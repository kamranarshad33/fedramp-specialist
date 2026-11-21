#!/usr/bin/env python3
"""
Query the FedRAMP Consolidated Rules for 2026 (fedramp-consolidated-rules.json).

The JSON is the machine-readable authority for rule text, force (MUST/SHOULD/MAY),
affected parties, class variation and effective dates. This tool exists so those
facts are read, not paraphrased from memory: every command prints the record as
stored, plus the markdown page and line where the rule is rendered, so an answer
can cite both.

    python3 scripts/rules.py rule MKT-FRP-SOF FRC-CSX-VVK
    python3 scripts/rules.py search "significant change" --affects Providers --force MUST
    python3 scripts/rules.py search vulnerability --track 20x --class C
    python3 scripts/rules.py family VDR
    python3 scripts/rules.py families [--markdown]
    python3 scripts/rules.py dates [--family FRC]
    python3 scripts/rules.py party Advisors
    python3 scripts/rules.py ksi [KSI-IAM | KSI-IAM-JIT]
    python3 scripts/rules.py define "significant change"
    python3 scripts/rules.py control IR-04
    python3 scripts/rules.py changed --since 2026-08-01
    python3 scripts/rules.py info

Standard library only. Paths resolve relative to this file, so it works from any cwd.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULES_JSON = ROOT / "corpus" / "rules" / "fedramp-consolidated-rules.json"
MD = ROOT / "corpus" / "2026-markdown"

FAMILY_PAGE_DIRS = [
    "reference",               # complete rendering, every subset
    "providers/20x/rules",
    "providers/rev5/rules",
    "agencies/rules",
    "assessors/rules",
    "advisors/rules",
    "responsibilities",
]


def load() -> dict:
    if not RULES_JSON.exists():
        sys.exit(f"rules JSON not found at {RULES_JSON}\nRun: bash {ROOT.as_posix()}/scripts/sync.sh --force")
    return json.loads(RULES_JSON.read_text(encoding="utf-8"))


# --------------------------------------------------------------------- walking

def iter_rules(d: dict):
    """Yield (family, variant, subset, rule_id, record) for all 246-ish rules.

    `variant` is 'all' for rules that apply on both tracks, or '20x' / 'rev5'
    for track-specific rules. A rule id is unique across the whole file.
    """
    for fam, fv in d["FRR"].items():
        for variant, subsets in fv["data"].items():
            for subset, rules in subsets.items():
                for rid, rec in rules.items():
                    yield fam, variant, subset, rid, rec


def subset_meta(d: dict, fam: str, variant: str, subset: str) -> dict:
    info = d["FRR"][fam]["info"]
    if variant == "all":
        return (info.get("subsets") or {}).get(subset, {})
    return ((info.get(variant) or {}).get("subsets") or {}).get(subset, {})


def effective_for(d: dict, fam: str) -> dict[str, dict]:
    """Effective-date blocks keyed by track. Families carry either one general
    block (`info.effective`) or separate `info.20x` / `info.rev5` blocks."""
    info = d["FRR"][fam]["info"]
    out = {}
    if "effective" in info:
        out["all"] = info["effective"]
    for t in ("20x", "rev5"):
        if isinstance(info.get(t), dict) and "effective" in info[t]:
            out[t] = info[t]["effective"]
    return out


def relevant_dates(eff: dict, variant: str, applicability: dict) -> dict:
    """The effective-date blocks that actually govern one rule.

    A rule in the shared `all` variant can still be track-limited by its subset
    (every FRC-CLA-* rule is 20x-only). Printing the family's Rev5 dates beside a
    20x-only rule reads as "this also applies to Rev5 from 2027-01-01", which is
    false — so filter by the subset's applicability types when they are given.
    """
    if variant in eff:
        return {variant: eff[variant]}
    if "all" in eff:
        return {"all": eff["all"]}
    types = [t.lower() for t in (applicability or {}).get("types", [])]
    picked = {k: v for k, v in eff.items() if not types or k in types}
    return picked or eff


# Labels match the rendered tables in the corpus (PAIN-n, LEV + IRV, ...), so a
# number quoted from this tool reads the same as the page it will be cited to.
PAIN_LABELS = {"irv_lev": "LEV + IRV", "nirv_lev": "LEV + NIRV", "nlev": "NLEV"}


UNITS = {"bizdays": "business days", "bizday": "business day"}


def unit(u: str | None, n=None) -> str:
    """Human unit for a stored timeframe_type ('bizdays' -> 'business days')."""
    u = UNITS.get(u or "", u or "")
    if n == 1 and u.endswith("s"):
        u = u[:-1]
    return u


def fmt_pain(pt: dict, compact: bool = False) -> list[str]:
    """Render a `pain_timeframes` table: Potential Agency Impact N-rating x
    reachability/exploitability -> maximum days. Highest impact first, because
    that is the row a reader is usually looking for."""
    rows = []
    for n in sorted(pt, key=lambda x: -int(x) if str(x).isdigit() else 0):
        cells = pt[n] or {}
        if not cells:
            rows.append(f"PAIN-{n}: no timeframe set")
            continue
        parts = []
        for key in ("irv_lev", "nirv_lev", "nlev"):
            c = cells.get(key)
            if not c:
                continue
            label = PAIN_LABELS.get(key, key)
            parts.append(f"{label} {c.get('timeframe_num')} {unit(c.get('timeframe_type'), c.get('timeframe_num'))}".rstrip())
        for key, c in cells.items():
            # Incident-report clocks (IEC-CSO-IIR/OIR/FIR) and anything upstream adds
            # later: the cell carries its own description, which is the only label
            # that means anything to a reader ("iir" does not).
            if key not in PAIN_LABELS:
                label = c.get("description") or key
                parts.append(f"{label} {c.get('timeframe_num')} {unit(c.get('timeframe_type'), c.get('timeframe_num'))}".rstrip())
        rows.append(f"PAIN-{n}: " + (" · " if compact else "; ").join(parts))
    return rows


def class_extras(v: dict) -> dict:
    """Everything in a class variant besides statement and force. These carry
    the numbers that decide outcomes (timeframes, remediation clocks, artifact
    lists), so they must never be dropped on the way to the reader."""
    return {k: x for k, x in v.items() if k not in ("statement", "force")}


def statements(rec: dict) -> list[tuple[str, str, str]]:
    """(class_label, force, statement). Class-varying rules return one row per class."""
    if rec.get("varies_by_class"):
        return [
            (f"Class {k.upper()}", v.get("force", ""), v.get("statement", ""))
            for k, v in rec["varies_by_class"].items()
        ]
    return [("", rec.get("force", ""), rec.get("statement", ""))]


# ------------------------------------------------------------------ markdown

def md_locations(needle: str, limit: int = 6) -> list[str]:
    """path:line hits for an exact string in the markdown corpus."""
    if not MD.exists():
        return []
    try:
        out = subprocess.run(
            ["grep", "-rnF", "--include=*.md", needle, str(MD)],
            capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=20,
        ).stdout
    except Exception:
        return []
    hits = []
    for line in out.splitlines():
        # "<path>:<line>:<text>". A Windows path has a colon of its own after the drive
        # letter, so split on the ".md:<digits>:" that ends the path, not on the first colon.
        m = re.match(r"(.+?\.md):(\d+):", line)
        if not m:
            continue
        path = Path(m.group(1))
        if ".git" in path.parts:
            continue
        try:
            rel = path.relative_to(MD).as_posix()
        except ValueError:
            continue
        hits.append(f"{rel}:{m.group(2)}")
    # The definitional rendering (`??? abstract "ID"`) is the one to cite first.
    hits.sort(key=lambda h: (not h.startswith("reference/"), h.count("/"), h))
    return hits[:limit]


def family_pages(web_name: str) -> list[str]:
    pages = []
    for d in FAMILY_PAGE_DIRS:
        p = MD / d / f"{web_name}.md"
        if p.exists():
            pages.append(p.relative_to(MD).as_posix())
    return pages


# ------------------------------------------------------------------ printing

def wrap(s: str, indent: str = "    ") -> str:
    return textwrap.fill(s, width=100, initial_indent=indent, subsequent_indent=indent)


def fmt_dates(eff: dict) -> str:
    dt = eff.get("date", {})
    g = dt.get("grace", {}) or {}
    parts = [
        f"is={eff.get('is')}",
        f"obtain={dt.get('obtain')}",
        f"maintain={dt.get('maintain')}",
        f"optional_adoption={dt.get('optional_adoption')}",
        f"grace={g.get('default')}" + (" (or until next assessment)" if g.get("until_next_assessment") else ""),
    ]
    return ", ".join(parts)


KNOWN = {"name", "statement", "force", "affects", "terms", "updated", "varies_by_class",
         "timeframe_num", "timeframe_type", "timeframe_num_min", "timeframe_num_max"}


def print_rule(d: dict, fam: str, variant: str, subset: str, rid: str, rec: dict, full: bool = True):
    fi = d["FRR"][fam]["info"]
    sm = subset_meta(d, fam, variant, subset)
    app = sm.get("applicability", {})
    print(f"{rid} — {rec.get('name')}")
    print(f"  family: {fam} ({fi.get('name')}) · subset: {subset} ({sm.get('name', '?')}) · track: {variant}")
    if app:
        print(f"  applies to: types={app.get('types')} paths={app.get('paths')} "
              f"classes={app.get('classes')} affects={app.get('affects')}")
    print(f"  affects: {', '.join(rec.get('affects', []))}")
    variants = rec.get("varies_by_class") or {}
    for label, force, stmt in statements(rec):
        head = f"  [{force}]" + (f" {label}:" if label else "")
        print(head)
        print(wrap(stmt))
        if not label:
            continue
        extras = class_extras(variants.get(label.split()[-1].lower(), {}))
        if "timeframe_num" in extras:
            tn = extras.pop('timeframe_num')
            print(f"      timeframe: {tn} {unit(extras.pop('timeframe_type', ''), tn)}".rstrip())
        if "pain_timeframes" in extras:
            pt = extras.pop("pain_timeframes")
            # The statement above says what the clock runs from; don't restate it here.
            print("      timeframes by PAIN (Potential Agency Impact N-rating):")
            if any(k in PAIN_LABELS for cells in pt.values() for k in (cells or {})):
                print("      (LEV = Likely Exploitable Vulnerability; IRV / NIRV = (Not) Internet-Reachable)")
            for row in fmt_pain(pt):
                print(f"        {row}")
        for k, v in extras.items():
            if isinstance(v, list) and all(isinstance(i, str) for i in v):
                print(f"      {k}:")
                for i in v:
                    print(wrap("- " + i, "        "))
            else:
                print(f"      {k}: {v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)}")
    if not full:
        return
    eff = effective_for(d, fam)
    for k, v in relevant_dates(eff, variant, app).items():
        print(f"  effective ({k}): {fmt_dates(v)}")
    if rec.get("timeframe_num") is not None:
        tn = rec["timeframe_num"]
        print(f"  timeframe: {tn} {unit(rec.get('timeframe_type'), tn)}")
    elif rec.get("timeframe_num_min") is not None:
        print(f"  timeframe: {rec['timeframe_num_min']}–{rec.get('timeframe_num_max')} "
              f"{unit(rec.get('timeframe_type'))}")
    if rec.get("terms"):
        print(f"  defined terms used: {', '.join(rec['terms'])}")
    # Everything else, verbatim — never silently drop a field.
    for k, v in rec.items():
        if k in KNOWN:
            continue
        if isinstance(v, str):
            print(f"  {k}:")
            print(wrap(v))
        else:
            print(f"  {k}: {json.dumps(v, ensure_ascii=False)}")
    upd = rec.get("updated") or []
    if upd:
        print("  history: " + " | ".join(f"{u.get('date')}: {u.get('comment')}" for u in upd))
    locs = md_locations(f'"{rid}"') or md_locations(rid)
    if locs:
        print(f"  rendered at: {', '.join(locs)}")
    print()


# ------------------------------------------------------------------ commands

def cmd_rule(d, a):
    want = {x.upper() for x in a.ids}
    found = set()
    for fam, var, sub, rid, rec in iter_rules(d):
        if rid.upper() in want:
            print_rule(d, fam, var, sub, rid, rec)
            found.add(rid.upper())
    for miss in sorted(want - found):
        # Maybe it is a KSI or a definition id.
        if miss.startswith("KSI-"):
            cmd_ksi(d, argparse.Namespace(id=miss))
        elif miss.startswith("FRD-"):
            rec = d["FRD"]["data"]["all"].get(miss)
            print_def(miss, rec) if rec else print(f"{miss}: not found")
        else:
            print(f"{miss}: not found. Try: rules.py search {miss.split('-')[-1]}")


def all_text(o) -> list[str]:
    """Every string anywhere inside a record. Searching only name + statement
    missed content that lives in following_information, notes, artifacts and
    class variants — e.g. the OSCAL mention in AGU-AGC-GRC."""
    if isinstance(o, str):
        return [o]
    if isinstance(o, dict):
        return [t for v in o.values() for t in all_text(v)]
    if isinstance(o, list):
        return [t for v in o for t in all_text(v)]
    return []


def matches(rec: dict, rid: str, rx: re.Pattern) -> bool:
    return bool(rx.search(" ".join([rid] + all_text(rec))))


def effective_applicability(d: dict, fam: str, variant: str, subset: str) -> dict:
    """Subset applicability, falling back to the family-level subset of the same
    name when a track-level subset carries no metadata (e.g. rev5 TFR in VDR)."""
    app = subset_meta(d, fam, variant, subset).get("applicability") or {}
    if not app and variant != "all":
        app = ((d["FRR"][fam]["info"].get("subsets") or {}).get(subset, {}) or {}).get("applicability") or {}
    return app


def class_applies(d, fam, variant, subset, rec, klass: str) -> tuple[bool, str]:
    """Does this rule speak to `klass`? Returns (applies, note).

    A rule that varies by class is decisive: it applies to exactly the classes it
    has statements for, even where its subset metadata disagrees (22 rules sit in
    B–D subsets yet carry Class A statements — see references/known-gaps.md).
    Otherwise the subset's class list decides; an empty list means unscoped."""
    k = klass.lower()
    variants = rec.get("varies_by_class") or {}
    listed = [c.lower() for c in effective_applicability(d, fam, variant, subset).get("classes", [])]
    if variants:
        ok = k in variants
        note = (f"subset lists {''.join(c.upper() for c in listed)}" if ok and listed and k not in listed else "")
        return ok, note
    return (not listed or k in listed), ""


def track_applies(d, fam, variant, subset, track: str) -> bool:
    t = track.lower()
    if variant != "all":
        return variant == t
    types = [x.lower() for x in effective_applicability(d, fam, variant, subset).get("types", [])]
    return not types or t in types


def cmd_search(d, a):
    rx = re.compile(a.text, re.I)
    n = 0
    for fam, var, sub, rid, rec in iter_rules(d):
        if a.family and fam != a.family.upper():
            continue
        if a.track and a.track.lower() != "all" and not track_applies(d, fam, var, sub, a.track):
            continue
        if a.affects and a.affects.lower() not in [x.lower() for x in rec.get("affects", [])]:
            continue
        rows = statements(rec)
        if a.force and not any(f == a.force.upper() for _, f, _ in rows):
            continue
        cnote = ""
        if a.klass:
            ok, cnote = class_applies(d, fam, var, sub, rec, a.klass)
            if not ok:
                continue
        if not matches(rec, rid, rx):
            continue
        n += 1
        if a.brief:
            forces = "/".join(sorted({f for _, f, _ in rows}))
            if a.klass and rec.get("varies_by_class"):
                v = rec["varies_by_class"][a.klass.lower()]
                forces = v.get("force", forces)
            flag = f"  [!] {cnote}" if cnote else ""
            print(f"{rid:<16} [{forces}] {rec.get('name')}  ({fam}, {var}){flag}")
        else:
            print_rule(d, fam, var, sub, rid, rec, full=False)
    print(f"-- {n} rule(s)")


def cmd_family(d, a):
    fam = a.code.upper()
    if fam not in d["FRR"]:
        sys.exit(f"unknown family {fam}; known: {', '.join(d['FRR'])}")
    fi = d["FRR"][fam]["info"]
    print(f"{fam} — {fi['name']}  (status: {fi.get('status')}, tag: {fi.get('tag')})")
    print(wrap(fi.get("purpose", ""), "  "))
    for k, v in effective_for(d, fam).items():
        print(f"  effective ({k}): {fmt_dates(v)}")
    pages = family_pages(fi["web_name"])
    print(f"  markdown: {', '.join(pages) or '(none found)'}")
    if fi.get("flows"):
        print(f"  flows: {json.dumps(fi['flows'], ensure_ascii=False)[:600]}")
    print()
    for fam2, var, sub, rid, rec in iter_rules(d):
        if fam2 != fam:
            continue
        forces = "/".join(sorted({f for _, f, _ in statements(rec)}))
        print(f"  {rid:<16} {var:<5} [{forces:<11}] {rec.get('name')}  -> {', '.join(rec.get('affects', []))}")


def cmd_families(d, a):
    rows = []
    counts: dict[str, int] = {}
    for fam, *_ in iter_rules(d):
        counts[fam] = counts.get(fam, 0) + 1
    for fam, fv in d["FRR"].items():
        fi = fv["info"]
        eff = effective_for(d, fam)
        parts = []
        for k, v in eff.items():
            dt = v.get("date", {})
            parts.append(f"{k}: obtain {dt.get('obtain')}, maintain {dt.get('maintain')}")
        affects = sorted({p for f2, _, _, _, r in iter_rules(d) if f2 == fam for p in r.get("affects", [])})
        rows.append((fam, fi["name"], counts.get(fam, 0), ", ".join(affects), "; ".join(parts),
                     f"reference/{fi['web_name']}.md", fi.get("purpose", "")))
    if a.markdown:
        print("# FedRAMP rule families (FRR) — generated")
        print()
        print(f"_Generated by `scripts/rules.py families --markdown` from rules version "
              f"{d['info']['version']} ({d['info']['last_updated']}). Do not hand-edit; "
              f"`scripts/sync.sh` rebuilds it._")
        print()
        print("| Code | Family | Rules | Affects | Effective | Full page |")
        print("|---|---|---|---|---|---|")
        for r in rows:
            print(f"| `{r[0]}` | {r[1]} | {r[2]} | {r[3]} | {r[4]} | `{r[5]}` |")
        print()
        print("## Purpose of each family")
        print()
        for r in rows:
            print(f"- **{r[0]} — {r[1]}.** {r[6]}")
        print()
        print("## Other datasets in the same file")
        print()
        print(f"- **FRD — FedRAMP Definitions** ({len(d['FRD']['data']['all'])} terms). "
              "A defined term inside a rule must be read with its definition. `rules.py define <term>`.")
        ks = sum(len(t['indicators']) for t in d['KSI'].values())
        print(f"- **KSI — Key Security Indicators** ({len(d['KSI'])} themes, {ks} indicators; 20x). "
              "`rules.py ksi`.")
        print(f"- **CTL — Rev5 control guidance** ({sum(len(v) for v in d['CTL'].values())} controls across "
              f"{len(d['CTL'])} families). `rules.py control <ID>`.")
    else:
        for r in rows:
            print(f"{r[0]:<4} {r[1]:<48} {r[2]:>3} rules  affects: {r[3]}")
            print(f"     {r[4]}")


def cmd_dates(d, a):
    for fam in d["FRR"]:
        if a.family and fam != a.family.upper():
            continue
        print(f"{fam} — {d['FRR'][fam]['info']['name']}")
        for k, v in effective_for(d, fam).items():
            print(f"  {k:<4} {fmt_dates(v)}")


def cmd_party(d, a):
    party = a.name.lower()
    by: dict[str, list] = {}
    for fam, var, sub, rid, rec in iter_rules(d):
        if party in [x.lower() for x in rec.get("affects", [])]:
            by.setdefault(fam, []).append((rid, var, sub, rec))
    total = sum(len(v) for v in by.values())
    print(f"{total} rule(s) affect {a.name}")
    for fam, items in by.items():
        print(f"\n{fam} — {d['FRR'][fam]['info']['name']}")
        for rid, var, sub, rec in items:
            forces = "/".join(sorted({f for _, f, _ in statements(rec)}))
            if a.full:
                # Full record: a statement ending "the following information:" is
                # meaningless without its `following_information` list.
                print()
                print_rule(d, fam, var, sub, rid, rec)
            else:
                print(f"  {rid:<16} {var:<5} [{forces}] {rec.get('name')}")


def cmd_ksi(d, a):
    want = (a.id or "").upper()
    for tid, t in d["KSI"].items():
        if want and not (want == t["id"] or want.startswith(t["id"] + "-")):
            continue
        print(f"{t['id']} — {t['name']}  (status: {t.get('status')})")
        if not want:
            for iid, ind in t["indicators"].items():
                print(f"  {iid:<14} {ind.get('name')}")
            continue
        for iid, ind in t["indicators"].items():
            if want != t["id"] and iid != want:
                continue
            print(f"  {iid} — {ind.get('name')}")
            if ind.get("statement"):
                print(wrap(ind["statement"], "      "))
            for k, v in ind.items():
                if k in ("name", "statement", "updated"):
                    continue
                print(f"      {k}: {json.dumps(v, ensure_ascii=False)}")
            locs = md_locations(iid, 3)
            if locs:
                print(f"      rendered at: {', '.join(locs)}")


def print_def(fid: str, rec: dict):
    print(f"{fid} — {rec.get('term')}")
    print(wrap(rec.get("definition", "")))
    for k, v in rec.items():
        if k in ("term", "definition", "updated"):
            continue
        print(f"    {k}: {v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)}")
    print()


def cmd_define(d, a):
    rx = re.compile(a.term, re.I)
    n = 0
    for fid, rec in d["FRD"]["data"]["all"].items():
        names = [rec.get("term", "")] + rec.get("alts", [])
        if any(rx.search(x) for x in names) or (a.anywhere and rx.search(rec.get("definition", ""))):
            print_def(fid, rec)
            n += 1
    if not n:
        print(f"No defined term matches '{a.term}'. FedRAMP then expects the plain-language meaning "
              f"(FRD purpose). Try --anywhere to search definition text.")


def cmd_control(d, a):
    m = re.match(r"^\s*([A-Za-z]{2})[-\s]?(\d+)(?:[.(\-](\d+)\)?)?\s*$", a.id)
    if not m:
        sys.exit(f"unrecognised control id {a.id!r}; use e.g. AC-2, AC-02, AC-2(1), ac-2.1")
    fam = m.group(1).upper()
    base = f"{fam}-{int(m.group(2)):02d}"
    want = f"{base}-{int(m.group(3)):02d}" if m.group(3) else base
    fams = [fam] if fam in d["CTL"] else []
    n = 0
    for f in fams:
        for cid, rec in d["CTL"][f].items():
            cu = cid.upper()
            # exact control, or (when no enhancement was asked for) its enhancements
            if cu == want or (not m.group(3) and cu.startswith(want + "-")):
                print(cid)
                for k, v in rec.items():
                    if isinstance(v, list):
                        for line in v:
                            print(wrap(str(line)))
                    else:
                        print(wrap(f"{k}: {v}"))
                n += 1
    # Controls are also cited from KSIs, lower-case with dots (ac-2.2).
    # KSIs cite controls lower-case, unpadded, dotted: ac-2, ac-2.1
    dotted = f"{fam.lower()}-{int(m.group(2))}" + (f".{int(m.group(3))}" if m.group(3) else "")
    ksis = [iid for t in d["KSI"].values() for iid, ind in t["indicators"].items()
            if any(c.lower() == dotted or (not m.group(3) and c.lower().startswith(dotted + "."))
                   for c in ind.get("controls", []))]
    if ksis:
        print(f"cited by KSIs: {', '.join(ksis)}")
    if not n and not ksis:
        print(f"No FedRAMP-specific guidance for {a.id} in CTL (that dataset only carries controls "
              f"FedRAMP adds guidance to). Check reference/controls/ and providers/rev5/controls/.")


def cmd_changed(d, a):
    rows = []
    for fam, var, sub, rid, rec in iter_rules(d):
        for u in rec.get("updated", []):
            if u.get("date", "") >= a.since:
                rows.append((u["date"], rid, rec.get("name"), u.get("comment", "")))
    for fid, rec in d["FRD"]["data"]["all"].items():
        for u in rec.get("updated", []):
            if u.get("date", "") >= a.since:
                rows.append((u["date"], fid, rec.get("term"), u.get("comment", "")))
    for t in d["KSI"].values():
        for iid, ind in t["indicators"].items():
            for u in ind.get("updated", []):
                if u.get("date", "") >= a.since:
                    rows.append((u["date"], iid, ind.get("name"), u.get("comment", "")))
    for date, rid, name, comment in sorted(rows, reverse=True):
        print(f"{date}  {rid:<16} {name}\n            {comment}")
    print(f"-- {len(rows)} change record(s) since {a.since}")


def cmd_info(d, a):
    i = d["info"]
    print(f"{i['title']} — version {i['version']}, last updated {i['last_updated']}")
    print(f"rules: {sum(1 for _ in iter_rules(d))}  definitions: {len(d['FRD']['data']['all'])}  "
          f"KSI indicators: {sum(len(t['indicators']) for t in d['KSI'].values())}  "
          f"control guidance: {sum(len(v) for v in d['CTL'].values())}")
    src = MD / "_sources.json"
    if src.exists():
        s = json.loads(src.read_text(encoding="utf-8"))
        print(f"markdown built {s.get('generated_at')} from rules@{s['rules']['sha'][:8]}, site@{s['site']['sha'][:8]}")
    print("default artifacts expected for every rule:")
    for x in i.get("default_artifacts", {}).get("FRR", []):
        print(wrap("- " + x))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)

    s = sp.add_parser("rule"); s.add_argument("ids", nargs="+"); s.set_defaults(fn=cmd_rule)
    s = sp.add_parser("search"); s.add_argument("text")
    s.add_argument("--family"); s.add_argument("--affects"); s.add_argument("--force")
    s.add_argument("--track", choices=["20x", "rev5", "all"]); s.add_argument("--class", dest="klass")
    s.add_argument("--brief", action="store_true"); s.set_defaults(fn=cmd_search)
    s = sp.add_parser("family"); s.add_argument("code"); s.set_defaults(fn=cmd_family)
    s = sp.add_parser("families"); s.add_argument("--markdown", action="store_true"); s.set_defaults(fn=cmd_families)
    s = sp.add_parser("dates"); s.add_argument("--family"); s.set_defaults(fn=cmd_dates)
    s = sp.add_parser("party"); s.add_argument("name"); s.add_argument("--full", action="store_true"); s.set_defaults(fn=cmd_party)
    s = sp.add_parser("ksi"); s.add_argument("id", nargs="?"); s.set_defaults(fn=cmd_ksi)
    s = sp.add_parser("define"); s.add_argument("term"); s.add_argument("--anywhere", action="store_true"); s.set_defaults(fn=cmd_define)
    s = sp.add_parser("control"); s.add_argument("id"); s.set_defaults(fn=cmd_control)
    s = sp.add_parser("changed"); s.add_argument("--since", required=True); s.set_defaults(fn=cmd_changed)
    s = sp.add_parser("info"); s.set_defaults(fn=cmd_info)

    a = p.parse_args()
    # Rule text is UTF-8. A Windows pipe would otherwise get a legacy code page and \r\n.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    a.fn(load(), a)


if __name__ == "__main__":
    main()

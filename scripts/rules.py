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
    python3 scripts/rules.py profile 20x A
    python3 scripts/rules.py family VDR
    python3 scripts/rules.py families [--markdown]
    python3 scripts/rules.py dates [--family FRC]
    python3 scripts/rules.py party Advisors
    python3 scripts/rules.py ksi [KSI-IAM | KSI-IAM-JIT] [--class A]
    python3 scripts/rules.py define "significant change"
    python3 scripts/rules.py control IR-04 [--class D]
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
    """Yield (family, variant, subset, rule_id, record) for every rule.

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
    common = (info.get("subsets") or {}).get(subset, {})
    if variant == "all":
        return common
    # A track bucket may have no subset declaration of its own (VDR's 20x and rev5
    # TFR buckets); the common declaration of the same name then governs.
    return ((info.get(variant) or {}).get("subsets") or {}).get(subset) or common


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


CLASS_KEYS = ("a", "b", "c", "d")


def release_name(d: dict) -> str:
    """FedRAMP's name for the release. Since CR26.v33 `info.version` is a
    two-digit string and the name is `info.meta.baseline` + ".v" + version
    (CR26.v33); earlier files had a date-based version (2026.11.02.01) and no
    `meta`, so the version itself is the name."""
    i = d["info"]
    base = (i.get("meta") or {}).get("baseline")
    return f"{base}.v{i['version']}" if base else str(i["version"])


def resolve(rec: dict, klass: str) -> dict:
    """The content one class reads, for a rule or a KSI. Each field that the
    class entry in `varies_by_class` supplies replaces the common field whole (a
    list or object included); fields it omits inherit the common value; and
    `applicable` only selects the class, it is not content. This is FedRAMP's
    own reading: the rules repo's AGENTS.md (step 4) and
    tools/src/class-content.ts (resolveClassContent)."""
    out = {k: v for k, v in rec.items() if k != "varies_by_class"}
    out.update((rec.get("varies_by_class") or {}).get(klass.lower()) or {})
    out.pop("applicable", None)
    return out


def rule_subsets(d: dict, fam: str, variant: str, subset: str) -> list[dict]:
    """The subset declarations that govern a rule: the common one under
    `info.subsets` and, for a rule in a track bucket, that track's one as well
    (tools/src/class-content.ts, getRuleSubsets)."""
    info = d["FRR"][fam]["info"]
    found = [(info.get("subsets") or {}).get(subset)]
    if variant in ("20x", "rev5"):
        found.append(((info.get(variant) or {}).get("subsets") or {}).get(subset))
    return [s for s in found if s]


def applicable_classes(d: dict, fam: str, variant: str, subset: str, rec: dict) -> tuple[list[str], list[str], dict]:
    """(classes the rule applies to, classes its subsets list, the rule's own flags).

    The classes the subset declarations list, then the rule's
    `varies_by_class.<class>.applicable`: true adds that class, false removes
    it, and no flag leaves the subset's answer (AGENTS.md step 2;
    tools/src/class-content.ts, getApplicableClasses). Before CR26.v33 no rule
    carried the flag."""
    listed = sorted({c.lower() for s in rule_subsets(d, fam, variant, subset)
                     for c in (s.get("applicability") or {}).get("classes", [])})
    vbc = rec.get("varies_by_class") or {}
    if vbc and not d["info"].get("meta"):
        # Files before CR26.v33 had no `applicable` flag: a rule that varied by
        # class applied to exactly the classes it had entries for.
        return sorted(vbc), listed, {}
    flags = {k: v["applicable"] for k, v in vbc.items() if isinstance(v.get("applicable"), bool)}
    classes = (set(listed) | {k for k, f in flags.items() if f}) - {k for k, f in flags.items() if not f}
    return sorted(classes), listed, flags


def class_extras(v: dict) -> dict:
    """Everything a class entry sets besides statement and force. These carry
    the numbers that decide outcomes (timeframes, remediation clocks, artifact
    lists), so they must never be dropped on the way to the reader."""
    return {k: x for k, x in v.items() if k not in ("statement", "force", "applicable")}


def statements(rec: dict, classes: list[str] | None = None) -> list[tuple[str, str, str, dict]]:
    """(class_label, force, statement, class_fields) rows.

    A rule without class variation gives one unlabelled row. A rule that varies
    by class gives one row per group of `classes` whose own entries read the
    same. Force and statement are resolved, so a class that inherits them still
    shows them; class_fields are the fields that class sets itself. Without
    `classes`, every class that has an entry and is not switched off is shown."""
    vbc = rec.get("varies_by_class") or {}
    if not vbc:
        return [("", rec.get("force", ""), rec.get("statement", ""), {})]
    if not classes:
        classes = [c for c in sorted(vbc) if vbc[c].get("applicable") is not False]
    groups: list[tuple[list[str], dict]] = []
    index: dict[str, int] = {}
    for c in classes:
        own = {k: v for k, v in (vbc.get(c) or {}).items() if k != "applicable"}
        key = json.dumps(own, sort_keys=True, ensure_ascii=False)
        if key in index:
            groups[index[key]][0].append(c)
        else:
            index[key] = len(groups)
            groups.append(([c], own))
    rows = []
    for cs, own in groups:
        r = resolve(rec, cs[0])
        label = ("Class " if len(cs) == 1 else "Classes ") + ", ".join(c.upper() for c in cs)
        rows.append((label, r.get("force", ""), r.get("statement", ""), own))
    return rows


def ksi_forces(ind: dict) -> str:
    """A KSI's force by class, grouped ('A MAY · B, C, D MUST'). CR26.v33 gave 43
    of the 46 KSIs a force per class; the other three carry one force for all."""
    vbc = ind.get("varies_by_class") or {}
    if not vbc:
        return ind.get("force", "")
    groups: dict[str, list[str]] = {}
    for c in sorted(vbc):
        groups.setdefault(resolve(ind, c).get("force", ""), []).append(c.upper())
    return " · ".join(f"{', '.join(cs)} {f}" for f, cs in groups.items())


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
    classes, listed, flags = applicable_classes(d, fam, variant, subset, rec)
    if flags:
        print(f"  classes: {', '.join(c.upper() for c in classes) or 'none'} (the subset lists "
              f"{''.join(c.upper() for c in listed) or 'none'}; this rule sets "
              + ", ".join(f"Class {k.upper()} applicable={str(v).lower()}" for k, v in sorted(flags.items())) + ")")
    print(f"  affects: {', '.join(rec.get('affects', []))}")
    for label, force, stmt, own in statements(rec, classes):
        head = f"  [{force}]" + (f" {label}:" if label else "")
        print(head)
        print(wrap(stmt))
        if not label:
            continue
        extras = class_extras(own)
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
    """Does this rule apply to `klass`? Returns (applies, note).

    FedRAMP's reading since CR26.v33 (applicable_classes): the classes the
    subset lists, changed by the rule's own `applicable` flags. The note says
    when the rule itself added a class its subset does not list. A rule whose
    subsets list no class at all (the assessor, advisor and FedRAMP subsets) is
    not scoped by class: it matches every class, with a note saying so."""
    k = klass.lower()
    classes, listed, flags = applicable_classes(d, fam, variant, subset, rec)
    if not listed and not flags and not (rec.get("varies_by_class") and not d["info"].get("meta")):
        return True, "subset lists no class"
    if k not in classes:
        return False, ""
    if listed and k not in listed:
        return True, f"Class {k.upper()} by this rule; subset lists {''.join(c.upper() for c in listed)}"
    return True, ""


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
        cnote = ""
        if a.klass:
            ok, cnote = class_applies(d, fam, var, sub, rec, a.klass)
            if not ok:
                continue
        rows = statements(rec, applicable_classes(d, fam, var, sub, rec)[0])
        # With --class, the force that counts is the one that class reads.
        forces_here = ({resolve(rec, a.klass).get("force", "")} if a.klass
                       else {f for _, f, _, _ in rows})
        if a.force and a.force.upper() not in forces_here:
            continue
        if not matches(rec, rid, rx):
            continue
        n += 1
        if a.brief:
            forces = "/".join(sorted(forces_here))
            flag = f"  [!] {cnote}" if cnote else ""
            print(f"{rid:<16} [{forces}] {rec.get('name')}  ({fam}, {var}){flag}")
        else:
            print_rule(d, fam, var, sub, rid, rec, full=False)
    print(f"-- {n} rule(s)")


PROFILE_FORCE_ORDER = ["MUST", "MUST NOT", "SHOULD", "SHOULD NOT", "MAY", "unspecified"]


def profile_rules(d: dict, ctype: str, klass: str) -> list[tuple[str, str, str]]:
    """(rule_id, name, force) for one provider profile, FedRAMP's own selection
    (rules repo tools/src/reports/profile.ts, `bun report profile <type> <class>`):
    rules that affect Providers, sit in the shared or that type's bucket, whose
    subset declarations list the type, and that apply to the class once the
    rule's own `applicable` flags are read. Paths are not filtered."""
    t = {"20x": "20x", "rev5": "Rev5"}[ctype.lower()]
    k = klass.lower()
    out = []
    for fam, var, sub, rid, rec in iter_rules(d):
        if "Providers" not in rec.get("affects", []) or var not in ("all", t.lower()):
            continue
        types = {x for s in rule_subsets(d, fam, var, sub) for x in (s.get("applicability") or {}).get("types", [])}
        if t not in types or k not in applicable_classes(d, fam, var, sub, rec)[0]:
            continue
        out.append((rid, rec.get("name", ""), resolve(rec, k).get("force") or "unspecified"))
    return out


def cmd_profile(d, a):
    rows = profile_rules(d, a.type, a.klass)
    t = {"20x": "20x", "rev5": "Rev5"}[a.type.lower()]
    print(f"{release_name(d)}: {t} Class {a.klass.upper()} provider profile, {len(rows)} rules")
    forces = PROFILE_FORCE_ORDER + sorted({f for *_, f in rows} - set(PROFILE_FORCE_ORDER))
    for f in forces:
        group = [(rid, name) for rid, name, g in rows if g == f]
        if group:
            print(f"\n{f} ({len(group)}):")
            for rid, name in group:
                print(f"  {rid:<16} {name}")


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
        classes = applicable_classes(d, fam, var, sub, rec)[0]
        forces = "/".join(sorted({f for _, f, _, _ in statements(rec, classes)}))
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
        print(f"_Generated by `scripts/rules.py families --markdown` from rules "
              f"{release_name(d)} ({d['info']['last_updated']}). Do not hand-edit; "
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
              "`rules.py ksi`; force by class: `rules.py ksi --class A`.")
        print(f"- **CTL — Rev5 controls** ({sum(len(v) for v in d['CTL'].values())} controls across "
              f"{len(d['CTL'])} families: force by class for Classes B-D, the yearly assessment flag, and "
              f"FedRAMP guidance or parameters where given). `rules.py control <ID>`.")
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
            classes = applicable_classes(d, fam, var, sub, rec)[0]
            forces = "/".join(sorted({f for _, f, _, _ in statements(rec, classes)}))
            if a.full:
                # Full record: a statement ending "the following information:" is
                # meaningless without its `following_information` list.
                print()
                print_rule(d, fam, var, sub, rid, rec)
            else:
                print(f"  {rid:<16} {var:<5} [{forces}] {rec.get('name')}")


def cmd_ksi(d, a):
    want = (a.id or "").upper()
    k = (getattr(a, "klass", None) or "").lower()
    tally: dict[str, int] = {}
    for tid, t in d["KSI"].items():
        if want and not (want == t["id"] or want.startswith(t["id"] + "-")):
            continue
        print(f"{t['id']} — {t['name']}  (status: {t.get('status')})")
        for iid, ind in t["indicators"].items():
            if want and want != t["id"] and iid != want:
                continue
            # With --class, the force that class reads; otherwise force by class.
            force = resolve(ind, k).get("force", "") if k else ksi_forces(ind)
            if k:
                tally[force] = tally.get(force, 0) + 1
            if not want:
                print(f"  {iid:<14} [{force}] {ind.get('name')}")
                continue
            print(f"  {iid} — {ind.get('name')}")
            print(f"      force: {force}" + (f" (Class {k.upper()})" if k else ""))
            stmt = resolve(ind, k).get("statement") if k else ind.get("statement")
            if stmt:
                print(wrap(stmt, "      "))
            for c, e in sorted((ind.get("varies_by_class") or {}).items()):
                other = {x: y for x, y in e.items() if x not in ("force", "applicable")}
                if other and not k:
                    print(f"      Class {c.upper()} sets: {json.dumps(other, ensure_ascii=False)}")
            for f, v in ind.items():
                if f in ("name", "statement", "updated", "varies_by_class", "force"):
                    continue
                print(f"      {f}: {json.dumps(v, ensure_ascii=False)}")
            locs = md_locations(iid, 3)
            if locs:
                print(f"      rendered at: {', '.join(locs)}")
    if k and tally:
        print(f"-- Class {k.upper()}: " + ", ".join(f"{n} {f or '(no force)'}" for f, n in sorted(tally.items())))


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


CTL_META = ("varies_by_class", "assess_yearly_by_class", "updated")


def print_ctl_field(label: str, v) -> None:
    if isinstance(v, list):
        print(wrap(f"{label}:"))
        for line in v:
            print(wrap(line if isinstance(line, str) else json.dumps(line, ensure_ascii=False), "        "))
    else:
        print(wrap(f"{label}: {v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)}"))


def print_control(cid: str, rec: dict, klass: str | None = None) -> None:
    """One CTL entry. FedRAMP files guidance and parameter values under one control
    or enhancement, common to all classes or for one class (rules repo AGENTS.md
    step 6), so every label says which control and which classes a value is for:
    a value must not be carried to a related control, an enhancement or a KSI."""
    vbc = rec.get("varies_by_class") or {}
    yearly = rec.get("assess_yearly_by_class") or {}
    print(f"{cid}  (the FedRAMP values below apply to {cid} only)")
    if klass:
        k = klass.lower()
        if vbc and k not in vbc:
            print(wrap(f"Class {k.upper()}: no entry; CTL covers the Rev5 baselines of Classes "
                       f"{', '.join(c.upper() for c in sorted(vbc))}."))
            return
        force = (vbc.get(k) or {}).get("force")
        line = f"Class {k.upper()}: force {force or 'not given'}"
        if force == "MUST":
            line += " (in the FRC-CSF-BSL baseline)"
        if k in yearly:
            line += f"; assessed every year (IVV-CSF-AIA list): {'yes' if yearly[k] else 'no'}"
        print(wrap(line))
        content = {fld: v for fld, v in resolve(rec, k).items() if fld not in CTL_META and fld != "force"}
        for fld, v in content.items():
            print_ctl_field(f"{fld} (Class {k.upper()})", v)
        if not content:
            print(wrap("No FedRAMP guidance or FedRAMP-assigned parameter values for this class."))
    else:
        if vbc:
            # MUST for a class = the control is in that class's baseline list in
            # FRC-CSF-BSL (checked for CR26.v33).
            print(wrap("force by class (MUST = in the FRC-CSF-BSL baseline): "
                       + " · ".join(f"{c.upper()} {e.get('force')}" for c, e in sorted(vbc.items()))))
        if yearly:
            print(wrap("assessed every year (IVV-CSF-AIA list) by class: "
                       + " · ".join(f"{c.upper()} {'yes' if f else 'no'}" for c, f in sorted(yearly.items()))))
        for fld, v in rec.items():
            if fld not in CTL_META:
                print_ctl_field(f"{fld} (all classes)" if vbc else fld, v)
        # Class-specific values, one block per group of classes that read the same.
        groups: dict[str, list[str]] = {}
        for c in sorted(vbc):
            own = {x: y for x, y in vbc[c].items() if x != "force"}
            if own:
                groups.setdefault(json.dumps(own, sort_keys=True, ensure_ascii=False), []).append(c.upper())
        for key, cs in groups.items():
            for fld, v in json.loads(key).items():
                print_ctl_field(f"{fld} ({'Class' if len(cs) == 1 else 'Classes'} {', '.join(cs)} only)", v)
        if not groups and not any(fld not in CTL_META for fld in rec):
            print(wrap("No FedRAMP guidance or FedRAMP-assigned parameter values."))
    if rec.get("updated"):
        print_ctl_field("history", [f"{u.get('date')}: {u.get('comment')}" for u in rec["updated"]])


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
                print_control(cid, rec, getattr(a, "klass", None))
                n += 1
    # Controls are also cited from KSIs, lower-case with dots (ac-2.2).
    # KSIs cite controls lower-case, unpadded, dotted: ac-2, ac-2.1
    dotted = f"{fam.lower()}-{int(m.group(2))}" + (f".{int(m.group(3))}" if m.group(3) else "")
    ksis = [iid for t in d["KSI"].values() for iid, ind in t["indicators"].items()
            if any(c.lower() == dotted or (not m.group(3) and c.lower().startswith(dotted + "."))
                   for c in ind.get("controls", []))]
    if ksis:
        print(wrap(f"KSIs that list {a.id} in their control mapping: {', '.join(ksis)}. A mapping only: "
                   f"the control's FedRAMP guidance and parameter values above are not part of those KSIs.", ""))
    if not n and not ksis:
        print(f"{a.id} has no entry in CTL. Since CR26.v33 CTL lists every control in the Rev5 Class B-D "
              f"baselines (FRC-CSF-BSL); earlier releases listed only the controls FedRAMP added guidance to. "
              f"Check reference/controls/ and providers/rev5/controls/.")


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
    print(f"{i['title']} — {release_name(d)} (info.version {i['version']}), last updated {i['last_updated']}")
    print(f"rules: {sum(1 for _ in iter_rules(d))}  definitions: {len(d['FRD']['data']['all'])}  "
          f"KSI indicators: {sum(len(t['indicators']) for t in d['KSI'].values())}  "
          f"CTL controls: {sum(len(v) for v in d['CTL'].values())}")
    profiles = (i.get("meta") or {}).get("profiles") or {}
    if profiles:
        print("provider profiles: " + "; ".join(f"{t} Classes {', '.join(c.upper() for c in cs)}"
                                                for t, cs in profiles.items()))
    src = MD / "_sources.json"
    if src.exists():
        s = json.loads(src.read_text(encoding="utf-8"))
        print(f"markdown built {s.get('generated_at')} from rules@{s['rules']['sha'][:8]}, site@{s['site']['sha'][:8]}")
    # CR26.v33 removed the shared default artifact list; rules carry their own.
    arts = (i.get("default_artifacts") or {}).get("FRR", [])
    if arts:
        print("default artifacts expected for every rule:")
        for x in arts:
            print(wrap("- " + x))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)

    s = sp.add_parser("rule"); s.add_argument("ids", nargs="+"); s.set_defaults(fn=cmd_rule)
    s = sp.add_parser("search"); s.add_argument("text")
    s.add_argument("--family"); s.add_argument("--affects"); s.add_argument("--force")
    s.add_argument("--track", choices=["20x", "rev5", "all"]); s.add_argument("--class", dest="klass")
    s.add_argument("--brief", action="store_true"); s.set_defaults(fn=cmd_search)
    s = sp.add_parser("profile"); s.add_argument("type", choices=["20x", "rev5", "Rev5"])
    s.add_argument("klass", metavar="class", choices=list("ABCDabcd")); s.set_defaults(fn=cmd_profile)
    s = sp.add_parser("family"); s.add_argument("code"); s.set_defaults(fn=cmd_family)
    s = sp.add_parser("families"); s.add_argument("--markdown", action="store_true"); s.set_defaults(fn=cmd_families)
    s = sp.add_parser("dates"); s.add_argument("--family"); s.set_defaults(fn=cmd_dates)
    s = sp.add_parser("party"); s.add_argument("name"); s.add_argument("--full", action="store_true"); s.set_defaults(fn=cmd_party)
    s = sp.add_parser("ksi"); s.add_argument("id", nargs="?"); s.add_argument("--class", dest="klass")
    s.set_defaults(fn=cmd_ksi)
    s = sp.add_parser("define"); s.add_argument("term"); s.add_argument("--anywhere", action="store_true"); s.set_defaults(fn=cmd_define)
    s = sp.add_parser("control"); s.add_argument("id"); s.add_argument("--class", dest="klass", choices=list("ABCDabcd"))
    s.set_defaults(fn=cmd_control)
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

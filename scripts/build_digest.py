#!/usr/bin/env python3
"""
Compile the complete rule set into a dense, citable digest, and install the
FedRAMP Specialist subagent with that digest embedded in its instructions.

    python3 scripts/build_digest.py                 # digest + agent
    python3 scripts/build_digest.py --digest-only

WHY THE DIGEST IS GENERATED, NOT WRITTEN

The agent is meant to know every rule "by heart": to recognise that a client's
question touches VDR-TFR-* or FRC-CLA-ASF without first searching for them. The
only honest way to give a model that is to put every rule in front of it on
turn one. Writing that list by hand would make it wrong the first time FedRAMP
edits a rule, and FedRAMP edits rules roughly monthly. So the digest is built
from fedramp-consolidated-rules.json on every sync, and the agent file is
rebuilt from agent-template.md at the same moment. Nothing in either is typed.

The digest is a MAP, not a quotation source: statements are verbatim, but
notes, examples and schemas are omitted for length. Anything going into a
client document is re-read with `rules.py rule <ID>` first.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import rules as R  # noqa: E402

DIGEST = ROOT / "references" / "rules-digest.md"
TEMPLATE = ROOT / "agent-template.md"
import os  # noqa: E402
AGENT = Path(os.environ.get("FEDRAMP_AGENT_PATH", Path.home() / ".claude" / "agents" / "fedramp-specialist.md"))


def eff_line(d, fam) -> str:
    out = []
    for track, e in R.effective_for(d, fam).items():
        dt = e.get("date", {})
        g = dt.get("grace", {}) or {}
        grace = g.get("default")
        if g.get("until_next_assessment"):
            grace = f"{grace} or next assessment"
        label = {"all": "both tracks", "20x": "20x", "rev5": "Rev5"}[track]
        out.append(f"{label}: {e.get('is')}; optional adoption {dt.get('optional_adoption')}, "
                   f"obtain {dt.get('obtain')}, maintain {dt.get('maintain')}, grace ends {grace}")
    return " · ".join(out)


def applicability(meta: dict) -> str:
    a = meta.get("applicability") or {}
    bits = []
    if a.get("types"):
        bits.append("/".join(a["types"]))
    if a.get("paths"):
        bits.append("/".join(a["paths"]) + " path")
    if a.get("classes"):
        bits.append("Class " + "".join(a["classes"]))
    if a.get("affects"):
        bits.append("→ " + ", ".join(a["affects"]))
    return " · ".join(bits)


def rule_lines(d: dict, fam: str, variant: str, subset: str, rid: str, rec: dict) -> list[str]:
    classes, listed, flags = R.applicable_classes(d, fam, variant, subset, rec)
    rows = R.statements(rec, classes)
    # Since CR26.v33 a rule can add or drop a class its subset lists; the subset
    # line above it would otherwise mislead, so say which classes it covers.
    scope = (f" _(Classes {''.join(c.upper() for c in classes) or 'none'}; the subset lists "
             f"{''.join(c.upper() for c in listed) or 'none'})_" if flags else "")
    extra = []
    fi = rec.get("following_information") or rec.get("following_information_bullets")
    if fi:
        items = fi if isinstance(fi, list) else [fi]
        extra.append("  - includes: " + " | ".join(str(x) for x in items))
    if rec.get("timeframe_num") is not None or rec.get("timeframe_num_min") is not None:
        tf = rec.get("timeframe_num", f"{rec.get('timeframe_num_min')}–{rec.get('timeframe_num_max')}")
        extra.append(f"  - timeframe: {tf} {R.unit(rec.get('timeframe_type'), tf)}".rstrip())
    # Consequences and "how to notify" are short and decide real outcomes
    # (MKT-CAS-RFR's delisting, IEC-FRP-ORV's corrective action plan), so they
    # stay in the digest even though notes and examples do not.
    if rec.get("corrective_actions"):
        extra.append("  - if not followed: " + " ".join(rec["corrective_actions"]))
    for nt in rec.get("notification") or []:
        extra.append(f"  - notify via {nt.get('method')}: {nt.get('name')} <{nt.get('target')}>")
    if rec.get("danger"):
        extra.append(f"  - warning: {rec['danger']}")
    if len(rows) == 1 and not R.class_extras(rows[0][3]):
        _, force, stmt, _ = rows[0]
        head = f"- **{rid}** [{force}] *{rec.get('name')}*{scope} — {stmt}"
        return [head] + extra
    forces = " · ".join(f"{lbl.replace('Classes ', '').replace('Class ', '')} {f}" for lbl, f, _, _ in rows)
    out = [f"- **{rid}** [{forces}] *{rec.get('name')}*{scope} — varies by class:"]
    for lbl, f, stmt, own in rows:
        out.append(f"  - {lbl} [{f}]: {stmt}")
        # The class-level numbers are the part people act on — keep them.
        ex = R.class_extras(own)
        if "timeframe_num" in ex:
            out.append(f"    - timeframe: {ex['timeframe_num']} {R.unit(ex.get('timeframe_type'), ex['timeframe_num'])}".rstrip())
        if "pain_timeframes" in ex:
            out.append("    - timeframes by PAIN (Potential Agency Impact N-rating): "
                       + " | ".join(R.fmt_pain(ex["pain_timeframes"], compact=True)))
        fi2 = ex.get("following_information")
        if fi2:
            out.append("    - includes: " + " | ".join(str(x) for x in (fi2 if isinstance(fi2, list) else [fi2])))
    return out + extra


def build_digest(d: dict) -> str:
    info = d["info"]
    src = {}
    sp = R.MD / "_sources.json"
    if sp.exists():
        src = json.loads(sp.read_text(encoding="utf-8"))
    L: list[str] = []
    L += [
        "# FedRAMP Consolidated Rules for 2026 — complete digest",
        "",
        f"_Generated by `scripts/build_digest.py` from `fedramp-consolidated-rules.json` release "
        f"**{R.release_name(d)}** (last updated {info['last_updated']}); markdown snapshot "
        f"{src.get('generated_at', '?')}. Statements are verbatim. Notes, examples, schemas and "
        f"artifact lists are omitted — run `rules.py rule <ID>` before quoting a rule to a client._",
        "",
        "**Reading this:** `FAMILY-SUBSET-NAME`. Force words are RFC 2119-style and binding exactly as "
        "written. A capitalised defined term inside a statement carries its FRD definition (section at "
        "the end). *Track* `all` = both 20x and Rev5; otherwise the rule is track-specific. "
        "Certification classes run A to D; which classes each track and path offers is in references/certification-model.md. "
        "A rule applies to the classes its subset lists unless the rule itself adds or drops one; the line then says so. "
        "A class-varying rule shows one line per group of classes that read the same.",
        "",
    ]
    # CR26.v33 dropped the shared default artifact list; older files still carry one.
    arts = (info.get("default_artifacts") or {}).get("FRR", [])
    if arts:
        L += ["Every rule also expects the default artifacts: "
              + " ".join(f"({i+1}) {x}" for i, x in enumerate(arts)), ""]
    for fam, fv in d["FRR"].items():
        fi = fv["info"]
        n = sum(1 for f, *_ in R.iter_rules(d) if f == fam)
        L += [f"## {fam} — {fi['name']} ({n} rules)", ""]
        L += [fi.get("purpose", ""), ""]
        L += [f"*Effective:* {eff_line(d, fam)}", ""]
        for variant, subsets in fv["data"].items():
            for subset, rules in subsets.items():
                if not rules:
                    continue
                meta = R.subset_meta(d, fam, variant, subset)
                track = "" if variant == "all" else f" [{variant} only]"
                L.append(f"**{subset} — {meta.get('name', '?')}**{track} ({applicability(meta)})")
                for rid, rec in rules.items():
                    L += rule_lines(d, fam, variant, subset, rid, rec)
                L.append("")
    # KSIs
    L += ["## KSI — Key Security Indicators (20x)", "",
          "Force by class is shown in brackets; `rules.py ksi --class <A-D>` lists one class.", ""]
    for t in d["KSI"].values():
        L.append(f"**{t['id']} — {t['name']}**")
        for iid, ind in t["indicators"].items():
            # Mapped Rev5 controls are omitted for length: `rules.py ksi <ID>` lists them.
            n_ctl = len(ind.get("controls") or [])
            force = R.ksi_forces(ind)
            L.append(f"- **{iid}**{f' [{force}]' if force else ''} *{ind.get('name')}* — "
                     f"{ind.get('statement', '')} _({n_ctl} mapped controls)_")
        L.append("")
    # Definitions
    L += ["## FRD — FedRAMP Definitions", "",
          "A defined term used in a rule MUST be read with this meaning even where common usage differs.", ""]
    for fid, rec in d["FRD"]["data"]["all"].items():
        # Notes omitted for length; flagged so the reader knows to fetch them.
        note = " _(has note: `rules.py define`)_" if rec.get("note") else ""
        L.append(f"- **{rec.get('term')}** ({fid}) — {rec.get('definition', '')}{note}")
    L.append("")
    # Controls
    # Only WHICH controls carry FedRAMP-specific guidance; the text is one
    # `rules.py control <ID>` away and is only needed for Rev5 control work.
    ctl = {cid: rec for f in d["CTL"].values() for cid, rec in f.items()}
    guided = {f: [cid for cid, rec in ctls.items() if rec.get("guidance") or rec.get("parameters")]
              for f, ctls in d["CTL"].items()}
    L += ["## CTL — Rev5 controls", ""]
    if any("varies_by_class" in rec for rec in ctl.values()):
        # CR26.v33 and later: one entry per control in the Class B-D baselines.
        size = {c: sum(1 for rec in ctl.values()
                       if ((rec.get("varies_by_class") or {}).get(c) or {}).get("force") == "MUST")
                for c in "bcd"}
        yearly = {c: sum(1 for rec in ctl.values() if (rec.get("assess_yearly_by_class") or {}).get(c))
                  for c in "bcd"}
        L += [f"{len(ctl)} entries: every control in the Rev5 Class B-D baselines (FRC-CSF-BSL). Each gives its "
              "force by class (MUST where the control is in that class's baseline) and whether it is assessed "
              "every year (IVV-CSF-AIA). Baseline size: "
              + ", ".join(f"Class {c.upper()} {size[c]}" for c in "bcd")
              + "; assessed every year: " + ", ".join(f"Class {c.upper()} {yearly[c]}" for c in "bcd") + ".", "",
              "Controls that carry FedRAMP guidance or parameters (read them with `rules.py control <ID>`; much "
              "of the guidance redirects a control to a FedRAMP ruleset, e.g. the IR family to Incident "
              "Evaluation and Communication):", ""]
    else:
        L += ["Read the guidance with `rules.py control <ID>`. Much of it redirects a control to a "
              "FedRAMP ruleset (e.g. the IR family points at Incident Evaluation and Communication).", ""]
        guided = {f: list(ctls) for f, ctls in d["CTL"].items()}
    for fam, ctls in guided.items():
        if ctls:
            L.append(f"- **{fam}**: " + ", ".join(ctls))
    L.append("")
    return "\n".join(L)


def install_agent(digest: str, d: dict) -> None:
    if not TEMPLATE.exists():
        print(f"no agent template at {TEMPLATE}; skipping agent install")
        return
    t = TEMPLATE.read_text(encoding="utf-8")
    # The briefing is hand-curated from the verified research guides: concepts and
    # structure a specialist needs in mind, each with a citation. It deliberately
    # quotes no rule text — the generated digest below it is the authority for that,
    # and it is the half that moves when FedRAMP edits a rule.
    brief_path = ROOT / "references" / "agent-briefing.md"
    briefing = (brief_path.read_text(encoding="utf-8").split("\n", 1)[1].strip()
                if brief_path.exists()
                else "_No briefing file yet — rely on the digest and the references._")
    # SKILL_DIR uses forward slashes on every platform: the agent pastes it into bash
    # commands, where a Windows backslash would be read as an escape.
    body = (t.replace("{{BRIEFING}}", briefing)
             .replace("{{RULES_DIGEST}}", digest)
             .replace("{{RULES_VERSION}}", R.release_name(d))
             .replace("{{RULES_UPDATED}}", d["info"]["last_updated"])
             .replace("{{SKILL_DIR}}", ROOT.as_posix()))
    AGENT.parent.mkdir(parents=True, exist_ok=True)
    # Bytes, not write_text: Windows would otherwise write a legacy code page and \r\n.
    AGENT.write_bytes(body.encode("utf-8"))
    print(f"installed {AGENT} ({len(body.split()):,} words)")


def main():
    d = R.load()
    digest = build_digest(d)
    DIGEST.write_bytes(digest.encode("utf-8"))
    print(f"wrote {DIGEST} ({len(digest.split()):,} words, ~{len(digest)//4:,} tokens)")
    if "--digest-only" not in sys.argv:
        install_agent(digest, d)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Check the `path:line` citations in the hand-written guides against the corpus.

    python3 scripts/check_citations.py            # report; exit 1 if anything is stale
    python3 scripts/check_citations.py -v         # also list every citation that only moved
    python3 scripts/check_citations.py --fix      # renumber the guides for the current corpus
    python3 scripts/check_citations.py --accept   # after reading the changed passages by hand
    python3 scripts/check_citations.py --list     # every citation and the file it was read as

WHY THIS EXISTS

The guides in references/ cite the corpus by line (`reference/marketplace-listing.md:230`).
FedRAMP regenerates its markdown about once a month, and one extra line near the top of a
page moves every citation below it. Nothing warned about that, so a guide could keep
pointing at lines that no longer said what the guide claimed.

TWO CHECKS

1. Against the last verified snapshot. references/guides-verified.json records the commit of
   each clone the guides were last checked against (for the pages, which scripts/build_pages.py
   builds on each machine, also the FedRAMP commits they were built from). The checker reads
   every cited line at that commit and looks for the same text in the working copy:

     ok       the same text is still on the same lines
     moved    the same text is on other lines              --fix renumbers these
     changed  the text was edited, extended or removed     a person must read these
     invalid  no such file, or the lines held nothing

   `--fix` renumbers every citation, records the commits the guides now match, and lists the
   changed ones under "review" in the JSON file. The checker keeps failing until they have
   been read against what the guide says and cleared with `--accept`.

2. Against the guide's own words. Where a guide puts a quotation in front of a citation, the
   quoted words must be on the cited lines of the working copy. This needs no snapshot, so it
   also catches a line number that was typed wrong in the first place.

Blank lines and `{ ... }` attribute lines are ignored when comparing. A changelog entry added
inside a cited range does not count as a change to the range; `-v` lists those entries,
because each one means the rule itself changed (`rules.py changed --since <date>`).

The checker also fails while a file still says "Verified against rules <version>" for a
version other than the one recorded in the JSON file, so the statements get updated too.

HOW A CITATION IS READ

  `definitions.md:76`             a path from corpus/2026-markdown/ (or corpus/, as in
                                  `rules/AGENTS.md:5`)
  `path.md:44`                    if no such file is at the top: the file of that name cited
                                  last, else a neighbour of a file cited recently
  `providers/{20x,rev5}/x.md:40`  both files, which must agree
  `:245`                          the file of the citation before it on the same line; in a
                                  table row, the file cited in the row's last cell; otherwise
                                  the latest page named above that renders the rule or holds
                                  the quotation the guide attaches to it

Citations are followed only into the upstream clones, which carry their own git history. A
citation of any other file is checked for existence and line range. Standard library only.
"""
from __future__ import annotations

import argparse
import bisect
import difflib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STAMP = ROOT / "references" / "guides-verified.json"

# Hand-written files. The generated ones (file-index, rule-families, rules-digest,
# secondary-index) are rebuilt by sync.sh and never carry stale line numbers.
GUIDES = [
    "references/routing-map-and-pitfalls.md",
    "references/certification-model.md",
    "references/timeline-and-changes.md",
    "references/provider-playbook.md",
    "references/agency-and-fedramp-roles.md",
    "references/assessors-advisors-marketplace.md",
    "references/scope-authority-definitions.md",
    "references/known-gaps.md",
    "references/agent-briefing.md",
    "SKILL.md",
    "README.md",
    "agent-template.md",
]

CLONES = ("corpus/2026-markdown", "corpus/rules", "corpus/legacy")
BASES = ("corpus/2026-markdown", "corpus", "", "references")

PART = r"\d+(?:[-\u2013]\d+)?"
SPEC = PART + r"(?:," + PART + r")*"
NAME = r"\.?[A-Za-z0-9_](?:[\w./-]|\{[\w.,-]+\})*\.(?:md|json|ya?ml)"
FULL = re.compile(r"(?<![\w./{}-])(" + NAME + r"):(" + SPEC + r")")
SHORT = re.compile(r"(?<=[`( ]):(" + SPEC + r")(?=[`),;. ]|$)", re.M)
BARE = re.compile(r"`(" + NAME + r")`")
BRACES = re.compile(r"\{([^{}]*)\}")
RULE_ID = re.compile(r"\b((?:[A-Z]{3}-){1,2}[A-Z0-9]{3})\b((?:/[A-Z0-9]{3}\b(?!-))*)")
ANCHOR = re.compile(r'^\?\?\? abstract "(?:\*\*ID:\*\* )?([A-Z0-9-]+)"')
ATTRS = re.compile(r"\{[^{}]*\}")
LOG_ENTRY = re.compile(r"- \*\*\d{4}-\d\d-\d\d:\*\*")
QUOTED = re.compile(r'"([^"\n|`]{12,})"')
# "quoted words" (RULE-ID, `path:70`): a quotation the guide pins to the citations in the brackets.
CLAIM = re.compile(r'"([^"\n|`]{12,})"[.,;:]?\s*\(([^()\n]*)\)')
# Rules releases were named by date (2026.11.02.01) until FedRAMP switched to CR26.v33.
VERIFIED = re.compile(r"(?:[Vv]erified|[Cc]hecked)(?:\s+on\s+[\d-]+)?\s+against\s+rules\s+"
                      r"(\d{4}\.\d\d\.\d\d\.\d\d|CR\d+\.v\d+)")


# ------------------------------------------------------------------- sources

def git(clone: str, *args: str, data: bytes | None = None) -> bytes:
    r = subprocess.run(["git", "-C", str(ROOT / clone), *args], input=data, capture_output=True)
    if r.returncode:
        raise RuntimeError(f"git {' '.join(args)} failed in {clone}: {r.stderr.decode('utf-8', 'replace').strip()}")
    return r.stdout


def head_of(clone: str) -> str | None:
    if not (ROOT / clone / ".git").exists():
        return None
    return git(clone, "rev-parse", "HEAD").decode().strip()


def has_commit(clone: str, commit: str) -> bool:
    """False for a commit outside the clone's history, e.g. in the shallow corpus/legacy clone."""
    r = subprocess.run(["git", "-C", str(ROOT / clone), "cat-file", "-e", commit + "^{commit}"], capture_output=True)
    return r.returncode == 0


def built_from(commit: str = "HEAD") -> dict | None:
    """The site and rules commits the pages of one local build came from (_sources.json)."""
    try:
        src = json.loads(git(CLONES[0], "show", f"{commit}:_sources.json"))
        return {k: {"sha": src[k]["sha"]} for k in ("site", "rules")}
    except (RuntimeError, ValueError, KeyError):
        return None


def same_build(sources: dict | None) -> str | None:
    """scripts/build_pages.py makes the pages on each machine, so the commit recorded on one does
    not exist on another. The build of the same sources does, and holds the same text."""
    if sources:
        for commit in git(CLONES[0], "log", "--format=%H", "--", "_sources.json").decode().split():
            if built_from(commit) == sources:
                return commit
    return None


def tracked(clone: str, commit: str) -> set[str]:
    out = git(clone, "ls-tree", "-r", "--name-only", commit).decode("utf-8", "replace")
    return {f"{clone}/{p}" for p in out.splitlines()}


def blobs(clone: str, commit: str, paths: list[str]) -> dict[str, list[str] | None]:
    """The lines of each path as it was at `commit`, read in one git call."""
    data = git(clone, "cat-file", "--batch", data="".join(f"{commit}:{p}\n" for p in paths).encode())
    out, pos = {}, 0
    for p in paths:
        nl = data.index(b"\n", pos)
        head = data[pos:nl].decode()
        pos = nl + 1
        if head.endswith("missing"):
            out[p] = None
            continue
        size = int(head.rsplit(" ", 1)[1])
        out[p] = data[pos:pos + size].decode("utf-8", "replace").splitlines()
        pos += size + 1
    return out


def current(path: str) -> list[str] | None:
    f = ROOT / path
    return f.read_bytes().decode("utf-8", "replace").splitlines() if f.is_file() else None


def clone_of(path: str) -> str | None:
    return next((c for c in CLONES if path.startswith(c + "/")), None)


def short_name(path: str) -> str:
    """A cited file as the guides write it: without the corpus/2026-markdown/ prefix."""
    c = clone_of(path)
    return path[len(c) + 1:] if c == CLONES[0] else path


# --------------------------------------------------------------- comparison

def significant(lines: list[str]) -> list[tuple[int, str]]:
    """(line number, text) for the lines that carry content."""
    out = []
    for n, raw in enumerate(lines, 1):
        s = raw.strip()
        if not s or ATTRS.fullmatch(s):
            continue
        if s.startswith('??? abstract "**ID:** '):   # label format before 2026-10; same anchor
            s = s.replace('"**ID:** ', '"', 1)
        out.append((n, s))
    return out


class FileMap:
    """Where the lines of one file went between the verified commit and now."""

    def __init__(self, old: list[str], new: list[str]):
        self.old, self.new = significant(old), significant(new)
        self.old_no = [n for n, _ in self.old]
        self.ops = difflib.SequenceMatcher(
            None, [s for _, s in self.old], [s for _, s in self.new], autojunk=False).get_opcodes()
        self.to = {i1 + k: j1 + k for tag, i1, i2, j1, _ in self.ops if tag == "equal" for k in range(i2 - i1)}

    def _image(self, i: int, last: bool) -> int | None:
        """The new line standing where old line i stood, when i itself was edited or removed."""
        for _, i1, i2, j1, j2 in self.ops:
            if i1 <= i < i2:
                if j1 == j2:                        # removed: the neighbour on the inside of the range
                    j = j1 - 1 if last else j1
                    return j if 0 <= j < len(self.new) else None
                return max(j1, j2 - (i2 - i)) if last else min(j2 - 1, j1 + (i - i1))
        return None

    def locate(self, a: int, b: int) -> dict:
        lo, hi = bisect.bisect_left(self.old_no, a), bisect.bisect_right(self.old_no, b)
        if lo == hi:
            return {"status": "invalid", "why": "the cited lines were empty at the verified commit"}
        was = self.old[lo:hi]
        img = [self.to.get(i) for i in range(lo, hi)]
        r = {"was": [s for _, s in was]}
        if None not in img:
            extra = [self.new[j][1] for j in range(img[0], img[-1] + 1) if j not in set(img)]
            if all(LOG_ENTRY.match(s) for s in extra):
                na, nb = self.new[img[0]][0], self.new[img[-1]][0]
                r.update(status="ok" if (na, nb) == (was[0][0], was[-1][0]) else "moved", new=(na, nb), log=extra)
                return r
        else:
            # Not where the alignment expected it. A block that was cut and pasted elsewhere
            # in the page still counts as moved if it turns up exactly once.
            want, have = r["was"], [s for _, s in self.new]
            at = [j for j in range(len(have) - len(want) + 1) if have[j:j + len(want)] == want]
            if len(at) == 1:
                r.update(status="moved", new=(self.new[at[0]][0], self.new[at[0] + len(want) - 1][0]), log=[])
                return r
        ja = img[0] if img[0] is not None else self._image(lo, False)
        jb = img[-1] if img[-1] is not None else self._image(hi - 1, True)
        r["status"] = "changed"
        if ja is not None and jb is not None and ja <= jb:
            r["new"] = (self.new[ja][0], self.new[jb][0])
            r["now"] = [s for _, s in self.new[ja:jb + 1]]
        return r


# ---------------------------------------------------- what the guide says

def plain(s: str) -> str:
    """Text with markdown dressing removed, for comparing a quotation with the page."""
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)          # [text](link) -> text
    s = ATTRS.sub(" ", re.sub(r"<[^>]+>", " ", s))
    s = s.translate(str.maketrans({"\u2013": "-", "\u2014": "-", "\u00a0": " "}))
    return re.sub(r"\s+", " ", re.sub("[*_`\"'\u201c\u201d\u2018\u2019]", "", s)).strip().lower()


def pieces(quote: str) -> list[str]:
    """The stretches of a quotation that must appear verbatim: split at ellipses and [edits]."""
    parts = re.split(r"\u2026|\.\.\.|\[[^\]]*\]", quote)
    return [p for p in (plain(x).strip(" .,;:") for x in parts) if len(p) >= 10]


def holds(lines: list[str] | None, a: int, b: int, quote: str) -> bool:
    """Are the quoted words on lines a..b? A citation of a rule's heading or anchor line
    stands for the whole rendered rule, and the heading that lines sit under counts as part
    of them, so a quoted term or rule name holds for any line of its entry."""
    if not lines or a > len(lines):
        return False
    if a == b and (ANCHOR.match(lines[a - 1]) or lines[a - 1].startswith("#")):
        b = next((n for n in range(a + 2, len(lines) + 1) if lines[n - 1].startswith("#")), len(lines) + 1) - 1
    heading = next((lines[i] for i in range(a - 1, -1, -1) if lines[i].startswith("#")), "")
    text = plain(heading + " " + " ".join(lines[a - 1:b]))
    want = pieces(quote)
    return bool(want) and all(p in text for p in want)


def block_id(lines: list[str], n: int) -> str | None:
    """The rule, definition or indicator whose rendered block holds line n."""
    for i in range(min(n, len(lines)) - 1, -1, -1):
        m = ANCHOR.match(lines[i])
        if m:
            return m.group(1)
        if lines[i].startswith("#"):
            # Reached a heading first: line n is the heading, or sits between it and its
            # anchor. The heading belongs to the block whose anchor follows it directly.
            nxt = next((x for x in lines[i + 1:i + 4] if x.strip()), "")
            m = ANCHOR.match(nxt)
            return m.group(1) if m else None
    return None


# ------------------------------------------------------------------ parsing

class Cite:
    def __init__(self, guide: str, start: int, end: int, written: str | None, spec: str):
        self.guide, self.start, self.end = guide, start, end   # start/end: the line numbers' span
        self.written = written                                  # path as typed, None for `:245`
        self.spec = spec
        self.parts = []                                         # [(first line, last line)]
        for p in spec.split(","):
            a, _, b = p.replace("\u2013", "-").partition("-")
            self.parts.append((int(a), int(b or a)))
        self.paths: list[str] = []                              # more than one for {20x,rev5}
        self.how = ""
        self.results: list[dict] = []

    def label(self) -> str:
        if self.written:
            return f"{self.written}:{self.spec}"
        return f"({short_name(self.paths[0]) if self.paths else '?'}):{self.spec}"


class Guide:
    def __init__(self, name: str, text: str):
        self.name, self.text = name, text
        self.cites = [Cite(name, m.start(2), m.end(2), m.group(1), m.group(2)) for m in FULL.finditer(text)]
        taken = [(m.start(), m.end()) for m in FULL.finditer(text)]
        inside = lambda p: any(s <= p < e for s, e in taken)
        self.cites += [Cite(name, m.start(1), m.end(1), None, m.group(1))
                       for m in SHORT.finditer(text) if not inside(m.start())]
        self.cites.sort(key=lambda c: c.start)
        self.bare = [(m.start(1), m.group(1)) for m in BARE.finditer(text) if not inside(m.start(1))]
        self.claims = []                                        # (quotation, the citations it is pinned to)
        for m in CLAIM.finditer(text):
            pinned = [c for c in self.cites if m.start(2) <= c.start < m.end(2)]
            if pinned:
                self.claims.append((m.group(1), pinned))

    def line(self, pos: int) -> tuple[int, int]:
        a = self.text.rfind("\n", 0, pos) + 1
        b = self.text.find("\n", pos)
        return a, len(self.text) if b < 0 else b

    def line_no(self, pos: int) -> int:
        return self.text.count("\n", 0, pos) + 1

    def ids(self, pos: int) -> set[str]:
        a, b = self.line(pos)
        out = set()
        for m in RULE_ID.finditer(self.text[a:b]):
            out.add(m.group(1))
            stem = m.group(1).rsplit("-", 1)[0]
            out.update(f"{stem}-{x}" for x in m.group(2).split("/") if x)   # REC-IAS-ACC/PSC -> REC-IAS-PSC
        return out

    def quotes(self, pos: int) -> list[str]:
        a, b = self.line(pos)
        return QUOTED.findall(self.text[a:b])


class Resolver:
    """Turn what a guide typed into files under the skill directory."""

    def __init__(self, known: set[str], text_at):
        self.known, self.text_at = known, text_at

    def exists(self, p: str) -> bool:
        return p in self.known or (ROOT / p).is_file()

    def named(self, written: str, seen: list[str]) -> str | None:
        p = written[2:] if written.startswith("./") else written
        for base in BASES:
            cand = f"{base}/{p}" if base else p
            if self.exists(cand):
                return cand
        for prev in reversed(seen):                 # the file of that name cited last
            if prev.endswith("/" + p):
                return prev
        for prev in reversed(seen):                 # a neighbour of a recent citation
            d = prev.rsplit("/", 1)[0]
            while d:
                if self.exists(f"{d}/{p}"):
                    return f"{d}/{p}"
                if d in CLONES or "/" not in d:
                    break
                d = d.rsplit("/", 1)[0]
        hits = [k for k in self.known if k.endswith("/" + p)]
        return hits[0] if len(hits) == 1 else None

    def full(self, written: str, seen: list[str]) -> list[str]:
        names = [written]
        while any("{" in n for n in names):         # providers/{20x,rev5}/x.md -> two names
            names = [BRACES.sub(alt, n, count=1) for n in names for alt in BRACES.search(n).group(1).split(",")]
        found = [self.named(n, seen) for n in names]
        return [] if None in found else found

    def short(self, g: Guide, c: Cite, mentions: list[tuple[int, str, bool]]) -> tuple[str | None, str]:
        a, b = g.line(c.start)
        on_line = [m for m in mentions if a <= m[0] < c.start]
        cands = [(p, "same line") for _, p, cited in reversed(on_line) if cited]
        row = g.text[a:b]
        if row.lstrip().startswith("|"):
            # A table row that names its page in the last cell ("Where", "Cite").
            m = FULL.search(row.rstrip().rstrip("|").rsplit("|", 1)[-1])
            made = self.full(m.group(1), [p for _, p, _ in mentions]) if m else []
            cands += [(made[0], "row")] if made else []
        cands += [(p, "same line") for _, p, cited in reversed(on_line) if not cited]
        earlier = list(dict.fromkeys(p for pos, p, _ in reversed(mentions) if pos < a))
        cands += [(p, "above") for p in earlier[:12]]

        ids, quotes = g.ids(c.start), g.quotes(c.start)
        first, last_line = c.parts[0]
        fits = []
        for path, how in cands:
            lines = self.text_at(path)
            if not lines or last_line > len(lines) or not any(x.strip() for x in lines[first - 1:last_line]):
                continue
            fits.append((path, how))
            if (ids and block_id(lines, first) in ids) or any(holds(lines, first, last_line, q) for q in quotes):
                return path, how + ", confirmed"
        return fits[0] if fits else (None, "")


# --------------------------------------------------------------------- main

def load_stamp() -> dict:
    if STAMP.exists():
        return json.loads(STAMP.read_text(encoding="utf-8"))
    return {"verified": {}, "review": []}


def save_stamp(stamp: dict) -> None:
    STAMP.write_bytes((json.dumps(stamp, indent=2, ensure_ascii=False) + "\n").encode("utf-8"))


def rules_version() -> str:
    """The release name: `info.meta.baseline` + ".v" + `info.version` (CR26.v33) since
    FedRAMP made the version a two-digit string; before that the date-based version."""
    f = ROOT / "corpus" / "rules" / "fedramp-consolidated-rules.json"
    if not f.exists():
        return "?"
    info = json.loads(f.read_text(encoding="utf-8"))["info"]
    base = (info.get("meta") or {}).get("baseline")
    return f"{base}.v{info['version']}" if base else info["version"]


def spec_for(parts) -> str:
    return ",".join(str(a) if a == b else f"{a}-{b}" for a, b in parts)


def merge(per_file: list[dict], names: list[str]) -> dict:
    """One verdict for a citation of several files ({20x,rev5}): they must still agree."""
    if len(per_file) == 1:
        return per_file[0]
    order = ["ok", "moved", "changed", "invalid"]
    r = dict(max(per_file, key=lambda x: order.index(x["status"])))
    if len({x.get("new") for x in per_file}) > 1:
        where = "; ".join(f"{short_name(n)}:{spec_for([x['new']]) if 'new' in x else '?'}" for n, x in zip(names, per_file))
        r = {"status": "invalid", "why": f"the files no longer share line numbers ({where}): cite each one"}
    return r


def analyse(stamp: dict):
    heads = {c: head_of(c) for c in CLONES}
    if not heads[CLONES[0]]:
        raise RuntimeError(f"no corpus at {(ROOT / CLONES[0]).as_posix()}\nRun: bash {ROOT.as_posix()}/scripts/sync.sh --force")
    base, lost = {}, {}
    for c in CLONES:
        if not heads[c]:
            continue
        want = stamp.get("verified", {}).get(c) or heads[c]
        if c == CLONES[0] and not has_commit(c, want):
            want = same_build(stamp.get("pages_from")) or want
        if not has_commit(c, want):
            lost[c], want = want, heads[c]          # nothing to compare with: take the clone as it is
        base[c] = want
    known: set[str] = set()
    for c in CLONES[:2]:                            # files elsewhere are looked up on disk
        if c in base:
            known |= tracked(c, base[c]) | tracked(c, heads[c])

    old_cache: dict[str, list[str] | None] = {}
    new_cache: dict[str, list[str] | None] = {}

    def text_at(path: str):
        """A file as the guides last saw it: at the verified commit, else as it is now."""
        if path not in old_cache:
            c = clone_of(path)
            old_cache[path] = blobs(c, base[c], [path[len(c) + 1:]])[path[len(c) + 1:]] if c in base else current(path)
        return old_cache[path]

    def text_now(path: str):
        if path not in new_cache:
            new_cache[path] = current(path)
        return new_cache[path]

    guides = [Guide(g, (ROOT / g).read_bytes().decode("utf-8")) for g in GUIDES if (ROOT / g).is_file()]
    res = Resolver(known, text_at)
    # Read every file the guides could mean in one git call per clone, before resolving.
    # Not for corpus/legacy: it is a blob-less clone, and asking for a blob fetches it.
    for clone in CLONES[:2]:
        if clone not in base:
            continue
        want = sorted(p[len(clone) + 1:] for p in known
                      if p.startswith(clone + "/") and p.endswith((".md", ".json", ".yml", ".yaml"))
                      and any(p.rsplit("/", 1)[-1] in g.text for g in guides))
        for rel, lines in blobs(clone, base[clone], want).items():
            old_cache[f"{clone}/{rel}"] = lines

    maps: dict[str, FileMap] = {}
    for g in guides:
        mentions: list[tuple[int, str, bool]] = []          # (position, file, cited with lines)
        events = sorted([(c.start, c) for c in g.cites] + [(pos, w) for pos, w in g.bare], key=lambda e: e[0])
        for pos, item in events:
            seen = [p for _, p, _ in mentions]
            if isinstance(item, str):
                made = res.full(item, seen)
                if len(made) == 1 and clone_of(made[0]):
                    mentions.append((pos, made[0], False))
                continue
            c = item
            if c.written:
                c.paths, c.how = res.full(c.written, seen), "named"
            else:
                path, c.how = res.short(g, c, mentions)
                c.paths = [path] if path else []
            if c.paths:
                mentions.append((pos, c.paths[0], True))

        for c in g.cites:
            if not c.paths:
                c.results = [{"status": "invalid", "why": "cannot tell which file this means"}] * len(c.parts)
                continue
            gone = next((lost[k] for k in map(clone_of, c.paths) if k in lost), None)
            if gone:
                why = f"verified commit {gone[:7]} is not in this clone's history, so the text cannot be compared"
                c.results = [{"status": "invalid", "why": why}] * len(c.parts)
                continue
            for a, b in c.parts:
                per_file = []
                for path in c.paths:
                    old, new = text_at(path), text_now(path)
                    if new is None:
                        per_file.append({"status": "invalid", "why": "the file is no longer in the corpus"})
                        continue
                    old = new if old is None else old
                    if a > b or b > len(old):
                        per_file.append({"status": "invalid", "why": f"the file had {len(old)} lines"})
                        continue
                    if path not in maps:
                        maps[path] = FileMap(old, new)
                    per_file.append(maps[path].locate(a, b))
                c.results.append(merge(per_file, c.paths))
    return guides, heads, base, text_now, text_at


def worst(c: Cite) -> str:
    order = ["ok", "moved", "changed", "invalid"]
    return max((r["status"] for r in c.results), key=order.index)


def clip(s: str, n: int = 150) -> str:
    return s if len(s) <= n else s[:n - 1] + "\u2026"


def describe(g: Guide, c: Cite, verbose: bool) -> list[str]:
    out = []
    for (a, b), r in zip(c.parts, c.results):
        if r["status"] == "ok" or (r["status"] == "moved" and not verbose):
            continue
        new = spec_for([r["new"]]) if "new" in r else "?"
        head = f"  {g.name}:{g.line_no(c.start)}  {c.label()}"
        if r["status"] == "moved":
            out.append(f"{head}  [{spec_for([(a, b)])} -> {new}]")
        elif r["status"] == "changed":
            out.append(f"{head}  [{spec_for([(a, b)])} -> {new}]  CHANGED")
            gone = [s for s in r["was"] if s not in r.get("now", [])]
            came = [s for s in r.get("now", []) if s not in r["was"]]
            out += [f"      - {clip(s)}" for s in gone[:6]] + [f"      + {clip(s)}" for s in came[:6]]
            if len(gone) > 6 or len(came) > 6:
                out.append(f"      ({len(gone)} lines gone, {len(came)} new in all)")
        else:
            out.append(f"{head}  INVALID: {r['why']}")
    return out


def misquotes(g: Guide, text_now) -> list[str]:
    """Quotations that are not on the lines the guide pins them to, in the working copy."""
    out = []
    for quote, pinned in g.claims:
        spans = [(p, a, b) for c in pinned for p in c.paths for a, b in c.parts]
        if not pieces(quote) or not spans or any(holds(text_now(p), a, b, quote) for p, a, b in spans):
            continue
        where = ""
        for p in dict.fromkeys(p for p, _, _ in spans):
            lines = text_now(p) or []
            hit = next((n for n in range(1, len(lines) + 1) if pieces(quote)[0] in plain(lines[n - 1])), None)
            if hit:
                where = f"  (found at {short_name(p)}:{hit})"
                break
        c = pinned[0]
        out.append(f"  {g.name}:{g.line_no(c.start)}  {c.label()}  does not hold \"{clip(quote, 90)}\"{where}")
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--fix", action="store_true", help="renumber the guides and record the corpus commits")
    ap.add_argument("--accept", action="store_true", help="clear the review list once it has been read")
    ap.add_argument("-v", "--verbose", action="store_true", help="list moved citations and added changelog entries")
    ap.add_argument("--list", action="store_true", help="print every citation with the file it was read as")
    args = ap.parse_args()
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace", newline="\n")

    stamp = load_stamp()
    if args.accept:
        n = len(stamp.get("review", []))
        stamp["review"] = []
        save_stamp(stamp)
        print(f"cleared {n} review item(s)")
        return 0

    try:
        guides, heads, base, text_now, _ = analyse(stamp)
    except RuntimeError as e:
        print(e, file=sys.stderr)
        return 2
    cites = [c for g in guides for c in g.cites]
    if args.list:
        for g in guides:
            for c in g.cites:
                print(f"{g.name}:{g.line_no(c.start)}\t{c.label()}\t{','.join(c.paths) or '?'}\t{c.how}\t{worst(c)}")
        return 0

    count = {s: sum(1 for c in cites if worst(c) == s) for s in ("ok", "moved", "changed", "invalid")}
    for clone in sorted({clone_of(p) for c in cites for p in c.paths if clone_of(p)}):
        same = base[clone] == heads[clone]
        print(f"{clone}: verified at {base[clone][:7]}, " + ("unchanged since" if same else f"now at {heads[clone][:7]}"))
    print(f"{len(cites)} citations in {len(guides)} files: {count['ok']} ok, {count['moved']} moved, "
          f"{count['changed']} changed, {count['invalid']} invalid")

    for g in guides:
        lines = [x for c in g.cites for x in describe(g, c, args.verbose)]
        if lines:
            print(f"\n{g.name}\n" + "\n".join(lines))

    if args.verbose:
        logs = sorted({(p, e) for c in cites for r in c.results for e in r.get("log", []) for p in c.paths[:1]})
        if logs:
            print("\nchangelog entries added inside cited ranges (the rule changed; the citation still holds):")
            print("\n".join(f"  {short_name(p)}: {clip(e, 120)}" for p, e in logs))

    version = rules_version()
    recorded = stamp.get("rules_version", version)
    notes = [f"  {g.name} says it was verified against rules {m.group(1)}; the record says {recorded}"
             for g in guides for m in VERIFIED.finditer(g.text) if m.group(1) != recorded]
    if notes:
        print("\nverification statements that disagree with references/guides-verified.json:\n" + "\n".join(notes))

    if args.fix:
        review = list(stamp.get("review", []))
        for g in guides:
            text = g.text
            for c in sorted(g.cites, key=lambda c: -c.start):
                for (a, b), r in zip(c.parts, c.results):
                    if r["status"] in ("changed", "invalid"):
                        why = r.get("why") or ("the cited text was edited" if "new" in r else
                                               "the cited text is gone: the number was left as it was and is now wrong")
                        review.append({
                            "guide": g.name, "line": g.line_no(c.start),
                            "cite": c.written or f"({short_name(c.paths[0]) if c.paths else '?'})",
                            "was": spec_for([(a, b)]), "now": spec_for([r["new"]]) if "new" in r else None,
                            "since": (base.get(clone_of(c.paths[0]) or "") or "")[:7] if c.paths else "",
                            "why": why,
                        })
                new_spec = spec_for(r.get("new", p) if r["status"] in ("moved", "changed") else p
                                    for p, r in zip(c.parts, c.results))
                if new_spec != spec_for(c.parts):
                    text = text[:c.start] + new_spec + text[c.end:]
            if text != g.text:
                (ROOT / g.name).write_bytes(text.encode("utf-8"))
        stamp = {
            "about": "Written by scripts/check_citations.py: the upstream commits the hand-written guides were "
                     "last checked against, and the citations whose text changed and still need a human read.",
            "rules_version": version,
            "verified": {c: heads[c] for c in CLONES if heads[c]},
            "pages_from": built_from(),
            "review": sorted(review, key=lambda r: (r["guide"], r["line"])),
        }
        save_stamp(stamp)
        print(f"\nrenumbered {count['moved'] + count['changed']} citation(s); "
              f"{len(stamp['review'])} to review, listed in {STAMP.name}")
        return 1 if stamp["review"] else 0

    # The quotation check reads the working copy, so it only means something once the
    # line numbers are current.
    stale = count["moved"] + count["changed"] + count["invalid"]
    bad_quotes = [] if stale else [x for g in guides for x in misquotes(g, text_now)]
    if bad_quotes:
        print("\nquotations that are not on the lines cited for them:\n" + "\n".join(bad_quotes))
    pending = stamp.get("review", [])
    if pending:
        print(f"\n{len(pending)} citation(s) renumbered by an earlier --fix still need reading (then run --accept):")
        for r in pending:
            print(f"  {r['guide']}:{r['line']}  {r.get('cite', '')}:{r['was']} -> {r['now'] or '?'}  ({r['why']})")
    if stale:
        print("\nRun with --fix to renumber, then read the CHANGED and INVALID ones against the guide.")
    failed = bool(stale or pending or bad_quotes or notes)
    if not failed:
        print("every citation holds what it held when the guides were verified")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

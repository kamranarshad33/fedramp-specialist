#!/usr/bin/env python3
"""
Fetch the documents the FedRAMP corpus cites but does not contain, into
corpus/secondary/, each stamped with its tier, source and the corpus lines that
cite it. Also writes references/secondary-index.md.

    python3 scripts/fetch_secondary.py

WHY. A few answers turn on text outside the 2026 corpus. Vulnerability Detection
and Response is "Mandated by CISA BOD 26-04", FedRAMP explains what a directive
means for providers in public notices (NTC-0014 for BOD 26-04), and the Program
pipeline rests on NTC-0008. Without those texts the best an answer can do is say
"outside the corpus". FedRAMP's own standard is "If it is not written down in
these rules or on fedramp.gov then it is not real" (support.md:46), so its
public notices count as official. Everything fetched here is still labelled,
because none of it is the Consolidated Rules.

TIERS (written into every file's front matter)
  notice     FedRAMP public notices, fedramp.gov/notices/NNNN — every notice on
             the index, not only the cited ones, because notices carry
             obligations the corpus refers to generically.
  directive  Government documents the corpus or rules link to: CISA directives
             and fact sheets, OMB documents. Authoritative for their own subject.
  legacy     Not fetched here. sync.sh keeps a sparse clone of FedRAMP/docs-legacy
             in corpus/legacy/; this script only lists its pages in the index.

BOUNDARY. Only the hosts in ALLOWED, and only URLs the corpus or rules actually
cite (plus the notice index), are fetched. This keeps the tier to "what FedRAMP
points to" rather than whatever a search would find.
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import re
import shutil
import subprocess
import sys
import urllib.parse
import urllib.request
from html import unescape
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT / "corpus" / "2026-markdown"
RULES = ROOT / "corpus" / "rules" / "fedramp-consolidated-rules.json"
LEGACY = ROOT / "corpus" / "legacy"
OUT = ROOT / "corpus" / "secondary"
INDEX = ROOT / "references" / "secondary-index.md"
UA = {"User-Agent": "fedramp-specialist-skill/1.0"}
NOTICE_INDEX = "https://www.fedramp.gov/notices/"

ALLOWED = {
    "fedramp.gov", "www.fedramp.gov",
    "cisa.gov", "www.cisa.gov",
    "whitehouse.gov", "www.whitehouse.gov", "bidenwhitehouse.archives.gov",
}
URL_RE = re.compile(r"https?://[A-Za-z0-9.\-]+(?:/[A-Za-z0-9._~%/\-#?=&+]*)?")
LINK_RE = re.compile(r"\[([^\]]{3,160})\]\((https?://[^)\s]+)\)")
NTC_RE = re.compile(r"\bNTC-(\d{4})\b")


def classify(url: str) -> str | None:
    """Return the tier for a cited URL, or None to skip it."""
    u = urllib.parse.urlparse(url)
    host, path = (u.hostname or "").lower(), u.path.rstrip("/")
    if host not in ALLOWED:
        return None
    if host.endswith("fedramp.gov"):
        # Schemas are fetch_schemas.py's job; the 2026 site IS the corpus;
        # the legacy playbook comes from the docs-legacy clone.
        return "notice" if re.fullmatch(r"/notices/\d{4}", path) else None
    if host.endswith("cisa.gov"):
        if path.startswith("/news-events/directives/") or path.endswith(".pdf"):
            return "directive"
        return None
    return "directive" if path.endswith(".pdf") else None


def normalise(url: str) -> str:
    u = urllib.parse.urlparse(url.rstrip(".,);_*"))
    host = (u.hostname or "").lower()
    if host == "fedramp.gov":
        host = "www.fedramp.gov"
    path = u.path
    if host.endswith("fedramp.gov") and not path.endswith("/"):
        path += "/"
    return urllib.parse.urlunparse(("https", host, path, "", "", ""))


def harvest() -> dict[str, dict]:
    """Every in-boundary URL the corpus or rules cite, with where it is cited."""
    found: dict[str, dict] = {}

    def add(url, where, label=None):
        tier = classify(url)
        if not tier:
            return
        e = found.setdefault(normalise(url), {"tier": tier, "cited_by": [], "labels": []})
        if where not in e["cited_by"]:
            e["cited_by"].append(where)
        if label and label not in e["labels"]:
            e["labels"].append(label)

    # Sorted on path parts, and cited with forward slashes, so the output is the same on Windows.
    for p in sorted(MD.rglob("*.md"), key=lambda q: q.relative_to(MD).parts):
        if ".git" in p.parts:
            continue
        rel = p.relative_to(MD).as_posix()
        for n, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            for m in URL_RE.finditer(line):
                add(m.group(0), f"{rel}:{n}")
            for m in LINK_RE.finditer(line):
                add(m.group(2), f"{rel}:{n}", m.group(1).strip())
            # Notices are often named ("As indicated by NTC-0008 …") rather than linked.
            for m in NTC_RE.finditer(line):
                add(f"https://www.fedramp.gov/notices/{m.group(1)}/", f"{rel}:{n}")
    if RULES.exists():
        def walk(o, rid="rules"):
            if isinstance(o, dict):
                for k, v in o.items():
                    is_id = isinstance(k, str) and k.isupper() and k.count("-") == 2
                    walk(v, k if is_id else rid)
            elif isinstance(o, list):
                for v in o:
                    walk(v, rid)
            elif isinstance(o, str):
                for m in URL_RE.finditer(o):
                    add(m.group(0), f"rules JSON {rid}")
        walk(json.loads(RULES.read_text(encoding="utf-8")))
    return found


def fetch(url: str) -> tuple[bytes, str]:
    host = urllib.parse.urlparse(url).hostname or ""
    if host not in ALLOWED:
        raise ValueError(f"refusing host outside the allowlist: {url}")
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
        return r.read(), r.headers.get("Content-Type", "")


class Extract(HTMLParser):
    """HTML -> plain markdown for one content region of a government page.

    fedramp.gov wraps page content in `.usa-prose`; cisa.gov in `<main>`.
    Navigation, related-content teasers and chrome are dropped.
    """
    VOID = {"br", "img", "hr", "input", "meta", "link", "source", "wbr", "col", "area"}
    SKIP_TAGS = {"script", "style", "nav", "header", "footer", "aside", "form", "button", "svg", "noscript", "template"}
    SKIP_CLASS = re.compile(r"(teaser|breadcrumb|menu|share|sidebar__left|sidenav|skip-link|usa-banner|identifier|search|pager|c-tags|visually-hidden|sr-only)")

    def __init__(self, base: str, root: str):
        super().__init__(convert_charrefs=True)
        self.base, self.root = base, root
        self.depth = 0          # >0 while inside the content root
        self.skip = 0           # >0 while inside a skipped element
        self.out: list[str] = []
        self.href: list[str | None] = []
        self.title = ""
        self._in_title = False
        self._title_done = False   # SVG icons carry <title> too; keep only the page's
        self.row: list[str] | None = None
        self.cell: list[str] | None = None
        self.images: list[tuple[str, str]] = []   # (absolute src, alt) of content figures

    def _is_root(self, tag, attrs):
        cls = attrs.get("class") or ""
        if self.root == "prose":
            return tag == "div" and "usa-prose" in cls
        return tag == "main"

    def emit(self, s):
        if self.cell is not None:
            self.cell.append(s)
        else:
            self.out.append(s)

    def handle_starttag(self, tag, attrs_list):
        attrs = dict(attrs_list)
        if tag == "title" and not self._title_done:
            self._in_title = True
        if self.depth == 0:
            if self._is_root(tag, attrs):
                self.depth = 1
            return
        if tag not in self.VOID:
            self.depth += 1
        if self.skip:
            if tag not in self.VOID:
                self.skip += 1
            return
        cls = " ".join(filter(None, [attrs.get("class"), attrs.get("id")]))
        if tag in self.SKIP_TAGS or (cls and self.SKIP_CLASS.search(cls)) or attrs.get("aria-hidden") == "true":
            if tag not in self.VOID:
                self.skip = 1
            return
        if re.fullmatch(r"h[1-6]", tag):
            self.emit("\n\n" + "#" * int(tag[1]) + " ")
        elif tag == "li":
            self.emit("\n- ")
        elif tag in ("p", "div", "section", "article", "blockquote", "dl", "ul", "ol", "figure"):
            self.emit("\n\n")
        elif tag in ("dt", "dd"):
            self.emit("\n")
        elif tag == "br":
            self.emit("\n")
        elif tag == "img":
            # Some directives publish their key table only as an image (BOD 26-04 Table 1).
            alt, src = (attrs.get("alt") or "").strip(), attrs.get("src")
            if src and len(alt) > 5 and not re.search(r"logo|flag|icon|seal|carousel", alt + src, re.I):
                self.images.append((urllib.parse.urljoin(self.base, src), alt))
                self.emit(f"\n\n![{alt}](@@IMG{len(self.images) - 1}@@)\n\n")
        elif tag in ("strong", "b"):
            self.emit("**")
        elif tag == "tr":
            self.row = []
        elif tag in ("td", "th"):
            self.cell = []
        elif tag == "a":
            href = attrs.get("href")
            if href and not href.startswith("#") and not href.startswith("javascript"):
                self.href.append(urllib.parse.urljoin(self.base, href))
                self.emit("[")
            else:
                self.href.append(None)

    def handle_endtag(self, tag):
        if tag == "title" and self._in_title:
            self._in_title = False
            self._title_done = True
        if self.depth == 0 or tag in self.VOID:
            return
        self.depth -= 1
        if self.skip:
            self.skip -= 1
            return
        if tag in ("strong", "b"):
            self.emit("**")
        elif tag == "a" and self.href:
            h = self.href.pop()
            if h:
                self.emit(f"]({h})")
        elif tag in ("td", "th") and self.cell is not None and self.row is not None:
            self.row.append(re.sub(r"\s+", " ", "".join(self.cell)).strip().replace("|", "\\|"))
            self.cell = None
        elif tag == "tr" and self.row is not None:
            self.out.append("\n| " + " | ".join(self.row) + " |")
            self.row = None
        elif tag in ("p", "div", "section", "h1", "h2", "h3", "h4", "h5", "h6", "table", "ul", "ol"):
            self.emit("\n")

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self.depth and not self.skip:
            self.emit(re.sub(r"\s+", " ", data))

    def markdown(self) -> str:
        text = "".join(self.out)
        text = re.sub(r"\[\s*\]\([^)]*\)", "", text)           # empty links
        text = re.sub(r"^#+\s*$", "", text, flags=re.M)          # empty headings
        text = re.sub(r"\n-\s*\n+\s*", "\n- ", text)             # <li><p>… split across lines
        text = re.sub(r"[ \t]+\n", "\n", text)
        text = re.sub(r"\n[ \t]+", "\n", text)
        text = re.sub(r"\*\*\s*\*\*", "", text)
        text = re.sub(r"\n{3,}", "\n\n", text)
        return text.strip()


def html_to_md(body: bytes, url: str, dest: Path) -> tuple[str, str]:
    html = body.decode("utf-8", errors="replace")
    root = "prose" if "fedramp.gov" in url else "main"
    p = Extract(url, root)
    p.feed(html)
    title = unescape(p.title).strip()
    title = re.sub(r"\s*\|\s*(FedRAMP|CISA).*$", "", title)
    md = p.markdown()
    for i, (src, alt) in enumerate(p.images):
        name = f"{dest.stem}-fig{i + 1}{Path(urllib.parse.urlparse(src).path).suffix or '.png'}"
        try:
            img, _ = fetch(src)
            (dest.parent / name).write_bytes(img)
            md = md.replace(f"@@IMG{i}@@", name)
        except Exception:
            md = md.replace(f"@@IMG{i}@@", src)
    if p.images:
        md = ("_Figures from the page are saved next to this file; open them with the Read tool — some "
              "carry content (such as tables) that is not in the text._\n\n" + md)
    return title, md


def notice_markdown(url: str) -> tuple[str, str, str] | None:
    """FedRAMP publishes each notice as markdown too; it is cleaner than the HTML."""
    num = urllib.parse.urlparse(url).path.rstrip("/").rsplit("/", 1)[-1]
    try:
        body, ctype = fetch(f"https://www.fedramp.gov/notices/markdown/NTC-{num}.md")
    except Exception:
        return None
    text = body.decode("utf-8", errors="replace")
    if "html" in ctype or not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    fm, rest = text[3:end], text[end + 4:].strip()
    get = lambda k: (re.search(rf"^{k}:\s*'?(.*?)'?\s*$", fm, re.M) or [None, ""])[1]
    return get("title"), get("noticeDate")[:10], rest


def pdf_title(pdf: Path) -> str | None:
    exe = shutil.which("pdfinfo")
    if exe:
        r = subprocess.run([exe, "-enc", "UTF-8", str(pdf)], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=60)
        m = re.search(r"^Title:\s*(.+)$", r.stdout, re.M)
        t = m.group(1).strip() if m else ""
    else:
        # No pdfinfo (Git for Windows ships pdftotext without it): take the title from the PDF's
        # XMP metadata packet, which is stored uncompressed.
        m = re.search(rb"<dc:title>.*?<rdf:li[^>]*>(.*?)</rdf:li>", pdf.read_bytes(), re.S)
        t = unescape(m.group(1).decode("utf-8", errors="replace")).strip() if m else ""
    # Word-processor defaults ("Microsoft Word - x.docx", "untitled") are not titles.
    return t if len(t) > 8 and not re.search(r"^(microsoft|untitled)|\.docx?$", t, re.I) else None


def pdf_to_text(pdf: Path) -> str | None:
    exe = shutil.which("pdftotext")
    if not exe:
        return None
    # -enc UTF-8: poppler's pdftotext already defaults to it, xpdf's (the one Git for Windows ships) to Latin-1.
    r = subprocess.run([exe, "-layout", "-enc", "UTF-8", str(pdf), "-"], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", timeout=120)
    return r.stdout if r.returncode == 0 else None


def slug(url: str, tier: str) -> str:
    path = urllib.parse.urlparse(url).path.rstrip("/")
    if tier == "notice":
        return "NTC-" + path.rsplit("/", 1)[-1]
    name = path.rsplit("/", 1)[-1]
    name = re.sub(r"\.pdf$", "", name, flags=re.I)
    return re.sub(r"[^A-Za-z0-9._-]+", "-", name)[:90]


def header(meta: dict) -> str:
    cited = meta["cited_by"] or ["(listed on the fedramp.gov notice index)"]
    what = {
        "notice": "an official FedRAMP public notice. Its text is authoritative for what it announces, but it is "
                  "not part of the Consolidated Rules for 2026: where it and the rules JSON disagree, say so and "
                  "treat the later-dated statement with care",
        "directive": "a government document the FedRAMP corpus links to. It is authoritative for its own subject, "
                     "not for FedRAMP's rules",
    }[meta["tier"]]
    fm = ["---",
          f"tier: {meta['tier']}",
          f"title: {json.dumps(meta['title'])}",
          f"source_url: {meta['url']}",
          *([f"published: {meta['published']}"] if meta.get("published") else []),
          f"fetched: {meta['fetched']}",
          f"sha256: {meta['sha256']}",
          "cited_by:"] + [f"  - {c}" for c in cited[:12]] + (
          [f"  - (+{len(cited) - 12} more)"] if len(cited) > 12 else []) + ["---", ""]
    note = (f"> **Secondary source.** This is {what}. Cite it as *{meta['title']}* ({meta['url']}), "
            f"fetched {meta['fetched']}, and label it secondary to the FedRAMP corpus.\n")
    return "\n".join(fm) + note + "\n"


def notice_urls() -> list[str]:
    body, _ = fetch(NOTICE_INDEX)
    nums = sorted(set(re.findall(r'href="[^"]*/notices/(\d{4})/?"', body.decode("utf-8", "replace"))))
    return [f"https://www.fedramp.gov/notices/{n}/" for n in nums]


def legacy_pages() -> list[tuple[str, str]]:
    content = LEGACY / "content"
    if not content.exists():
        return []
    rows = []
    for p in sorted(content.rglob("*.md"), key=lambda q: q.relative_to(LEGACY).parts):
        text = p.read_text(encoding="utf-8", errors="replace")
        m = re.search(r"^#\s+(.+)$", text, re.M) or re.search(r"^title:\s*(.+)$", text, re.M)
        rows.append((p.relative_to(LEGACY).as_posix(), (m.group(1).strip() if m else p.stem)))
    return rows


def write_index(manifest: dict, failures: list[str]) -> None:
    today = dt.date.today().isoformat()
    L = ["# Secondary sources — generated", "",
         f"_Generated by `scripts/fetch_secondary.py` on {today}. Rebuilt by `scripts/sync.sh`; do not hand-edit._", "",
         "These are the documents the 2026 corpus points to but does not contain. None of them is the Consolidated "
         "Rules. Use them after the corpus, never instead of it, and label what you take from them.", "",
         "| Tier | What it is | How to use it |", "|---|---|---|",
         "| **notice** | FedRAMP public notices (fedramp.gov/notices) | Official FedRAMP statements. Cite by notice number (NTC-0014) and date. The corpus's own standard counts fedramp.gov as real (`support.md:46`). |",
         "| **directive** | CISA directives and fact sheets, OMB documents linked from the corpus | Authoritative for their own subject (e.g. what BOD 26-04 requires of agencies). The FedRAMP consequence comes from the rules and notices. |",
         "| **legacy** | FedRAMP/docs-legacy (`corpus/legacy/`) | **Historical.** FedRAMP's README says it is not a source of truth for current requirements. Use it only where the corpus sends people to the legacy process (agency-sponsored Rev5, legacy SAP/SAR) or to explain what an existing Rev5 authorization was built on. Never present it as a current FedRAMP rule. |",
         ""]
    for tier, label in (("notice", "FedRAMP public notices"), ("directive", "Government documents cited by the corpus")):
        rows = sorted((k, v) for k, v in manifest.items() if v["tier"] == tier)
        L += [f"## {label} ({len(rows)})", ""]
        for key, v in rows:
            cites = ", ".join(f"`{c}`" for c in v["cited_by"][:3])
            more = f" (+{len(v['cited_by']) - 3})" if len(v["cited_by"]) > 3 else ""
            pub = f" · published {v['published']}" if v.get("published") else ""
            L.append(f"- `corpus/secondary/{v['file']}` — **{v['title']}**{pub} · {v['url']}"
                     + (f" · cited by {cites}{more}" if cites else " · not cited directly; on the notice index"))
        L.append("")
    lp = legacy_pages()
    L += [f"## Legacy FedRAMP documentation — historical ({len(lp)} pages)", ""]
    if lp:
        L += ["Corpus pointers into this set: `agencies/sponsoring/initial.md:26` (agency sponsoring), "
              "`assessors/fedramp-assessments/rev5.md:42` (legacy SAP/SAR). Templates and spreadsheets are not "
              "bundled; the pages link to them on fedramp.gov.", ""]
        L += [f"- `corpus/legacy/{p}` — {t}" for p, t in lp]
    else:
        L.append("_Not cloned yet: run `scripts/sync.sh --force`._")
    L.append("")
    if failures:
        L += ["## Fetch failures on the last run", ""] + [f"- {f}" for f in failures] + [""]
    # Bytes, not write_text: Windows would otherwise write a legacy code page and \r\n.
    INDEX.write_bytes("\n".join(L).encode("utf-8"))


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    cited = harvest()
    failures: list[str] = []
    try:
        for u in notice_urls():
            cited.setdefault(u, {"tier": "notice", "cited_by": [], "labels": []})
    except Exception as e:
        failures.append(f"{NOTICE_INDEX}: {e}")
    old = {}
    mf = OUT / "MANIFEST.json"
    if mf.exists():
        old = json.loads(mf.read_text(encoding="utf-8"))
    manifest = {}
    changed: list[str] = []
    today = dt.date.today().isoformat()
    for url, meta in sorted(cited.items()):
        tier = meta["tier"]
        name = slug(url, tier)
        sub = OUT / ("notices" if tier == "notice" else "directives")
        sub.mkdir(exist_ok=True)
        try:
            body, ctype = fetch(url)
        except Exception as e:
            failures.append(f"{url}: {e}")
            if url in old:                      # keep the last good copy
                manifest[url] = old[url]
            continue
        rec = {"url": url, "tier": tier, "cited_by": meta["cited_by"], "fetched": today}
        if "pdf" in ctype or url.lower().endswith(".pdf"):
            pdf = sub / f"{name}.pdf"
            pdf.write_bytes(body)
            text = pdf_to_text(pdf)
            m = re.search(r"\S.{10,120}", text or "")
            # Link text is the corpus's own name for the document; skip sentence-style link text.
            labels = [x for x in meta.get("labels", [])
                      if not re.search(r"^http|available at|click|\bhere\b|version of this", x, re.I)]
            rec["title"] = (pdf_title(pdf) or (max(labels, key=len) if labels else None)
                            or (m.group(0).strip() if m else name))
            rec["pdf"] = pdf.relative_to(OUT).as_posix()
            body_md = text if text else "_No text layer extracted; read the PDF next to this file._"
            body_md = "```text\n" + body_md.strip() + "\n```" if text else body_md
        else:
            nm = notice_markdown(url) if tier == "notice" else None
            if nm and nm[2]:
                title, rec["published"], body_md = nm
            else:
                title, body_md = html_to_md(body, url, sub / f"{name}.md")
            rec["title"] = title or name
            if len(body_md) < 200:
                failures.append(f"{url}: extracted only {len(body_md)} characters; check the page layout")
        dest = sub / f"{name}.md"
        rec["file"] = dest.relative_to(OUT).as_posix()
        # Hash the extracted text, not the response: government pages embed per-request tokens.
        rec["sha256"] = hashlib.sha256(body_md.encode()).hexdigest()
        prev = old.get(url, {})
        if prev.get("sha256") != rec["sha256"]:
            rec["changed_on"] = today
            if prev:
                changed.append(rec["file"])
        else:
            rec["changed_on"] = prev.get("changed_on", today)
        dest.write_bytes((header(rec) + body_md + "\n").encode("utf-8"))
        manifest[url] = rec
    mf.write_bytes(json.dumps(manifest, indent=2).encode("utf-8"))
    write_index(manifest, failures)
    n = {t: sum(1 for v in manifest.values() if v["tier"] == t) for t in ("notice", "directive")}
    added = [v["file"] for u, v in manifest.items() if u not in old] if old else []
    print(f"secondary: {n['notice']} notices, {n['directive']} directive documents in {OUT}"
          + (f"; NEW: {', '.join(added)}" if added else "")
          + (f"; CHANGED: {', '.join(changed)}" if changed else ""))
    for f in failures:
        print(f"  WARNING {f}", file=sys.stderr)
    if failures and not manifest:
        sys.exit(1)


if __name__ == "__main__":
    main()

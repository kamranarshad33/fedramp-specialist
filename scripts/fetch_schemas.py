#!/usr/bin/env python3
"""
Fetch every JSON schema the FedRAMP rules name, into corpus/schemas/.

    python3 scripts/fetch_schemas.py

WHY. Twenty-odd rules say "supply this as JSON valid against schema X" (the
advisor website, the certification package overview, incident reports, the
security decision record...). Neither upstream repository ships those schemas,
so without them nobody can check a real document against the rule. The rules
JSON itself names each schema's URL, which is what keeps this inside the
skill's authority boundary: we fetch only what the rules point to, only from
fedramp.gov, and follow `$ref`s to other fedramp.gov schemas.

Writes corpus/schemas/<file>.json and corpus/schemas/MANIFEST.json (url,
sha256, bytes, the rules that cite it, fetched date).
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RULES = ROOT / "corpus" / "rules" / "fedramp-consolidated-rules.json"
OUT = ROOT / "corpus" / "schemas"
ALLOWED_HOSTS = {"fedramp.gov", "www.fedramp.gov"}


def rule_schema_urls(d: dict) -> dict[str, dict]:
    found: dict[str, dict] = {}

    def walk(o, rid=None):
        if isinstance(o, dict):
            sc = o.get("schema")
            if isinstance(sc, dict) and sc.get("url"):
                e = found.setdefault(sc["url"], {"name": sc.get("name"), "rules": set()})
                if rid:
                    e["rules"].add(rid)
            for k, v in o.items():
                is_id = isinstance(k, str) and k.isupper() and k.count("-") == 2
                walk(v, k if is_id else rid)
        elif isinstance(o, list):
            for v in o:
                walk(v, rid)

    walk(d.get("FRR", {}))
    return found


def refs_in(o) -> set[str]:
    out = set()
    if isinstance(o, dict):
        r = o.get("$ref")
        if isinstance(r, str) and not r.startswith("#"):
            out.add(r.split("#", 1)[0])
        for v in o.values():
            out |= refs_in(v)
    elif isinstance(o, list):
        for v in o:
            out |= refs_in(v)
    return out


def fetch(url: str) -> bytes:
    host = urllib.parse.urlparse(url).hostname or ""
    if host not in ALLOWED_HOSTS:
        raise ValueError(f"refusing non-fedramp.gov schema host: {url}")
    req = urllib.request.Request(url, headers={"User-Agent": "fedramp-specialist-skill/1.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()


def main():
    d = json.loads(RULES.read_text(encoding="utf-8"))
    queue = rule_schema_urls(d)
    OUT.mkdir(parents=True, exist_ok=True)
    manifest = {}
    todo = list(queue)
    seen = set()
    failures = []
    while todo:
        url = todo.pop(0)
        if url in seen:
            continue
        seen.add(url)
        try:
            body = fetch(url)
            doc = json.loads(body)
        except Exception as e:  # keep going; report at the end
            failures.append(f"{url}: {e}")
            continue
        name = Path(urllib.parse.urlparse(url).path).name or "schema.json"
        (OUT / name).write_bytes(body)
        meta = queue.get(url, {"name": doc.get("title"), "rules": set()})
        manifest[name] = {
            "url": url,
            "title": doc.get("title") or meta.get("name"),
            "cited_by_rules": sorted(meta.get("rules", [])),
            "sha256": hashlib.sha256(body).hexdigest(),
            "bytes": len(body),
            "fetched": dt.date.today().isoformat(),
        }
        for ref in refs_in(doc):
            absolute = urllib.parse.urljoin(url, ref)
            if absolute not in seen:
                todo.append(absolute)
    (OUT / "MANIFEST.json").write_bytes(json.dumps(manifest, indent=2).encode("utf-8"))
    print(f"fetched {len(manifest)} schema(s) into {OUT}")
    for f in failures:
        print(f"  FAILED {f}", file=sys.stderr)
    if failures and not manifest:
        sys.exit(1)


if __name__ == "__main__":
    main()

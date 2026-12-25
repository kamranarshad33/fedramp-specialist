#!/usr/bin/env python3
"""
Build corpus/2026-markdown from FedRAMP's website source and rules.

    python3 scripts/build_pages.py            # build if either source moved
    python3 scripts/build_pages.py --force    # build even if nothing moved

WHY THIS EXISTS

FedRAMP used to publish the corpus ready-made as FedRAMP/2026-markdown. It retired that
repository on 2026-12-24 and emptied it. The two sources it was built from are still live:

  corpus/site    FedRAMP/2026     the hand-written pages and FedRAMP's page generator
  corpus/rules   FedRAMP/rules    the machine-readable rules

So this script runs the same generator on the same sources. On 2026-12-25 it reproduced the
last published snapshot byte for byte (286 of 286 pages, from site@ed0fbfd6 and
rules@43e916b3). fedramp.gov is not a substitute: it publishes markdown for the hand-written
pages only, and a one-line placeholder for every generated rule page.

WHAT IT DOES

1. Copies both sources, at their checked-out commits, into a temporary folder.
2. Installs FedRAMP's locked build dependencies there, and the Bun version FedRAMP pins, from
   npm. Nothing is installed system-wide and install scripts are not run. The first build
   downloads about 200 MB; later ones reuse corpus/.build-cache and take seconds.
3. Runs the generator (build_corpus.ts).
4. Refuses the result if it lost a required page or more than a fifth of the pages.
5. Replaces the pages in corpus/2026-markdown and commits them to its local git history,
   which check_citations.py uses to tell a moved line from a changed one. If any part of the
   swap fails, the previous pages are restored.

The commits are local: the folder has no remote, so nothing can pull the retired repository
over it.

Exit status: 0 built or already current, 3 cannot build here (npm missing), 1 failed. The
existing pages are untouched unless the build succeeds. Needs npm and network access, and only
when a source has moved. Python standard library only.
"""
from __future__ import annotations

import io
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "corpus"
SITE, RULES, MD = CORPUS / "site", CORPUS / "rules", CORPUS / "2026-markdown"
CACHE = CORPUS / ".build-cache"  # downloaded build dependencies; safe to delete
STAMP = ROOT / "references" / "guides-verified.json"

# Pages the guides and rules.py depend on. A build without one of them is broken.
REQUIRED = ["index.md", "changelog.md", "definitions.md", "timeline.md", "scope.md", "reference/index.md",
            "reference/key-security-indicators.md", "reference/marketplace-listing.md",
            "providers/updating/deadlines/rev5.md", "providers/20x/index.md", "providers/rev5/index.md"]
KEEP = 0.8  # smallest share of the current page count a new build may have

README = """# FedRAMP 2026 pages, built locally

Built by `scripts/build_pages.py` from github.com/FedRAMP/2026 and github.com/FedRAMP/rules with
FedRAMP's own generator. `_sources.json` records both commits. Do not edit: the next build
replaces everything here. FedRAMP published this corpus as FedRAMP/2026-markdown until
2026-12-24, and the git history here continues from that repository.
"""


def run(cmd: list[str], cwd: Path, env: dict | None = None) -> str:
    r = subprocess.run(cmd, cwd=cwd, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        raise RuntimeError(f"{' '.join(map(str, cmd[:4]))} failed:\n{(r.stderr or r.stdout).strip()[-1500:]}")
    return r.stdout


def head(repo: Path) -> str:
    return run(["git", "rev-parse", "HEAD"], repo).strip()


def export(repo: Path, commit: str, dest: Path) -> None:
    """The files of one commit, without history or local changes."""
    tar = subprocess.run(["git", "archive", "--format=tar", commit], cwd=repo, capture_output=True, check=True).stdout
    dest.mkdir(parents=True, exist_ok=True)
    with tarfile.open(fileobj=io.BytesIO(tar)) as t:
        if hasattr(tarfile, "data_filter"):
            t.extractall(dest, filter="data")
        else:  # Python before 3.12
            t.extractall(dest)


def bun_binary(folder: Path) -> Path:
    exe = "bun.exe" if os.name == "nt" else "bun"
    found = sorted(folder.glob(f"node_modules/@oven/bun-*/bin/{exe}"))
    for path in found:  # npm can install more than one build for the same platform
        if subprocess.run([str(path), "--version"], capture_output=True).returncode == 0:
            return path
    raise RuntimeError("npm installed Bun but no build of it runs on this machine")


def generate(work: Path, npm: str, sources: dict) -> Path:
    """Run FedRAMP's generator in `work` and return the folder of finished pages."""
    print(f"building pages from site@{sources['site']['sha'][:8]} and rules@{sources['rules']['sha'][:8]}")
    export(SITE, sources["site"]["sha"], work / "site")
    tools = work / "site" / "tools"
    export(RULES, sources["rules"]["sha"], tools / "rules")
    pinned = json.loads((tools / "package.json").read_text(encoding="utf-8")).get("packageManager", "")
    m = re.fullmatch(r"bun@(\d+\.\d+\.\d+)(?:\+.*)?", pinned)
    if not m:
        raise RuntimeError(f"FedRAMP/2026 no longer pins a Bun version in tools/package.json (found {pinned!r})")
    holder = work / "bun"
    holder.mkdir()
    (holder / "package.json").write_text("{}", encoding="utf-8")
    run([npm, "install", "--ignore-scripts", "--no-audit", "--no-fund", "--prefer-offline", f"bun@{m[1]}"], holder)
    bun = str(bun_binary(holder))
    env = {**os.environ, "BUN_INSTALL_CACHE_DIR": str(CACHE)}
    run([bun, "install", "--frozen-lockfile", "--ignore-scripts"], tools, env)
    print("  " + run([bun, "run", str(ROOT / "scripts" / "build_corpus.ts"), str(tools)], tools, env).strip().splitlines()[-1])
    return work / "site" / "src"


def check(src: Path) -> int:
    """Refuse a result that would gut the corpus. Returns the page count."""
    def count(root: Path) -> int:
        return sum(1 for p in root.rglob("*.md") if ".git" not in p.parts and p.name not in ("README.md", "AGENTS.md"))

    pages = count(src)
    missing = [p for p in REQUIRED if not (src / p).is_file()]
    if missing:
        raise RuntimeError(f"the build has no {', '.join(missing)}")
    current = count(MD) if MD.exists() else 0
    if pages < current * KEEP and not os.environ.get("FEDRAMP_ALLOW_SHRINK"):
        raise RuntimeError(f"the build has {pages} pages and the corpus has {current}. If FedRAMP really removed "
                           "that many, run again with FEDRAMP_ALLOW_SHRINK=1")
    return pages


def install(src: Path, sources: dict) -> None:
    """Swap the new pages in and commit them. On any error the previous pages come back."""
    # Bytes, so that Windows does not turn the line endings into \r\n.
    (src / "README.md").write_bytes(README.encode("utf-8"))
    (src / "_sources.json").write_bytes((json.dumps(sources, indent=2) + "\n").encode("utf-8"))
    # Plain settings, so a user's own git configuration (signing, hooks, line endings) has no effect here.
    git = ["git", "-c", "user.name=fedramp-specialist", "-c", "user.email=sync@localhost", "-c", "commit.gpgsign=false",
           "-c", "core.hooksPath=/dev/null", "-c", "core.autocrlf=false"]
    MD.mkdir(parents=True, exist_ok=True)
    if not (MD / ".git").exists():
        run([*git, "init", "--quiet"], MD)
    if "origin" in run(["git", "remote"], MD).split():
        run(["git", "remote", "remove", "origin"], MD)
        print("  removed the link to the retired FedRAMP/2026-markdown repository")
    try:
        for p in MD.iterdir():
            if p.name != ".git":
                shutil.rmtree(p) if p.is_dir() and not p.is_symlink() else p.unlink()
        shutil.copytree(src, MD, dirs_exist_ok=True)
        run([*git, "add", "--all", "--force"], MD)
        run([*git, "commit", "--quiet", "-m", f"Build from fedramp/2026@{sources['site']['sha'][:8]} "
                                              f"and fedramp/rules@{sources['rules']['sha'][:8]}"], MD)
    except BaseException:
        if subprocess.run(["git", "rev-parse", "--verify", "--quiet", "HEAD"], cwd=MD, capture_output=True).returncode == 0:
            run([*git, "reset", "--quiet", "--hard", "HEAD"], MD)
            run([*git, "clean", "-fdxq"], MD)
        raise


def build(npm: str, sources: dict) -> None:
    work = Path(tempfile.mkdtemp(prefix="fedramp-build-"))
    try:
        src = generate(work, npm, sources)
        pages = check(src)
        install(src, {**sources, "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")})
    finally:
        shutil.rmtree(work, ignore_errors=True)
    print(f"  installed {pages} pages in corpus/2026-markdown")


def baseline() -> dict | None:
    """The sources the guides were last verified against, when no local build of them exists.

    check_citations.py compares today's pages with those. A new install has no history, and
    neither does a copy that updates its guides after the sources have moved on."""
    want = json.loads(STAMP.read_text(encoding="utf-8")).get("pages_from") if STAMP.exists() else None
    if not want:
        return None
    for key, repo in (("site", SITE), ("rules", RULES)):
        if subprocess.run(["git", "cat-file", "-e", want[key]["sha"] + "^{commit}"], cwd=repo, capture_output=True).returncode:
            return None
    if (MD / ".git").exists():
        for commit in run(["git", "log", "--all", "--format=%H", "--", "_sources.json"], MD).split():
            shown = subprocess.run(["git", "show", f"{commit}:_sources.json"], cwd=MD, capture_output=True)
            if shown.returncode == 0:
                built = json.loads(shown.stdout)
                if all(built[k]["sha"] == want[k]["sha"] for k in want):
                    return None
    return want


def main() -> int:
    want = {"site": {"repo": "fedramp/2026", "ref": "main", "sha": head(SITE)},
            "rules": {"repo": "fedramp/rules", "ref": "main", "sha": head(RULES)}}
    first = baseline()
    if first and all(first[k]["sha"] == want[k]["sha"] for k in want):
        first = None  # the build below is the baseline
    stamp = MD / "_sources.json"
    current = False
    if stamp.exists() and "--force" not in sys.argv[1:]:
        have = json.loads(stamp.read_text(encoding="utf-8"))
        current = all(have.get(k, {}).get("sha") == want[k]["sha"] for k in want)
    if current and not first:
        print("pages already match both sources")
        return 0
    npm = shutil.which("npm")
    if not npm:
        print("cannot build the pages: npm is not installed (it comes with Node.js)", file=sys.stderr)
        return 3
    if first:
        try:
            build(npm, first)
            current = False
        except (RuntimeError, OSError, subprocess.CalledProcessError) as err:
            print(f"  no baseline for check_citations.py: {err}", file=sys.stderr)
    if not current:
        build(npm, want)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (RuntimeError, OSError, subprocess.CalledProcessError) as err:
        print(f"page build failed, existing pages kept: {err}", file=sys.stderr)
        sys.exit(1)

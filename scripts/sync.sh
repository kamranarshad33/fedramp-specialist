#!/usr/bin/env bash
# Refresh the FedRAMP corpus from its upstream sources.
#
#   bash scripts/sync.sh            # pull if the corpus is stale (default: >7 days)
#   bash scripts/sync.sh --force    # pull regardless
#   bash scripts/sync.sh --status   # report age and SHAs, change nothing
#
# Sources (the two FedRAMP's Source Data page names, https://www.fedramp.gov/2026/sources/):
#   corpus/rules          <- https://github.com/FedRAMP/rules          (fedramp-consolidated-rules.json + schema)
#   corpus/site           <- https://github.com/FedRAMP/2026           (hand-written pages + FedRAMP's page generator)
# Built here from those two by scripts/build_pages.py (needs npm, which comes with Node.js):
#   corpus/2026-markdown  narrative + generated rule pages. FedRAMP published this ready-made as
#                         FedRAMP/2026-markdown until it retired and emptied that repository on 2026-12-24.
# Secondary, labelled as such wherever they are used:
#   corpus/schemas        <- the JSON schemas the rules name, on fedramp.gov (fetch_schemas.py)
#   corpus/secondary      <- FedRAMP public notices + CISA/OMB documents the corpus cites (fetch_secondary.py)
#   corpus/legacy         <- https://github.com/FedRAMP/docs-legacy, pages only (sparse clone). HISTORICAL:
#                            FedRAMP's README says it is not a source of truth for current requirements; the
#                            corpus still sends agency-sponsored Rev5 work there.
#
# The pages record which site and rules commits they were built from in
# _sources.json. This script compares the rules commit with the rules checkout:
# they differ only when the last page build failed or could not run. Then the
# pages can describe a rule differently from the JSON, and the answer should say
# which one it used.
#
# No source may gut the corpus: a pull that would remove more than half of a
# repository's files is refused, and so is a page build that loses pages.
set -euo pipefail

# On Windows, Python prints in a legacy code page unless told otherwise. The corpus is UTF-8.
export PYTHONUTF8=1

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CORPUS="$HERE/corpus"
STAMP="$CORPUS/.last-sync"
MAX_AGE_DAYS="${FEDRAMP_MAX_AGE_DAYS:-7}"
# Several agents often start FedRAMP work at once and each runs --force. A pull finished moments ago is
# as fresh as another one, and two pulls in the same checkout collide on git's lock, so --force skips a
# pull newer than this many seconds and every pull runs under a lock.
FORCE_MIN_AGE="${FEDRAMP_FORCE_MIN_AGE:-600}"
LOCK="$CORPUS/.sync.lock"
MODE="${1:-auto}"

acquire_lock() {
  local i
  # A lock older than 15 minutes belongs to a sync that died; clear it.
  if [[ -d "$LOCK" ]] && [[ -n "$(find "$LOCK" -maxdepth 0 -mmin +15 2>/dev/null)" ]]; then rmdir "$LOCK" 2>/dev/null || true; fi
  for i in $(seq 1 180); do
    if mkdir "$LOCK" 2>/dev/null; then trap 'rmdir "$LOCK" 2>/dev/null || true' EXIT; return 0; fi
    sleep 1
  done
  echo "another sync has held the lock for 3 minutes — using the current snapshot"
  return 1
}

seconds_since_sync() {
  [[ -f "$STAMP" ]] || { echo 999999999; return; }
  echo $(( $(date +%s) - $(cat "$STAMP") ))
}

locked_pull() {
  mkdir -p "$CORPUS"
  acquire_lock || return 0
  # Another agent may have finished a pull while this one waited for the lock.
  if [[ "${1:-}" == "--force" ]] && (( $(seconds_since_sync) < FORCE_MIN_AGE )); then
    echo "corpus was refreshed $(seconds_since_sync)s ago — not pulling again (FEDRAMP_FORCE_MIN_AGE=0 overrides)"
    return 0
  fi
  pull
}

# Plain "name url mode" lines: macOS ships bash 3.2, which has no associative arrays.
# mode "pages" = shallow, blob-less clone of content/ only (docs-legacy carries ~30 MB of Office templates).
REPOS="rules https://github.com/FedRAMP/rules.git full
site https://github.com/FedRAMP/2026.git full
legacy https://github.com/FedRAMP/docs-legacy.git pages"

age_days() {
  [[ -f "$STAMP" ]] || { echo 9999; return; }
  local then now
  then=$(cat "$STAMP")
  now=$(date +%s)
  echo $(( (now - then) / 86400 ))
}

# Epoch seconds as local time. GNU date (Linux, Git Bash) takes -d @<seconds>; BSD date (macOS) takes -r <seconds>.
fmt_epoch() {
  if date --version >/dev/null 2>&1; then date -d "@$1" '+%Y-%m-%d %H:%M'; else date -r "$1" '+%Y-%m-%d %H:%M'; fi
}

report() {
  echo "corpus: $CORPUS"
  echo "last sync: $( [[ -f "$STAMP" ]] && fmt_epoch "$(cat "$STAMP")" || echo never ) ($(age_days) days ago)"
  for name in rules site legacy 2026-markdown; do
    local d="$CORPUS/$name"
    if [[ -d "$d/.git" ]]; then
      echo "  $name: $(git -C "$d" log -1 --format='%h %ad %s' --date=short)"
    else
      echo "  $name: MISSING"
    fi
  done
  if [[ -f "$CORPUS/2026-markdown/_sources.json" && -d "$CORPUS/rules/.git" ]]; then
    local pinned head
    # tr: Python on Windows ends a printed line with \r\n, and $(...) strips only the \n.
    pinned=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1], encoding='utf-8'))['rules']['sha'])" "$CORPUS/2026-markdown/_sources.json" | tr -d '\r')
    head=$(git -C "$CORPUS/rules" rev-parse HEAD)
    if [[ "$pinned" == "$head" ]]; then
      echo "  pages were built from rules@${head:0:8} — in sync"
    else
      echo "  WARNING: pages were built from rules@${pinned:0:8}, rules checkout is at ${head:0:8}."
      echo "           The JSON is newer than the pages because the last page build did not finish. For exact"
      echo "           rule text, prefer the JSON and say so. To retry: python3 scripts/build_pages.py"
    fi
  fi
  if [[ -f "$CORPUS/2026-markdown/_sources.json" && -d "$CORPUS/site/.git" ]] &&
     ! grep -q "$(git -C "$CORPUS/site" rev-parse HEAD)" "$CORPUS/2026-markdown/_sources.json"; then
    echo "  WARNING: the hand-written pages are older than the site checkout. To retry: python3 scripts/build_pages.py"
  fi
  local rv
  # FedRAMP's release name is meta.baseline + ".v" + version (CR26.v33) since the version became two digits.
  rv=$(python3 -c "import json,sys;d=json.load(open(sys.argv[1], encoding='utf-8'))['info'];b=(d.get('meta') or {}).get('baseline');print((b+'.v'+d['version']) if b else d['version'],d['last_updated'])" "$CORPUS/rules/fedramp-consolidated-rules.json" 2>/dev/null | tr -d '\r' || echo "?")
  echo "  rules version: $rv"
}

# Fast-forward one clone, unless upstream has been emptied. FedRAMP retires a repository by deleting
# its files and leaving a notice, and a plain pull would delete them here too.
update_repo() {
  local name="$1" d="$2" have next
  if ! git -C "$d" fetch --quiet origin; then
    echo "WARNING: could not reach the $name repository; keeping the current copy"
    return 1
  fi
  next=$(git -C "$d" rev-parse '@{upstream}')
  have=$(git -C "$d" ls-tree -r --name-only HEAD | wc -l)
  if (( $(git -C "$d" ls-tree -r --name-only "$next" | wc -l) * 2 < have )); then
    echo "WARNING: upstream removed more than half of $name; keeping the current copy. Its README may name a new address:"
    echo "         $(git -C "$d" remote get-url origin)"
    return 1
  fi
  git -C "$d" merge --quiet --ff-only "$next"
}

pull() {
  mkdir -p "$CORPUS"
  while read -r name url mode; do
    [[ -n "$name" ]] || continue
    local d="$CORPUS/$name" before after
    if [[ -d "$d/.git" ]]; then
      before=$(git -C "$d" rev-parse HEAD)
      update_repo "$name" "$d" || continue
      after=$(git -C "$d" rev-parse HEAD)
      if [[ "$before" != "$after" ]]; then
        echo "updated $name ${before:0:8} -> ${after:0:8}:"
        git -C "$d" log --format='    %h %ad %s' --date=short "$before..$after" | head -20
        git -C "$d" diff --stat "$before" "$after" | tail -1 | sed 's/^/    /'
      else
        echo "$name already current"
      fi
    elif [[ "$mode" == "pages" ]]; then
      git clone --quiet --depth 1 --filter=blob:none --sparse "$url" "$d"
      git -C "$d" sparse-checkout set content
      echo "cloned $name (pages only)"
    else
      git clone --quiet "$url" "$d"
      echo "cloned $name"
    fi
  done <<< "$REPOS"
  python3 "$HERE/scripts/build_pages.py" || echo "WARNING: the pages were not rebuilt; corpus/2026-markdown may be older than the rules"
  # The schemas the rules name live on fedramp.gov, not in either repo.
  python3 "$HERE/scripts/fetch_schemas.py" || echo "WARNING: schema fetch failed; corpus/schemas may be stale"
  # Notices and government documents the corpus cites; also writes references/secondary-index.md.
  python3 "$HERE/scripts/fetch_secondary.py" || echo "WARNING: secondary fetch failed; corpus/secondary may be stale"
  date +%s > "$STAMP"
  # Indexes are derived from the corpus; rebuild them whenever it moves.
  python3 "$HERE/scripts/build_index.py" >/dev/null && echo "rebuilt references/file-index.md"
  python3 "$HERE/scripts/rules.py" families --markdown > "$HERE/references/rule-families.md" && echo "rebuilt references/rule-families.md"
  # Rebuilds references/rules-digest.md AND reinstalls ~/.claude/agents/fedramp-specialist.md,
  # so the agent's "by heart" knowledge moves with the corpus instead of going stale.
  python3 "$HERE/scripts/build_digest.py"
}

case "$MODE" in
  --status) report ;;
  --force)  locked_pull --force; report ;;
  auto|"")
    if (( $(age_days) > MAX_AGE_DAYS )) || [[ ! -d "$CORPUS/2026-markdown/.git" ]]; then
      echo "corpus is $(age_days) days old (limit $MAX_AGE_DAYS) — refreshing"
      locked_pull
    else
      echo "corpus is $(age_days) days old — fresh enough, not pulling (use --force to override)"
    fi
    report
    ;;
  *) echo "usage: sync.sh [--status|--force]" >&2; exit 2 ;;
esac

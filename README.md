# FedRAMP Specialist (Claude Code skill + subagent)

A Claude Code skill that answers FedRAMP questions from the official FedRAMP 2026 material and cites the
rule or page behind each answer. It bundles FedRAMP's 2026 markdown corpus and machine-readable Consolidated Rules, a command-line
lookup tool over the rules, and hand-researched guides that route each kind of question to the right page.
A matching subagent carries every rule in its instructions for larger work such as gap assessments and
package reviews.

## What's inside

| Path | Contents |
|---|---|
| `SKILL.md` | The skill: when it triggers, how it routes questions, how it cites |
| `agent-template.md` | Template for the `fedramp-specialist` subagent; the build fills in the full rule digest |
| `corpus/2026-markdown/` | FedRAMP's 2026 pages: hand-written guidance plus generated rule pages. Built by `scripts/build_pages.py` |
| `corpus/site/` | Clone of github.com/FedRAMP/2026, the website source and page generator the pages are built from |
| `corpus/rules/` | Clone of github.com/FedRAMP/rules (`fedramp-consolidated-rules.json`) |
| `corpus/schemas/` | The JSON schemas the rules name, fetched from fedramp.gov |
| `corpus/secondary/` | FedRAMP public notices and the CISA/OMB documents the corpus cites (labelled secondary) |
| `corpus/legacy/` | Pages-only clone of github.com/FedRAMP/docs-legacy (historical only) |
| `references/` | Routing map, certification model, timelines, playbooks, known gaps, and generated indexes |
| `scripts/sync.sh` | Refreshes everything above and rebuilds the indexes and the subagent |
| `scripts/build_pages.py` | Builds the pages from FedRAMP's two repositories with FedRAMP's own generator |
| `scripts/rules.py` | Lookup CLI: `rule`, `search`, `family`, `party`, `dates`, `define`, `ksi`, `control`, `changed`, `info` |
| `scripts/check_citations.py` | Finds `path:line` citations in the guides that a corpus update left stale, and renumbers them |
| `evals/evals.json` | Three test prompts with pass criteria |

## Install

Requires Claude Code, `git`, `bash`, Python 3.9 or later (standard library only), and `npm` (it comes with Node.js).

```bash
git clone https://github.com/kamranarshad33/fedramp-specialist.git ~/.claude/skills/fedramp-specialist
bash ~/.claude/skills/fedramp-specialist/scripts/sync.sh --force
```

The repository does not include the three upstream FedRAMP repositories; the first sync clones them into
`corpus/` and builds the pages. The first build downloads about 200 MB of build tools into `corpus/.build-cache`;
later builds take seconds. After that, the sync pulls the latest FedRAMP repositories, rebuilds the pages if either source
moved, refetches the schemas and notices, rebuilds the indexes, and
writes the subagent to `~/.claude/agents/fedramp-specialist.md` with paths for your machine. To write the
subagent somewhere else, set `FEDRAMP_AGENT_PATH` first.

## Update

```bash
cd ~/.claude/skills/fedramp-specialist
git checkout -- references corpus
git pull
bash scripts/sync.sh --force
```

The second line discards the indexes your last sync regenerated, along with any edits of your own in those two folders.

Update any copy from before December 25, 2026. Until then the sync pulled FedRAMP/2026-markdown, which FedRAMP retired
and emptied on December 24, so an older copy loses its pages at its next sync. If yours already has, these steps rebuild them.

## Use

- In Claude Code, ask any FedRAMP question, or call `/fedramp-specialist`.
- For larger jobs, ask Claude to delegate to the `fedramp-specialist` subagent and give it the facts and file paths.
- From a shell: `python3 ~/.claude/skills/fedramp-specialist/scripts/rules.py search "significant change" --brief`,
  or `rules.py profile 20x A` for every rule a 20x Class A provider must address.

## How it decides what is true

1. Rules JSON
2. 2026 markdown corpus
3. FedRAMP public notices (official, secondary)
4. CISA and OMB documents the corpus cites
5. Legacy playbook (historical only)

The guides in `references/` were checked line by line against the September 2026 rules and last verified
against rules CR26.v33 and the December 24, 2026 pages. When a guide and the corpus disagree, the corpus wins. FedRAMP
changes its rules about once a month, so run `sync.sh` before any date-sensitive work, and
`python3 scripts/check_citations.py` after a sync that brings changes: it shows which citations in the
guides no longer point at the text they were written for.

## License

The skill, scripts and guides are released under the MIT License. The FedRAMP, CISA and OMB documents in
`corpus/` are U.S. government publications and are not covered by it. See `LICENSE` for the details.

This project is not affiliated with or endorsed by FedRAMP or GSA.
Its answers explain the program's rules; they are not legal advice or a certification decision.

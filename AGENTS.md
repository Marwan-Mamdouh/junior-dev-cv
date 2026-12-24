# AGENTS.md

## What this repo is
- Agent-skill package for writing junior software-engineer CVs (Markdown instructions + reference docs + one Python checker). Not a buildable app.
- No package manager, build, lint, test suite, or CI (`git log` shows a single initial commit; no workflows/configs).

## Layout (source of truth)
- `SKILL.md` — the skill definition. Keep YAML frontmatter (`name`, `description`) valid; the body is the workflow/rules agents follow.
- `references/guidelines.md` — profiles/section order, bullet formula, template, checklist. `SKILL.md` points here by name/section; keep headings/structure consistent.
- `references/regions/{egypt,gulf,global}.md` — market-specific rules. `egypt.md` is the default.
- `scripts/check_cv.py` — optional offline sanity checker (Python stdlib only; reads one file; no network; writes nothing).
- `README.md` — human-facing overview; keep it in sync with the layout and checker command.

## Command (only runnable thing)
- Run checker: `py -3 scripts/check_cv.py <path/to/cv.md>` (verified on this Windows machine).
  - `python3` as shown in README/shebang is a broken Windows Store stub here; use `py -3`.
  - Exit code `1` if any ERROR, else `0`. Output = ERROR/WARN/`CONFIRM` number-audit lines.
  - The checker validates structure only (missing skill proof, leftover `[VERIFY]` tags, placeholders, lint). It cannot verify truth of claims/numbers.

## Editing constraints (repo-specific)
- Core invariant: never invent facts. Unconfirmed numbers stay as `[VERIFY: ...]`; do not add fabricated metrics/titles/dates/certs.
- Region files use evidence labels per rule: `sourced` / `mixed` / `unverified` / `judgment` (see `references/regions/egypt.md` header). Preserve labels; do not present `unverified`/`mixed` items as firm rules. When changing regional claims, update the "Last researched" date and Sources, and keep "Research gaps" honest.
- When editing rules/template/section names, update `SKILL.md`, `references/guidelines.md`, and `README.md` together so they don't drift.
- No automated tests exist. For script changes, sanity-check by running `py -3 scripts/check_cv.py` against a representative sample CV (happy path + a case with an unbacked skill / `[VERIFY]` tag) and confirm exit codes.

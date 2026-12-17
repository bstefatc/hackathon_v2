# Harness Rebuild Map

## Destination

Rebuild `/entry` on branch `be-harness-cleanup` into a clean, cross-harness, story-driven iterative development skill (`.agents/skills/entry/` + updated `harness/*.py` + `docs/project-conventions.md` + `HARNESS.md`) that safely builds stories on top of an existing codebase (`app/` kept intact), paired with a standalone QA skill contract, and verified by one control run on a real story in an isolated worktree/branch.

## Notes

- **Domain & skills:** consult `grilling`, `domain-modeling`, and `writing-for-agents` when resolving decision tickets.
- **Tracker:** local markdown in `.scratch/harness-rebuild/` (per `docs/agents/issue-tracker.md`).
- **Settled framing from charting:**
  - Skill name stays `entry` (canonical location `.agents/skills/entry/`, symlinked into `.claude/skills/entry`).
  - **Story-driven & non-destructive by default:** `/entry` builds/updates passed stories on top of existing `app/` and never wipes workspace state; destructive reset/archiving lives in a separate `/archive` skill.
  - **Existing `app/` is protected:** do not break the team's working demo; control run executes in an isolated branch/worktree.
  - **3-layer separation:** domain-agnostic harness engine (`.agents/skills/entry/` + `harness/`) / project config (`docs/project-conventions.md`) / task inputs (`docs/stories/` + optional `docs/prototype/`).
  - **QA decoupled:** remove inline phase `4a` from `/entry`; QA becomes a separate standalone skill taking stories/epics as input.
  - **No separate `/entry change` branch:** remove `harness/req_diff.py` and the `C1..C7` workflow branch; preserve the `Existing tests` authorization rule inside standard `plan`.

## Decisions so far

<!-- One line per resolved ticket: - [Ticket Title](issues/NN-slug.md): one-line gist -->

- [Story input, readiness, and re-run contract](issues/01-story-input-and-readiness-contract.md): `/entry` is non-destructive and flagless (`<targets...>` or `<phase> [targets...]`, separate `/archive` skill for `clean.py`), runs one combined pipeline with per-slice `builder` subagents, enforces strict 2-state readiness (`READY`/`READY, caveat` pass; any `NOT READY` fails fast, no `--force`), skips dependency-parser scripts, and guards re-runs via in-place `spec` updates + `**Existing tests:**` gated in `plan` and diff-checked in `review`.
- [Traceability IDs and legacy R1/SG test coexistence](issues/02-traceability-ids-and-legacy-tests.md): Dev tests and `verify.py --ids` standardize on `US-X.Y` (with `ID_RE` also accepting `FR-*/NFR-*`), legacy `R1-*`/`SG-*` tests run as mandatory regression without retagging (`req_plugin.py` filtered by `ID_RE`, collapsed to one summary count), `verify.py` skips QA `app/tests/` and unconfigured optional brownfield tools (`eslint`/dev Playwright/relaxed `pins`), `output/traceability.md` is a cumulative 7-column ledger (`Story | Requirements | Implementation | Dev Tests | QA Tests | Status | Notes`), and `gates.py` reads active targets from `--ids` or `output/targets.txt` with `req_diff.py`, `--change`, and greenfield `skeleton` removed.
- [Project conventions split and optional prototype contract](issues/03-project-conventions-and-prototype-boundary.md): Engine `.agents/skills/entry/constitution.md` stays 100% domain-agnostic while optional `docs/project-conventions.md` (≤ ~150 lines for NPE) holds stack, run contract, cross-cutting invariants, out-of-scope, input caveats, and `## Demo roles`; all duplicated feature-specific rules are deleted from prompts/conventions (`requirements.md > stories > project-conventions > DECISIONS > spec > prototype`); `docs/prototype/` (without `gate-1-pack.md`) works in 3 modes with brownfield guards for `design_tokens.py extract` and `reviewer` missing screenshots; root `entry.prompt.md` is deleted; `verify.py` makes `/api/roles`+`/api/session` smoke steps conditional and `gates.py` drops `"demo roles"` from generic `README_SECTIONS`.
- [Cross-harness skill structure, roles packaging, and script decoupling](issues/04-cross-harness-skill-and-roles-packaging.md): Canonical user-invoked skills live in `.agents/skills/entry/` (`SKILL.md`, `constitution.md`, 6 `roles/*.md` with `tier: fast|standard|strong` — `Haiku 5.5` / `Sonnet 5.5` / `Opus 5.5` as Claude examples — plus 5 bundled `references/*.md` + `SOURCES.md`) and `.agents/skills/archive/` (explicit confirmation before `clean.py`), symlinked into `.claude/skills/`; capability-based subagent dispatch with sequential inline fallback; `.claude/commands/entry.md`, 6 entry `.claude/agents/*.md`, 5 duplicate `.claude/skills/*`, and hardcoded `additionalDirectories` in `.claude/settings.json` are removed (2 QA agents/skills kept for Ticket 05); `preflight.py` drops `claude` CLI checks and `budget.py` reads `tier` from `.agents/skills/entry/roles/` and counts `builder-escalation`/`builder-opus`.

## Not yet specified

- **Implementation tickets (`harness/*.py` & skill migration):** concrete code/file changes to `verify.py`, `gates.py`, `preflight.py`, `budget.py`, `req_plugin.py`, and `.agents/skills/entry/` — graduate into an implementation spec/tickets once the design decisions on this map are resolved.

## Out of scope

- Deleting unused third-party skills (BMAD/BMOD, Matt Pocock `.agents/skills/`, `.claude/workflows/gate1-*.js`) — will be cleaned manually by the user and teammates.
- Renaming `/entry` to another command name — stays `entry` for now.
- Full greenfield rebuild of `app/` from `docs/stories/E1..E11` — existing demo stays intact.
- Editing business requirements in `docs/requirements.md` or regenerating `docs/stories/`.

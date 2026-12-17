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

## Not yet specified

- **Multi-run `output/` layout:** how `output/spec/`, `output/plan.md`, `output/log.md`, and `output/REPORT.md` accumulate across sequential `/entry US-*` runs without overwriting prior story specs or growing messy. Depends on settling the story input contract and traceability IDs.
- **Preventing `DECISIONS.md` sprawl:** how to avoid accumulating 90+ chained `D-n` overrides across runs (e.g., optional human checkpoint after `spec`/`plan` vs per-story scoping).
- **Implementation tickets (`harness/*.py` & skill migration):** concrete code/file changes to `verify.py`, `gates.py`, `preflight.py`, `budget.py`, `req_plugin.py`, and `.agents/skills/entry/` — graduate into an implementation spec/tickets once the design decisions on this map are resolved.

## Out of scope

- Deleting unused third-party skills (BMAD/BMOD, Matt Pocock `.agents/skills/`, `.claude/workflows/gate1-*.js`) — will be cleaned manually by the user and teammates.
- Renaming `/entry` to another command name — stays `entry` for now.
- Full greenfield rebuild of `app/` from `docs/stories/E1..E11` — existing demo stays intact.
- Editing business requirements in `docs/requirements.md` or regenerating `docs/stories/`.

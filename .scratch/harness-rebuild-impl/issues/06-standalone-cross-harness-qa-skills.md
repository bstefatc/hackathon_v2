# 06: Standalone cross-harness QA skills (/qa, /test-cases, /playwright-tests) and legacy QA cleanup

**What to build:** Decouple QA test design and layered Playwright automation completely from `/entry` into three canonical, symlinked cross-harness skills: `/qa` (end-to-end orchestrator chaining `test-designer` and `playwright-generator` at `standard` tier with capability-based dispatch and inline fallback), `/test-cases` (standalone design skill and single source of truth for test-design references), and `/playwright-tests` (standalone automation/refactor skill and single source of truth for Playwright architecture references). Remove legacy Claude QA agents and the legacy ZIP-overlay workflow guide.

**Blocked by:** 03: Isolated local QA runner and Playwright environment wiring

**Status:** resolved

- [x] Three canonical user-invoked skills (`/qa`, `/test-cases`, `/playwright-tests`) live in the shared cross-harness skills directory and are symlinked into Claude skills; `/qa` sets `disable-model-invocation: true` and packages `test-designer` and `playwright-generator` role briefs with `tier: standard` and sequential inline fallback.
- [x] All inline `/entry` phase 4a, legacy root prompt, frontend E2E folder, legacy QA output path, and dev verification-runner references are stripped from `/test-cases` and `/playwright-tests`.
- [x] `/qa` accepts flagless inputs (story IDs, epics, `git diff`/`diff`, or paths) plus natural-language run preferences, updates per-epic test-case catalogs and summary counts (preserving stable `TC-nnn` IDs), writes layered Playwright specs in the existing QA Playwright test root with mandatory architecture self-review (`Architecture: PASS | BLOCKED | NOT_APPLICABLE`), and overwrites a dedicated QA run report per run.
- [x] QA skills enforce lowest-reliable-layer deduplication against existing backend pytest and frontend Vitest assertions, keep legacy QA test titles untouched, and tag newly generated story-driven QA titles with Story ID + Requirement ID (when present) + Case ID (`US-X.Y FR-*: [TC-nnn]`).
- [x] `NOT READY` stories are logged as `blocked` cases rather than aborting `/qa`, and automation skips non-candidate rows (`Architecture: NOT_APPLICABLE` when zero candidates remain).
- [x] On real product failures, `/qa` never edits product code and never weakens or skips valid assertions — fixing only test/architecture defects, preserving failing test evidence, logging reproduction details in the QA report, and exiting with `DONE_WITH_CONCERNS`.
- [x] `/qa` runs local mutating E2E tests via `npm run test:qa:local`, opportunistically backfills `[TC-nnn]` + spec references into matching rows of the traceability ledger's `QA Tests` column when present, and never writes to `/entry`'s execution log or invokes dev verification/budget scripts.
- [x] Legacy Claude QA agents (`test-designer`, `playwright-generator`) and the legacy ZIP-overlay QA workflow guide are removed cleanly with no broken references.

## Comments

Left for other tickets and for the team:

- Not shown here: no `/qa` run was made. The criteria above are met by the skill texts, checked against the real runner, suite and catalogs. Ticket 07 runs `/qa US-10.6` for the first time.
- `/test-cases` and `/playwright-tests` stay discoverable by the agent, as before: this ticket asks for `disable-model-invocation` on `/qa` only.
- Ticket 07: TC-091 (PERM-12, who reads the report) is `blocked` in the catalog, while US-10.6 is `READY`. The designer now judges such rows again from the story.
- An existing QA test that a story overrules is corrected; if its title states the old behaviour, a new test replaces it. Titles are otherwise never edited.
- `docs/test-cases/` names no Playwright spec yet, although 67 of its case IDs have one in `app/tests/specs/`. `/qa` finds them by title; nothing was changed in `docs/`.
- Ticket 08: `harness/budget.py:10` still names `.claude/agents/` as the fallback for older logs. The folder is gone; the fallback is intended and tested.

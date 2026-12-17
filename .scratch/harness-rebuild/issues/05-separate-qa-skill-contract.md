# Standalone QA skill contract and handoff from /entry

Type: grilling
Status: resolved
Blocked by: 01, 02

## Question

Define the standalone QA skill that replaces inline phase `4a` inside `/entry`:

1. Name, location (`.agents/skills/<qa-skill>/` + symlink in `.claude/skills/`), and relationship to the existing `.claude/skills/test-cases/` and `.claude/skills/playwright-tests/` skills.
2. Input contract (story IDs `US-*`, epic `E<n>`, or `git diff`) and output contract (`docs/test-cases/` + layered Playwright specs in `app/tests/` + coverage/architecture report).
3. How it avoids duplicating unit/Vitest tests written by `/entry` and how it handles server startup / DB state isolation for mutating E2E tests (separate from `verify.py`'s single shared `smoke.db`).
4. Cleanup of `.claude/QA-WORKFLOW.md` (removing ZIP-installation notes and reflecting the real standalone workflow).

## Answer

### 1. Cross-harness skill packaging & legacy `.claude/` cleanup

- **Three canonical user-invoked skills in `.agents/skills/`** (each symlinked into `.claude/skills/<name> -> ../../.agents/skills/<name>`):
  - **`.agents/skills/qa/`** (`/qa`, `disable-model-invocation: true`): standalone end-to-end QA orchestrator chaining `test-designer` → `playwright-generator`. Uses the same cross-harness capability-based subagent dispatch and sequential inline fallback defined in Ticket 04, with role briefs in `.agents/skills/qa/roles/{test-designer,playwright-generator}.md` (frontmatter `tier: standard`).
  - **`.agents/skills/test-cases/`** (`/test-cases`): migrated from `.claude/skills/test-cases/`, remains invocable directly for design-only runs and serves as the single source of truth for `references/{test-design.md,case-format.md}`. Strip all inline `/entry` phase `4a`, `entry.prompt.md`, and `output/qa/test-cases.md` coupling.
  - **`.agents/skills/playwright-tests/`** (`/playwright-tests`): migrated from `.claude/skills/playwright-tests/`, remains invocable directly for standalone automation or scoped `refactor` runs and serves as the single source of truth for `references/{architecture.md,best-practices.md,patterns.md}`. Strip all inline `/entry`, `entry.prompt.md`, `app/frontend/e2e/`, `output/qa/automation.md`, and `harness/verify.py` coupling.
- **Delete legacy `.claude/` QA artifacts:**
  - Delete `.claude/agents/test-designer.md` and `.claude/agents/playwright-generator.md` (replaced by `.agents/skills/qa/roles/`).
  - Delete `.claude/QA-WORKFLOW.md` (legacy ZIP-overlay guide). Operational QA contract lives in `.agents/skills/qa/SKILL.md`; human/jury overview lives in root `HARNESS.md` (Ticket 06).

### 2. Input contract, readiness/failure semantics, and output destinations

- **Invocation:** flagless like `/entry`, accepting story IDs (`US-3.2 US-3.3`), epics (`E3`), `git diff` / `diff`, or explicit paths, plus natural-language run preferences inherited from `/test-cases` and `/playwright-tests` (e.g., `generate only, do not run`, `api`, `ui`). Single-stage design or spec refactors invoke `/test-cases` or `/playwright-tests` directly.
- **Catalog (`docs/test-cases/`):** update the matching per-epic file `docs/test-cases/E<n>-test-cases.md` and summary counts in `docs/test-cases/README.md` (preserving stable `TC-nnn` IDs and unrelated rows; only create a custom catalog file when requested or in a project without `docs/test-cases/`).
- **Playwright automation (`app/tests/`):** write/update specs and supporting layers in the project's existing QA Playwright root (`app/tests/` per root `playwright.config.ts`), reusing its existing layered structure (`specs/{api,ui}/`, `api/`, `locators/`, `pages/`, `steps/`, `data/`, `fixtures/`, `utils/`). Never write QA specs into `app/frontend/e2e/`. Mandatory architecture self-review (`Architecture: PASS | BLOCKED | NOT_APPLICABLE`) remains enforced even for a single spec.
- **Run report (`output/qa/report.md`):** overwritten on each `/qa` run (since `docs/test-cases/` and `output/traceability.md` are the cumulative ledgers). Records scope, case disposition counts (distinct from execution), `Architecture: PASS | BLOCKED | NOT_APPLICABLE` with per-layer file evidence, discovery (`--list`) and execution counts (`pass / fail / skipped / not-run / blocked`), and any product defects with reproduction steps.
- **Handoff & isolation from `/entry`:**
  - If `output/traceability.md` exists and contains matching `US-X.Y` rows, `/qa` updates their `QA Tests` column with `[TC-nnn]` + spec path (opportunistic — never fails if `output/traceability.md` is absent).
  - `/qa` never writes to `output/log.md` and never touches `harness/budget.py` or `harness/verify.py`.
- **`NOT READY` stories & product-bug handling:**
  - Unlike `/entry`, `/qa` does not abort on `NOT READY` stories or unresolved `DQ-nn`/`G-nn` gaps: `test-designer` logs them as `blocked` cases in `docs/test-cases/`, and `playwright-generator` skips `blocked`/`manual`/`deferred`/`retired` rows, automating only `candidate` rows with grounded oracles (if 0 candidates remain, automation is skipped with `Architecture: NOT_APPLICABLE`).
  - On real product failures during execution, `/qa` **never** modifies product code (`app/backend/`, `app/frontend/`) and never weakens or skips (`test.skip`) a valid assertion. It fixes only test/architecture defects, leaves confirmed product-bug tests failing as evidence, logs reproduction details in `output/qa/report.md`, and exits with `DONE_WITH_CONCERNS`.

### 3. Dev/QA test boundary and ID tagging

- **Lowest-reliable-layer deduplication:** `test-designer` and `playwright-generator` inspect existing dev tests (`app/backend/tests/` pytest and `app/frontend/src/` Vitest) by actual assertion before proposing candidates. Add Playwright API specs only for real-HTTP/contract/cross-layer risks and UI specs only for distinct user-visible workflows/integration risks; never duplicate unit/component checks or target fixed quotas.
- **Test title IDs in `app/tests/`:** keep all existing `FR-*-nn: [TC-nnn] ...` titles untouched (no bulk retagging). Tag newly generated story-driven QA specs with Story ID + Requirement ID (when present) + Case ID — e.g. `US-3.2 FR-CHG-07: [TC-022] ...` (or `US-X.Y: [TC-nnn] ...` when no `FR-*` applies).

### 4. Local server & DB isolation (`playwright.config.ts` and `harness/qa_run.py`)

- **Configurable `baseURL`:** update root `playwright.config.ts` to read `baseURL: process.env.QA_BASE_URL || 'https://santa-hall.onrender.com/'`, keeping the Render demo URL as the default for remote/CI read-only runs (where `app/tests/fixtures/index.ts`'s `isolatedServer` guard automatically skips mutating `*-writes.spec.ts` specs).
- **Isolated local runner (`harness/qa_run.py` + `npm run test:qa:local`):** add a small standalone runner script `harness/qa_run.py` (exposed as `test:qa:local` in root `package.json`, completely separate from `harness/verify.py`'s `smoke.db`) that:
  1. Seeds a fresh temporary SQLite DB (`APP_DB_PATH` in a temp dir) — never touching `app/backend/station_cards.db`.
  2. Starts `uvicorn` (`app/backend/`) and the Vite frontend (`app/frontend/`) on free local ports, passing `E2E_API_URL=http://127.0.0.1:<api_port>` to Vite.
  3. Runs `QA_BASE_URL=http://127.0.0.1:<web_port> npx playwright test <pass-through args>` from repo root (enabling both read and mutating `isolatedServer` E2E specs).
  4. Cleanly terminates both server processes and deletes the temp DB on exit.
- **Port-collision fix in `app/frontend/vite.config.ts`:** 1-line non-breaking change (`"/api": process.env.E2E_API_URL || "http://127.0.0.1:8000"`) so default `npm run dev` stays unchanged on `:8000` while `harness/qa_run.py` (and `verify.py`) never collide with running local dev servers.

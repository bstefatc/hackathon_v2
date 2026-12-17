# HARNESS.md facade, README alignment, and isolated control run

Type: grilling
Status: resolved
Blocked by: 02, 04, 05, 07

## Question

Pin down the jury-facing documentation and proof-of-life verification criteria:

1. Structure and contents of root `HARNESS.md` (closing all 5 broken references in the repo, Mermaid architecture diagram, clean story-driven flow without legacy v1/v2 clutter, prerequisites, commands, and real metrics).
2. Minimal update to root `README.md` so judges immediately see the full pipeline (`interview → requirements → stories → /entry → QA → app`).
3. Which concrete `READY` story (or small pair of stories) to execute as the proof-of-life control run in an isolated worktree/branch, and the exact pass criteria proving the rebuilt harness works end-to-end.

## Answer

### 1. Root `HARNESS.md` facade & closing broken references

Create root `HARNESS.md` as a concise (~2-minute read), jury- and teammate-facing architectural facade with **zero legacy v1/v2 clutter** and **no prompt duplication** (operational rules stay in `.agents/skills/entry/{SKILL.md,constitution.md}` and `.agents/skills/qa/SKILL.md`).

Required 7-section structure (explicitly preserving `## Prerequisites` and `## Budget` headings to satisfy all cross-repo anchor references):

1. **Overview & 3-Layer Separation** — domain-agnostic engine (`.agents/skills/` + `harness/`) / project config (`docs/project-conventions.md`) / task inputs (`docs/stories/` + optional `docs/prototype/`); clear boundary between `/entry` (non-destructive brownfield build), `/qa` (standalone QA), and `/archive` (explicit destructive reset).
2. **Architecture & Workflow** — one clean Mermaid diagram (`interview → requirements → stories → /entry [spec → plan → build → review → deliver] → /qa [test-designer → playwright-generator]`) plus a compact summary table of roles (`tier: fast | standard | strong`) and deterministic Python gates (`preflight.py`, `gates.py`, `verify.py`, `budget.py`, `qa_run.py`).
3. **`## Prerequisites`** — Python `3.12` via `uv`, Node `20+`, `npm`, Playwright Chromium, and verification via `python3 harness/preflight.py`.
4. **Commands & Quick Reference** — flagless `/entry <targets...>`, `/entry <phase>`, `/qa <targets...>`, `/archive`, plus direct Python script invocations and `npm run test:qa:local`.
5. **Artifacts & Guardrails** — `output/` lifecycle (2 cumulative artifacts `output/traceability.md` + `output/DECISIONS.md` vs per-run working files, isolated `output/qa/report.md`), strict 2-state readiness gate, `Existing tests` authorization rule, and strict dev/QA suite separation.
6. **`## Budget`** — how `harness/budget.py` computes wall time, dispatches by role/tier, gate retries, and how headless `total_cost_usd` is recorded in `output/REPORT.md`.
7. **Verified Metrics** — strictly live, verifiable numbers only:
   - Current `app/` regression baseline on disk (`349` pytest + `161` Vitest + `186` QA Playwright tests).
   - Real metrics from the isolated proof-of-life control run (`wall time`, dispatches per role, review rounds, newly added dev + QA tests, link to the control-run branch/commit).
   - No legacy v1/v2 `R1`/`SG` historical run metrics carried forward.

**Broken-reference cleanup across the repo (all 5 closed):**
- `app/README.md:156` — update stale toolchain versions (`Python 3.11+, Node 18+` → `Python 3.12, Node 20+`) alongside the now-live link to `HARNESS.md` (`## Prerequisites`).
- `.agents/skills/entry/references/documentation.md` (migrated from `.claude/skills/documentation/SKILL.md:14,44`) — links to `HARNESS.md` (`## Prerequisites`) now resolve.
- `harness/budget.py:12` — docstring reference to `HARNESS.md, Budget` now resolves.
- `entry.prompt.md:40` — deleted per Ticket 03; immutability rule carried in `.agents/skills/entry/constitution.md` referencing `HARNESS.md`.

### 2. Root `README.md` & `AGENTS.md` alignment

- **`README.md` (minimal update, ~50–60 lines):** refresh `Where we are`, add a compact full-pipeline overview for judges (`stakeholder-interview → requirements → stories → /entry → /qa → app`) with direct links to `HARNESS.md`, `app/README.md`, `docs/requirements.md`, `docs/stories/`, and `docs/test-cases/`, while preserving all existing Gate 1, `docs/knowledge/`, and `docs/prototype/` links.
- **`AGENTS.md` (targeted pointers only):** add ~4 concise rows to `Where things are` and `Read this first, by task` pointing to `HARNESS.md`, `docs/project-conventions.md`, `docs/stories/`, and `app/`, without duplicating operational harness rules.

### 3. Isolated proof-of-life control run (`US-10.6`)

- **Target story:** **`US-10.6`** (*Who sees the report, and no ranking*, Epic E10, `READY`, 0 inline TBCs).
  - Genuine unimplemented brownfield delta in current `app/` (currently `GET /api/report` and `/report` tab restrict access to `santa` only, whereas `US-10.6` requires `santa` + `halls_administrator` see all halls, `hall_responsible` sees own hall only, technician/seasonal redirected, fixed hall order, no ranking; QA already flagged this gap in `app/tests/specs/api/e11-login-roles.spec.ts:33`).
  - Full-stack (`roles.py`, `api/report.py`, `domain/report.py`, `roles.ts`, `Report.tsx`) with no DB migration, and naturally exercises the **`Existing tests` authorization rule** (existing tests assert `403` for `hall_responsible` on `/api/report`).
- **Execution scope:** run **both** rebuilt skills sequentially in an isolated git worktree/branch (`control-run/us-10-6`):
  1. `/entry US-10.6` end-to-end (`spec → plan → build → review → deliver`).
  2. Standalone `/qa US-10.6` with isolated local execution via `npm run test:qa:local` (`harness/qa_run.py`).
- **Exact Pass Criteria:**
  1. **`/entry` green:** `harness/preflight.py`, `harness/gates.py {spec,plan,review,deliver}`, and `harness/verify.py --ids US-10.6` all exit `0`; `0` regressions across all `510` legacy dev tests (`349` pytest + `161` Vitest, with authorized changes explicitly listed under `**Existing tests:**` in `output/plan.md` and verified in `review`); ≥1 passing new backend + frontend dev test tagged `US-10.6`; `output/REPORT.md` contains a populated `## Budget` section generated by `harness/budget.py`; `output/traceability.md` contains one valid 7-column row for `US-10.6`. *(Note for implementation: `app/backend/pyproject.toml` does not declare `ruff`, so `verify.py` must skip `ruff` cleanly with a note in `test-report.md` when unconfigured, matching brownfield handling for `eslint` and dev Playwright from Ticket 02.)*
  2. **`/qa` green:** updates `docs/test-cases/E10-test-cases.md` and `app/tests/` with `Architecture: PASS`; executes cleanly against the isolated temp-DB local server via `npm run test:qa:local` (`harness/qa_run.py`) without touching `app/backend/station_cards.db`; writes `output/qa/report.md`; opportunistically populates `[TC-nnn]` into `output/traceability.md`'s `QA Tests` column; leaves `output/log.md` and all product code (`app/backend/`, `app/frontend/`) untouched.
- **Branch aftermath (Variant A — isolated proof-of-life):** keep the control-run commits on dedicated branch `control-run/us-10-6` without auto-merging into `be-harness-cleanup`, keeping `app/` on `be-harness-cleanup` 100% untouched pending team review. Commit only the rebuilt harness, updated `README.md`/`AGENTS.md`, clean `output/`, and `HARNESS.md` (with verified control-run metrics + branch/commit reference) on `be-harness-cleanup`. Merging `control-run/us-10-6` remains an optional, separate team decision.

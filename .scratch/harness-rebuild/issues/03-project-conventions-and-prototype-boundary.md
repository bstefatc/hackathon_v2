# Project conventions split and optional prototype contract

Type: grilling
Status: resolved

## Question

Define the exact 3-layer boundary between the generic harness engine, `docs/project-conventions.md`, and `docs/prototype/`:

1. Which rules from `entry.prompt.md` belong in the domain-agnostic engine (`.agents/skills/entry/constitution.md`) vs `docs/project-conventions.md` (stack, run contract, NPE privacy/auth/UTC/serialized_write invariants, out-of-scope rules)?
2. Which feature-specific business rules currently duplicated in `entry.prompt.md` and `.claude/agents/reviewer.md` should be deleted because they already live in `docs/stories/`?
3. How does optional `docs/prototype/` work in three modes: fresh bootstrap (empty `app/` after `/archive`: tokens + seed + schema reference), incremental story run (only touched screens in `ux.md` and `reviewer`), and a project with no prototype at all (graceful skip in `design_tokens.py` / `verify.py`)?
4. What happens to the root `entry.prompt.md` file (delete, or keep as a short pointer to `.agents/skills/entry/constitution.md` + `docs/project-conventions.md`)?

## Answer

### 1. Three-layer boundary: Engine vs Project Conventions vs Task Inputs

- **Layer 1 — Generic engine (`.agents/skills/entry/constitution.md`):** strictly domain-agnostic harness rules only — 3-layer input model, phase/gate lifecycle, vocabulary, precedence, severity (`High`/`Medium`/`Low`), `app/MAP.md` handoff contract, test-ID tagging via `ID_RE`, and subagent batching / status-line protocol.
- **Layer 2 — Project conventions (`docs/project-conventions.md`):**
  - **Optional for the generic engine:** read whenever present; if absent in another repository, agents infer stack and run commands from `app/` and `app/MAP.md`.
  - **For this NPE repository:** create one concise file (≤ ~150 lines, without duplicating full dependency lists from `pyproject.toml`/`package.json`) holding all five project-specific blocks:
    1. **Stack & version pinning** (Python 3.12 / FastAPI / SQLModel / SQLite / `uv` / ruff / pytest; Vite / React / TS / Tailwind / shadcn / Vitest / ESLint / Playwright; exact pinning rule).
    2. **Run contract** (`app/backend/` `server.seed` & `server.main:app`, `APP_DB_PATH`, `app/frontend/` scripts/proxy/Playwright env vars, smoke endpoints `/api/health`, `/api/roles`, `/api/session`).
    3. **Cross-cutting engineering & NPE invariants** (role-picker Bearer session with no passwords, NPE privacy/no-person-tracking guardrail, `{"detail", "code"}` API error envelope with 401/403/404/409/422, UTC + injectable clock, `serialized_write()` single-worker SQLite atomicity, simulated translation, browser `@media print`, deterministic offline seed / fresh-clone rule).
    4. **Project out-of-scope rules** (no ElfHR/core system links, no external services/hosted fonts, no returner metrics, no real sign-in, no night view).
    5. **Project-specific input caveats & documentation rules** (`docs/prototype/app/index.html` overrides pre-15-Dec Ukrainian `screens/*.png`; ignore removed `screens/11..14`, `presentation/`, and `use-cases/`; `app/README.md` must include `## Demo roles`).
- **Layer 3 — Task inputs:** `docs/stories/` (active targets), `docs/requirements.md` (baseline requirements), and optional `docs/prototype/`. Drop `docs/prototype/gate-1-pack.md` from the harness input list (defines no requirements; unnecessary context load).

### 2. Deletion of duplicated feature-specific business rules

- Delete all feature-specific business rules from `constitution.md`, `docs/project-conventions.md`, and role prompts (`spec`, `planner`, `reviewer`) — including card status transitions, printing blocked on `needs_update`, equal step counts across languages, STOP-card tick, "never prints a STOP card" (which contradicted `FR-CHG-07`/`US-3.3`), request auto-closing, guide question states, near-miss time/shift regex & station-role-only notes, and bell recomputation.
- Feature behavior lives exclusively in `docs/requirements.md` and `docs/stories/`. `reviewer` audits generically against the target stories, `output/spec/`, and the cross-cutting invariants in `docs/project-conventions.md`.

### 3. Precedence hierarchy

- Product & implementation precedence:
  `docs/requirements.md` > target stories in `docs/stories/` > `docs/project-conventions.md` > `output/DECISIONS.md` (later `D-n` wins) > `output/spec/` (`requirements.md` / `domain.md` / `ux.md`) > `docs/prototype/` (when present).
- `.agents/skills/entry/constitution.md` governs harness process and gates and is never overridden by task inputs.

### 4. Optional `docs/prototype/` contract (3 modes + brownfield guards)

Recognized optional prototype assets: `app/index.html`, `domain-schema.sql`, `README.md`, `app/README.md`, and `screens/*.png` (excluding `gate-1-pack.md`, `presentation/`, `use-cases/`).

- **Mode A — No prototype (`docs/prototype/` or `app/index.html` absent):** `harness/design_tokens.py extract` exits `0` with `skipped` (instead of exit `2` red); `design_tokens.py check` returns `skipped`; `gates.py spec` skips token verification; `spec` and `reviewer` rely solely on stories, `docs/project-conventions.md`, and existing `app/`.
- **Mode B — Fresh bootstrap (empty `app/` after `/archive`, prototype present):** `design_tokens.py extract` writes `output/spec/tokens.{json,css}`; bootstrap slice copies `tokens.css` verbatim to `app/frontend/src/styles/tokens.css` and uses `docs/prototype/` for `ux.md`, schema reference (`domain-schema.sql`), and seed data (`app/index.html`); `verify.py` enforces `design_tokens.py check`.
- **Mode C — Incremental brownfield (`app/` exists, prototype present):**
  - `spec` (`ux.md`) and `reviewer` consult `docs/prototype/` **only for screens/flows touched by the target stories** (skipping UI/prototype checks entirely on backend/NFR-only runs).
  - **Brownfield design-token guard:** `design_tokens.py extract` runs **only** when `app/` is empty OR `app/frontend/src/styles/tokens.css` / `output/spec/tokens.json` already exists; otherwise it exits `0` with `skipped` (protecting brownfield apps like this repo's `app/frontend/src/index.css` Tailwind HSL theme from failing `verify.py` on 24 missing prototype vars).
  - **Brownfield visual-check guard (`reviewer`):** a missing screenshot for a touched screen is a `Medium` finding **only** when dev `e2e Playwright` (`app/frontend/playwright.config.*`) is configured and ran. When `e2e Playwright` is `skipped` or the run declares `No UI changes`, `reviewer` reviews touched UI code against `output/spec/ux.md` and `docs/prototype/app/index.html` (if present) without raising a missing-screenshot finding.

### 5. Root `entry.prompt.md` & script-level decoupling

- **Delete root `entry.prompt.md`** once `.agents/skills/entry/constitution.md` and `docs/project-conventions.md` replace it and all active skill/role files point to them (single source of truth; old copy stays in git history).
- **`harness/verify.py` (`smoke_steps`):** keep `GET /api/health` mandatory; make `GET /api/roles` + `POST /api/session {"role_id": ...}` conditional (verified when `/api/roles` returns `200`, skipped on `404` for non-role-picker apps).
- **`harness/gates.py` (`README_SECTIONS`):** remove `"demo roles"` from the generic required tuple (refining Ticket 02's 7 sections to 6 generic sections: `quick start`, `tests`, `configuration`, `architecture`, `api`, `troubleshooting`), and keep `## Demo roles` as a project requirement in `docs/project-conventions.md` enforced by `docs`/`reviewer`.

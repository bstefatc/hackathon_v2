# Project conventions

> **Status:** written by an AI agent (Claude Code), 17 December 2026. **Not reviewed by the team.** No stakeholder has approved anything in it.

How the Station Cards app is built: layer 2 of the development harness, read by every `/entry`
role. It holds what is true of every feature. What a feature does is in
[`requirements.md`](requirements.md) and [`stories/`](stories/README.md), which win over this file.

## 1. Stack and version pinning

| Part | Stack |
| --- | --- |
| Backend, `app/backend/` | Python 3.12, FastAPI, SQLModel on SQLite, managed with `uv`; pytest with httpx `TestClient`; ruff |
| Frontend, `app/frontend/` | Vite, React, TypeScript, Tailwind with shadcn/ui components on Radix; Vitest with Testing Library; ESLint; Playwright (Chromium) |

- Versions live in `pyproject.toml` and `package.json` only. Pin every dependency exactly: `==` in
  the first, no `^` or `~` in the second. Keep `uv.lock` and `package-lock.json` in step.
- `app/backend/.python-version` pins the interpreter.
- **Not set up today:** ruff, the ESLint `lint` script and the dev Playwright config.
  `harness/verify.py` reports them as skipped. Leave it so unless a story or the user asks. A
  fresh app gets all three in its first slice.
- shadcn components are hand-written in `app/frontend/src/components/ui/`.

## 2. Run contract

`harness/verify.py`, `harness/qa_run.py` and the README rely on these names. Keep them.

**Backend**, from `app/backend/`:

- `uv run python -m server.seed` drops, creates and seeds the database.
- `uv run uvicorn server.main:app` serves the API on port 8000, as one worker.
- Both use the SQLite file in `APP_DB_PATH`, or `app/backend/station_cards.db` without it.

**Frontend**, from `app/frontend/`:

- Scripts: `dev` (port 5173), `build` (writes `dist/index.html`), `preview` (port 4173) and `test`.
- The dev and preview servers proxy `/api` to `E2E_API_URL`, or to port 8000 without it.
- Vitest collects `src/**/*.test.{ts,tsx}` only.

**Smoke endpoints:**

- `GET /api/health` answers 200 without a session.
- `GET /api/roles` returns a JSON list of objects, each with an `id`.
- `POST /api/session {"role_id": "<id>"}` answers 200 with a JSON `token`.

**Once the missing tools are set up:**

- `lint` is `eslint . --max-warnings 0`. `uv run ruff check .` passes without warnings.
- `app/frontend/playwright.config.ts` has `testDir: "e2e"`, the projects `desktop` (1280×800) and
  `mobile` (390×844), and a `webServer` that runs
  `vite preview --host 127.0.0.1 --port $E2E_WEB_PORT --strictPort`.
- These tests are screen checks only: one per key screen, titled `US-X.Y: screen <name>`. Each
  asserts the heading and a clean console, and saves
  `$E2E_SCREENS_DIR/<screen-slug>--<project>.png`. Wider browser tests belong to `/qa`.

## 3. Cross-cutting invariants

- **Session by role, no password.** The user picks a role; there are no accounts and no names.
  The API returns an opaque random token and stores it with the role only. The client sends
  `Authorization: Bearer <token>`. The server reads the role from the session row and decides
  what it may see and do; the interface only mirrors that. `DELETE /api/session` logs out.
- **Privacy guardrail.** NPE's Works Council agreement says nothing may track or rank an
  individual elf's productivity (company §6), and any use of data that could identify or assess one
  needs the Council and Elf People (brief §8). In code:
  - Record no author, user, confirmer, login time or reading history. Whoever answers for something is
    stored as a role.
  - Store a personal field only where a requirement names it, and return it only where one says so.
  - Report figures by hall and month only: never per elf, bench or shift, and never as a ranking
    (`NFR-04`, `FR-RPT-01`, `FR-RPT-09`).
  - Application logs hold nothing that points to an elf.
- **API errors.** Every error is `{"detail": "<message for people>", "code": "<UPPER_SNAKE>"}`:
  401 no or invalid session, 403 wrong role, 404 unknown ID, 409 valid input that the current
  state rejects, 422 invalid input. All routes are JSON under `/api`.
- **Time.** Store and compare in UTC; a month is a UTC calendar month; timestamps are ISO 8601 with
  `Z`. Read the time only through the injectable clock (`server/clock.py`), so tests can freeze it.
- **Writes.** Every state change runs inside `serialized_write()` (`server/db.py`): one
  process-wide lock around one `BEGIN IMMEDIATE` transaction. Everything that must change together
  changes in that one transaction. Derived counts are computed on read, never stored.
- **Rules live in the backend** domain layer, `server/domain/`. The frontend mirrors them for
  convenience and is never the only check.
- **Translation is simulated** from a fixed table in the repo. No translation service or model is
  called.
- **Printing** is a print-ready page with CSS `@media print`, sent by the browser. The app
  talks to no printer.
- **Offline, deterministic seed.** The same "now" gives the same data: fixed IDs and texts,
  timestamps relative to a passed-in time. All data is invented.
- **Fresh clone.** A clone sets up, seeds, runs and tests with the README's commands. After the
  packages are installed, nothing needs the network.

## 4. Out of scope

A story that seems to need one of these is a question for the team, not a feature to build:

- links to ElfHR, FORGE, LISTA, StockKeeper, Compass or any other core system;
- external services at run time, hosted fonts included (the app uses system fonts);
- counting or measuring returners;
- real sign-in, accounts or passwords;
- a night view;
- notifications outside the app.

## 5. Input caveats and documentation

**Requirements and stories**

- Build rows marked Confirmed, Team design and Inferred. An Unresolved row waits on its `DQ-nn`:
  where a ready story depends on one, take the story's reading and record it as a decision. The
  run answers no `DQ-nn` for NPE.
- IDs such as `HAL-51` or `EIR-14` are citations of interview findings. Keep them where they explain
  a rule. Do not look them up: `docs/knowledge/` is not a harness input.
- No stakeholder has approved anything. Write "Eira Lund said the Council would need", never "the
  Council approved", in specs, documents and interface copy (`AGENTS.md`, rule 5).

**Prototype**

- Harness inputs in `docs/prototype/`: `app/index.html`, `app/README.md`, `README.md`,
  `domain-schema.sql` and `screens/*.png`. Nothing else there is one: skip `gate-1-pack.md`,
  `presentation/` and `use-cases/`.
- `app/index.html` beats the captures. They predate 15 December 2026 and show a Ukrainian interface:
  take layout from them, never copy or status names. Skip `screens/11-*` to `14-*`, which show
  removed steps.
- `index.html` loads hosted fonts. The app does not (section 4).
- `domain-schema.sql` is a reference for a fresh schema, not a contract.

**App README**

- `app/README.md` has a `## Demo roles` section after Quick start: each role in the picker, where it
  lands, what it can see and do, and a short walk through the main flows on the seeded data,
  checked against the running app.

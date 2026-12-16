# Harness Constitution

The rules that bind the orchestrator (`/entry`, `.claude/commands/entry.md`) and every
subagent in `.claude/agents/`. Together the agents turn the business requirements and UI
prototype in the input folder (below) into a tested, documented web app. Each agent file
points here.

---

## Constitution

### Mission

Deliver an app that implements every REQ ID in `docs/requirements.md`, proven by tests,
generated entirely during this run. An optional **change run** (`/entry change`) then keeps
that app in line with the inputs as they change. It updates the spec, plan and app in place
for the requirements that changed since the spec was written. The run is unattended: resolve every ambiguity with a
**decision** and keep moving.

### Inputs (read-only)

The inputs are three paths in this repo, the same three `.claude/commands/entry.md` names.
The prototype folder is called **`$INPUT`** below: `docs/prototype/`. (`harness/verify.py`
names the inputs in one place, `INPUT_ROOT`, `INPUT_PATHS` and `PROTOTYPE`; the
`HARNESS_INPUT` environment variable overrides the root, `docs/`.)

| Input | Use |
| --- | --- |
| `docs/requirements.md` | **Source of truth**: station cards, positions and station guide. REQ IDs are its functional rows (`FR-<area>-nn`, section 4, each with acceptance criteria) and non-functional rows (`NFR-nn`, section 11). Its rules (`RULE-nn`, section 5), states (section 6), data (section 7), permissions (`PERM-nn`, section 8), validations (`VAL-nn`, section 9) and edge cases (`EC-nn`, section 10) bind the REQ IDs that cite them. Section 12 holds the open questions (`DQ-nn`), section 15 the delivery status per requirement. |
| `docs/prototype/stories/` | User stories, one file per epic (`E1` … `E11`), with Gherkin acceptance criteria. Use them for acceptance criteria and test scenarios; each story names the REQ IDs it covers. |
| `$INPUT/gate-1-pack.md` | The business statement: problem, recommendation, constraints and approvals, open questions. Context for every agent; it defines no requirements of its own. |
| `$INPUT/app/index.html` | **The UI prototype**: one HTML file holding the current screens, flow, copy, roles ("Working as") and demo data. The design source for `ux.md` and the seed. Read it in parts. |
| `$INPUT/README.md`, `$INPUT/app/README.md` | The flow (card statuses, bells, STOP card), the screens, routes, what was checked, open points. |
| `$INPUT/domain-schema.sql`, `$INPUT/domain-schema.png` | The prototype's data model (SQLite): a reference for `domain.md` and the SQLModel tables, not a contract. |
| `$INPUT/screens/*.png` | Screen captures, read as images. They predate 15 December 2026: they show the Ukrainian UI, and screens 11–14 are of removed steps. Where a capture and `index.html` differ, `index.html` wins. |

Nothing else is an input: not the rest of `docs/` (the knowledge base, findings and sessions
the requirements cite). Finding IDs such as `HAL-51` or `EIR-14` are citations: keep them in
the spec where they explain a rule, but don't look them up.
Everything under `.claude/` and `harness/`, plus `entry.prompt.md` and `HARNESS.md`, stays
untouched, and no input is ever written.

**Requirements vs prototype and stories.** The requirement text wins over the stories, the
prototype, the gate pack and the captures; a story wins over the prototype. A row whose Status
is *Unresolved* waits on a `DQ-nn`: build what the prototype does, if anything, and record a
D-n that marks the ID partial; where the open question is a decision for NPE rather than a
feature, the ID is **skipped** with a D-n. *Confirmed*, *Team design* and *Inferred* rows are
all built.

### Stack (fixed)

- **Backend:** Python 3.12 (pinned: `app/backend/.python-version` holds `3.12`, and
  `requires-python = "==3.12.*"`), FastAPI, SQLModel on SQLite, pytest + httpx `TestClient`,
  ruff, managed with `uv`. Tables via `SQLModel.metadata.create_all` plus a seed script.
- **Frontend:** Vite + React + TypeScript, Tailwind + shadcn/ui, Vitest, ESLint (flat config,
  `typescript-eslint`), Playwright (Chromium only).
- **Tests:** backend pytest and frontend Vitest carry the rules. Playwright runs only **screen
  checks**: one test per key screen (the plan's screen-check table) that opens it as a role at
  1280 and 390 px, asserts its heading and that the console has no errors, and saves a
  screenshot. No other end-to-end tests.
- **Lint:** `uv run ruff check .` and `npm run lint` pass with no errors or warnings. Fix the
  code; never silence a rule to pass, except with a D-n that names the rule and the reason.
- Pin every dependency version: `==` in `pyproject.toml`, exact versions in `package.json`
  (no `^` or `~`), lock files committed. `harness/verify.py` checks it.
- **Design tokens:** `harness/design_tokens.py extract` writes the prototype's CSS custom
  properties to `output/spec/tokens.css` before the spec phase. The skeleton slice copies that
  file verbatim to `app/frontend/src/styles/tokens.css` and imports it first; shadcn and Tailwind
  names map onto it with `var(--name)`. Nobody re-types a colour or font from the prototype.
- **No template:** the whole app, configs and plumbing included, is written during the run.
  The skeleton slice sets up both projects (`uv` for the backend, `npm` for the frontend, with
  lock files), the shadcn primitives the screens need, the plumbing every later slice reuses
  (an injectable clock, the `{detail, code}` error handlers, the serialized write below, a
  typed API client with the Bearer token), the lint and Playwright setup of the run contract,
  the design tokens, and `app/MAP.md`.

### Conventions (fixed)

Settled for every run so that runs agree. `spec` restates them; no agent re-decides them.

- **Identity: pick a role, no login.** There are no accounts and no names. `GET /api/roles`
  lists the pickable roles (`id`, `label`, what the role can do), taken from the prototype's
  "Working as" switch and the roles the requirements name. `POST /api/session {"role_id"}`
  returns an opaque random token stored in a `Session` table with that role; the client sends
  `Authorization: Bearer <token>`; `DELETE /api/session` deletes it. The backend reads the
  role from the session row and enforces what that role may see and do; the UI only mirrors it.
  The role picker is the first screen, and switching role starts a new session.
- **Privacy (company rules and Eira's conditions):** whoever answers for a station is a role,
  never a person. Nothing records who did what: no author, user or worker name on any row.
  Near-miss notes keep only the card, the month and the text; a note naming a time of day or a
  shift is refused (422). Guide questions record no asker, time or shift. Every count leaves
  the system by hall and month only.
- **API:** JSON under `/api`, `GET /api/health` for liveness. Every error is
  `{"detail": "<message for people>", "code": "<UPPER_SNAKE>"}` with 401 (no or invalid
  session), 403 (wrong role), 404 (unknown id), 422 (invalid input), 409 (valid input the
  current state rejects, such as confirming a card that is not waiting for new paper).
- **Time:** stored and compared in UTC; a "month" is a UTC calendar month; API timestamps are
  ISO 8601 with `Z`. Code reads the time through one injectable clock so tests can freeze it.
- **Writes:** every state change (a change request, a card revision or status change, closing
  a request, a guide question's state) runs in one `serialized_write()` context
  manager (built in the skeleton slice): one process-wide lock around a `BEGIN IMMEDIATE` transaction, so the API runs as one worker. A
  request closes in the same transaction that makes its last card current. Bells and counts are
  computed at read time, never stored.
- **Languages:** cards and guide sheets exist in English plus every language the station's
  workers read. Translation is simulated as in the prototype: a missing translation shows the
  English text marked as a machine translation. No translation service is called.
- **Printing:** "print" renders a print-ready page (CSS `@media print`) in the browser. Nothing
  talks to a printer, and the app never prints a STOP card.
- **Seed:** deterministic (fixed ids and names, timestamps relative to a passed-in "now"),
  taken from the prototype's demo data in `index.html`: its halls, stations, boards, cards with
  their texts and languages, roles, open and closed change requests, near-miss notes, guide
  questions and hall-month counts, so every screen has data and every status appears at least
  once. Every hall, station and card is invented, as in the prototype.
- **Fresh clone:** a fresh clone sets up, seeds, runs and tests with the README's commands and
  no external services.
- **Run contract (the skeleton slice builds it; `harness/verify.py`'s smoke and screen checks rely on
  it):** the backend package is `server` in `app/backend/`; `uv run python -m server.seed`
  seeds the database and `uv run uvicorn server.main:app` serves the API; both use the SQLite
  file named by the `APP_DB_PATH` environment variable when it is set. `GET /api/roles`
  returns a JSON list of objects with an `id`; `POST /api/session {"role_id": <that id>}`
  answers 200 with a JSON `token`. `npm run build` writes `app/frontend/dist/index.html`.
  `app/frontend/package.json` has the scripts `lint` (`eslint . --max-warnings 0`), `build`
  and `preview`. Vitest collects only `src/**/*.test.{ts,tsx}`. `playwright.config.ts` has
  `testDir: "e2e"`, the projects `desktop` (1280×800) and `mobile` (390×844), and a `webServer`
  that runs `vite preview --host 127.0.0.1 --port $E2E_WEB_PORT --strictPort` with `baseURL`
  on that port; `vite.config.ts` proxies the preview's `/api` to `$E2E_API_URL`. Each screen
  check is named `<REQ ID>: screen <Screen name>` and saves
  `$E2E_SCREENS_DIR/<screen-slug>--<project>.png`. `verify.py` starts the seeded API and sets
  those variables; a builder who runs Playwright by hand sets them too.
- **Scope:** station cards, positions and the station guide, as `docs/requirements.md` defines
  them. Out of scope: everything it lists as out of scope, the returners priority,
  real sign-in, a night view, notifications outside the app, and any link to ElfHR or other
  core systems.

### Output layout

```text
app/
├── backend/           # FastAPI app, tests in backend/tests/
├── frontend/          # Vite app
└── README.md          # setup, run, test, demo roles, architecture
output/
├── spec/requirements.md  spec/domain.md  spec/ux.md
├── plan.md            # slices, API, schema, test plan
├── test-report.md     # latest harness/verify.py run, overwritten each time
├── spec/tokens.json  spec/tokens.css  # the prototype's design tokens (harness/design_tokens.py)
├── screens/           # screenshots from the Playwright screen checks, refreshed by each verify run
├── review-<k>.md      # one review per run: 1 for the full run, the next k per change run
├── review-<k>-recheck-<a>.md  # the reviewer's re-check after review fix attempt <a>
├── inputs-baseline.json  # the inputs the spec reflects (harness/req_diff.py snapshot)
├── changes/change-<n>.md # a change run's input diff, ending with the spec's Impact section
├── traceability.md    # REQ ID → files → tests → status
├── DECISIONS.md       # append-only
├── REPORT.md          # living run report
├── log.md             # append-only, one line per dispatch and gate
└── logs/env.md        # toolchain facts from harness/preflight.py: read it, don't probe
```

### Vocabulary

- **REQ ID:** a requirement ID from a table row of `docs/requirements.md` (`FR-<area>-nn`, `NFR-nn`);
  `python3 harness/req_diff.py ids` lists the current set. The key that threads spec → plan
  → code → tests → report.
- **phase:** one of `init`, `spec`, `plan`, `build`, `review`, `deliver`.
- **change run:** `/entry change`, run on an app that a full run delivered. Its phases are
  logged as `change <n> <phase>`. The input diff in `output/changes/change-<n>.md` (the
  **change file**) drives it, and it builds change slices `C<n>.k` appended to `plan.md`.
  Finished slices are never rebuilt. The whole suite, old tests included, stays the gate.
- **slice:** a vertical chunk of the app (API + UI + tests) covering a named set of REQ IDs.
- **gate:** the pass condition that ends a phase, checked by a script: `harness/gates.py`
  (spec, plan, review, deliver) or `harness/verify.py` (build and every fix). The orchestrator
  runs the script and acts on its exit code; it does not judge a gate by reading.
- **green / red:** the full test suite passes / fails.
- **decision:** an ambiguity resolved by choosing the simplest reading consistent with the requirements, appended to `output/DECISIONS.md` as `D-<n> | REQ ID | question | choice | reason`.
- **blocked:** a slice or finding that stayed red after its retry limit; recorded with the last error and left behind.
- **skipped:** work not attempted; recorded with its decision.
- **precedence:** `docs/requirements.md` > the stories > Conventions > `DECISIONS.md` (a later D-n wins over
  an earlier one) > `requirements.md` / `domain.md` > `ux.md` > the prototype and captures. A
  decision that cuts or simplifies behaviour the requirements do not require is binding on every
  later agent.
- **severity:** **High** = a requirement or business rule violated or untested, a privacy
  rule broken (a name, author or shift stored or shown), an authorization hole, data corruption or a crash. **Medium** = spec'd behaviour wrong in
  an edge case, an error or validation mismatch with the spec, or a screen whose **layout**
  differs from `ux.md` and the reference capture (columns, regions or their order, a missing
  region or component, a broken 390 px layout). **Low** = copy, spacing or other visual detail
  that differs from `ux.md`, code quality.

### Working rules

- Tag every test with its REQ ID: `@pytest.mark.req("FR-ORG-04")` in pytest, a `FR-ORG-04:` prefix in Vitest test names.
- Tag every Playwright screen check the same way: `FR-ORG-04: screen Stations`.
- **Measure with `python3 harness/verify.py`** (optionally `--slice <name> --ids <ID,ID>`). It
  checks the pins, runs ruff and backend pytest, ESLint, frontend Vitest and the production
  build, checks the design tokens, runs a smoke check of the run contract (seeded server
  answers health, roles and session) and the Playwright screen checks against that server,
  saves their screenshots to `output/screens/`, counts passing tests per REQ ID, overwrites
  `output/test-report.md` and prints one `verify: GREEN|RED | …` line.
  Exit 0 = green and every `--ids` ID has a passing tagged test. Never hand-edit the report.
- Business rules (card statuses and their order, printing blocked while a card needs an update, the same number of steps in every language, a request closing when its last card is current, the STOP-card tick, privacy refusals, server-side role checks) live in the backend domain layer; the UI mirrors them.
- Start servers whenever you need them; stop every process you started before you return
  (`lsof -ti:<port>` then `kill <pid>`, or `pkill -f uvicorn` / `pkill -f vite`).
- Bash runs under an allowlist (`.claude/settings.json`): `uv`, `npm`, `npx` (so
  `npx playwright install chromium` and `npx playwright test`), `node`,
  `curl` to localhost, and the commands above. Keep commands simple (`cd app/backend && uv run pytest`
  is fine), never redirect output to a file (`>`), and write files with Write/Edit, not heredocs.
  If a tool is missing or a command is denied, record it as a decision instead of retrying.
- **Batch tool calls.** Every turn re-sends your whole context, so time grows with the number
  of turns, not the number of tool calls. Put every call that doesn't depend on another call's
  result into the same turn: read all the files you need at once, and write all of a step's
  files at once (e.g. a slice's tests in one turn, then its implementation in a few turns, not
  one file per turn). Run a call on its own only when its input depends on an earlier result,
  as with a verify run after edits, or an Edit after the Read it needs.
- **Codebase map.** `app/MAP.md` (written in the skeleton slice) is the handoff between agents:
  one line per file (`path` — purpose — key names: functions, classes, fixtures, components,
  routes), plus run commands and patterns; at most 150 lines. Every agent that works on
  `app/` reads it first and opens only the files its task touches, instead of exploring.
  Whoever adds, renames or removes a file, or changes a key name, updates the map in the
  same turn as the code. It describes the code; it never overrides the spec or decisions.
- **Skills:** a subagent works by any project skills preloaded from `.claude/skills/`
  (`skills:` in its agent file); the orchestrator loads `subagent-driven-development`.
  A skill shapes how the work is done; it never overrides this Constitution or the
  orchestrator steps.
- Subagents return to the orchestrator a short summary: what changed, gate status, and paths to anything written,
  ending with one status line: `DONE`, `DONE_WITH_CONCERNS: <concerns>` or `BLOCKED: <cause>`.

# Plan

Inputs: `output/spec/requirements.md`, `output/spec/domain.md`, `output/spec/ux.md`, `output/DECISIONS.md` (D-1 … D-23 from spec, D-24 … D-45 from this plan). Precedence as in the Constitution. Every REQ ID maps to a slice and named tests in the **Traceability** table at the end.

---

## 1. Architecture

### 1.1 Layout inside `app/`

```text
app/
├── README.md                      # setup, run, test, demo roles, architecture, "Stored fields and readers", "What is logged"
├── MAP.md                         # codebase map (≤150 lines), kept current by every slice
├── backend/
│   ├── pyproject.toml             # uv project "station-cards-server", requires-python ">=3.11", pinned deps (1.3)
│   ├── uv.lock
│   ├── .python-version            # 3.12
│   ├── server/
│   │   ├── __init__.py
│   │   ├── main.py                # create_app(): routers, error handlers, lifespan (create_all, log setup); app = create_app()
│   │   ├── config.py              # db_path() from APP_DB_PATH, default <backend>/station_cards.db
│   │   ├── db.py                  # make_engine(path), get_session dep, serialized_write(), sqlite pragmas, BEGIN IMMEDIATE recipe
│   │   ├── clock.py               # Clock protocol, SystemClock, FrozenClock, get_clock dep, month_of(dt), iso_z(dt)
│   │   ├── errors.py              # AppError(status, code, detail); handlers for AppError, RequestValidationError, StarletteHTTPException, Exception
│   │   ├── logging_setup.py       # configure_logging(): uvicorn.access disabled, no body/token/address (D-14)
│   │   ├── auth.py                # current_session / current_role deps, require_roles(*ids)
│   │   ├── models.py              # SQLModel tables (section 2)
│   │   ├── schemas.py             # Pydantic request/response models (section 3)
│   │   ├── domain/
│   │   │   ├── __init__.py
│   │   │   ├── roles.py           # ROLE_DEFS, STATION_ROLES, Policy(role): visibility and permission checks
│   │   │   ├── privacy.py         # names_time_or_shift(text), names_person(text) (D-20)
│   │   │   ├── translate.py       # LANGS, TR table, machine_translate(text, lang), reverse_translate(text, lang)
│   │   │   ├── cards.py           # card_view, card_texts, save_revision, confirm_replacement, print_payload, history
│   │   │   ├── requests.py        # file_request, close_finished_requests, request_progress, list_requests
│   │   │   ├── counts.py          # read-time bells and counts: hall_bells, station_tiles, waiting, nav_counts
│   │   │   ├── notes.py           # leave_note, list_notes, mark_handled
│   │   │   ├── guide.py           # list_guide (search), record_question, save_answer, count_shown, print_question, print_binder, confirm_sheet, remove_sheet, season_of, get_talk, save_talk
│   │   │   └── report.py          # build_report
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   ├── session.py         # /api/health, /api/roles, /api/session, /api/nav
│   │   │   ├── halls.py           # /api/halls, /api/halls/{id}
│   │   │   ├── stations.py        # /api/stations/{id}
│   │   │   ├── cards.py           # /api/stations/{sid}/cards/{code}..., /api/cards/waiting
│   │   │   ├── requests.py        # /api/requests
│   │   │   ├── notes.py           # /api/stations/{sid}/notes, /api/notes/{id}/handled, POST note on a card
│   │   │   ├── guide.py           # /api/stations/{sid}/guide..., /api/guide/...
│   │   │   └── report.py          # /api/report
│   │   ├── seed_data.py           # literal demo data (halls, boards, stations, card titles, guide questions, offsets)
│   │   └── seed.py                # seed(session, now); __main__: drop_all + create_all + seed with SystemClock now
│   └── tests/
│       ├── conftest.py            # FROZEN_NOW, seeded template db, engine/client fixtures, login(role_id) -> headers, as_role
│       └── test_*.py              # one file per slice area (section 5)
└── frontend/
    ├── package.json, package-lock.json
    ├── index.html                 # <title>, no external links (R1-35)
    ├── vite.config.ts             # react plugin, "@" alias, /api proxy to 127.0.0.1:8000 (dev + preview), vitest config (jsdom, setup)
    ├── tsconfig.json, tsconfig.app.json, tsconfig.node.json
    ├── tailwind.config.ts         # tokens of ux.md as CSS-variable colors, font stacks, radius
    ├── postcss.config.js
    ├── components.json            # shadcn config (style default, aliases) for reference
    └── src/
        ├── main.tsx, App.tsx      # BrowserRouter, SessionProvider, routes (1.5)
        ├── index.css              # :root tokens (HSL), base, @media print rules (#print-area only)
        ├── lib/
        │   ├── api.ts             # request<T>(), ApiError{status,code,detail}, token get/set (localStorage "station-cards-token"), typed endpoint functions
        │   ├── types.ts           # response types mirroring schemas.py
        │   ├── session.tsx        # SessionProvider, useSession(): role, pick(roleId), switchRole, clear on 401
        │   ├── roles.ts           # landingFor(role), tabsFor(role), canOpen(role, route)
        │   ├── text.ts            # plural("station", n), statusLabel, eventLabel, langName
        │   ├── translate.ts       # machineTranslate(text, lang, table) (mirror of backend, preview only, D-27)
        │   ├── print.ts           # printArea(html-free React node) -> window.print()
        │   └── utils.ts           # cn()
        ├── components/
        │   ├── ui/                # shadcn primitives, hand-written (D-26): button, card, badge, alert, input, textarea, label, checkbox, tabs, skeleton, tooltip, table, native-select
        │   ├── Shell.tsx          # header (brand, tabs with counts, Working as select), main region focus, footer
        │   ├── Crumbs.tsx, Bell.tsx, StatusBadge.tsx, LanguageTabs.tsx, ErrorAlert.tsx, StatusNote.tsx, PrintArea.tsx, RequireRole.tsx
        ├── pages/
        │   ├── RolePicker.tsx, Halls.tsx, Hall.tsx, StationCards.tsx (view + history), CardEdit.tsx,
        │   ├── Waiting.tsx, Requests.tsx, Notes.tsx, Report.tsx, Guide.tsx, Answer.tsx, Review.tsx, NotFound.tsx
        └── test/
            ├── setup.ts           # jest-dom, cleanup, localStorage reset, window.print stub
            ├── fetchStub.ts       # stubApi({ "GET /api/halls": body | (req)=>Response }) replaces global fetch, records calls
            └── render.tsx         # renderAt(path, { role }) with MemoryRouter + SessionProvider
```

### 1.2 Plumbing the skeleton builds (reused by every slice)

- **Clock** (`server/clock.py`): `class Clock(Protocol): def now(self) -> datetime` (aware UTC). `SystemClock`, `FrozenClock(dt)` with `advance(timedelta)`. FastAPI dependency `get_clock()` returns `app.state.clock`; tests set `app.state.clock = FrozenClock(FROZEN_NOW)`. Domain functions take `now: datetime` as a parameter; routers pass `clock.now()`. `iso_z(dt)` formats `YYYY-MM-DDTHH:MM:SSZ`. SQLite stores naive UTC; a `UTCDateTime` TypeDecorator re-attaches `tzinfo=UTC` on read.
- **Errors** (`server/errors.py`): `AppError(status:int, code:str, detail:str)`; helpers `not_found(code, what)`, `forbidden()`, `conflict(code, detail)`, `invalid(code, detail)`. Handlers: `AppError` → its body; `RequestValidationError` → 422 `VALIDATION_ERROR` with a short detail; Starlette 404 → `NOT_FOUND` "No such page.", 405 → `METHOD_NOT_ALLOWED` (D-35); unhandled `Exception` → 500 `INTERNAL_ERROR` "Something went wrong.", logged with type and traceback only (R1-29).
- **Serialized write** (`server/db.py`): module-level `threading.Lock`. `@contextmanager serialized_write(engine) -> Session`: acquire lock, open `Session(engine)`, connection with execution option `immediate=True`; the engine's `begin` event listener emits `BEGIN IMMEDIATE` when that option is set, else `BEGIN` (the pysqlite recipe: `connect` listener sets `dbapi_conn.isolation_level = None`, `PRAGMA foreign_keys=ON`, `PRAGMA busy_timeout=30000`). Commit on success, rollback on exception, release lock. Reads use `get_session` (plain `BEGIN`). Every state-changing domain function is called inside `serialized_write`; the domain function itself never commits.
- **Auth** (`server/auth.py`): `current_session` reads `Authorization: Bearer <t>`; missing/unknown → 401 `UNAUTHENTICATED` "Pick a role first.". `current_role` returns the `Role` row. `require_roles(*ids)` → 403 `FORBIDDEN_ROLE` "Your role cannot do this.". Finer checks (hall scope, station ownership) live in `domain/roles.py::Policy`.
- **Logging** (`server/logging_setup.py`): called in lifespan; sets `logging.getLogger("uvicorn.access").disabled = True`, `propagate=False`, no handlers; app logger logs startup ("server started, db <basename>") and unhandled errors only.
- **API client** (`src/lib/api.ts`): `request<T>(method, path, body?)` adds `Authorization: Bearer` from localStorage, parses JSON, throws `ApiError(status, code, detail)` on non-2xx (network failure → `ApiError(0, "NETWORK", "Could not reach the server.")`); on 401 calls the registered `onUnauthorized` (SessionProvider clears token, shows picker). One typed function per endpoint (`getHalls()`, `fileRequest(body)`, …).
- **Session** (`src/lib/session.tsx`): on load, if a token exists call `GET /api/session`; `pick(roleId)` → POST, store token, navigate to `role.landing`; `switchRole(roleId)` → DELETE then POST.
- **Run contract:** `uv run python -m server.seed` (drop_all, create_all, seed with SystemClock now truncated to the minute, D-42) and `uv run uvicorn server.main:app` (port 8000), both honour `APP_DB_PATH`. `npm run build` → `dist/index.html`. `npm run dev` serves :5173 with the `/api` proxy; `npm test` = `vitest run`.

### 1.3 Pinned dependencies (D-29)

Backend (`pyproject.toml`, exact `==`): `fastapi==0.115.6`, `uvicorn==0.34.0`, `sqlmodel==0.0.22`, `pydantic==2.10.4`. Dev group: `pytest==8.3.4`, `httpx==0.28.1`. pytest config in `pyproject.toml`: `testpaths=["tests"]`, `markers=["req(id): requirement id"]`.

Frontend (`package.json`, exact versions, no `^`): `react 18.3.1`, `react-dom 18.3.1`, `react-router-dom 6.28.1`, `@radix-ui/react-slot 1.1.1`, `@radix-ui/react-checkbox 1.1.3`, `@radix-ui/react-tabs 1.1.2`, `@radix-ui/react-label 2.1.1`, `@radix-ui/react-tooltip 1.1.6`, `class-variance-authority 0.7.1`, `clsx 2.1.1`, `tailwind-merge 2.6.0`, `lucide-react 0.469.0`, `tailwindcss-animate 1.0.7`. Dev: `vite 6.0.7`, `@vitejs/plugin-react 4.3.4`, `typescript 5.7.2`, `@types/react 18.3.18`, `@types/react-dom 18.3.5`, `@types/node 22.10.5`, `tailwindcss 3.4.17`, `postcss 8.4.49`, `autoprefixer 10.4.20`, `vitest 2.1.8`, `jsdom 25.0.1`, `@testing-library/react 16.1.0`, `@testing-library/user-event 14.5.2`, `@testing-library/jest-dom 6.6.3`. If a pinned version fails to install, the builder pins the nearest available version and records a D-n.

### 1.4 How the domain layer enforces the invariants

Routers parse input, resolve the session, call one domain function, and map its return to a schema. All rules below are in `server/domain/`; the UI only mirrors them (hides buttons, shows copy).

- **Role visibility** (`roles.py::Policy`): built from the session's `Role`. `require_halls_list()` (santa, halls_administrator, station roles), `require_hall(hall)` (hall_responsible only `role.hall_id`), `require_station(station)` → `require_hall(station.hall)`, `require_requests_read()` (santa, station roles), `require_request_filer()` (santa, setup_technician), `require_waiting()` (santa, halls_administrator, station roles), `require_report()` (santa), `require_guide_writer(station)` (hall_responsible and `station.hall_id == role.hall_id`), `require_station_owner(station)` (D-24 order: not a station role 403 → no responsible 409 `STATION_NOT_ASSIGNED` → not the station's role 403), `require_note_reader(station)` (station role equal to `station.responsible_role_id`, else 403, including no-role stations, D-6). Read check order: role-level 403, then 404, then hall-scope 403 (D-25).
- **Card status flow** (`cards.py`, `requests.py`): status is a `str` column with `CheckConstraint("status in ('current','needs_update','needs_replacement')")`; revision has `CheckConstraint("revision >= 1")`. Only three functions change status, each writing a `CardHistory` row in the same `serialized_write` transaction via one helper `_set_status(card, status, request_id, now)`:
  - `file_request(station, board, reason, stop_card_hung, now)`: reason trimmed ≥5 else 422 `REASON_TOO_SHORT`; board's cards at the station empty → 409 `NO_CARDS_FOR_BOARD`; `stop_card_hung is not True` → 422 `STOP_CARD_TICK_REQUIRED` (R1-05 order). Creates the request, one `ChangeRequestCard` per card, each card → `needs_update` with history (request id), whatever its status (D-19).
  - `save_revision(card, steps_by_lang, now)`: after `require_station_owner`; trims lines, drops empties; `en` empty → 422 `ENGLISH_STEPS_EMPTY`; key set ≠ station language set → 422 `LANGUAGE_MISMATCH`; any count ≠ English → 422 `STEP_COUNT_MISMATCH` (detail with n). Upserts `CardText` steps per language (titles unchanged, D-36), `revision += 1`, → `needs_replacement`, history request = latest open request containing the card or null.
  - `confirm_replacement(card, stop_card_removed, now)`: after `require_station_owner`; `needs_update` → 409 `CARD_NOT_UPDATED`; `current` → 409 `CARD_NOT_AWAITING_PAPER`; then tick false → 422 `STOP_CARD_REMOVAL_TICK_REQUIRED`. → `current` with history, then `close_finished_requests(card, now)` in the same transaction.
- **Blocked printing** (`cards.py::print_payload(card, lang, now)`): `lang` not a station language → 422 `LANGUAGE_MISMATCH` (D-40); `needs_update` → 409 `CARD_NEEDS_UPDATE`; else returns the payload. It is a read (`GET`), uses no `serialized_write`, writes nothing (R1-18). The frontend fetches it before calling `window.print()`, so a stale page still hits the 409.
- **Request closes with its last card** (`requests.py::close_finished_requests`): for every open request linked to the card, if all its linked cards are `current` set `closed_at = now`. Called only from `confirm_replacement`, inside the same transaction. A closed request is never reopened (R1-09).
- **Same steps in every language:** enforced in `save_revision`; seed data is generated with three steps per language.
- **Privacy refusals** (`privacy.py`): `TIME_OR_SHIFT = r"\d{1,2}[:.]\d{2}|\b(night|evening|morning|day|early|late)\s+shift|\bon\s+(the|my|this|that)\s+shift\b|\b(yesterday|tonight|this morning)\b"` (case-insensitive); `PERSON = r"\b(newcomer|new elf|veteran|elf)\s+[A-Z][a-z]+"` (case-sensitive). `notes.leave_note` uses time/shift only (R1-32); guide question, answer, translations and talk use both (SG-05, SG-06, SG-10). Schema has no author/shift/time-of-day column; `NearMissNote` stores `month` only.
- **Guide states** (`guide.py`): `CheckConstraint("(state = 'open') = (answer IS NULL)")`, state in the three values, topic in the three topics. Each transition function checks the current state and raises the 409 codes of requirements.md. Ask counts are upserted into `GuideAskCount(hall_id, month)`; removing a question never touches them.
- **Counts at read time** (`counts.py`, `report.py`): bells, tile counts, tab counts and report figures are SQL aggregates on every read; nothing is cached or stored, except `GuideAskCount`, which is the event count itself (SG-04/05).

### 1.5 Frontend routes

`/` RolePicker (no session) · `/halls` · `/halls/:hallId` · `/stations/:stationId/cards/:code?` · `/stations/:stationId/cards/:code/edit` · `/stations/:stationId/cards/:code/history` · `/waiting` · `/requests` · `/stations/:stationId/notes` · `/report` · `/stations/:stationId/guide` · `/stations/:stationId/guide/review` · `/stations/:stationId/guide/:questionId` · `*` NotFound. `RequireRole` wraps each route with `canOpen(role, route)` and redirects to `landingFor(role)`; an API 403 on a page also redirects to the landing route.

---

## 2. Data model (SQLModel, `server/models.py`)

All ids `int` primary keys unless noted. Datetimes are `UTCDateTime` (naive UTC in SQLite, aware on read). No table has a name/author/user/worker/shift/asker column except the entity names listed (Hall.name, Station.name, Board.name, Language.name, Role.label).

| Table | Fields | Constraints |
| --- | --- | --- |
| `role` | `id: str` PK, `label: str`, `can: str`, `is_station_role: bool`, `hall_id: int \| None` FK hall, `sort: int` | seeded, read-only |
| `session` (class `SessionRow`) | `token: str` PK, `role_id: str` FK role, `created_at: datetime` | nothing else (R1-18) |
| `hall` | `id`, `name: str` unique, `icon: str` | icon in (chip, saw, sew, book, gift, gear) |
| `station` | `id`, `hall_id` FK, `name: str`, `responsible_role_id: str \| None` FK role | unique (hall_id, name); FK guarantees one of the eight roles (R1-17); NULL = no responsible |
| `language` | `code: str` PK, `name: str`, `sort: int` | en, pl, uk, fr |
| `station_language` | `station_id` FK, `language` FK language.code | PK both |
| `board` | `id`, `code: str` unique, `name: str` | |
| `card` | `id`, `code: str` unique, `station_id` FK, `board_id` FK, `revision: int = 1`, `status: str = 'current'` | check status in three; check revision ≥ 1 |
| `card_text` | `card_id` FK, `language` FK, `title: str`, `steps: list[str]` (JSON column) | PK (card_id, language) |
| `change_request` | `id`, `station_id` FK, `board_id` FK, `reason: str`, `created_at`, `closed_at: datetime \| None` | code = `R-<id>` computed |
| `change_request_card` | `request_id` FK, `card_id` FK | PK both |
| `card_history` | `id`, `card_id` FK, `revision: int`, `status: str`, `change_request_id: int \| None` FK, `at: datetime` | check status in three |
| `near_miss_note` | `id`, `card_id` FK, `month: str` (`YYYY-MM`), `text: str`, `handled: bool = False` | check length(month)=7 |
| `guide_question` | `id`, `station_id` FK, `topic: str`, `question: str`, `answer: str \| None`, `state: str`, `checked_by_role_id: str \| None` FK role, `checked_at: date \| None` | check state in (open, closed, printed); check `(state='open') = (answer is null)`; check topic in three |
| `guide_question_text` | `question_id` FK (cascade delete), `language` FK (≠ en), `question: str \| None`, `answer: str \| None` | PK both; corrected translations only |
| `guide_ask_count` | `hall_id` FK, `month: str`, `new: int = 0`, `repeat: int = 0` | PK both |
| `guide_review_talk` | `station_id` FK, `season: str`, `changed: str`, `missing: str`, `wrong: str` | PK both |

---

## 3. API

Conventions: JSON under `/api`; every error `{"detail","code"}`; timestamps `YYYY-MM-DDTHH:MM:SSZ`; dates `YYYY-MM-DD`. "Auth" = needs Bearer (401 `UNAUTHENTICATED`). Station roles = SR. Role-level 403 is `FORBIDDEN_ROLE`. Malformed JSON or wrong field types → 422 `VALIDATION_ERROR` (after auth, before 404, D-34); domain ticks default to `false` and texts to `""` so a missing value gets the domain code.

Shared shapes:
- `RoleOut {id, label, can}`; `MeOut {id, label, can, is_station_role, hall_id, hall_name|null, landing}`.
- `RoleRef {id, label}` (label lower-cased by the UI).
- `CardSummary {id, code, title, status, revision}`.
- `CardText {language, language_name, title, steps: string[], machine: bool}`.
- `RequestOut {id, code, created_at, closed_at|null, state: "open"|"closed", hall {id,name}, station {id,name}, board {id,code,name}, reason, cards: [{code, status}], total, updated, replaced}`.
- `GuideText {question, question_kind, answer|null, answer_kind}` with kind ∈ `original` (en), `machine`, `corrected`, `empty`.
- `QuestionOut {id, station_id, topic, topic_texts {lang: str}, state, checked_by_role: RoleRef|null, checked_at|null, texts {lang: GuideText}}`.

| # | Method, path | Roles | Request | Response | Errors |
| --- | --- | --- | --- | --- | --- |
| 1 | `GET /api/health` | none | | `{status:"ok"}` | |
| 2 | `GET /api/roles` | none | | `RoleOut[]` in picker order | |
| 3 | `POST /api/session` | none | `{role_id}` | 200 `{token, role: MeOut}` | 404 `ROLE_NOT_FOUND`, 422 |
| 4 | `GET /api/session` | auth | | `MeOut` | 401 |
| 5 | `DELETE /api/session` | auth | | 204 | 401 |
| 6 | `GET /api/nav` | auth | | `{waiting_cards: int\|null, open_requests: int\|null}` (null when the role cannot see that tab, D-43) | 401 |
| 7 | `GET /api/halls` | santa, halls_administrator, SR | | `[{id, name, icon, station_count, open_requests, open_questions}]` | 401, 403 |
| 8 | `GET /api/halls/{id}` | santa, halls_administrator, SR, hall_responsible (own hall) | | `{id, name, icon, stations: [{id, name, responsible_role: RoleRef\|null, card_count, cards_not_current, printed_sheets, open_questions, open_notes: int\|null}]}`; `open_notes` only for the station's role, else null (D-6) | 401, 403, 404 `HALL_NOT_FOUND` |
| 9 | `GET /api/stations/{id}` | as #8 by hall | | `{id, name, hall {id,name}, responsible_role\|null, languages: [{code,name}], boards: [{id, code, name, cards: CardSummary[]}], is_owner: bool}` | 401, 403, 404 `STATION_NOT_FOUND` |
| 10 | `GET /api/stations/{sid}/cards/{code}` | as #8 | | `{id, code, status, revision, board {id,code,name}, station {id,name,hall{id,name},responsible_role\|null,languages}, texts: CardText[] (station languages, en first), open_request: {id, code, reason}\|null, can_edit: bool}` | 401, 403, 404 `STATION_NOT_FOUND`/`CARD_NOT_FOUND` (also when the card is at another station) |
| 11 | `GET /api/stations/{sid}/cards/{code}/history` | as #8 | | `[{at, revision, status, request_code\|null}]` newest first, ties by id desc | as #10 |
| 12 | `GET /api/stations/{sid}/cards/{code}/print?lang=` | as #8 | `lang` default `en` | `{code, title, steps, language, language_name, machine: bool, board_code, station_name, revision, printed_at}` | as #10; 422 `LANGUAGE_MISMATCH`; 409 `CARD_NEEDS_UPDATE` |
| 13 | `POST /api/stations/{sid}/cards/{code}/revision` | station's role | `{steps: {lang: string[]}}` | card (#10 shape) | 401; 403 (not SR); 404; 409 `STATION_NOT_ASSIGNED`; 403 (not the station's role); 422 `ENGLISH_STEPS_EMPTY`, `LANGUAGE_MISMATCH`, `STEP_COUNT_MISMATCH` (D-24) |
| 14 | `POST /api/stations/{sid}/cards/{code}/confirm` | station's role | `{stop_card_removed: bool}` | `{card: #10, closed_requests: ["R-1"]}` | 401; 403; 404; 409 `STATION_NOT_ASSIGNED`; 403; 409 `CARD_NOT_UPDATED`, `CARD_NOT_AWAITING_PAPER`; 422 `STOP_CARD_REMOVAL_TICK_REQUIRED` |
| 15 | `POST /api/stations/{sid}/cards/{code}/notes` | any role that sees the station | `{text}` | 201 `{id, month}` | 401, 403, 404, 422 `NOTE_TOO_SHORT`, `NOTE_NAMES_TIME_OR_SHIFT` |
| 16 | `GET /api/cards/waiting` | santa, halls_administrator, SR | | `{needs_update: Row[], needs_replacement: Row[]}`, Row `{code, title, station_id, station_name, hall_name, board_code, board_name, responsible_role\|null, revision}` ordered by hall, station, code | 401, 403 |
| 17 | `GET /api/requests` | santa, SR | | `RequestOut[]` newest first | 401, 403 |
| 18 | `POST /api/requests` | santa, setup_technician | `{station_id, board_id, reason, stop_card_hung}` | 201 `RequestOut` | 401, 403, 404 `STATION_NOT_FOUND`/`BOARD_NOT_FOUND`, 422 `REASON_TOO_SHORT`, 409 `NO_CARDS_FOR_BOARD`, 422 `STOP_CARD_TICK_REQUIRED` |
| 19 | `GET /api/stations/{sid}/notes` | station's role | | `{station {id,name,hall}, notes: [{id, month, card_code, card_title, text, handled}]}` open first, then month desc, then id desc | 401, 404, 403 (everyone else, and all roles at a no-role station) |
| 20 | `POST /api/notes/{id}/handled` | station's role of the note's card | | note row (`handled: true`); repeat is 200 | 401, 404 `NOTE_NOT_FOUND`, 403 |
| 21 | `GET /api/report` | santa | | `{months: ["YYYY-MM"...] ascending, halls: [{id, name, stations_with_role, stations_total, open_requests_no_role, printed_sheets, open_questions, months: {"YYYY-MM": {avg_days: float\|null, closed_requests, notes, guide_new, guide_repeat}}}]}` | 401, 403 |
| 22 | `GET /api/stations/{sid}/guide?q=` | as #8 | `q` optional | `{station {id,name,hall,languages,responsible_role}, can_write: bool, total: int, questions: QuestionOut[]}` filtered by `q` (D-21), ordered by id | 401, 403, 404 |
| 23 | `GET /api/guide/machine-translations` | auth | | `{entries: {"<en>": {"pl": ..., "uk": ...}}, hands: "<fixed line>"}` (D-27) | 401 |
| 24 | `POST /api/stations/{sid}/guide/questions` | hall_responsible of hall | `{topic, texts: {lang: str}}` | 201 `{question: QuestionOut, message}` | 401, 403, 404, 422 `QUESTION_EMPTY`, `INVALID_TOPIC`, `QUESTION_TOO_SHORT`, `TEXT_NAMES_PERSON_TIME_OR_SHIFT`, 409 `DUPLICATE_QUESTION` (in the order SG-05 lists, `INVALID_TOPIC` last) |
| 25 | `GET /api/guide/questions/{qid}` | as #8 by the question's hall | | `QuestionOut` + `corrected {lang: {question\|null, answer\|null}}` + `default_checked_by` | 401, 403, 404 `QUESTION_NOT_FOUND` |
| 26 | `PUT /api/guide/questions/{qid}/answer` | hall_responsible of hall | `{question_en, answer_en, translations: {lang: {question, answer}}, checked_by_role, read_back_confirmed}` | `{question: QuestionOut, message}` | 401, 403, 404, 422/409 in SG-06 order, 422 `INVALID_ROLE` last |
| 27 | `POST /api/guide/questions/{qid}/shown` | hall_responsible of hall | | `{topic, question, message}` | 401, 403, 404, 409 `QUESTION_NOT_PRINTED` |
| 28 | `POST /api/guide/questions/{qid}/print` | hall_responsible of hall | | `{sheets: [Sheet], contents: Contents, message}` | 401, 403, 404, 409 `QUESTION_NOT_CLOSED` |
| 29 | `POST /api/stations/{sid}/guide/print` | hall_responsible of hall | | `{sheets: [Sheet], contents: Contents, message}` | 401, 403, 404, 409 `GUIDE_EMPTY` |
| 30 | `POST /api/guide/questions/{qid}/confirm` | hall_responsible of hall | | `{question: QuestionOut, message}` | 401, 403, 404, 409 `QUESTION_OPEN` |
| 31 | `DELETE /api/guide/questions/{qid}` | hall_responsible of hall | | `{message}` | 401, 403, 404, 409 `QUESTION_OPEN` |
| 32 | `GET /api/stations/{sid}/guide/talk` | as #8 | | `{season, changed, missing, wrong}` (empty strings if none) | 401, 403, 404 |
| 33 | `PUT /api/stations/{sid}/guide/talk` | hall_responsible of hall | `{changed, missing, wrong}` | `{talk, message: "Talk saved."}` | 401, 403, 404, 422 `TALK_EMPTY`, `TEXT_NAMES_PERSON_TIME_OR_SHIFT` |

`Sheet {question_id, station_name, topic, heading, blocks: [{language, language_name, question, answer, kind: "original"|"machine"|"corrected"}], checked_by: label, checked_at, printed_at}`; `Contents {station_name, groups: [{topic, items: [{question, translations: {lang: str}}]}], printed_at}`. Messages and copy are exactly those in requirements.md.

Removed/absent routes (404 `NOT_FOUND`): anything with `workers`, review dates, night view, STOP-card print.

---

## 4. Seed data (`server/seed_data.py`, `server/seed.py`)

`seed(session, now)`: deterministic; ids fixed in creation order; every time = `now + (prototype_time − DEMO_NOW)` with `DEMO_NOW = 2026-12-14T09:00Z`; dates = `now.date() + (prototype_date − 2026-12-14)`; months = `month_of(now) − k`. Tests freeze `now = 2026-12-14T09:00Z`, so seeded values equal the prototype's. `python -m server.seed` uses the system clock truncated to the minute (D-42). Text sources in `$INPUT/app/index.html`: card titles (en/pl/uk) lines 262–279, `stepsFor` lines 335–341, K-014 rev-2 steps lines 316–318, notes 327–331, `TR` lines 599–649, guide questions 668–707.

**Roles** (`sort` = picker order): `santa` "Santa" / "Superadmin: sees everything"; `setup_technician` "Setup technician" / "Changes boards, files requests, answers for its stations"; `halls_administrator` "Halls administrator" / "Sees halls and cards"; `hall_responsible` "Hall responsible" / "Sees only the Electronics hall; keeps its station guides" (`hall_id=1`); `shift_lead` "Shift lead", `quality_technician` "Quality technician", `repair_technician` "Repair technician", `intake_technician` "Intake technician", each "Answers for its stations". Landing: hall_responsible `/halls/1`, setup_technician `/requests`, others `/halls`.

**Languages:** en English (1), pl Polski (2), uk Українська (3), fr Français (4). Every station: en, pl, uk; station 1 Board intake also fr (D-3).

**Halls:** 1 Electronics chip, 2 Woodcraft saw, 3 Textiles sew, 4 Books & Games book, 5 Assembly & Wrapping gift, 6 Repair & Refurbish gear.

**Boards:** 1 EL-01 Controller, 2 EL-02 Power, 3 EL-03 Glowbot panel, 4 EL-04 Radio module, 5 EL-05 Sensor board, 6 EL-06 Sound board, 7 WC-01 Wooden train, 8 WC-02 Doll's wardrobe, 9 TX-01 Plush bear, 10 TX-02 Scarf, 11 BG-01 Pop-up book, 12 BG-02 Board game, 13 AW-01 Gift set, 14 RR-01 Repaired toy.

**Stations and cards** (card id: code board title-en). Codes `K-100` upward in creation order except the three named.

| St | Hall | Name | Responsible | Cards |
| --- | --- | --- | --- | --- |
| 1 | 1 | Board intake | intake_technician | 1 K-100 EL-05 Check the packaging; 2 K-101 EL-05 Match the batch; 3 K-102 EL-06 Check for damage; 4 K-103 EL-06 Label the tray |
| 2 | 1 | Component fitting | setup_technician | 5 K-104 EL-03 Fit resistors; 6 K-105 Fit capacitors; 7 K-106 Fit the chip; 8 K-107 Diode polarity; 9 K-108 EL-05 Fit the connector; 10 K-109 Fix the heatsink; 11 K-110 Fit buttons; 12 K-111 Check after fitting |
| 3 | 1 | Soldering | setup_technician | 13 K-014 EL-01 Solder the connector; 14 K-015 EL-01 Inspect the joints; 15 K-021 EL-02 Fit the terminal; 16 K-112 EL-03 Solder the LEDs; 17 K-113 Solder the wires; 18 K-114 Clean the tip; 19 K-115 Check before switch-on |
| 4 | 1 | Flashing | setup_technician | 20 K-116 EL-01 Flash the controller; 21 K-117 EL-03 Connect the programmer; 22 K-118 Pick the firmware version; 23 K-119 Check the checksum; 24 K-120 Mark the flashed board |
| 5 | 1 | Module assembly | shift_lead | 25 K-121 EL-03 Assemble the case; 26 K-122 Connect the ribbon; 27 K-123 Fix with screws; 28 K-124 EL-06 Fit the battery; 29 K-125 Serial number label; 30 K-126 Check the module |
| 6 | 1 | Calibration | setup_technician | 31 K-127 EL-03 Panel brightness; 32 K-128 Check against the reference; 33 K-129 EL-05 Zero the sensor; 34 K-130 Record the calibration |
| 7 | 1 | Testing | quality_technician | 35 K-131 EL-05 Power test; 36 K-132 Button test; 37 K-133 Battery test; 38 K-134 EL-06 Light test; 39 K-135 Sound test; 40 K-136 Where rejects go |
| 8 | 1 | Board repair | repair_technician | 41 K-137 EL-04 Replace the radio module; 42 K-138 Re-solder the antenna; 43 K-139 Link test; 44 K-140 EL-03 Replace an LED; 45 K-141 Remove solder |
| 9 | 1 | Final check | shift_lead | 46 K-142 EL-06 Visual check; 47 K-143 Box it; 48 K-144 Sign off the batch |
| 10 | 2 | Cutting | shift_lead | 49 K-145 WC-01 Mark the blank |
| 11 | 2 | Lathe | none | 50 K-146 WC-02 Guard check; 51 K-147 Change the cutter |
| 12 | 2 | Sanding | setup_technician | 52 K-148 WC-01 Sandpaper grit |
| 13 | 3 | Fabric cutting | shift_lead | 53 K-149 TX-01 Lay the patterns |
| 14 | 3 | Sewing | setup_technician | 54 K-150 TX-01 Thread the machine; 55 K-151 TX-02 Edge seam |
| 15 | 3 | Stuffing | none | 56 K-152 TX-01 How much filling |
| 16 | 4 | Printing | setup_technician | 57 K-153 BG-01 Load the paper |
| 17 | 4 | Binding | shift_lead | 58 K-154 BG-01 Guillotine safety |
| 18 | 4 | Game packing | shift_lead | 59 K-155 BG-02 Check the game is complete |
| 19 | 5 | Set assembly | shift_lead | 60 K-156 AW-01 What goes in the set |
| 20 | 5 | Wrapping | shift_lead | 61 K-157 AW-01 Shrink wrapper |
| 21 | 5 | Ribbons and bows | none | 62 K-158 AW-01 Bow to the sample |
| 22 | 6 | Intake | repair_technician | 63 K-159 RR-01 Describe the fault |
| 23 | 6 | Repair | repair_technician | 64 K-160 RR-01 Take the toy apart |
| 24 | 6 | Check | quality_technician | 65 K-161 RR-01 Check after repair |

Card texts: en/pl/uk titles from the prototype `T(en,pl,uk)`; steps from `stepsFor` (three per language: `Check the <code> (<name>) marking`, `<title>: follow the sample`, `Compare the result with the sample. If it differs, call the station's responsible`, with the pl/uk forms). No `fr` text anywhere (machine translation). K-014 rev 2 uses the prototype's rev-D steps.

**History and requests** (prototype times → relative): every card `current` rev 1 at 2026-09-20 10:00. Requests (id, board, station, reason, created): 1 EL-01 Soldering "New controller revision: rev D, connector turned 90°." 2026-12-10 08:30 (cards 13, 14); 5 EL-01 Flashing "New controller revision: rev D, different programmer connector." 12-10 08:40 (card 20); 2 EL-02 Soldering "Different power terminal from the supplier, fixed from the top." 12-12 14:10 (card 15); 3 EL-04 Board repair "New radio module RM-2: different antenna and test point." 12-13 11:45 (cards 41–43). Each flagged card: `needs_update` row with its request at the request time. K-014: rev 2 `needs_replacement` R-1 12-11 09:15, `current` R-1 12-11 13:40. K-015: rev 2 `needs_replacement` R-1 12-12 10:05. Request 4 WC-01 Cutting "New saw blade, different guard." 2026-11-17 08:00 (card 49): `needs_update` 11-17 08:00, rev 2 `needs_replacement` 11-18 15:00, `current` 11-19 10:30, `closed_at` 11-19 10:30 (2.1 days). Requests 1, 2, 3, 5 open. Insert with explicit ids; next id 6. Insert history rows in the order above (ids ascending).

**Near-miss notes:** 1 card 18 K-114 "Clean the tip" month now−1 "The tip at the station is not the one on the card any more. It was cleaned with the wrong sponge."; 2 card 40 K-136 month now "The reject tray was moved. The card shows the old place, and a board nearly went in with the good ones."; 3 card 50 K-146 month now−1 "The guard closes differently from the card: you have to press until it clicks."; 4 card 49 K-145 month now−2 "The marking on the card is for the old blade. Noticed before cutting." handled.

**Guide questions** (ids 1–26 in this order, texts verbatim from the prototype; `checked_by_role` = station's responsible, `checked_at` relative date; HANDS = "A veteran shows this at the station. Call them."): Flashing (st 4): 1 printed 10-06, 2 printed 10-14, 3 printed 10-21, 4 printed 11-03 (HANDS), 5 closed 12-12, 6 open. Board intake (st 1): 7 printed 10-08, 8 printed 10-08, 9 closed 12-11. Component fitting (st 2): 10 printed 10-09, 11 printed 10-20, 12 closed 11-24. Soldering (st 3): 13 printed 10-07, 14 printed 10-07, 15 printed 10-13 (HANDS), 16 closed 12-09, 17 open. Module assembly (st 5): 18 printed 10-23, 19 open. Calibration (st 6): 20 printed 10-15, 21 closed 12-02 (HANDS). Testing (st 7): 22 printed 10-20 (HANDS), 23 open. Board repair (st 8): 24 printed 10-09 (HANDS), 25 printed 10-22. Final check (st 9): 26 printed 10-12. No `guide_question_text` rows (all translations come from `TR`). Totals: printed 17, closed 5, open 4 = 26. No talks.

**Ask counts:** hall 1: now−2 months new 14 repeat 5; now−1 new 7 repeat 16; now new 2 repeat 9.

**Seed checks** (asserted by `test_seed.py`): 6 halls with 9/3/3/3/3/3 stations; 14 boards; 65 cards; EL-03 at stations 2,3,4,5,6,8; statuses: needs_update 5 (K-021, K-116, K-137, K-138, K-139), needs_replacement 1 (K-015), current 59; requests open 4 / closed 1; Electronics hall bell 4; questions 26 with all three states.

---

## 5. Slices

Test files: backend `app/backend/tests/<file>::<test>` tagged `@pytest.mark.req(...)`; frontend `app/frontend/src/.../<file>.test.tsx` with names prefixed `<REQ>: `. A test may carry several REQ tags. Frontend tests stub `fetch` with `src/test/fetchStub.ts`; none starts a server.

### S0 Skeleton

**REQ IDs:** R1-17, R1-18, R1-19, R1-27, R1-29, R1-35 (structural), plus guard tests for the skipped R1-13, R1-20, R1-28, R1-30, R1-31, R1-36 (D-30).
**Build:** both projects with lock files and pinned versions (1.3); Tailwind config with the ux.md tokens; shadcn primitives (D-26); plumbing of 1.2 (clock, errors, serialized_write, auth, logging, API client, session); all tables (section 2); `seed.py` with the full seed (section 4); endpoints #1–#6; `Shell`, `Crumbs`, `RequireRole`, `RolePicker`, `NotFound`, route table with placeholder pages; `app/README.md` (setup, run, test, demo roles, architecture, "Stored fields and readers", "What is logged"); `app/MAP.md`.
**Screens:** Role picker, Shell (header, tabs, Working as select, footer), Not found.
**Tests (backend):**
- `test_plumbing.py::test_health_ok` (R1-27), `::test_error_body_shape_for_unknown_route` (R1-19: `GET /api/workers` → 404 `NOT_FOUND`), `::test_validation_error_code`, `::test_serialized_write_rolls_back_on_error`, `::test_serialized_write_serializes_threads`, `::test_frozen_clock_drives_now`.
- `test_session.py::test_roles_listed_in_picker_order` (R1-17), `::test_create_session_returns_token` , `::test_unknown_role_404`, `::test_missing_token_401`, `::test_invalid_token_401`, `::test_delete_session_invalidates_token`, `::test_session_row_holds_only_token_role_time` (R1-18), `::test_me_returns_landing` .
- `test_privacy_schema.py::test_no_forbidden_columns` (R1-18: no column named user, author, worker, shift, asker, bench, ip, user_agent, read_count, print_count; `name` only on hall/station/board/language), `::test_no_worker_table_or_route` (R1-19), `::test_station_responsible_is_role_fk_nullable` (R1-17), `::test_no_review_date_column` (R1-31), `::test_no_night_view_route` (R1-13: `GET /api/cards/changed-today` 404), `::test_no_rostered_hours_field` (R1-20).
- `test_infra.py::test_no_outbound_network_during_operations` (R1-27, R1-35: monkeypatch `socket.socket.connect` to fail, run seed + one call of each read endpoint), `::test_server_imports_no_http_client` (R1-27: no `requests`, `httpx`, `urllib.request`, `aiohttp` import under `server/`), `::test_no_core_system_config_keys` (R1-27: no env read for LISTA/FORGE/StockKeeper/Compass/ElfHR in `server/*.py` except `seed_data.py`), `::test_access_log_disabled` (R1-29), `::test_unhandled_error_logs_no_token_or_body` (R1-29, caplog on a test-only failing route), `::test_readme_lists_stored_fields_and_logging` (R1-29, R1-30), `::test_readme_documents_local_run_only` (R1-28), `::test_backend_dependencies_are_pinned_open_source_only` (R1-36: pyproject deps exactly the pinned list).
- `test_seed.py::test_seed_counts` (R1-01 structure), `::test_seed_is_deterministic` (two seeds with same now equal), `::test_seed_times_relative_to_now`, `::test_seed_statuses_all_present` (R1-03).
**Tests (frontend):**
- `src/pages/RolePicker.test.tsx`: "R1-17: lists roles with their can text and no name field", "R1-18: picking a role posts only role_id and stores the token", "R1-17: shows the roles error alert when loading fails".
- `src/components/Shell.test.tsx`: "R1-17: tabs follow the role (santa four, hall_responsible Electronics)", "R1-18: switching role deletes the session and creates a new one", "R1-17: a 401 clears the session and shows the picker".
- `src/lib/api.test.ts`: "R1-27: client calls only relative /api URLs with the Bearer token", "R1-27: error responses become ApiError with code and detail".
- `src/build.test.ts`: "R1-35: the production build references no external host" (runs `vite build` to a temp dir via the Vite API, greps every file for `https?://` hosts other than localhost, 127.0.0.1 and `www.w3.org`; timeout 120 s, D-31), "R1-35: index.html and src reference no CDN font or script".

### S1 Halls and stations

**REQ IDs:** R1-01, R1-14, R1-16 (tile), R1-17 (display), SG-13, SG-14.
**Endpoints:** #7, #8, #9.
**Screens:** Halls, Hall stations.
**Tests (backend)** `test_halls.py`:
- `test_halls_list_six_with_station_counts` (R1-01), `test_hall_bell_counts_open_requests` (R1-14: Electronics 4, Woodcraft 0), `test_hall_bell_counts_request_once` (R1-14), `test_closed_request_not_counted` (R1-14), `test_station_bells_cards_not_current` (R1-14: Soldering 2, Flashing 1, Board repair 3, others 0), `test_hall_open_questions_sum` (SG-14), `test_station_tile_guide_counts` (SG-14: Flashing 4 printed/1 open), `test_station_without_role_shows_null` (R1-16, R1-17), `test_responsible_is_role_ref` (R1-17), `test_station_names_unique_in_hall` (R1-01, IntegrityError), `test_board_has_cards_at_six_stations` (R1-01, R1-33), `test_unknown_hall_404` (R1-01), `test_hall_responsible_only_own_hall` (R1-01: hall 2 → 403, GET /api/halls → 403), `test_station_languages_english_first` (SG-13: station 1 en,pl,uk,fr), `test_open_notes_only_for_station_role` (R1-32 via tile, D-6), `test_no_mutation_routes_for_halls` (R1-01: POST/PUT/DELETE /api/halls → 405).
**Tests (frontend)** `src/pages/Halls.test.tsx`, `src/pages/Hall.test.tsx`:
- "R1-01: shows six hall tiles with station counts", "R1-14: hall tile shows a red bell with the open-request count and accessible name", "R1-14: no bell when the count is zero", "SG-14: hall tile shows a yellow bell for open questions", "R1-01: an empty hall shows No stations.", "R1-16: a station with no role shows No responsible assigned", "R1-17: responsible role shown in lower case", "SG-14: station guide link shows sheets and open questions (singular and plural)", "SG-14: no open-question suffix at zero", "R1-32: near-miss link shown only when open_notes is a number above zero".

### S2 Card view, history and print

**REQ IDs:** R1-02, R1-03, R1-04, R1-07, R1-08 (note), R1-23, R1-24, R1-25, R1-26.
**Endpoints:** #10, #11, #12.
**Screens:** Cards at a station (list, card view, language tabs, history panel, print area).
**Tests (backend)** `test_cards_read.py`:
- `test_card_fields` (R1-02), `test_card_at_other_station_404` (R1-02), `test_unknown_card_404` (R1-02), `test_status_check_constraint` (R1-03: direct insert of `bogus` raises), `test_history_newest_first_ties_by_id` (R1-04: K-014 four rows), `test_history_rows_carry_no_person` (R1-04), `test_print_blocked_for_needs_update` (R1-07: K-021 → 409 `CARD_NEEDS_UPDATE`), `test_print_current_and_needs_replacement` (R1-07, R1-11: K-014, K-015), `test_print_changes_nothing` (R1-18: table snapshot before/after two calls), `test_print_payload_code_line_fields` (R1-25), `test_print_language_must_be_station_language` (R1-24: fr at Soldering → 422), `test_machine_translation_when_missing` (R1-23: K-100 fr machine, en title), `test_machine_translation_when_equal_to_english` (R1-23, R1-24), `test_print_machine_flag_only_for_non_english` (R1-24), `test_needs_update_card_has_open_request` (R1-08: K-021 → R-2 with reason), `test_hall_responsible_cannot_read_other_hall_card` (R1-02).
**Tests (frontend)** `src/pages/StationCards.test.tsx`, `src/components/PrintArea.test.tsx`:
- "R1-02: shows code, board, revision and numbered steps", "R1-03: badge label per status", "R1-08: needs-update card shows the STOP note with board, request and reason", "R1-08: the note omits the request part when there is none", "R1-07: Print card disabled with the red sentence for needs_update", "R1-07: a 409 at print time shows the message", "R1-23: language tabs follow the station languages, English first", "R1-23: machine translation label under the tab", "R1-04: change history table lists When, Revision, Event, Request newest first", "R1-25: print area shows title, code line, steps and foot with print date", "R1-24: machine-translated print adds the not-checked line", "R1-26: Print card fetches the payload then calls window.print", "R1-11: needs_replacement card shows the print-and-replace note".

### S3 Change requests

**REQ IDs:** R1-05, R1-06, R1-08, R1-09 (list, progress).
**Endpoints:** #17, #18 (uses #7–#9 for the form selects).
**Screens:** Requests.
**Tests (backend)** `test_requests.py`:
- `test_setup_technician_files_request` (R1-05: 201, `R-6`, flagged cards listed), `test_santa_files_request` (R1-05), `test_other_roles_cannot_file` (R1-05: shift_lead, halls_administrator, hall_responsible 403), `test_reason_too_short` (R1-05: 5 spaces → 422 `REASON_TOO_SHORT`), `test_no_cards_for_board_409` (R1-05, R1-06), `test_stop_tick_required` (R1-05, R1-08), `test_validation_order` (R1-05: unknown board with short reason → 404 first; short reason without tick → `REASON_TOO_SHORT`), `test_request_flags_only_named_station` (R1-06: EL-03 at Calibration flags K-127/K-128 only; Soldering EL-03 cards stay current), `test_flag_writes_history_with_request` (R1-04, R1-06), `test_refiling_flagged_cards_allowed` (R1-06: Soldering EL-01 again → K-014, K-015 needs_update, one more history row each, D-19), `test_request_at_station_without_role_allowed` (R1-16), `test_requests_list_newest_first_with_progress` (R1-09: R-1 with K-014 current and K-015 needs_replacement shows updated 2 of 2, replaced 1 of 2), `test_requests_readers` (R1-05: halls_administrator, hall_responsible 403), `test_refused_request_changes_nothing` (R1-05).
**Tests (frontend)** `src/pages/Requests.test.tsx`:
- "R1-08: Board replaced is hidden until the STOP tick and hides again when unticked", "R1-05: dependent selects reset when the hall changes", "R1-05: board options show the card count", "R1-05: client errors Choose a hall / station / board", "R1-05: API error detail shown and form values kept", "R1-05: success lists the request on top and resets the form", "R1-05: form hidden for shift_lead", "R1-09: table shows Open/Closed badge and three progress pills".

### S4 Revision and confirmation

**REQ IDs:** R1-09 (closing), R1-10, R1-11, R1-12, R1-16 (enforced), R1-21, R1-22.
**Endpoints:** #13, #14.
**Screens:** Card edit mode, confirm form on the card view.
**Tests (backend)** `test_revision.py`, `test_confirm.py`:
- `test_save_revision_raises_revision_and_status` (R1-10, R1-11: K-021 → rev 2 needs_replacement, history row with R-2), `test_save_from_current_and_needs_replacement` (R1-10, R1-11), `test_two_saves_raise_twice` (R1-10), `test_print_after_save_succeeds` (R1-11), `test_non_station_role_403` (R1-10: santa), `test_other_station_role_403` (R1-10: shift_lead at Soldering), `test_station_without_role_409` (R1-16: setup_technician at Lathe → `STATION_NOT_ASSIGNED`), `test_english_empty_422` (R1-10), `test_language_mismatch_422` (R1-10, R1-23: missing uk; extra fr at Soldering), `test_step_count_mismatch_422` (R1-23), `test_lines_trimmed_empty_dropped` (R1-10), `test_refused_save_changes_nothing` (R1-11), `test_rule_breaking_text_saved_unchanged` (R1-21, R1-22: D-12), `test_seeded_steps_follow_hint` (R1-21, R1-22: first step "Check the … marking", last step calls the station's responsible);
- `test_confirm_needs_replacement_makes_current` (R1-12: K-015 → current, R-1 closes), `test_confirm_closes_request_in_same_transaction` (R1-09: closed_at == history `at`), `test_confirm_closes_two_requests` (R1-09, R1-12: refile Soldering EL-01, then revise+confirm both cards), `test_request_stays_open_until_last_card` (R1-09), `test_closed_request_stays_closed_when_reflagged` (R1-09), `test_confirm_needs_update_409` (R1-12: `CARD_NOT_UPDATED`), `test_confirm_current_409` (R1-12: `CARD_NOT_AWAITING_PAPER`), `test_confirm_state_before_tick` (R1-12: K-021 without tick → 409), `test_confirm_without_tick_422` (R1-12), `test_second_confirm_409` (R1-12), `test_confirm_role_rules` (R1-12, R1-16), `test_refused_confirm_writes_no_history` (R1-04, R1-12).
**Tests (frontend)** `src/pages/CardEdit.test.tsx`, `src/pages/StationCards.confirm.test.tsx`:
- "R1-10: edit form shows one textarea per station language prefilled and New revision n+1", "R1-21: edit form shows the content hint", "R1-10: save posts steps by language and returns to the card", "R1-10: API errors shown and typed text kept", "R1-16: no role: Edit hidden and the not-assigned note shown", "R1-10: Edit hidden for roles other than the station's", "R1-12: confirm form only for needs_replacement and the station's role", "R1-12: confirm without tick shows the API alert", "R1-09: confirm success refreshes the card as current".

### S5 Cards waiting and tab counts

**REQ IDs:** R1-15, R1-14 (tab counts).
**Endpoints:** #16, #6 (filled in).
**Screens:** Cards waiting; tab counts in Shell.
**Tests (backend)** `test_waiting.py`: `test_waiting_two_lists` (R1-15: 5 and 1 rows), `test_waiting_rows_fields` (R1-15: Where, board, revision), `test_waiting_not_assigned_station` (R1-15, R1-16: file at Lathe, row role null), `test_waiting_readers` (R1-15: hall_responsible 403; halls_administrator 200), `test_waiting_empty_lists` (R1-15), `test_nav_counts_by_role` (R1-14, R1-15: santa 6/4, halls_administrator 6/null, hall_responsible null/null).
**Tests (frontend)** `src/pages/Waiting.test.tsx`, `src/components/Shell.counts.test.tsx`: "R1-15: two panels with counts in the headings", "R1-15: empty copy for both lists", "R1-15: not assigned in red", "R1-15: card link goes to the station card", "R1-15: tab counts hidden at zero".

### S6 Near-miss notes

**REQ IDs:** R1-32.
**Endpoints:** #15, #19, #20.
**Screens:** near-miss form on the card view; Near-miss notes page.
**Tests (backend)** `test_notes.py`: `test_leave_note_stores_card_month_text_only` (R1-32, R1-18), `test_note_too_short` (R1-32), `test_note_with_clock_time_refused` (R1-32: "at 14:30"), `test_note_with_shift_refused` (R1-32: "on the night shift", "yesterday"), `test_any_viewer_may_leave_note` (R1-32: santa, halls_administrator, hall_responsible at Electronics), `test_hall_responsible_note_other_hall_403` (R1-32), `test_station_role_reads_notes_sorted` (R1-32: open first, month desc), `test_other_roles_cannot_read_notes` (R1-32: santa, halls_administrator, hall_responsible, shift_lead at Soldering 403), `test_no_role_station_notes_403_for_all` (R1-32, R1-16: Lathe), `test_mark_handled_and_repeat` (R1-32), `test_mark_handled_wrong_role_403`, `test_unknown_note_404`, `test_note_month_from_clock` (R1-32: frozen clock on 1 Jan 00:00 → new month).
**Tests (frontend)** `src/pages/Notes.test.tsx`, `src/pages/StationCards.notes.test.tsx`: "R1-32: note form copy names the station's role or nobody", "R1-32: refusal keeps the text and shows the alert", "R1-32: success shows Note left. Thank you. and clears", "R1-32: notes page lists open notes first with Dealt with", "R1-32: handled notes greyed with dealt with", "R1-32: no-role station shows Nobody reads these notes without calling the API", "R1-32: other roles are redirected".

### S7 Station guide: read and search

**REQ IDs:** SG-01, SG-02, SG-03, SG-12 (display), SG-13.
**Endpoints:** #22, #23, #25.
**Screens:** Station guide (read part: info note, language tabs, search, three groups, question cards).
**Tests (backend)** `test_guide_read.py`: `test_guide_lists_station_questions` (SG-01: Flashing 6), `test_question_fields_no_asker` (SG-01, R1-18: schema of guide tables), `test_empty_guide_outside_electronics` (SG-01), `test_state_answer_constraint` (SG-02: open with answer raises; closed without answer raises), `test_three_states_present` (SG-02), `test_search_every_word_must_match` (SG-03: "cable" → 2 at Flashing incl. answers; "after flashing" → 0), `test_search_case_insensitive_and_blank_q` (SG-03), `test_search_matches_translations` (SG-03: Polish word "kabel" matches), `test_machine_translation_from_table` (SG-12: pl/uk from TR, trailing full stop rule, fr copy), `test_question_mark_text_is_copy` (SG-12), `test_corrected_translation_kind` (SG-12), `test_languages_follow_station` (SG-13: Board intake has fr), `test_guide_read_scope` (SG-01: hall_responsible other hall 403; all others 200; `can_write` true only for hall_responsible in Electronics), `test_machine_translation_table_endpoint` (SG-12).
**Tests (frontend)** `src/pages/Guide.read.test.tsx`: "SG-01: info note lists the station languages", "SG-02: three groups with labels and None. when empty", "SG-03: typing searches with q and shows matches", "SG-03: no match shows Not in the binder and copies the text into the English question box", "SG-12: language tab shows machine or corrected text", "SG-13: a station with only English shows no language tabs", "SG-02: read-only roles see no action buttons".

### S8 Station guide: record, answer, already in the binder

**REQ IDs:** SG-04, SG-05, SG-06, SG-12 (storing corrections).
**Endpoints:** #24, #26, #27.
**Screens:** New question form, Answer screen, "Already in the binder" action.
**Tests (backend)** `test_guide_write.py`:
- `test_record_question_open_and_counts_new` (SG-05), `test_record_from_polish_fills_english_from_table` (SG-05, SG-12), `test_record_question_empty_422`, `test_record_too_short_7_vs_8` (SG-05), `test_record_refuses_time_shift_person` (SG-05: "Elf Bob", "on the night shift"), `test_record_duplicate_409_case_insensitive` (SG-05), `test_duplicate_in_other_station_allowed` (SG-05), `test_record_invalid_topic` (SG-05), `test_refusals_count_nothing` (SG-05, SG-11), `test_record_role_scope` (SG-05: santa, station roles 403), `test_corrected_translation_stored_when_different` (SG-05, SG-12);
- `test_answer_closes_question` (SG-06: open → closed, checked_at today, role), `test_answer_requires_read_back` (SG-06), `test_answer_error_order` (SG-06: question short, privacy question, duplicate, answer short, privacy answer, tick, role), `test_answer_5_chars_ok` (SG-06), `test_answer_own_text_not_duplicate` (SG-06), `test_answer_printed_returns_to_closed` (SG-06), `test_unchanged_translation_not_stored` (SG-06, SG-12), `test_reset_translation_drops_correction` (SG-12), `test_default_checked_by_setup_when_no_role` (SG-06), `test_invalid_role_422` (SG-06);
- `test_shown_counts_repeat` (SG-04: twice → +2, message text), `test_shown_only_printed_409` (SG-04), `test_shown_month_from_clock` (SG-04), `test_shown_other_hall_403` (SG-04), `test_shown_removed_question_404` (SG-04).
**Tests (frontend)** `src/pages/Guide.write.test.tsx`, `src/pages/Answer.test.tsx`: "SG-05: Record the question disabled until some language has text", "SG-05: refusal keeps the typed text and shows the alert", "SG-05: success shows the recorded flash", "SG-04: Already in the binder counts and shows the sheet message", "SG-06: English and per-language fields with machine text following the English", "SG-06: The veteran shows this fills all languages", "SG-06: refusal keeps every field and the tick", "SG-06: printed question shows the reprint notice", "SG-06: role select lists the five station roles in lower case".

### S9 Station guide: print and January review

**REQ IDs:** SG-07, SG-08, SG-09, SG-10.
**Endpoints:** #28, #29, #30, #31, #32, #33.
**Screens:** Print area for sheets and contents, January review (talk form, sheets table).
**Tests (backend)** `test_guide_print.py`, `test_guide_review.py`:
- `test_print_closed_question_sets_printed` (SG-07), `test_print_not_closed_409` (SG-07: open, printed), `test_sheet_blocks_machine_and_corrected` (SG-07, SG-12), `test_sheet_empty_translation_reads_translation_to_come` (SG-07, SG-12), `test_contents_grouped_by_topic_omits_empty` (SG-07), `test_print_binder_marks_all_closed` (SG-08: Flashing → 5 sheets), `test_print_binder_only_printed_returns_sheets` (SG-08), `test_print_binder_only_open_409` (SG-08), `test_print_binder_repeat_changes_nothing` (SG-08), `test_print_role_scope` (SG-07, SG-08);
- `test_confirm_sets_new_date_keeps_state` (SG-09), `test_confirm_open_409` (SG-09), `test_remove_deletes_question_and_texts` (SG-09), `test_remove_twice_404` (SG-09), `test_remove_open_409` (SG-09), `test_remove_keeps_counts` (SG-09, SG-11), `test_talk_save_and_read` (SG-10), `test_talk_empty_422` (SG-10), `test_talk_privacy_422` (SG-10), `test_talk_replaces_in_season` (SG-10), `test_season_boundary_september` (SG-10: Aug 31 → previous year, Sep 1 → current), `test_talk_role_scope` (SG-10).
**Tests (frontend)** `src/pages/Guide.print.test.tsx`, `src/pages/Review.test.tsx`: "SG-07: Print the sheet renders sheet and contents in the print area and calls print", "SG-08: Print the whole binder disabled when nothing closed or printed", "SG-09: Remove asks Remove for good / No and No disarms", "SG-09: Confirmed shows the new check date flash", "SG-09: empty binder row", "SG-10: talk form saves and shows Talk saved.", "SG-10: talk refusal shows the alert and keeps the text".

### S10 Report

**REQ IDs:** R1-34, SG-11, R1-33.
**Endpoints:** #21.
**Screens:** Report.
**Tests (backend)** `test_report.py`: `test_report_santa_only` (R1-34, SG-11: all other roles 403), `test_report_stations_with_role` (R1-34: Electronics 9 of 9, Woodcraft 2 of 3), `test_report_open_requests_no_role` (R1-34, R1-16: file at Lathe → Woodcraft 1), `test_report_avg_days_by_close_month` (R1-34: Woodcraft 2.1 in month now−1 for frozen now; "—" elsewhere), `test_report_notes_by_hall_month` (R1-34, R1-32), `test_report_guide_counts` (SG-11: Electronics 14/5, 7/16, 2/9; others 0), `test_report_sheets_and_open_questions` (SG-11: Electronics 17 printed, 4 open), `test_report_months_include_current` (R1-34, SG-11), `test_report_has_no_station_or_person_keys` (R1-34, SG-11: recursive key scan for station/shift/role/elf/person), `test_pilot_board_at_six_stations` (R1-33).
**Tests (frontend)** `src/pages/Report.test.tsx`: "R1-34: halls table with stations with a role, open requests with no role and per-month days and notes", "R1-34: days show — when null and (n requests) otherwise", "SG-11: guide table with New and Already there per month, sheets and open questions", "SG-11: limit paragraph shown", "R1-34: hall and month only note shown".

---

## 6. Traceability (REQ ID → slice → tests)

| REQ | Slice | Tests (representative; full list above) |
| --- | --- | --- |
| R1-01 | S1 | `test_halls.py::test_halls_list_six_with_station_counts`, `::test_board_has_cards_at_six_stations`; Halls.test "R1-01: shows six hall tiles…" |
| R1-02 | S2 | `test_cards_read.py::test_card_fields`, `::test_card_at_other_station_404`; StationCards.test "R1-02: …" |
| R1-03 | S2 | `test_cards_read.py::test_status_check_constraint`; `test_seed.py::test_seed_statuses_all_present` |
| R1-04 | S2 | `test_cards_read.py::test_history_newest_first_ties_by_id`, `::test_history_rows_carry_no_person` |
| R1-05 | S3 | `test_requests.py::test_setup_technician_files_request`, `::test_reason_too_short`, `::test_validation_order` |
| R1-06 | S3 | `test_requests.py::test_request_flags_only_named_station`, `::test_refiling_flagged_cards_allowed` |
| R1-07 | S2 | `test_cards_read.py::test_print_blocked_for_needs_update`; StationCards.test "R1-07: …" |
| R1-08 | S3 | `test_requests.py::test_stop_tick_required`; Requests.test "R1-08: Board replaced is hidden…" |
| R1-09 | S4 | `test_confirm.py::test_confirm_closes_request_in_same_transaction`, `::test_confirm_closes_two_requests` |
| R1-10 | S4 | `test_revision.py::test_save_revision_raises_revision_and_status`, `::test_other_station_role_403` |
| R1-11 | S4 | `test_revision.py::test_print_after_save_succeeds`, `::test_refused_save_changes_nothing` |
| R1-12 | S4 | `test_confirm.py::test_confirm_needs_replacement_makes_current`, `::test_confirm_state_before_tick` |
| R1-13 | S0 | `test_privacy_schema.py::test_no_night_view_route` (skipped, D-10) |
| R1-14 | S1 | `test_halls.py::test_hall_bell_counts_open_requests`, `::test_station_bells_cards_not_current` |
| R1-15 | S5 | `test_waiting.py::test_waiting_two_lists`, `::test_waiting_readers` |
| R1-16 | S4 | `test_revision.py::test_station_without_role_409`; Hall.test "R1-16: …" |
| R1-17 | S0 | `test_privacy_schema.py::test_station_responsible_is_role_fk_nullable`; `test_halls.py::test_responsible_is_role_ref` |
| R1-18 | S0 | `test_privacy_schema.py::test_no_forbidden_columns`; `test_cards_read.py::test_print_changes_nothing` |
| R1-19 | S0 | `test_privacy_schema.py::test_no_worker_table_or_route` |
| R1-20 | S0 | `test_privacy_schema.py::test_no_rostered_hours_field` (skipped, D-7) |
| R1-21 | S4 | `test_revision.py::test_seeded_steps_follow_hint`; CardEdit.test "R1-21: …" |
| R1-22 | S4 | `test_revision.py::test_rule_breaking_text_saved_unchanged`, `::test_seeded_steps_follow_hint` |
| R1-23 | S2 | `test_cards_read.py::test_machine_translation_when_missing`; `test_revision.py::test_step_count_mismatch_422` |
| R1-24 | S2 | `test_cards_read.py::test_print_machine_flag_only_for_non_english`; PrintArea.test "R1-24: …" |
| R1-25 | S2 | `test_cards_read.py::test_print_payload_code_line_fields`; PrintArea.test "R1-25: …" |
| R1-26 | S2 | StationCards.test "R1-26: Print card fetches the payload then calls window.print" |
| R1-27 | S0 | `test_infra.py::test_no_outbound_network_during_operations`, `::test_server_imports_no_http_client` |
| R1-28 | S0 | `test_infra.py::test_readme_documents_local_run_only` (skipped, D-8) |
| R1-29 | S0 | `test_infra.py::test_access_log_disabled`, `::test_unhandled_error_logs_no_token_or_body` |
| R1-30 | S0 | `test_infra.py::test_readme_lists_stored_fields_and_logging` (skipped, D-15) |
| R1-31 | S0 | `test_privacy_schema.py::test_no_review_date_column` (skipped, D-2) |
| R1-32 | S6 | `test_notes.py::test_leave_note_stores_card_month_text_only`, `::test_other_roles_cannot_read_notes` |
| R1-33 | S10 | `test_report.py::test_pilot_board_at_six_stations`; `test_halls.py::test_board_has_cards_at_six_stations` |
| R1-34 | S10 | `test_report.py::test_report_avg_days_by_close_month`, `::test_report_has_no_station_or_person_keys` |
| R1-35 | S0 | build.test "R1-35: the production build references no external host" |
| R1-36 | S0 | `test_infra.py::test_backend_dependencies_are_pinned_open_source_only` (skipped, D-9) |
| SG-01 | S7 | `test_guide_read.py::test_guide_lists_station_questions`, `::test_question_fields_no_asker` |
| SG-02 | S7 | `test_guide_read.py::test_state_answer_constraint` |
| SG-03 | S7 | `test_guide_read.py::test_search_every_word_must_match`; Guide.read.test "SG-03: no match…" |
| SG-04 | S8 | `test_guide_write.py::test_shown_counts_repeat`, `::test_shown_only_printed_409` |
| SG-05 | S8 | `test_guide_write.py::test_record_question_open_and_counts_new`, `::test_record_refuses_time_shift_person` |
| SG-06 | S8 | `test_guide_write.py::test_answer_closes_question`, `::test_answer_error_order` |
| SG-07 | S9 | `test_guide_print.py::test_print_closed_question_sets_printed`, `::test_sheet_blocks_machine_and_corrected` |
| SG-08 | S9 | `test_guide_print.py::test_print_binder_marks_all_closed`, `::test_print_binder_only_open_409` |
| SG-09 | S9 | `test_guide_review.py::test_confirm_sets_new_date_keeps_state`, `::test_remove_deletes_question_and_texts` |
| SG-10 | S9 | `test_guide_review.py::test_talk_save_and_read`, `::test_season_boundary_september` |
| SG-11 | S10 | `test_report.py::test_report_guide_counts`, `::test_report_sheets_and_open_questions` |
| SG-12 | S7 | `test_guide_read.py::test_machine_translation_from_table`; `test_guide_write.py::test_unchanged_translation_not_stored` |
| SG-13 | S7 | `test_guide_read.py::test_languages_follow_station`; `test_halls.py::test_station_languages_english_first` |
| SG-14 | S1 | `test_halls.py::test_station_tile_guide_counts`, `::test_hall_open_questions_sum` |

Decisions added by this plan: D-24 … D-43 in `output/DECISIONS.md`.

---

## Change 1

Inputs: `output/changes/change-1.md` (Impact section), `output/spec/requirements.md`, `domain.md`, `ux.md` (parts marked change 1 / C1), `app/MAP.md`, `output/DECISIONS.md` D-44 … D-79 (D-66 … D-79 from this change's spec). Decisions added by this plan: D-80 … D-91. Sections 1–6 above describe the built app; where they disagree with this section, this section wins.

**Rules for builders of this change.**
- Slices run in the order C1.1 … C1.7; each ends green (the whole suite, old tests included).
- A builder may change, retag or delete only the existing tests named under its slice's **Existing tests**. In a file that holds a named test, the module-level imports, constants and helper functions may change so that the file imports and the tests it does not name keep passing with their bodies untouched (D-89). Test-support files (`tests/conftest.py`, `src/test/fixtures.ts`, `src/test/cardFixtures.ts`, `src/test/render.tsx`, `src/test/fetchStub.ts`) may change where a slice says so.
- "change" = same name, new body or tags; "delete" = removed, usually with a replacement listed under **New tests**; "retag" = same body, different `req` tags.
- Every builder updates `app/MAP.md` in the same turn as the code.

### Change 1 deltas

#### Architecture

Backend (`app/backend/server/`):
- `domain/roles.py` rewritten: `ROLE_DEFS` = the five login roles (D-66); `STATION_ROLE_DEFS` = the five station roles (data only); `landing_for`; `Policy(role)` with the matrix of `domain.md` › Roles: `require_halls_list` (santa, halls_administrator), `require_hall(hall_id)` (those two any hall, hall_responsible hall 1), `require_station(station)`, `require_waiting` (santa, halls_administrator), `require_requests` (santa, electronics_technician; read, options and file), `require_report` (santa), `require_station_actor(station)` (D-67: santa, halls_administrator, hall_responsible in hall 1; then 409 `STATION_NOT_ASSIGNED` when the station has no role), `require_note_reader(station)` (D-68: same three, hall scope, 403 for everyone at a no-role station), `require_placer(station)` (santa, halls_administrator, hall_responsible at hall 1), `require_remover()` (santa, halls_administrator), `require_questionnaire()` (seasonal_elf, santa), `require_guide_writer(station)` (unchanged: hall_responsible of the hall). `require_station_role`, `require_station_owner` and `is_station_role` are removed.
- New `domain/positions.py`: `station_languages(db, station)` (derived, D-73; replaces the `halls.station_languages` read of `station_language`), `free_elves(db)`, `free_groups(db, station)` (R1-49 order), `positions_view(db, station, role)`, `select_elf(db, position, worker_id, role, now)` (R1-47, R1-48, R1-53), `remove_elf(db, position, role)` (R1-54), `get_position_or_404`.
- New `domain/questionnaire.py`: `questionnaire_view(db, role)`, `submit_answer(db, body)` (R1-41, R1-42, R1-56), `next_code(db)`, `validate_email`, `validate_postal_address`.
- `domain/cards.py`: `card_view` adds `new_language` and `station.position_count`; `history` rows add `language`; `save_revision` and `confirm_replacement` use `Policy.require_station_actor`; `save_revision` deletes texts of languages the station does not read (D-73); `confirm_replacement` picks the tick detail by `new_language` (D-76). `card_text` unchanged (cards keep "machine translation" = copy of English, R1-23).
- `domain/requests.py`: `file_request(db, station_id, board_id, card_ids, reason, stop_card_hung, now)` (R1-55 order, D-69); `request_options(db)`; `_set_status(card, status, request_id, now, language=None)` writes `CardHistory.language`.
- `domain/translate.py`: `lookup(text, lang)` stays; `machine()` and `to_english()` are removed; new `print_text(text, lang) -> (str, bool)` returns the table text and `True`, or `"Translation to come."` and `False` (SG-12, D-71; French always the second).
- `domain/guide.py`: English only (D-71): `question_out` is flat (no `texts`, no `topic_texts`), search over English question and answer, `record_question(db, station, topic, question, now)`, `save_answer(db, q, question, answer, checked_by_role, read_back_confirmed, now)`; `machine_table` removed. `domain/guide_print.py`: sheet blocks per derived station language via `print_text` (D-81).
- New routers `api/positions.py`, `api/questionnaire.py`; `api/requests.py` adds `GET /api/requests/options`; `api/guide.py` drops `GET /api/guide/machine-translations`.
- `seed_data.py`/`seed.py`: station roles, five login roles, positions and workers (D-79, D-88); no `station_language` rows; no `guide_question_text`.
- `app/README.md`: demo roles (five), "Stored fields and readers" gains `position`, `worker` (each questionnaire field, who reads it, retention "kept until a reseed; no retention rule is set", purpose R1-52), `card_history.language`, `session` (token and role only); "What is logged" adds that no email or postal address is logged.

Frontend (`app/frontend/src/`):
- `lib/types.ts`: `Me` loses `is_station_role`; `StationTile` gains `positions_total`, `positions_filled`; `StationDetail` gains `position_count`; `CardDetail` gains `new_language: Language | null`, `station.position_count`; `HistoryRow` gains `language: Language | null`; `GuideQuestion` flat (`question`, `answer`, no `texts`/`topic_texts`); `GuidePrintSheet.blocks[].kind` is `original | machine | missing`; new `RequestOptions`, `PositionsView`, `PositionRow`, `FreeGroup`, `FreeElf`, `SelectResult`, `QuestionnaireView`, `QuestionnaireAnswer`.
- `lib/api.ts`: add `getRequestOptions`, `getPositions`, `selectElf`, `removeElf`, `getQuestionnaire`, `submitQuestionnaire`; `logout` (= `deleteSession`); remove `getMachineTable`.
- `lib/roles.ts`: `RouteKey` adds `positions`, `questionnaire`; `canOpen` and `tabsFor` follow `ux.md` › Shell (C1) with role ids, not `is_station_role` (D-90).
- `lib/session.tsx`: `switchRole` replaced by `logout()` (DELETE, clear token even on 401, go to `/`).
- `lib/translate.ts` removed (D-71).
- `components/Shell.tsx`: role block "Working as <b>label</b>", `can` text, outline Button "Log out"; no select.
- `components/ui/dialog.tsx` (new, shadcn Dialog on `@radix-ui/react-dialog` pinned `1.1.4`, D-91); radios are native `<input type="radio">` in a fieldset (no Radix radio group).
- New pages `pages/Positions.tsx` (`/stations/:stationId/positions`; `/stations/:stationId/workers` redirects to it) and `pages/Questionnaire.tsx` (`/questionnaire`); `Placeholder` for `/questionnaire` until C1.6.
- `pages/Hall.tsx` tiles: "Positions: n of m filled" and "Cards: n" links (ux.md C1). `pages/StationCards.tsx`: new-language note, position count in the replace-paper note, tick label per `new_language`, history event with language. `pages/Requests.tsx`: options from `GET /api/requests/options`, card fieldset (R1-55), STOP tick copy. `pages/Guide.tsx`, `pages/Answer.tsx`: English only (one question box; one question and one answer field; no tabs). `components/GuidePrintArea.tsx`: "(<Language>, machine translation)" only for `kind: machine`.

#### Data model

| Table | Change | Fields / constraints |
| --- | --- | --- |
| `role` | changed | `id: str` PK, `label`, `can`, `hall_id: int \| None` FK hall, `sort`. Field `is_station_role` **removed**. Rows: the five login roles. |
| `station_role` | **added** | `id: str` PK, `label: str`, `sort: int`. Rows: the five station roles. |
| `station` | changed | `responsible_role_id` FK now → `station_role.id` (nullable). |
| `guide_question` | changed | `checked_by_role_id` FK now → `station_role.id` (nullable). |
| `session` | changed | `token` PK, `role_id` FK role. Field `created_at` **removed** (R1-37). |
| `position` | **added** | `id` PK, `station_id` FK station, `number: int` (check ≥ 1), `worker_id: int \| None` FK worker, **unique**. Unique (`station_id`, `number`). |
| `worker` | **added** | `id` PK, `code: str` unique, `experience_station_id` FK station, `years_experience: int` (check 0..99), `language` FK language.code, `contact_by: str \| None` (check null/email/post), `email: str \| None` **unique** (stored trimmed and lower-cased, D-87), `postal_address: str \| None`, `preferred_station_id: int \| None` FK station. Check: (`contact_by` is null and email is null and postal_address is null) or (`contact_by`='email' and email not null and postal_address is null) or (`contact_by`='post' and postal_address not null and email is null). No name, hall, position or time column. |
| `card_history` | changed | adds `language: str \| None` FK language.code (set only by the R1-53 event). |
| `station_language` | **removed** | languages are derived (D-73). |
| `guide_question_text` | **removed** | no corrected translation (D-71). |

#### API (numbers continue section 3; unlisted endpoints unchanged)

| # | Method, path | Roles (change 1) | Request | Response | Errors |
| --- | --- | --- | --- | --- | --- |
| 2 | `GET /api/roles` | none | | five `RoleOut` in picker order | |
| 3 | `POST /api/session` | none | `{role_id}` | `{token, role: MeOut}`; `MeOut {id, label, can, hall_id, hall_name, landing}` (no `is_station_role`) | 404 `ROLE_NOT_FOUND` (also for a station role id), 422 |
| 5 | `DELETE /api/session` | auth | | 204 (log out) | 401 |
| 6 | `GET /api/nav` | auth | | santa `{waiting_cards, open_requests}`; halls_administrator `{n, null}`; hall_responsible, seasonal_elf `{null, null}`; electronics_technician `{null, n}` | 401 |
| 7 | `GET /api/halls` | santa, halls_administrator | | as before | 401, 403 |
| 8 | `GET /api/halls/{id}` | santa, halls_administrator, hall_responsible (hall 1) | | tiles add `positions_total`, `positions_filled`; `can_read_notes` = caller may read notes (D-68) and the station has a role | 401, 403, 404 |
| 9 | `GET /api/stations/{id}` | as #8 by hall | | `languages` derived; adds `position_count`; `is_owner` = caller may save and confirm here (D-80) | 401, 403, 404 |
| 10 | `GET /api/stations/{sid}/cards/{code}` | as #8 | | adds `new_language: {code,name}\|null`, `station.position_count`; `texts` per derived language; `can_edit` per D-80 | as before |
| 11 | `…/history` | as #8 | | rows `{at, revision, status, request_code, language: {code,name}\|null}` | as before |
| 13 | `POST …/revision` | santa, halls_administrator, hall_responsible (hall 1) | `{steps}` keyed by derived languages | card | 401, 403 role, 404, 403 hall, 409 `STATION_NOT_ASSIGNED`, 422s (D-67) |
| 14 | `POST …/confirm` | as #13 | `{stop_card_removed}` | `{card, closed_requests}` | as before; 422 detail per D-76 |
| 15 | `POST …/notes` | santa, halls_administrator, hall_responsible (hall 1) | `{text}` | 201 | 401, 403, 404, 422 |
| 16 | `GET /api/cards/waiting` | santa, halls_administrator | | as before | 401, 403 |
| 17 | `GET /api/requests` | santa, electronics_technician | | as before (cards = the ticked cards) | 401, 403 |
| 18 | `POST /api/requests` | santa, electronics_technician | `{station_id, board_id, card_ids: int[], reason, stop_card_hung}` (`card_ids` defaults to `[]`) | 201 `RequestOut` | 401, 403, 404 `STATION_NOT_FOUND`/`BOARD_NOT_FOUND`/`CARD_NOT_FOUND`, 422 `REASON_TOO_SHORT`, 409 `NO_CARDS_FOR_BOARD`, 422 `NO_CARDS_TICKED`, 422 `CARD_NOT_OF_REQUEST`, 422 `STOP_CARD_TICK_REQUIRED`, 409 `CARD_ALREADY_UNDER_STOP_CARD` (D-69) |
| 19, 20 | notes list, mark handled | santa, halls_administrator, hall_responsible (hall 1); 403 for all at a no-role station | | as before | 401, 403, 404 |
| 22 | `GET /api/stations/{sid}/guide?q=` | as #8 | | `questions: QuestionOut[]`, `QuestionOut {id, station_id, topic, state, question, answer\|null, checked_by_role\|null, checked_at\|null}` (D-82); search English only | 401, 403, 404 |
| 23 | `GET /api/guide/machine-translations` | — | | **removed** (404 `NOT_FOUND`) | |
| 24 | `POST /api/stations/{sid}/guide/questions` | hall_responsible of hall | `{topic, question}` (`question` defaults to `""`) | 201 `{question: QuestionOut, message}` | 422 `QUESTION_EMPTY` ("Write the question."), `QUESTION_TOO_SHORT`, `TEXT_NAMES_PERSON_TIME_OR_SHIFT`, 409 `DUPLICATE_QUESTION`, 422 `INVALID_TOPIC` (SG-05 order) |
| 25 | `GET /api/guide/questions/{qid}` | as #8 | | `QuestionOut` + `default_checked_by` (no `corrected`) | 401, 403, 404 |
| 26 | `PUT /api/guide/questions/{qid}/answer` | hall_responsible of hall | `{question, answer, checked_by_role?, read_back_confirmed}` | `{question: QuestionOut, message}` | SG-06 order |
| 28, 29 | guide prints | hall_responsible of hall | | `Sheet.blocks[]`: `en` block `kind: "original"`; one block per other derived station language with `question`, `answer` from `print_text`, `kind: "machine"` when either came from the table, else `"missing"` (D-81); contents `items[].translations` only where the table has the question | as before |
| 34 | `GET /api/requests/options` | santa, electronics_technician | | `{halls: [{id, name, stations: [{id, name, boards: [{id, code, name, cards: [{id, code, title, status}]}]}]}]}` (every hall; boards with ≥1 card at the station; cards by id) | 401, 403 |
| 35 | `GET /api/stations/{sid}/positions` | santa, halls_administrator, hall_responsible (hall 1) | | `{station {id, name, hall {id,name}}, positions: [{id, number, elf: {id, code, years, language {code,name}}\|null}], can_place, can_remove, free_count, free_groups: [{station_id, label: "Most experience: <Hall> › <Station>", elves: [{id, code, years, language {code,name}, prefers: "<Hall> › <Station>"\|null}]}] (empty when `can_place` is false), languages: [{code,name}], current_cards: int}` | 401, 403 role, 404 `STATION_NOT_FOUND`, 403 hall |
| 36 | `POST /api/positions/{pid}/select` | santa, halls_administrator, hall_responsible (hall 1) | `{worker_id: int\|null}` (default null) | `{position: {id, number, elf}, new_language: {code,name}\|null, cards_to_replace: int}` | 401, 403 role, 404 `POSITION_NOT_FOUND`, 403 hall, 422 `ELF_REQUIRED`, 404 `ELF_NOT_FOUND`, 409 `POSITION_TAKEN`, 409 `ELF_NOT_FREE` |
| 37 | `POST /api/positions/{pid}/remove` | santa, halls_administrator | | `{position: {id, number, elf: null}}` | 401, 403 role (hall_responsible too), 404 `POSITION_NOT_FOUND`, 409 `POSITION_FREE` |
| 38 | `GET /api/questionnaire` | seasonal_elf, santa | | `{halls: [{id, name, stations: [{id, name}]}], languages: [{code,name}], answers: int\|null}` (`answers` for santa only, D-77) | 401, 403 |
| 39 | `POST /api/questionnaire` | seasonal_elf, santa | `{experience_station_id?, years?, language?, contact_by?, email?, postal_address?, preferred_station_id?}` (all optional; `years` string or integer) | 201 `{code, contact_by}` | D-83 order: 422 `VALIDATION_ERROR` (malformed, or a non-empty contact field that does not match `contact_by`), 404 `STATION_NOT_FOUND`, 422 `STATION_REQUIRED`, `YEARS_INVALID`, `LANGUAGE_REQUIRED`, `CONTACT_METHOD_REQUIRED`, `EMAIL_INVALID` / `POSTAL_ADDRESS_INVALID`, 409 `EMAIL_TAKEN` |

No response model contains `email` or `postal_address` (D-72).

#### Seed (in place, no migration; `seed(session, now)` stays deterministic)

- **Removed:** the eight-role `role` rows; every `station_language` row; nothing else of the flow data (D-70).
- **`role`** (picker order, labels and `can` texts exactly as R1-38): `santa`, `halls_administrator`, `hall_responsible` (`hall_id` 1), `electronics_technician`, `seasonal_elf`.
- **`station_role`:** `setup_technician` "Setup technician", `shift_lead` "Shift lead", `quality_technician` "Quality technician", `repair_technician` "Repair technician", `intake_technician` "Intake technician". Station responsible roles unchanged (section 4).
- **`position`:** 58 rows, ids 1–58 in station order 1…24, numbers 1…n per station, counts as `domain.md` › Seed (Board intake 2, Component fitting 4, Soldering 3, Flashing 2, Module assembly 3, Calibration 2, Testing 3, Board repair 2, Final check 2, Cutting 2, Lathe 2, Sanding 2, Fabric cutting 2, Sewing 3, Stuffing 2, Printing 2, Binding 2, Game packing 2, Set assembly 3, Wrapping 4, Ribbons and bows 2, Intake 2, Repair 3, Check 2). All `worker_id` null.
- **`worker`:** 60 rows, id = i + 1 for i = 0…59 (D-88): i = 0…22 one per Electronics position in position order (experience station = that position's station), i = 23, 24 Board intake extras (languages pl, fr), i = 25…59 one per remaining position in order; `code` `ELF-` + (1001 + 37·i), `years` 1 + ((29·i + 7·stationId) mod 58), `language` per D-79 (except the two extras); `contact_by`, `email`, `postal_address`, `preferred_station_id` null. Last code ELF-3184.
- **`card_text`:** unchanged (en/pl/uk kept; shown only once a reader is placed).
- **Consequences:** every station reads English only; card statuses, requests, history, notes, guide questions and ask counts unchanged; questionnaire count 0.

### C1.1 Five login roles, log out, role matrix

**REQ IDs:** R1-37, R1-38, R1-39, R1-17, R1-18, R1-05 (filing roles, options), R1-10 (roles), R1-12 (roles), R1-15 (readers), R1-32 (readers), SG-10 (roles), SG-11 (readers).
**Build:** `role` and `station_role` tables and seed rows; `station.responsible_role_id` and `guide_question.checked_by_role_id` re-pointed to `station_role` (the answer's `INVALID_ROLE` and `default_checked_by` read `station_role`); `session` without `created_at`; `Policy` rewrite (Change 1 deltas › Architecture) applied to every existing router; endpoints #2, #3, #5, #6, #7–#22 role changes, #34 `GET /api/requests/options`; filing still flags every card of the board when `card_ids` is absent (until C1.5, D-86). Frontend: `roles.ts`, `session.tsx` `logout`, Shell role block, RolePicker (five), `/questionnaire` Placeholder route, Requests form reads #34; `src/test/fixtures.ts` `ROLES` (five, exact labels and `can`) and `meFor` (landing per role, no `is_station_role`).
**Endpoints:** #2, #3, #5, #6, #34; role checks on #7–#33.
**Screens:** Role picker, Shell (role block, tabs per role), Requests (options source).
**New tests (backend):**
- `test_roles.py::test_five_login_roles_in_picker_order` (R1-38: ids, labels, `can` texts exactly), `::test_station_roles_cannot_log_in` (R1-37, R1-17: each station role id → 404 `ROLE_NOT_FOUND`), `::test_landing_per_role` (R1-38), `::test_nav_per_role` (R1-38: five shapes), `::test_role_matrix_reads` (R1-38: parametrized endpoint × role → 200/403 for #7, #8 (hall 1 and 2), #9, #10, #16, #17, #19, #21, #22, #34), `::test_technician_sees_only_requests` (R1-38), `::test_seasonal_elf_refused_everywhere` (R1-38: every built read 403), `::test_no_password_field` (R1-37: `SessionCreate` has only `role_id`; no column named `password` anywhere).
- `test_session.py::test_session_row_holds_only_token_and_role` (R1-37, R1-18: columns `{token, role_id}`), `::test_logout_then_old_token_401` (R1-39: DELETE 204, then GET 401, DELETE again 401).
- `test_requests.py::test_electronics_technician_files_request` (R1-05: 201 `R-6`), `::test_request_options_shape_and_readers` (R1-05: every hall; Soldering boards with cards and statuses; halls_administrator, hall_responsible, seasonal_elf 403).
- `test_revision.py::test_revision_allowed_for_acting_roles` (R1-10: santa, halls_administrator, hall_responsible each save at Soldering), `::test_revision_refused_for_technician_and_elf_403` (R1-10), `::test_revision_hall_responsible_outside_electronics_403` (R1-10: Cutting card → 403 before 409/422).
- `test_confirm.py::test_confirm_role_rules_after_cut` (R1-12, R1-16: technician and elf 403; hall_responsible at Cutting 403; santa at Lathe 409 `STATION_NOT_ASSIGNED`).
- `test_cards_read.py::test_card_can_edit_for_acting_roles` (R1-02, R1-10: true for santa/halls_administrator/hall_responsible at Soldering, false at Lathe).
- `test_notes.py::test_reader_roles_read_notes_sorted` (R1-32: each of the three reads Soldering's notes, open first, month desc), `::test_notes_refused_for_technician_and_elf` (R1-32: leave, read, mark → 403).
**New tests (frontend):**
- `src/components/Shell.test.tsx`: "R1-38: tabs follow the role for all five roles", "R1-39: the header shows Working as, the can text and Log out, and no role select", "R1-39: Log out deletes the session, forgets the token and shows the picker", "R1-39: Log out with an unknown token still clears and shows the picker".
- `src/pages/RolePicker.test.tsx`: "R1-38: five roles in picker order with their can text", "R1-37: a route without a session shows the role picker".
- `src/lib/roles.test.ts` (new): "R1-38: canOpen follows the five-role matrix", "R1-38: landing routes per role".
- `src/pages/Requests.test.tsx`: "R1-05: the form loads its options from /api/requests/options".
- `src/pages/StationCards.confirm.test.tsx`: "R1-12: confirm form only for needs_replacement and roles that may confirm", "R1-10: Edit hidden when can_edit is false".
**Existing tests:**
- `tests/test_session.py::test_roles_listed_in_picker_order` — change: five ids; retag R1-38 (R1-38 replaces the eight roles).
- `tests/test_session.py::test_session_row_holds_only_token_role_time` — delete (R1-37: no time of login); replaced by `test_session_row_holds_only_token_and_role`.
- `tests/test_session.py::test_me_returns_landing` — change (R1-38: no `setup_technician`/`shift_lead` login, no `is_station_role`).
- `tests/test_session.py::test_nav_counts_null_by_role` — change (R1-38: `shift_lead` cannot log in).
- `tests/test_plumbing.py::test_serialized_write_rolls_back_on_error`, `::test_serialized_write_serializes_threads` — change (R1-37: `SessionRow` has no `created_at`).
- `tests/test_plumbing.py::test_frozen_clock_drives_now` — change (R1-37: prove the clock on a note's `month` after `advance`, not on the session timestamp).
- `tests/test_privacy_schema.py::test_station_responsible_is_role_fk_nullable` — change (R1-17, R1-38: FK target `station_role.id`).
- `tests/test_halls.py::test_tile_has_no_note_count_only_reader_flag` — change (R1-32/D-68: readers are the three roles).
- `tests/test_halls.py::test_station_is_owner_flag` — change (R1-10/D-80: true for the acting roles where the station has a role).
- `tests/test_cards_read.py::test_card_fields` — change (D-80: `can_edit` true for santa at Soldering).
- `tests/test_cards_read.py::test_card_can_edit_only_for_station_role` — delete (R1-38: nobody logs in as a station role); replaced by `test_card_can_edit_for_acting_roles`.
- `tests/test_requests.py::test_setup_technician_files_request` — delete (R1-38, R1-05); replaced by `test_electronics_technician_files_request`.
- `tests/test_requests.py::test_other_roles_cannot_file`, `::test_requests_readers` — change (R1-05: filers and readers are santa and electronics_technician).
- `tests/test_requests.py::test_reason_too_short`, `::test_no_cards_for_board_409`, `::test_stop_tick_required`, `::test_validation_order`, `::test_request_flags_only_named_station`, `::test_flag_writes_history_with_request`, `::test_refiling_flagged_cards_allowed`, `::test_request_at_station_without_role_allowed`, `::test_new_request_listed_first`, `::test_refused_request_changes_nothing` — change: log in as `electronics_technician` and read cards as `santa` (R1-38: `setup_technician` cannot log in; the technician cannot read cards).
- `tests/test_revision.py::test_non_station_role_403`, `::test_other_station_role_403` — delete (D-67: those roles now act); replaced by the three new revision tests.
- `tests/test_revision.py::test_save_revision_raises_revision_and_status`, `::test_save_from_current_and_needs_replacement`, `::test_two_saves_raise_twice`, `::test_print_after_save_succeeds`, `::test_station_without_role_409`, `::test_unknown_station_and_card_404`, `::test_english_empty_422`, `::test_language_mismatch_422`, `::test_step_count_mismatch_422`, `::test_lines_trimmed_empty_dropped`, `::test_refused_save_changes_nothing`, `::test_rule_breaking_text_saved_unchanged` — change: act as `hall_responsible` (R1-38, D-67).
- `tests/test_confirm.py::test_confirm_role_rules` — delete (D-67); replaced by `test_confirm_role_rules_after_cut`.
- `tests/test_confirm.py::test_confirm_needs_replacement_makes_current`, `::test_confirm_closes_request_in_same_transaction`, `::test_confirm_closes_two_requests`, `::test_request_stays_open_until_last_card`, `::test_closed_request_stays_closed_when_reflagged`, `::test_confirm_needs_update_409`, `::test_confirm_current_409`, `::test_confirm_state_before_tick`, `::test_confirm_without_tick_422`, `::test_second_confirm_409`, `::test_confirm_at_station_without_role_409`, `::test_refused_confirm_writes_no_history` — change: act as `hall_responsible` (santa at Lathe), file as `electronics_technician`; the refused-role call in `test_refused_confirm_writes_no_history` uses `electronics_technician` (R1-38, D-67).
- `tests/test_atomicity.py::test_confirm_failure_after_close_leaves_everything_unchanged`, `::test_confirm_failure_after_status_change_leaves_card_and_history`, `::test_revision_failure_after_status_change_changes_nothing`, `::test_filing_failure_on_last_card_files_nothing` — change: log in as `hall_responsible` / `electronics_technician` (R1-38).
- `tests/test_waiting.py::test_waiting_readers` — change (R1-15: `shift_lead` gone; technician and elf 403).
- `tests/test_notes.py::test_leave_note_stores_card_month_text_only`, `::test_note_too_short`, `::test_note_with_clock_time_refused`, `::test_note_with_shift_refused`, `::test_mark_handled_and_repeat`, `::test_unknown_note_404`, `::test_note_month_from_clock` — change: act as `hall_responsible` (R1-38).
- `tests/test_notes.py::test_any_viewer_may_leave_note`, `::test_other_roles_cannot_read_notes`, `::test_no_role_station_notes_403_for_all`, `::test_mark_handled_wrong_role_403` — change (R1-32/D-68 reader and writer lists).
- `tests/test_notes.py::test_station_role_reads_notes_sorted` — delete (R1-32/D-68: the station's role cannot log in); replaced by `test_reader_roles_read_notes_sorted`.
- `tests/test_report.py::test_report_santa_only` — change (R1-34, SG-11: refused list is the four other login roles).
- `tests/test_guide_read.py::test_guide_read_scope` — change (R1-38: readers santa, halls_administrator, hall_responsible; technician and elf 403).
- `tests/test_guide_write.py::test_record_role_scope`, `::test_shown_other_hall_403` — change (R1-38: refused roles are santa, halls_administrator, electronics_technician, seasonal_elf).
- `tests/test_guide_print.py::test_print_role_scope` — change (R1-38).
- `tests/test_guide_review.py::test_talk_role_scope`, `::test_remove_and_confirm_refused_for_other_roles_and_halls` — change (R1-38, SG-10).
- `src/components/Shell.test.tsx` "R1-17: tabs follow the role (santa four, hall_responsible Electronics)" — delete (R1-38: santa has five tabs); replaced by "R1-38: tabs follow the role for all five roles".
- `src/components/Shell.test.tsx` "R1-18: switching role deletes the session and creates a new one" — delete (R1-39: no role select); replaced by the Log out tests.
- `src/pages/RolePicker.test.tsx` "R1-17: lists roles with their can text and no name field" — change (R1-38: five buttons).
- `src/pages/Hall.test.tsx` "R1-32: near-miss link without a count, only where can_read_notes is true" — change: render as `santa` (R1-38).
- `src/pages/Notes.test.tsx` "R1-32: notes page lists open notes first with Dealt with", "R1-32: marking announces and reloads", "R1-32: handled notes greyed with dealt with", "R1-32: no-role station shows Nobody reads these notes without calling the API" — change: render as `hall_responsible`; the info text of ux.md C1 (R1-32).
- `src/pages/Notes.test.tsx` "R1-32: other roles are redirected" — change: a 403 from the notes API for `hall_responsible` redirects to `/halls/1` (R1-32/D-68: santa reads now).
- `src/pages/StationCards.notes.test.tsx` all four tests — change: render as `halls_administrator` (R1-38).
- `src/pages/StationCards.confirm.test.tsx` "R1-12: confirm form only for needs_replacement and the station's role", "R1-10: Edit hidden for roles other than the station's" — delete (D-67); replaced by the two new tests.
- `src/pages/StationCards.confirm.test.tsx` "R1-12: no confirm form on a current card or for another role", "R1-12: confirm form hidden when the caller may not edit", "R1-10: a needs-update card offers Update card", "R1-16: no role: Edit hidden and the not-assigned note shown", "R1-12: confirm without tick shows the API alert", "R1-09: confirm success refreshes the card as current" — change: render as `hall_responsible` / `halls_administrator` (R1-38).
- `src/pages/CardEdit.test.tsx` all five tests — change: render as `hall_responsible` (R1-38).
- `src/pages/Requests.test.tsx` "R1-08: Board replaced is hidden until the STOP tick and hides again when unticked", "R1-05: dependent selects reset when the hall changes", "R1-05: board options show the card count", "R1-05: client errors Choose a hall / station / board", "R1-05: API error detail shown and form values kept", "R1-05: success lists the request on top and resets the form", "R1-09: table shows Open/Closed badge and three progress pills" — change: render as `electronics_technician`, stub `GET /api/requests/options` instead of halls and stations (R1-05, R1-38).
- `src/pages/Requests.test.tsx` "R1-05: form hidden for shift_lead" — delete (R1-38: every role that opens Requests may file).

### C1.2 Station guide in English only

**REQ IDs:** SG-01, SG-03, SG-05, SG-06, SG-07, SG-12, SG-09 (remove without texts).
**Build:** drop `GuideQuestionText` (model, seed, reads, writes); `translate.print_text`; flat `QuestionOut`; new record and answer bodies; remove #23 and `src/lib/translate.ts`; Guide list without tabs, one question box with the C1 helper copy; Answer screen with "Question in English" and "Answer in English" only; print area labels per `kind`. Station languages still come from the old source until C1.3.
**Endpoints:** #22, #24, #25, #26, #28, #29 (shape changes), #23 removed.
**Screens:** Station guide, Answer, guide print area.
**New tests (backend):**
- `test_guide_read.py::test_question_out_is_english_only` (SG-01: exact keys of `QuestionOut`), `::test_no_question_text_table` (SG-01, SG-12: no `guide_question_text` table, no `translation` column), `::test_search_is_english_only` (SG-03: "kabel" and "кабелі" find nothing at Flashing), `::test_machine_translation_route_removed` (SG-12: 404 `NOT_FOUND`), `::test_table_lookup_trailing_stop_and_question_mark` (SG-12: `print_text` with and without trailing full stop; "?" variant → "Translation to come."; `fr` always "Translation to come.").
- `test_guide_write.py::test_record_body_is_topic_and_question` (SG-05: an old `{texts}` body → 422 `QUESTION_EMPTY` "Write the question."), `::test_answer_ignores_translation_fields` (SG-06: a `translations` key changes nothing stored).
- `test_guide_print.py::test_sheet_blocks_from_table_or_translation_to_come` (SG-07, SG-12: Flashing question 5 → `pl`, `uk` blocks from the table, `kind` machine; a recorded and answered question outside the table → "Translation to come." both fields, `kind` missing), `::test_contents_translations_only_from_table` (SG-07, SG-12).
- `test_guide_review.py::test_remove_deletes_question` (SG-09: question gone, counts unchanged).
**New tests (frontend):**
- `src/pages/Guide.read.test.tsx`: "SG-03: no match shows Not in the binder and copies the text into the question box", "SG-05: Record the question stays disabled while the question box is empty", "SG-12: the guide list has no language tabs and no translation labels".
- `src/pages/Guide.write.test.tsx`: "SG-05: one question box with the English note; Record posts topic and question".
- `src/pages/Answer.test.tsx`: "SG-06: one question and one answer field in English, no language tabs", "SG-06: The veteran shows this fills the answer", "SG-06: save posts question, answer, role and tick only".
- `src/pages/Guide.print.test.tsx`: "SG-12: a missing translation prints Translation to come. without the machine label".
**Existing tests:**
- `tests/test_guide_read.py::test_guide_lists_station_questions` — change (SG-01/D-82: `first["question"]`, no `texts`).
- `tests/test_guide_read.py::test_question_fields_no_asker` — change (SG-01: `GuideQuestionText` no longer exists).
- `tests/test_guide_read.py::test_search_matches_translations`, `::test_machine_translation_from_table`, `::test_question_mark_text_is_copy`, `::test_corrected_translation_kind`, `::test_machine_translation_table_endpoint` — delete (SG-03, SG-12/D-71: no per-language texts, no corrections, no table endpoint, no copy of the English); replaced by the new read tests above.
- `tests/test_guide_read.py::test_open_question_has_no_answer_text` — change and retag SG-02 (flat `answer is None`; SG-12 no longer applies).
- `tests/test_guide_read.py::test_languages_follow_station` — delete (SG-13/D-71: no `texts` or `topic_texts`); C1.3 adds `test_guide_languages_follow_placed_elves`.
- `tests/test_guide_write.py::test_record_question_open_and_counts_new`, `::test_record_question_empty_422` (detail "Write the question."), `::test_record_too_short_7_vs_8`, `::test_record_refuses_time_shift_person` (drop the Polish case), `::test_record_duplicate_409_case_insensitive` (drop the Polish case), `::test_duplicate_in_other_station_allowed`, `::test_record_invalid_topic`, `::test_refusals_count_nothing`, `::test_record_role_scope` — change (SG-05: body `{topic, question}`).
- `tests/test_guide_write.py::test_record_from_polish_fills_english_from_table`, `::test_corrected_translation_stored_when_different`, `::test_unchanged_translation_not_stored`, `::test_reset_translation_drops_correction` — delete (SG-05, SG-06, SG-12/D-71).
- `tests/test_guide_write.py::test_answer_closes_question`, `::test_answer_requires_read_back`, `::test_answer_error_order` (drop the translation case), `::test_answer_5_chars_ok`, `::test_answer_own_text_not_duplicate`, `::test_answer_printed_returns_to_closed`, `::test_omitted_checking_role_uses_default`, `::test_invalid_role_422` — change (SG-06: body `{question, answer, checked_by_role, read_back_confirmed}`, flat output).
- `tests/test_guide_print.py::test_sheet_blocks_machine_and_corrected`, `::test_sheet_empty_translation_reads_translation_to_come` — delete (SG-07, SG-12: no corrected kind, no stored texts); replaced by `test_sheet_blocks_from_table_or_translation_to_come`.
- `tests/test_guide_review.py::test_remove_deletes_question_and_texts` — delete (SG-12: no texts); replaced by `test_remove_deletes_question`.
- `src/pages/Guide.read.test.tsx` "SG-01: info note lists the station languages", "SG-02: three groups with labels and None. when empty", "SG-02: all three state badges and checked-by line", "SG-03: typing searches with q and shows matches", "SG-13: a station with only English shows no language tabs", "SG-02: read-only roles see no action buttons", "SG-02: the writer sees answer links on open and answered questions" — change: fixture `question()` builds the flat `QuestionOut` (D-82).
- `src/pages/Guide.read.test.tsx` "SG-03: no match shows Not in the binder and copies the text into the English question box", "SG-05: Record the question stays disabled while no language has text" — delete (SG-05: one question box); replaced by the new tests.
- `src/pages/Guide.read.test.tsx` "SG-12: language tab shows machine or corrected text" — delete (SG-12/D-71).
- `src/pages/Guide.write.test.tsx` "SG-05: Record the question disabled until some language has text" — delete (SG-05); replaced by the new test. "SG-05: refusal keeps the typed text and shows the alert", "SG-05: success shows the recorded flash", "SG-04: Already in the binder counts and shows the sheet message" — change (flat fixture, one box).
- `src/pages/Guide.print.test.tsx` all four tests — change (flat fixture; block `kind` values, D-81).
- `src/pages/Review.test.tsx` all six tests — change (flat fixture, D-82).
- `src/pages/Answer.test.tsx` "SG-06: English and per-language fields with machine text following the English", "SG-06: The veteran shows this fills all languages", "SG-12: a stored correction shows instead of the machine text" — delete (SG-06, SG-12/D-71); replaced by the new Answer tests. "SG-06: refusal keeps every field and the tick", "SG-06: printed question shows the reprint notice", "SG-06: role select lists the five station roles in lower case" — change (flat fixture; no machine table stub).

### C1.3 Positions, free elves and derived languages (read)

**REQ IDs:** R1-01, R1-46, R1-47 (read: `can_place`, waiting copy), R1-49, R1-43, R1-50, R1-23, SG-13, R1-19, R1-18 (schema), SG-07 (blocks follow derived languages).
**Build:** `position`, `worker` tables; `station_language` removed; seed people data; `domain/positions.py` reads; derived languages wherever languages were read (station detail, card view, print, revision, guide, sheets); `save_revision` deletes texts of unread languages (D-73); tiles `positions_total`/`positions_filled`; station `position_count`; #35. `tests/conftest.py` gains `seat_elf(app, station_id, language) -> worker_id`: puts the lowest-id free seed worker of that language into the lowest-numbered free position of the station directly in the database, with no card change (D-89). Frontend: Positions page (read part, dropdown, Select button inert until C1.4), Hall tile links, `/stations/:id/workers` redirect, types.
**Endpoints:** #35; #8, #9, #10, #12, #13, #22, #28, #29 (derived languages).
**Screens:** Hall stations (tile links), Positions (read), Cards (tabs follow placed elves).
**New tests (backend):**
- `test_positions.py::test_seed_positions_and_free_elves` (R1-01, R1-46: 58 positions with the per-station counts, 60 workers, none placed, ELF-1001 first, ELF-3184 last, no contact, no preference), `::test_position_number_unique_per_station` (R1-01: IntegrityError), `::test_worker_in_at_most_one_position` (R1-48: unique `worker_id` IntegrityError), `::test_positions_read_shape` (R1-46: Soldering 3 positions, `elf` null, `languages` [en], `current_cards`, `free_count` 60), `::test_positions_read_roles` (R1-46: technician, elf 403; hall_responsible at Cutting 403; unknown station 404), `::test_can_place_and_can_remove_per_role` (R1-47, R1-54: santa and halls_administrator both true; hall_responsible place only), `::test_free_elves_order_station_first_then_hall_station` (R1-49: Soldering first group = Soldering elves by code, then groups in (hall, station) order, labels "Most experience: Electronics › Board intake"), `::test_free_elves_order_ignores_years_language_preference` (R1-43, R1-49: preferences set in the DB leave the order and the free list unchanged), `::test_preferred_station_shown_as_prefers` (R1-43: `prefers` "Electronics › Flashing" only where set), `::test_station_tile_positions_filled` (R1-46: Soldering 0 of 3, after `seat_elf` 1 of 3), `::test_station_languages_derived_from_placed_elves` (R1-50, SG-13: seat pl, uk, pl, en at Soldering → en, pl, uk; seed all English only), `::test_card_texts_follow_placed_elves` (R1-23, R1-50: Soldering K-014 texts [en], after seating pl [en, pl] with the stored Polish), `::test_revision_deletes_texts_of_unread_languages` (R1-23, R1-10/D-73), `::test_no_workers_api_route_and_worker_has_no_name` (R1-19: `/api/workers`, `/api/stations/1/workers` 404; `worker` has no `name`/`hall_id`/`position` column), `::test_guide_languages_follow_placed_elves` (SG-13, SG-07: guide station languages and sheet blocks follow seated elves).
**New tests (frontend):**
- `src/pages/Positions.test.tsx` (new): "R1-46: the table lists positions; a filled one shows code, years and language", "R1-47: a free position shows the dropdown and Select for a placing role", "R1-49: option groups are headed Most experience: Hall › Station in API order", "R1-43: an option shows prefers Hall › Station only when set", "R1-46: a free position with no free elves shows the red line", "R1-47: a caller who cannot place sees the waiting for copy and no dropdown", "R1-50: the languages line names the derived languages", "R1-46: /stations/:id/workers redirects to positions".
- `src/pages/Hall.test.tsx`: "R1-46: a station tile links Positions: n of m filled and Cards: n".
**Existing tests:**
- `tests/test_privacy_schema.py::test_no_forbidden_columns` — change (R1-18: allow `worker` and `position` with exactly the `domain.md` columns; forbid `name` outside hall, station, board, language, role, station_role (`label` only), forbid `login_at` and `created_at` on `session`, plus the old list).
- `tests/test_privacy_schema.py::test_no_worker_table_or_route` — delete (R1-19: the list of elves was withdrawn); replaced by `test_no_workers_api_route_and_worker_has_no_name`.
- `tests/test_seed.py::test_seed_counts` — change (R1-01: no `StationLanguage`; add position and worker counts).
- `tests/test_halls.py::test_station_languages_english_first` — change (SG-13, R1-50: seed English only; `seat_elf` fr, uk, pl at Board intake → en, pl, uk, fr).
- `tests/test_cards_read.py::test_card_fields` — change (R1-50: texts [en]).
- `tests/test_cards_read.py::test_print_language_must_be_station_language`, `::test_machine_translation_when_missing`, `::test_machine_translation_when_equal_to_english`, `::test_print_machine_flag_only_for_non_english` — change: `seat_elf` the languages first (R1-50: stations read English only at seed).
- `tests/test_revision.py::test_save_revision_raises_revision_and_status`, `::test_save_from_current_and_needs_replacement`, `::test_two_saves_raise_twice`, `::test_print_after_save_succeeds`, `::test_language_mismatch_422`, `::test_step_count_mismatch_422`, `::test_lines_trimmed_empty_dropped`, `::test_rule_breaking_text_saved_unchanged` — change: the module helper `steps()` sends English only by default; tests that need pl/uk `seat_elf` them first (R1-50, D-73).
- `tests/test_confirm.py::test_confirm_closes_two_requests`, `::test_request_stays_open_until_last_card` — change: module `STEPS` is English only (R1-50).
- `tests/test_atomicity.py::test_revision_failure_after_status_change_changes_nothing` — change: module `STEPS` English only (R1-50).
- `tests/test_guide_print.py::test_sheet_blocks_from_table_or_translation_to_come` (added in C1.2) — change: `seat_elf` pl, uk at Flashing and fr at Board intake first (R1-50, SG-13).
- `src/pages/Hall.test.tsx` — the module fixture `station()` gains `positions_total`, `positions_filled` (helper change only; no test body changes).

### C1.4 Select and remove elves; the new-language event

**REQ IDs:** R1-47, R1-48, R1-51, R1-53, R1-54, R1-50 (placing adds, removing drops), R1-04 (language rows), R1-12 (tick text), R1-14, R1-15, R1-10 (marker cleared).
**Build:** #36, #37 in `serialized_write`; `select_elf` runs the R1-53 event in the same transaction through `_set_status(..., language=code)`; `new_language` on the card (D-75); confirm detail per D-76; history event copy. Frontend: Dialog primitive; select dialog (with R1-53 warning computed from `languages` and `current_cards`), remove dialog, 409 handling, reload; StationCards notes and tick label; history language event.
**Endpoints:** #36, #37; #10, #11, #14 (new fields and detail).
**Screens:** Positions (select and remove dialogs), Cards (new-language note, tick, history row).
**New tests (backend)** `test_select.py`:
- `test_select_places_elf` (R1-47: position holds the elf; response position and `new_language`), `test_select_roles` (R1-47: technician, elf 403; hall_responsible at Cutting 403; santa, halls_administrator 200), `test_select_error_order` (R1-47: `ELF_REQUIRED` before `ELF_NOT_FOUND` before `POSITION_TAKEN` before `ELF_NOT_FREE`; unknown position 404 `POSITION_NOT_FOUND`), `test_selected_elf_leaves_every_dropdown` (R1-48), `test_select_same_elf_twice_409` (R1-48: second position → `ELF_NOT_FREE`), `test_new_language_sends_current_cards_to_replacement` (R1-53: pl at Soldering → every `current` card `needs_replacement`, revision unchanged; K-021 and K-015 untouched; `cards_to_replace` equals the count), `test_language_event_history_row_has_language_no_request` (R1-04, R1-53), `test_english_or_known_language_changes_nothing` (R1-53, R1-50), `test_new_language_marker_cleared_by_revision_and_confirm` (R1-53, R1-10, R1-12), `test_confirm_tick_detail_for_new_language` (R1-12, R1-53/D-76), `test_language_event_keeps_closed_request_closed` (R1-14/D-75: pl at Cutting → K-145 `needs_replacement`, R-4 closed, Woodcraft hall bell 0, Cutting station bell 1), `test_language_event_card_listed_under_replace_paper` (R1-15), `test_select_is_one_write` (R1-47, R1-53: fail after the first status change → no position, card or history change), `test_remove_frees_elf_changes_no_card` (R1-54, R1-48), `test_remove_roles` (R1-54: hall_responsible, technician, elf 403), `test_remove_free_position_409` (R1-54: `POSITION_FREE`; unknown 404), `test_remove_drops_language_keeps_status` (R1-50, R1-54), `test_same_language_again_after_removal_triggers_again` (R1-53).
**New tests (frontend):**
- `src/pages/Positions.select.test.tsx` (new): "R1-51: Select opens the one-way dialog naming the elf and the position", "R1-51: Cancel and Esc leave the position free and call nothing", "R1-51: Yes, select posts and reloads the table", "R1-53: the dialog warns when the language is new, with the current card count", "R1-53: the dialog says no card changes when none is current", "R1-47: Select with no elf chosen shows Choose a free elf from the list first.", "R1-48: a 409 shows That elf is no longer free. and reloads", "R1-54: Remove opens the dialog naming elf, position and station; Yes, remove posts", "R1-54: no Remove button when can_remove is false".
- `src/pages/StationCards.test.tsx`: "R1-53: a new-language card shows the language note", "R1-11: the replace-paper note names the number of positions", "R1-04: a history row with a language reads New language at the station (Polski), paper waiting to be replaced".
- `src/pages/StationCards.confirm.test.tsx`: "R1-53: a new-language card's tick reads The card in every language of the station hangs at every position".
**Existing tests:**
- `tests/test_cards_read.py::test_history_rows_carry_no_person` — change (R1-04: row keys add `language`).
- `src/test/cardFixtures.ts` — `card()` gains `new_language: null` and `station.position_count` (helper change only).

### C1.5 Requests tick the changed cards

**REQ IDs:** R1-55, R1-05, R1-06, R1-08, R1-09 (progress over ticked cards).
**Build:** `card_ids` required by the domain (D-69 order); refuse `needs_update` ticks; STOP-tick detail text of R1-08; form fieldset, disabled boxes, clearing on hall/station/board change, client check "Tick the cards that changed: at least one.", STOP tick label, helper text of ux.md C1.
**Endpoints:** #18 (with #34 for the form).
**Screens:** Requests.
**New tests (backend)** `test_requests.py`: `test_request_flags_only_ticked_cards` (R1-55, R1-06: tick K-127 of EL-03 at Calibration → K-127 `needs_update`, K-128 `current` and printable), `test_no_cards_ticked_422` (R1-55), `test_card_not_of_request_422` (R1-55: K-112 (Soldering) at Calibration), `test_unknown_card_id_404` (R1-55: `CARD_NOT_FOUND`), `test_card_already_under_stop_card_409` (R1-55, R1-06: K-021 → `CARD_ALREADY_UNDER_STOP_CARD`, nothing written), `test_needs_replacement_card_can_be_ticked` (R1-06, R1-55: K-015 → `needs_update`), `test_ticks_error_order` (R1-55, R1-05: reason → no cards for board → none ticked → not of request → STOP tick → already under STOP card), `test_request_stores_ticked_cards_progress` (R1-09, R1-55: total = ticked count), `test_stop_tick_detail_names_selected_cards` (R1-08: "Tick that a STOP card hangs in place of each selected card at every position.").
**New tests (frontend)** `src/pages/Requests.test.tsx`: "R1-55: after a board is chosen the card checkboxes list that board's cards", "R1-55: a needs_update card is disabled with (already under a STOP card)", "R1-55: changing the board clears the ticks", "R1-55: sending with no tick shows Tick the cards that changed: at least one.", "R1-55: the POST carries the ticked card_ids", "R1-08: the STOP tick reads STOP card hung in place of each selected card, at every position".
**Existing tests:**
- `tests/test_requests.py::test_validation_order` — change (R1-55: the new order includes `NO_CARDS_TICKED`).
- `tests/test_requests.py::test_stop_tick_required` — change (R1-08: new detail text).
- `tests/test_report.py::test_report_open_requests_no_role` — change (R1-55: body carries `card_ids`).
- `tests/test_waiting.py::test_waiting_not_assigned_station` — change (R1-55: body carries `card_ids`).
- `tests/test_atomicity.py::test_filing_failure_on_last_card_files_nothing` — change (R1-55: body ticks both Soldering EL-01 cards).
- `tests/test_requests.py` module helper `body()` gains `card_ids` (default: every card of that board at that station, looked up in the database); `tests/test_confirm.py` helper `refile()` sends both EL-01 card ids. Tests using them keep their bodies (helper change only).
- `src/pages/Requests.test.tsx` "R1-05: API error detail shown and form values kept", "R1-05: success lists the request on top and resets the form" — change: tick a card before sending; the POST body carries `card_ids` (R1-55). The module helper `tick()` uses the new STOP label (helper change).

### C1.6 Pre-season questionnaire

**REQ IDs:** R1-41, R1-42, R1-44, R1-52, R1-56, R1-45 (guards), R1-19, R1-27, R1-29, R1-34, SG-11.
**Build:** #38, #39 in `serialized_write`; `next_code`; validation of D-83; no response, log line or screen with email or address; README questionnaire fields; Questionnaire page (form, contact radios and notes of R1-52, thank-you, Santa's count panel); shell tab for santa and seasonal_elf.
**Endpoints:** #38, #39.
**Screens:** Questionnaire.
**New tests (backend)** `test_questionnaire.py`: `test_questionnaire_creates_free_elf` (R1-41, R1-42: 201 `{code: "ELF-3185", contact_by}`; worker in no position; no name), `test_questionnaire_roles` (R1-41: seasonal_elf and santa 201; the three others 403), `test_questionnaire_error_order` (R1-41: `STATION_REQUIRED`, `YEARS_INVALID`, `LANGUAGE_REQUIRED`, `CONTACT_METHOD_REQUIRED` in order; unknown station 404 first), `test_years_rules` (R1-41: " 3 ", "03", 0, 99 pass; "100", "-1", "3.5", "" fail), `test_email_rules_and_taken` (R1-56, R1-42: bad form 422 `EMAIL_INVALID`; "Elf@NPE.example " again → 409 `EMAIL_TAKEN`), `test_postal_address_rules_and_repeats` (R1-56, R1-42: "12" and "Main street 4" fail; "4 Main street, Elfvale 99" passes twice), `test_contact_field_mismatch_validation_error` (R1-42: `contact_by: email` with a postal address → 422 `VALIDATION_ERROR`), `test_exactly_one_contact_stored_check_constraint` (R1-56: direct insert breaking the check raises), `test_next_code_after_largest` (R1-42), `test_new_elf_in_every_free_list` (R1-42, R1-47), `test_answers_count_santa_only` (R1-44: santa 0 then 1; elf null), `test_refused_answer_keeps_count` (R1-44), `test_no_response_contains_email_or_address` (R1-45, R1-42: after two answers, every GET endpoint for every role scanned for the email and address strings and for keys `email`/`postal_address`), `test_readme_lists_questionnaire_fields_readers_retention` (R1-45, R1-19), `test_questionnaire_makes_no_outbound_call` (R1-27, R1-52: socket connect refused during submit), `test_questionnaire_logs_no_email_or_address` (R1-29: caplog), `test_report_has_no_questionnaire_or_returner_count` (R1-34, R1-44, SG-11: report unchanged by an answer; no key with `answer`, `questionnaire`, `returner`).
**New tests (frontend)** `src/pages/Questionnaire.test.tsx` (new): "R1-41: the station list depends on the hall and resets when the hall changes", "R1-41: client check Choose the hall you have most experience in.", "R1-56: By email shows only the Email field and focuses it", "R1-56: By post shows only the Postal address field", "R1-52: the contact note follows the choice and describes the field", "R1-56: only the chosen contact field is sent", "R1-41: an API refusal shows the alert and keeps the values", "R1-52: success shows the worker code and the way chosen, and empties the form", "R1-44: Santa sees Answers so far with 1 elf has / n elves have", "R1-44: the seasonal elf sees no count", "R1-45: the email is never shown back after sending".
**Existing tests:** none.

### C1.7 Docs and guards for text-only and skipped rows

**REQ IDs:** R1-40, R1-57 (skipped, D-74); R1-13, R1-20, R1-21, R1-26, R1-33, R1-35 (text-only changes; behaviour unchanged).
**Build:** README "Demo roles" lists the five roles and landing pages; README states that the demo has no password and that role proof and role issuing are for NPE before a pilot (R1-40); nothing about returners is stored or counted (R1-57).
**New tests (backend):** `test_infra.py::test_readme_lists_five_login_roles` (R1-38, R1-40: five labels; "no password"), `test_privacy_schema.py::test_no_returner_measure_anywhere` (R1-57: no table, column or report key with `returner`, `slip` or `first_weeks`).
**Existing tests (unchanged, re-run as the proof of the text-only rows):** `test_privacy_schema.py::test_no_night_view_route` (R1-13), `::test_no_rostered_hours_field` (R1-20), `test_revision.py::test_seeded_steps_follow_hint` (R1-21), `src/pages/StationCards.test.tsx` "R1-26: Print card fetches the payload then calls window.print" (R1-26), `test_report.py::test_pilot_board_at_six_stations` (R1-33), `src/build.test.ts` "R1-35: the production build references no external host" (R1-35). No existing test changes.

### Change 1 traceability (Impact IDs → change slice → tests)

| REQ | Slice | Tests |
| --- | --- | --- |
| R1-01 | C1.3 | `test_positions.py::test_seed_positions_and_free_elves`, `::test_position_number_unique_per_station`; `test_seed.py::test_seed_counts` (changed) |
| R1-04 | C1.4 | `test_select.py::test_language_event_history_row_has_language_no_request`; `test_cards_read.py::test_history_rows_carry_no_person` (changed); StationCards.test "R1-04: a history row with a language…" |
| R1-05 | C1.1, C1.5 | `test_requests.py::test_electronics_technician_files_request`, `::test_request_options_shape_and_readers`, `::test_ticks_error_order`; Requests.test "R1-05: the form loads its options from /api/requests/options" |
| R1-06 | C1.5 | `test_requests.py::test_request_flags_only_ticked_cards`, `::test_card_already_under_stop_card_409`, `::test_needs_replacement_card_can_be_ticked` |
| R1-08 | C1.5 | `test_requests.py::test_stop_tick_detail_names_selected_cards`; Requests.test "R1-08: the STOP tick reads…" |
| R1-10 | C1.1, C1.3 | `test_revision.py::test_revision_allowed_for_acting_roles`, `::test_revision_refused_for_technician_and_elf_403`, `::test_revision_hall_responsible_outside_electronics_403`; `test_positions.py::test_revision_deletes_texts_of_unread_languages` |
| R1-12 | C1.1, C1.4 | `test_confirm.py::test_confirm_role_rules_after_cut`; `test_select.py::test_confirm_tick_detail_for_new_language`; StationCards.confirm.test "R1-53: a new-language card's tick reads…" |
| R1-13 | C1.7 | `test_privacy_schema.py::test_no_night_view_route` (skipped, D-10) |
| R1-14 | C1.4 | `test_select.py::test_language_event_keeps_closed_request_closed` |
| R1-15 | C1.1, C1.4 | `test_waiting.py::test_waiting_readers` (changed); `test_select.py::test_language_event_card_listed_under_replace_paper` |
| R1-17 | C1.1 | `test_roles.py::test_station_roles_cannot_log_in`; `test_privacy_schema.py::test_station_responsible_is_role_fk_nullable` (changed) |
| R1-18 | C1.1, C1.3 | `test_session.py::test_session_row_holds_only_token_and_role`; `test_privacy_schema.py::test_no_forbidden_columns` (changed) |
| R1-19 | C1.3, C1.6 | `test_positions.py::test_no_workers_api_route_and_worker_has_no_name`; `test_questionnaire.py::test_readme_lists_questionnaire_fields_readers_retention` |
| R1-20 | C1.7 | `test_privacy_schema.py::test_no_rostered_hours_field` (skipped, D-7) |
| R1-21 | C1.7 | `test_revision.py::test_seeded_steps_follow_hint` |
| R1-23 | C1.3 | `test_positions.py::test_card_texts_follow_placed_elves`, `::test_revision_deletes_texts_of_unread_languages` |
| R1-26 | C1.7 | StationCards.test "R1-26: Print card fetches the payload then calls window.print" |
| R1-27 | C1.6 | `test_questionnaire.py::test_questionnaire_makes_no_outbound_call` |
| R1-29 | C1.6 | `test_questionnaire.py::test_questionnaire_logs_no_email_or_address` |
| R1-32 | C1.1 | `test_notes.py::test_reader_roles_read_notes_sorted`, `::test_notes_refused_for_technician_and_elf` |
| R1-33 | C1.7 | `test_report.py::test_pilot_board_at_six_stations` |
| R1-34 | C1.6 | `test_questionnaire.py::test_report_has_no_questionnaire_or_returner_count`; `test_report.py::test_report_santa_only` (changed, C1.1) |
| R1-35 | C1.7 | build.test "R1-35: the production build references no external host" |
| R1-37 | C1.1 | `test_roles.py::test_station_roles_cannot_log_in`, `::test_no_password_field`; `test_session.py::test_session_row_holds_only_token_and_role`; RolePicker.test "R1-37: a route without a session shows the role picker" |
| R1-38 | C1.1 | `test_roles.py::test_five_login_roles_in_picker_order`, `::test_role_matrix_reads`, `::test_technician_sees_only_requests`, `::test_seasonal_elf_refused_everywhere`; roles.test "R1-38: canOpen follows the five-role matrix"; Shell.test "R1-38: tabs follow the role for all five roles" |
| R1-39 | C1.1 | `test_session.py::test_logout_then_old_token_401`; Shell.test "R1-39: Log out deletes the session, forgets the token and shows the picker" |
| R1-40 | C1.7 | `test_infra.py::test_readme_lists_five_login_roles`; `test_roles.py::test_no_password_field` (skipped, D-74) |
| R1-41 | C1.6 | `test_questionnaire.py::test_questionnaire_creates_free_elf`, `::test_questionnaire_error_order`; Questionnaire.test "R1-41: …" |
| R1-42 | C1.6 | `test_questionnaire.py::test_next_code_after_largest`, `::test_email_rules_and_taken`, `::test_contact_field_mismatch_validation_error` |
| R1-43 | C1.3 | `test_positions.py::test_free_elves_order_ignores_years_language_preference`, `::test_preferred_station_shown_as_prefers`; Positions.test "R1-43: …" |
| R1-44 | C1.6 | `test_questionnaire.py::test_answers_count_santa_only`; Questionnaire.test "R1-44: Santa sees Answers so far…" |
| R1-45 | C1.6 | `test_questionnaire.py::test_no_response_contains_email_or_address`, `::test_readme_lists_questionnaire_fields_readers_retention` (skipped as a process, D-74) |
| R1-46 | C1.3 | `test_positions.py::test_positions_read_shape`, `::test_station_tile_positions_filled`; Positions.test "R1-46: …"; Hall.test "R1-46: …" |
| R1-47 | C1.3, C1.4 | `test_positions.py::test_can_place_and_can_remove_per_role`; `test_select.py::test_select_places_elf`, `::test_select_error_order` |
| R1-48 | C1.4 | `test_select.py::test_selected_elf_leaves_every_dropdown`, `::test_select_same_elf_twice_409`; `test_positions.py::test_worker_in_at_most_one_position` |
| R1-49 | C1.3 | `test_positions.py::test_free_elves_order_station_first_then_hall_station`; Positions.test "R1-49: …" |
| R1-50 | C1.3, C1.4 | `test_positions.py::test_station_languages_derived_from_placed_elves`; `test_select.py::test_remove_drops_language_keeps_status` |
| R1-51 | C1.4 | Positions.select.test "R1-51: Select opens the one-way dialog…", "R1-51: Cancel and Esc leave the position free and call nothing" |
| R1-52 | C1.6 | Questionnaire.test "R1-52: the contact note follows the choice…", "R1-52: success shows the worker code and the way chosen…"; `test_questionnaire.py::test_questionnaire_makes_no_outbound_call` |
| R1-53 | C1.4 | `test_select.py::test_new_language_sends_current_cards_to_replacement`, `::test_english_or_known_language_changes_nothing`; Positions.select.test "R1-53: …" |
| R1-54 | C1.4 | `test_select.py::test_remove_frees_elf_changes_no_card`, `::test_remove_roles`; Positions.select.test "R1-54: …" |
| R1-55 | C1.5 | `test_requests.py::test_request_flags_only_ticked_cards`, `::test_no_cards_ticked_422`, `::test_ticks_error_order`; Requests.test "R1-55: …" |
| R1-56 | C1.6 | `test_questionnaire.py::test_email_rules_and_taken`, `::test_postal_address_rules_and_repeats`, `::test_exactly_one_contact_stored_check_constraint`; Questionnaire.test "R1-56: …" |
| R1-57 | C1.7 | `test_privacy_schema.py::test_no_returner_measure_anywhere` (skipped, D-74) |
| SG-01 | C1.2 | `test_guide_read.py::test_question_out_is_english_only`, `::test_no_question_text_table` |
| SG-03 | C1.2 | `test_guide_read.py::test_search_is_english_only`; Guide.read.test "SG-03: no match … into the question box" |
| SG-05 | C1.2 | `test_guide_write.py::test_record_body_is_topic_and_question`; Guide.write.test "SG-05: one question box…" |
| SG-06 | C1.2 | `test_guide_write.py::test_answer_ignores_translation_fields`; Answer.test "SG-06: one question and one answer field in English…" |
| SG-07 | C1.2, C1.3 | `test_guide_print.py::test_sheet_blocks_from_table_or_translation_to_come`, `::test_contents_translations_only_from_table`; `test_positions.py::test_guide_languages_follow_placed_elves` |
| SG-10 | C1.1 | `test_guide_review.py::test_talk_role_scope` (changed); `::test_talk_privacy_422` (unchanged) |
| SG-11 | C1.1, C1.6 | `test_report.py::test_report_santa_only` (changed); `test_questionnaire.py::test_report_has_no_questionnaire_or_returner_count` |
| SG-12 | C1.2 | `test_guide_read.py::test_machine_translation_route_removed`, `::test_table_lookup_trailing_stop_and_question_mark`; Guide.print.test "SG-12: a missing translation prints Translation to come…" |
| SG-13 | C1.3 | `test_positions.py::test_station_languages_derived_from_placed_elves`, `::test_guide_languages_follow_placed_elves` |

Removed IDs: none.

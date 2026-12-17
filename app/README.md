# Station cards and station guide

A demo web app for North Pole Enterprises workshops: digital station cards that follow a board change (R1-01 to R1-57) and a station guide for newcomers (SG-01 to SG-14). Every hall, station and card is invented. It runs on one machine, with no external service.

## Quick start

Needs Python 3.12 with `uv`, and Node 20+ with `npm` (Node 26 needs [one setting](../HARNESS.md#prerequisites)). Clone the repo and set up both projects:

```bash
cd app/backend && uv sync
cd app/frontend && npm install
```

Seed the database, then start the API and the web app in two terminals:

```bash
cd app/backend && uv run python -m server.seed
```

```bash
cd app/backend && uv run uvicorn server.main:app --host 127.0.0.1 --port 8000
```

```bash
cd app/frontend && npm run dev
```

Open http://127.0.0.1:5173. The dev server forwards `/api` to the API on 127.0.0.1:8000.

## Demo roles

There is no sign-in and there are no names. The first screen asks for one of five roles; the role decides what you see and do. The header shows "Working as <role>" and a "Log out" button (R1-39); switching role means logging out and picking again. The roles that answer for stations (setup technician, shift lead and so on) are station data only: nobody logs in as one.

| Role | Lands on | Can do |
| --- | --- | --- |
| Santa | Halls | Superadmin: sees everything, files requests, saves and confirms cards, opens the report, picks positions, answers questionnaire |
| Halls administrator | Halls | Sees halls and cards; saves revisions and confirms paper; reads and leaves notes; guides read-only; picks positions |
| Electronics hall responsible | Electronics hall | Sees only the Electronics hall; saves and confirms cards, reads notes, keeps and prints the station guides, picks positions at Electronics |
| Electronics technician | Requests | Sees only Requests: files board change requests (R1-05, R1-55); no access to halls or stations |
| Seasonal elf | Questionnaire | Only the questionnaire (R1-41, R1-56): fills it once before the season with station experience, language and how to contact them |

**No password (R1-40):** the demo has no password and no sign-in: picking a role is all it takes. How a role is proved and who issues roles are for NPE to decide before a pilot.

**Card flow:** Pick a role and open a station to see its cards. Each card shows its status (green "Current", red "Needs update", amber "Replace the paper"), revision number and steps. When a board changes, the Electronics technician or Santa files a request with the reason and the board change details, then marks which cards changed (R1-55) and confirms the STOP card tick. The app marks only those cards as "Needs update". Santa, a halls administrator or the Electronics hall responsible edits the digital card, prints it, hangs it, and confirms the paper is in place. The card turns "Current", the request closes.

**Positions (R1-46 to R1-54):** A few days before the season, pick a role that may place elves (Santa, halls administrator, or Electronics hall responsible in Electronics) and open a station to see its empty positions. Use the questionnaire answers to place elves: each position shows how many are free, then a dropdown of free elves with their experience and language. Select one; a dialog warns if placing them brings a new language to the station (R1-53), and existing cards move to "Replace the paper". An elf in a position is no longer free; the halls administrator can remove them and they are free again.

**Station guide:** Pick `hall_responsible` and open a station guide at Electronics (the only hall with a guide in the seed). Search for a question or write a new one (topic, question in English only, D-71). Answer questions from newcomers and veterans. Print the sheet and contents page, hang them in the guide binder. At the end of the month, review the binder (confirm checked, correct an answer, or remove sheets) and record the January talk (what did the veteran say about the season, D-71).

## Tests

Run the backend and frontend test suites, the production build and a smoke check:

```bash
cd app/backend && uv run pytest
cd app/frontend && npm test
python3 harness/verify.py
```

The verify script runs all three suites and a smoke check in one command (run from the repo root). It counts passing tests per requirement ID and exits 0 only if green and every required ID has a passing tagged test.

Backend tests use `@pytest.mark.req("R1-01")` tags; frontend tests use `R1-01:` prefixes in test names.

## Configuration

**Database:** The SQLite file is named by `APP_DB_PATH` environment variable, or `app/backend/station_cards.db` when the variable is not set. Reset it at any time with `uv run python -m server.seed` from `app/backend/`.

**Ports:** The backend API listens on `127.0.0.1:8000`; the frontend dev server on `127.0.0.1:5173` and proxies `/api` to the backend.

**Production build:** `npm run build` writes the files to `app/frontend/dist/`; `npm run preview` serves them with the same `/api` proxying.

## Architecture

**Backend (`app/backend/server`):** FastAPI and SQLModel on SQLite.
- `api/` holds the routers organized by feature (halls, stations, cards, requests, notes, positions, guide, questionnaire, report).
- `domain/` holds the business rules: card statuses and transitions, position selection with language-driven card replacement, the questionnaire, privacy checks, role-based access control, guide state machine.
- `models.py` holds the SQLModel tables. `seed.py` and `seed_data.py` hold the demo data.
- Every state change (a request filed, a card updated or confirmed, a note left, an elf placed, a guide question recorded or answered) runs in one `serialized_write()` context: a process-wide lock around a `BEGIN IMMEDIATE` transaction, keeping the app consistent when run as one worker.
- Time comes from one injectable clock (UTC). Every timestamp in the API is ISO 8601 with `Z`. A month is `YYYY-MM`.

**Frontend (`app/frontend`):** Vite, React, TypeScript, Tailwind and hand-written shadcn components.
- Routes mirror the backend roles and features (halls, station cards, positions, requests, waiting list, notes, questionnaire, guide, report).
- The UI mirrors what the backend allows: role checks and business rules live in the backend, never in JavaScript.
- The token of the picked role is kept in `localStorage` under `station-cards-token`; a 401 response clears it.
- Fonts are the system stack; no external host is contacted.

**Card status flow:** Current → Needs update (request filed) → Needs replacement (card revised) → Current (paper confirmed). A new language at a station moves current cards to Needs replacement without a new revision, with a note in the history.

**Error shape:** Every error is `{"detail": "<message for people>", "code": "<UPPER_SNAKE>"}` with status 401 (no or invalid session), 403 (wrong role), 404 (unknown id), 422 (invalid input), 409 (valid input the current state rejects).

**Printing:** The browser's print function renders a print-ready page. The backend records nothing. STOP cards are never printed.

## API summary

Every endpoint except `GET /api/health`, `GET /api/roles` and `POST /api/session` requires `Authorization: Bearer <token>`.

| Method | Path | Role | Purpose |
| --- | --- | --- | --- |
| GET | `/api/health` | - | Liveness check |
| GET | `/api/roles` | - | List pickable roles |
| POST | `/api/session` | - | Create session, get token |
| GET | `/api/session` | any | Current session and role |
| DELETE | `/api/session` | any | End session |
| GET | `/api/nav` | any | Tabs and counts |
| GET | `/api/halls` | santa, halls_admin, hall_responsible | Six halls |
| GET | `/api/halls/{id}` | santa, halls_admin, hall_responsible (Electronics) | Stations in the hall |
| GET | `/api/stations/{id}` | santa, halls_admin, hall_responsible (Electronics) | Station detail with boards and cards |
| GET | `/api/stations/{id}/cards/{code}` | can see the station | Card view, status, language, history |
| GET | `/api/stations/{id}/cards/{code}/history` | can see the station | Card history |
| GET | `/api/stations/{id}/cards/{code}/print?lang=...` | can see the station | Print payload (title, steps, code, board, revision, time) |
| POST | `/api/stations/{id}/cards/{code}/revision` | santa, halls_admin, hall_responsible (Electronics) | Save new revision, increment version, status to needs_replacement |
| POST | `/api/stations/{id}/cards/{code}/confirm` | santa, halls_admin, hall_responsible (Electronics) | Confirm paper in place, status to current, close requests |
| POST | `/api/stations/{id}/cards/{code}/notes` | can see the station | Leave an anonymous near-miss note |
| GET | `/api/cards/waiting` | santa, halls_admin | Two lists: needs_update and needs_replacement cards |
| GET | `/api/stations/{id}/notes` | santa, halls_admin, hall_responsible (Electronics) | List near-miss notes with handled flag |
| POST | `/api/notes/{id}/handled` | santa, halls_admin, hall_responsible (Electronics) | Mark note as dealt with |
| GET | `/api/requests` | santa, electronics_technician | List change requests with progress |
| GET | `/api/requests/options` | santa, electronics_technician | Halls, stations, boards and cards for the request form |
| POST | `/api/requests` | santa, electronics_technician | File a board change request with ticked cards |
| GET | `/api/stations/{id}/positions` | santa, halls_admin, hall_responsible (Electronics) | Positions with free elves and language groups |
| POST | `/api/positions/{id}/select` | santa, halls_admin, hall_responsible (Electronics) | Place an elf in a position |
| POST | `/api/positions/{id}/remove` | santa, halls_admin | Remove elf from position (make them free again) |
| GET | `/api/questionnaire` | santa, seasonal_elf | Questionnaire form (empty until submitted) |
| POST | `/api/questionnaire` | santa, seasonal_elf | Submit questionnaire answers, create worker |
| GET | `/api/stations/{id}/guide?q=` | can see the station | Station guide, search by words |
| POST | `/api/stations/{id}/guide/questions` | hall_responsible | Record a new question |
| GET | `/api/guide/questions/{id}` | can see the station | Question detail for editing |
| PUT | `/api/guide/questions/{id}/answer` | hall_responsible | Save answer, mark checked, state to closed |
| POST | `/api/guide/questions/{id}/print` | hall_responsible | Print sheet and contents, state to printed |
| POST | `/api/guide/questions/{id}/confirm` | hall_responsible | Confirm sheet checked, update date |
| POST | `/api/guide/questions/{id}/shown` | hall_responsible | Count as "already in guide" (a printed question shown again) |
| DELETE | `/api/guide/questions/{id}` | hall_responsible | Remove question from binder |
| POST | `/api/stations/{id}/guide/print` | hall_responsible | Print whole guide at once |
| GET | `/api/stations/{id}/guide/talk` | can see the station | Current season's January talk |
| PUT | `/api/stations/{id}/guide/talk` | hall_responsible | Save January talk (what the veteran said) |
| GET | `/api/report` | santa | Report by hall and month: requests, notes, guide counts |

**Global error codes:** `UNAUTHENTICATED` (401), `FORBIDDEN_ROLE` (403), `HALL_NOT_FOUND`, `STATION_NOT_FOUND`, `CARD_NOT_FOUND`, `BOARD_NOT_FOUND`, `POSITION_NOT_FOUND`, `REQUEST_NOT_FOUND`, `NOTE_NOT_FOUND`, `QUESTION_NOT_FOUND`, `STATION_NOT_ASSIGNED`, `CARD_NEEDS_UPDATE`, `NO_CARDS_FOR_BOARD`, `NO_CARDS_TICKED`, `CARD_NOT_OF_REQUEST`, `CARD_ALREADY_UNDER_STOP_CARD`, `POSITION_FREE`, `EMAIL_TAKEN`, `EMAIL_INVALID`, `POSTAL_ADDRESS_INVALID`, `ELF_REQUIRED` (404 or 409 or 422).

## Troubleshooting

**Port already in use:** Kill the process holding the port or choose another with `--port` or by editing `vite.config.ts`.

```bash
lsof -ti:8000
kill <pid>
```

**Stale database:** Delete the database file and reseed:

```bash
rm app/backend/station_cards.db
cd app/backend && uv run python -m server.seed
```

**Missing toolchain:** See [Prerequisites in `HARNESS.md`](../HARNESS.md#prerequisites) (Python 3.12, Node 20+, uv and npm) and its preflight check.

**A role missing or picking the wrong landing:** Seed again (the seed creates all roles). Roles are picked from the role list at `/api/roles`.

## Stored fields and readers

What the database holds, and who can read it. Nothing records who did what: no name, author, user, shift or time of day is stored anywhere. The questionnaire's email or postal address is never returned to any screen or API; retention is until a reseed; purpose is to send working details before the season (R1-52).

| Table | Fields | Read by |
| --- | --- | --- |
| `session` | `token` (random, opaque), `role_id` (nothing else: no time of login, R1-37, R1-39) | the API, to find the role of a request |
| `role` | `id`, `label`, `can` (feature list), `hall_id` (null for roles not limited to one hall), `sort` | everyone (the role picker) |
| `station_role` | `id`, `label`, `sort` (a role that answers for stations; data only, nobody logs in as one, R1-38) | roles that may see the station |
| `hall` | `id`, `name`, `icon` (a fixed set of six) | roles that may see the hall |
| `station` | `id`, `hall_id`, `name`, `responsible_role_id` (a station role, never a person; null when none, R1-16) | roles that may see the hall |
| `board` | `id`, `code`, `name` | roles that see stations where it is used |
| `card` | `id`, `code`, `station_id`, `board_id`, `revision`, `status` (current, needs_update, needs_replacement, R1-03) | roles that may see the station |
| `card_text` | `card_id`, `language`, `title`, `steps` (one per line) | roles that may see the station |
| `worker` | `id`, `code` (ELF-nnnn, R1-42), `experience_station_id`, `years_experience`, `language`, `contact_by` (email or post, R1-56), `email` or `postal_address` (exactly one, R1-42), `preferred_station_id`; no name, hall, position or time | station of most experience, years, language and preferred station: whoever fills positions (santa, halls administrator, Electronics hall responsible, R1-47); `email` and `postal_address`: nobody in the app, no screen or API returns them (R1-45); retention: kept until a reseed; no retention rule is set; purpose: to send the elf their working details a few days before the season starts (R1-52) |
| `position` | `id`, `station_id`, `number`, `worker_id` (null while free, R1-46) | roles that may see the station |
| `card_history` | `id`, `card_id`, `revision`, `status`, `change_request_id` (null for history rows with no request), `language` (set only when an elf who reads a new language is placed, R1-53), `at` (UTC timestamp, R1-04) | roles that may see the station |
| `change_request` | `id`, `station_id`, `board_id`, `reason` (R1-55), `created_at` (UTC timestamp), `closed_at` (UTC timestamp or null, R1-09) | santa and electronics_technician only |
| `change_request_card` | `request_id`, `card_id` (the cards ticked on the request, R1-55) | read with the request |
| `language` | `code` (en, pl, uk, fr), `name`, `sort` | everyone (language selector) |
| `near_miss_note` | `id`, `card_id`, `month` (YYYY-MM, R1-32), `text`, `handled` (boolean) | santa, halls administrator, Electronics hall responsible (R1-32); no author, shift, time of day |
| `guide_question` | `id`, `station_id`, `topic`, `question` (English only, D-71), `answer`, `state` (open, closed, printed, SG-02), `checked_by_role_id` (a station role, null for open), `checked_at` (UTC date or null) | roles that may see the station; written by the hall responsible |
| `guide_ask_count` | `hall_id`, `month` (YYYY-MM), `new` and `repeat` counts (SG-05, SG-04) | santa only, in the report |
| `guide_review_talk` | `station_id`, `season` (YYYY), `changed`, `missing`, `wrong` (texts, no names, SG-10) | roles that may see the station; written by the hall responsible |

Every count leaves the system by hall and month only. No per-station, per-shift, per-elf or per-bench figure is computed or shown anywhere (R1-18, R1-34).

## What is logged

The technical log is the process output of the backend API. The uvicorn access log is switched off, so there is no line per request. The log never holds a token, a request body or a client address. No email or postal address from the questionnaire is ever logged. It holds one line when the server starts (the database file name) and, for an unhandled error, the error type and its traceback. How long the output is kept is up to whoever runs the process (R1-29).

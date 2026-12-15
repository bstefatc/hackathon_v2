# Bench Guide v3.2 — Locked Seam & API Contract

This document locks every cross-module seam between:
- **Slice 1 (Backend & SQLite):** `app/schema.sql`, `app/db.py`, `app/hollow.py`, `app/reports.py`
- **Slice 2 (PDF & Guardrails):** `app/pdf_gen.py`, `app/guardrails.py`
- **Slice 3 (ELF-Readable UI):** `app/static/index.html`, `app/static/styles.css`, `app/static/icons.js`, `app/static/app.js`
- **Integration (Server):** `app/server.py`, `app/__main__.py`

---

## 1. Python Module Contracts

### `app/hollow.py`
- `load_hollow_pages(sample_data_dir: Path) -> list[dict]`
  - Reads `hollow_page_index.csv` and `hollow_page_texts.csv` read-only.
  - Returns one dict per page that has text in `hollow_page_texts.csv` PLUS any index-only rows needed for competing-version detection.Wait: for fast SQLite import and instant search, `load_hollow_catalog(sample_data_dir: Path) -> tuple[list[dict], dict]` returns:
    - `pages`: list of dicts for all text-bearing pages (203 rows from `hollow_page_texts.csv`, left-joined to `hollow_page_index.csv`) PLUS curated index stats, OR all 9,003 pages (`9000` index + `3` missing-from-index `HOL-90000..90002`) with deterministic labels precomputed!
    - Let's lock the exact functions:
      - `classify_hollow_page(page: dict, all_pages: list[dict]) -> dict` -> returns `{"labels": list[str], "reasons": list[str], "competing_ids": list[str]}`
      - `load_hollow_records(sample_data_dir: Path) -> list[dict]` -> loads ALL index rows + text rows (9,003 total), joins `text`, computes deterministic `labels`, `reasons`, `competing_ids`. Each dict has:
        `page_id, title, space, owner, last_edited, has_text (bool), text, labels (list[str]), reasons (list[str]), competing_ids (list[str])`.
      - `summarize_hollow_stats(records: list[dict]) -> dict` -> `{"total_index": int, "total_with_text": int, "placeholders": int, "no_live_owner": int, "another_version": int}`.

### `app/db.py`
- `class BenchGuideDB`:
  - `__init__(self, db_path: Path | str, sample_data_dir: Path | None = None, hall_code: str = "ELECTRONICS")`
  - `init_db(self, seed_demo: bool = True) -> None`: creates schema from `app/schema.sql`, imports Hollow pages if `sample_data_dir` given, seeds the 9 synthetic Electronics stations (or Woodcraft stations when `hall_code == "WOODCRAFT"`).
  - `reset_demo(self) -> None`: wipes and re-seeds deterministically (clean demo reset!).
  - `get_state_summary(self) -> dict`: returns:
    ```json
    {
      "hall": {"code": "ELECTRONICS", "name": "Electronics Hall", "synthetic_notice": "Synthetic pilot data · Invented safety classification"},
      "k4_halted": false,
      "k4_reasons": [],
      "duty_roles": [{"role": "setup_technician", "active": true, "deputy_active": true}, ...],
      "counts": {
        "total_stations": 9,
        "ready": 5,
        "stop_card": 1,
        "swap_needed": 1,
        "needs_verify": 1,
        "unclassified": 1,
        "handover_actions": 2,
        "unrecovered_spares": 1
      },
      "stations": [ /* StationSummary[] */ ]
    }
    ```
  - **StationSummary shape** (used on Floor grid and Handover):
    ```json
    {
      "station_id": "ST-01",
      "name": "Soldering Bench",
      "icon": "solder",
      "area": "Bench Row A",
      "safety_class": "SAFETY",
      "floor_status": "READY", // one of: READY | STOP_CARD | SWAP_NEEDED | NEEDS_VERIFY | UNCLASSIFIED
      "issuable": true,
      "issuable_block_reason": null,
      "active_rev_code": "Rev B",
      "active_edition": 2,
      "verified_date": "2026-12-10",
      "verifier_role": "setup_technician",
      "call_role": "shift_lead",
      "hooks": [
        {"issue_id": "PI-01-H1", "spot": "Hook 1", "copy_class": "HOOK", "rev_code": "Rev B", "status": "CURRENT"},
        {"issue_id": "PI-01-H2", "spot": "Hook 2", "copy_class": "HOOK", "rev_code": "Rev B", "status": "CURRENT"},
        {"issue_id": "PI-01-S1", "spot": "Spare Tray", "copy_class": "SPARE", "rev_code": "Rev B", "status": "CURRENT"}
      ],
      "action_hint": "All hooks current",
      "attention_count": 0,
      "hollow_page_id": "HOL-02691",
      "hollow_warnings": ["another version exists"],
      "history_count": 2
    }
    ```
    Hook `status` values: `"CURRENT" | "STOP_CARD" | "STALE" | "UNRECOVERED" | "EMPTY"`.
  - `get_station_detail(self, station_id: str) -> dict`: extends `StationSummary` with:
    ```json
    {
      "...all StationSummary fields...",
      "safety_copy": "Verify board stamp before soldering, except damaged carriers which go to setup lead.",
      "policy_rev": "POL-EL-2026-1",
      "pre_checks": ["Iron tip clean and wet sponge ready", "Fume hood ON and green light lit", "Board stamp matches tray label"],
      "steps": ["Match board stamp dots against tray label.", "Place connector with key facing left.", "Solder pins and inspect joints against golden sample."],
      "subject": "Soldering connector setup",
      "mode": "SHOW",
      "hollow_page": {
        "page_id": "HOL-02691",
        "title": "Copy of How to order the soldering station",
        "owner": "u64201",
        "last_edited": "2022-04-11",
        "text": "Set the iron to 320C. Use the wet sponge.",
        "labels": ["another version exists"],
        "reasons": ["..."],
        "competing_ids": ["HOL-03587", "HOL-03914", "HOL-04170"]
      },
      "history": [
        {"edition": 2, "rev_code": "Rev B", "state": "LIVE", "verified_date": "2026-12-10", "verifier_role": "setup_technician", "change_note": "Updated Rev D two-dot stamp check"},
        {"edition": 1, "rev_code": "Rev A", "state": "WITHDRAWN", "verified_date": "2026-10-04", "verifier_role": "setup_technician", "change_note": "Initial verified bench card"}
      ],
      "open_withdrawal": null, // or {"change_id": "CHG-...", "reason": "...", "stop_card_hung": true, "pending_hooks": [...], "pending_spares": [...]}
      "unrecovered_spares": [
        {"issue_id": "PI-...", "spot": "Spare Tray", "rev_code": "Rev A", "reason": "SPARE_MISSING", "logged_week": "2026-W50"}
      ]
    }
    ```
  - Mutation methods (ALL enforce role rules + SQLite triggers; raise `ValueError` or `PermissionError` with plain human messages):
    - `classify_station(self, station_id: str, safety_class: str, actor_role: str) -> dict` (requires `quality_classifier`)
    - `link_hollow_page(self, station_id: str, hollow_page_id: str | None, actor_role: str) -> dict` (requires `setup_technician`)
    - `author_and_verify_revision(self, station_id: str, actor_role: str, payload: dict) -> dict`
      - `payload`: `{"steps": list[str], "pre_checks": list[str], "change_note": str, "hollow_page_id": str | None, "bench_run_confirmed": bool, "safety_copy_confirmed": bool, "hang_now": bool}`
      - Requires `setup_technician`. Enforces `bench_run_confirmed == True` and `safety_copy_confirmed == True`. Creates new immutable `card_version` + `edition` (`Rev A` -> `Rev B` -> `Rev C`...), marks prior `LIVE` edition `WITHDRAWN`, creates `change_strip` entry. If `hang_now` and hooks are free (or station is not safety-blocked), prints/hangs on hooks immediately; if safety station had Stop Card hung, replaces Stop Card with new verified Rev!
    - `pull_card(self, station_id: str, actor_role: str, reason: str, october_no_verifier: bool = False) -> dict`
      - Requires `shift_lead` or `setup_technician`.
      - Creates `change_event` + `withdrawal` + `takedown_item`s for active hooks & spares.
      - On `SAFETY` station: immediately sets `station.held = 1` (Stop Card exposed, blocks normal card printing!).
      - On `STANDARD` station: flags hooks as `STALE` for handover swap without halting the floor (`HAL-66`, `BRA-49`).
    - `confirm_stop_card_hung(self, station_id: str, actor_role: str) -> dict`
      - Requires `shift_lead` or `setup_technician`. Marks old safety hooks taken down & Stop Card hung so hooks are free for a technician to hang the next verified rev.
    - `confirm_hook_swapped(self, station_id: str, issue_id: str, actor_role: str) -> dict`
      - On `SAFETY` station: requires `setup_technician` to hang a new verified card (`BRA-48`, `HAL-65`).
      - On `STANDARD` station: `shift_lead` or `setup_technician` may swap stale paper at handover.
    - `log_unrecovered_spare(self, station_id: str, issue_id: str, reason: str, actor_role: str) -> dict`
      - Logs spare in `unrecovered_copy_exception` (`SPARE_MISSING`, `DRAWER_OR_APRON`, `TRANSFERRED_ROW`) so missing spare NEVER blocks hanging the new verified card on a free hook (`HAL-57`).
    - `set_role_duty_state(self, role_id: str, active: bool, deputy_active: bool, actor_role: str) -> dict`
      - Toggles `role_duty_state` so vacancy halt (`PIP-30`, `AF-R7`) can be tested & demonstrated cleanly!
    - `record_safety_breach_k4(self, station_id: str, reason: str, actor_role: str) -> dict`
      - Records a safety-station K4 breach (ONLY for `SAFETY` stations!) halting hall issuance; rejects K4 halt for `STANDARD` stations (`BRA-49`, `HAL-66`).
  - Query methods:
    - `get_handover_view(self) -> dict`: returns grouped lists: `stop_cards`, `swap_hooks`, `missing_spares`, `recent_changes` (for Change Strip).
    - `search_hollow(self, query: str = "", label_filter: str = "", text_only: bool = True, limit: int = 60) -> dict`: searches imported `hollow_page` rows cleanly, returning `{"stats": ..., "items": [...]}`.
    - `get_first_hour_walk_data(self) -> dict`: structured hall-level data for First-Hour Walk PDF (hall name, safety basics, key spots, call roles, zero personal fields).
    - `get_change_strip_data(self) -> dict`: hall changes since last season + every station's current `rev_code` and `floor_status` (for Change Strip PDF & handover check).
    - `get_weekly_report(self) -> dict`: delegates to `app/reports.py` (`build_weekly_hall_report`).

### `app/reports.py`
- `suppress_counts(counts: dict[str, int], floor: int = 5, single_unit_risk: bool = False) -> dict[str, dict]`
  - Applies Works Council `< 5` suppression AND complementary suppression so no hidden `< 5` cell can be inferred by subtracting from total (`AF-R8`, `EIR-05`, `EIR-50`).
  - If `single_unit_risk` is True (e.g., single tech or single shift), suppresses non-zero sensitive buckets as `"Protected (small unit)"`.
  - Returns per-key `{"display": str, "suppressed": bool, "raw_hidden": bool, "value": int | None}` (note: `"value"` is `None` whenever suppressed so raw numbers NEVER leak in JSON responses!).
- `build_weekly_hall_report(conn: sqlite3.Connection, floor: int = 5) -> dict`
  - Returns ONLY weekly hall-level equipment counts (zero names, zero roles, zero shifts, zero durations, zero hall-vs-hall comparison):
    ```json
    {
      "hall_code": "ELECTRONICS",
      "hall_name": "Electronics Hall",
      "snapshot_week": "2026-W50",
      "cadence": "Weekly snapshot only",
      "suppression_floor": 5,
      "council_notice": "Equipment and hall totals only. Zero elf records. Counts under 5 and complementary cells are hidden.",
      "total_stations": 9,
      "s2_coverage": {
        "verified_current": {"label": "Verified Current", "display": "Protected (<5 complement)", "suppressed": true, "value": null},
        "stop_card": {"label": "Stop Card Up", "display": "< 5 (Protected)", "suppressed": true, "value": null},
        "unchecked": {"label": "Unchecked / Pending", "display": "< 5 (Protected)", "suppressed": true, "value": null}
      },
      "history_coverage": {
        "label": "Stations with Verified History",
        "display": "7 of 9 (78%)",
        "suppressed": false,
        "value": 7
      },
      "governance_guarantees": [
        "Zero elf tables in database (AF-E3)",
        "No names, roles, shift times, or durations in reports",
        "Single-hall only — no hall-vs-hall people comparisons"
      ]
    }
    ```
  - Wait: check complementary suppression carefully! Look at the example above: if `verified_current = 5`, `stop_card = 1`, `unchecked = 3`, then BOTH `stop_card` (`1 < 5`) and `unchecked` (`3 < 5`) are suppressed, AND their sum `1 + 3 = 4 < 5`! Wait: if `verified_current = 5` is shown alongside `total_stations = 9`, someone knows `stop_card + unchecked = 4`, which is a combined count of 4 — still ambiguous between `(1,3)`, `(2,2)`, `(3,1)`, `(0,4)`, `(4,0)` — OR even stricter: if the sum of all suppressed cells `< floor`, we also suppress the smallest non-suppressed cell (`verified_current`), OR if at least 2 cells are suppressed and we want `verified_current` visible when `>= 5` and total non-verified `>= 5`? Let's make the rule crystal clear and mathematically strict:
    - Rule 1: Any cell with `0 < v < floor` is primary-suppressed (`"< 5 (Protected)"`).
    - Rule 2 (Complementary suppression): If the number of suppressed cells is `1`, OR if the sum of all suppressed cells is `0 < sum < floor`, suppress the smallest remaining non-zero cell too (`"Protected (complement)"`) so the suppressed cell(s) cannot be back-calculated to a sub-floor group from `total`!
    - Look how smart our 9-station Electronics seed can be if we want `Verified Current` to show nicely OR show complementary suppression in action:
      - Wait: if we have **10 synthetic Electronics stations** (notice `technical-solution-overview.md §1` literally says **"8–10 synthetic Electronics stations"**!!), look at the math with **10 stations**:
        - `Verified Current = 5` (`>= 5` → VISIBLE: `5`!)
        - `Stop Card = 2` (`< 5` → `< 5 (Protected)`) — e.g. `ST-04 High-Volt Burn-In` (October hold) + `ST-10 Thermal Reflow` (or `ST-06` pulled)!
        - `Unchecked / Pending = 3` (`< 5` → `< 5 (Protected)`) — e.g. `ST-05 Reject Desk`, `ST-06 Battery Tray`, `ST-09 Wire Harness`!
        - Sum of suppressed cells = `2 + 3 = 5 >= 5`!!
        - SO `Verified Current = 5` displays cleanly as `5` while `Stop Card` and `Unchecked` BOTH display `< 5 (Protected)` AND neither individual `< 5` count nor any sub-5 sum can be back-calculated from `Total = 10`!!
        - AND when you verify 1 more station (`Verified = 6`, suppressed sum = `4 < 5`), complementary suppression automatically kicks in live on screen!
      - GENIUS!! Let's use **10 synthetic Electronics stations** (`ST-01` through `ST-10`)! That hits the exact `8–10 synthetic Electronics stations` range in `technical-solution-overview.md` AND makes the Works Council math behave like a textbook privacy showcase!

### `app/pdf_gen.py`
Pure Python stdlib `%PDF-1.4` generator (zero external packages, uncompressed readable content streams or deterministic ASCII PDF text so `extract_pdf_text(pdf_bytes) -> str` can verify exact text preservation for `AF-R2`!):
- `render_bench_card_pdf(station_detail: dict) -> bytes`
  - Raises `ValueError("Printing blocked: station is not issuable")` if `not station_detail.get("issuable")`.
  - Renders A6 landscape/portrait crisp Bench Card PDF containing:
    - Large code `ST-07 · Rev C`
    - Station Name, Safety Class badge, `Verified: YYYY-MM-DD · Role: <role_label>`
    - Exact `safety_copy` verbatim (`AF-R2`)
    - `Before Switch-On` checks (`[ ] ...`)
    - Numbered `Steps` (`1. ...`)
    - `Need help? Call: <call_role>`
    - Blame-free footer: `If anything looks wrong, STOP and call the shift lead.`
- `render_stop_card_pdf(station_detail: dict) -> bytes`
  - Renders A6 bold dashed-border Stop Card PDF containing:
    - `STOP CARD`
    - Station code + name
    - Exact copy verbatim: `This station is not checked right now. Do not start it. Call the shift lead.`
    - Printed date + call role
- `render_first_hour_walk_pdf(walk_data: dict) -> bytes`
  - Renders A4 1-page universal First-Hour Walk sheet (English-only, zero personal fields, works for first-timers, moved returners, and late starters).
- `render_change_strip_pdf(strip_data: dict) -> bytes`
  - Renders A4 1-page Hall Change Strip (hall changes since last season + table of every station's current `rev_code` and hook status for shift handover comparison).
- `extract_pdf_text(pdf_bytes: bytes) -> str`
  - Deterministically extracts rendered text strings from PDFs generated by `pdf_gen.py` (used by `AF-R2` exact safety copy check).

### `app/guardrails.py`
Implements deterministic verification gates (`AF-E3`, `AF-E4`, `AF-E5`, `AF-R2`, `AF-R8`, `AF-R9`) using Python stdlib only:
- `ALLOWED_SCHEMA: dict[str, frozenset[str]]` — exact positive allowlist matching `app/schema.sql` (zero `elf` / `employee` / `worker` / `learner` tables or columns).
- `ALLOWED_VIEWS: frozenset[str] = frozenset({"issuable"})`
- `check_schema_allowlist(schema_path: Path) -> list[dict]` (`AF-E3`)
- `check_zero_ai_and_egress(app_dir: Path) -> list[dict]` (`AF-E4` — AST scan for banned AI & network egress imports + external `http(s)://` URL scan allowing only `127.0.0.1` / `localhost` / W3C SVG namespace)
- `verify_pdf_safety_copy(approved_copy: str, pdf_bytes: bytes) -> list[dict]` (`AF-R2` — exact verbatim safety clause verification)
- `run_all_guardrails(app_dir: Path, schema_path: Path) -> dict` — returns `{"ok": bool, "checks": [...], "violations": [...]}` (also exposed as a small clean "Verify Guards" read-only status modal or CLI `python -m app.guardrails` for Demo Step 6!).

---

## 2. HTTP JSON & PDF API Contract (`127.0.0.1:8765`)

All JSON responses set `Content-Type: application/json; charset=utf-8` and `Cache-Control: no-store`.
Role header: `X-Bench-Role: setup_technician | shift_lead | quality_classifier | hall_admin` (defaults to `setup_technician` if omitted; never accepts or stores personal names).

- `GET /` -> `app/static/index.html`
- `GET /static/<file>` -> static assets (`styles.css`, `icons.js`, `app.js`)
- `GET /api/state` -> `db.get_state_summary()` + `"roles": ROLES`
- `GET /api/stations/<station_id>` -> `db.get_station_detail(station_id)`
- `POST /api/stations/<station_id>/classify` body `{"safety_class": "SAFETY"|"STANDARD"}` -> `StationDetail`
- `POST /api/stations/<station_id>/link-hollow` body `{"hollow_page_id": "HOL-..."|null}` -> `StationDetail`
- `POST /api/stations/<station_id>/verify` body `{"steps": [...], "pre_checks": [...], "change_note": "...", "hollow_page_id": "...", "bench_run_confirmed": true, "safety_copy_confirmed": true, "hang_now": true}` -> `StationDetail`
- `POST /api/stations/<station_id>/pull` body `{"reason": "...", "october_no_verifier": false}` -> `StationDetail`
- `POST /api/stations/<station_id>/stop-card-hung` body `{}` -> `StationDetail`
- `POST /api/stations/<station_id>/swap-hook` body `{"issue_id": "PI-..."}` -> `StationDetail`
- `POST /api/stations/<station_id>/unrecovered-spare` body `{"issue_id": "PI-...", "reason": "SPARE_MISSING"|"DRAWER_OR_APRON"|"TRANSFERRED_ROW"}` -> `StationDetail`
- `POST /api/roles/<role_id>/duty` body `{"active": bool, "deputy_active": bool}` -> `StateSummary`
- `GET /api/handover` -> `db.get_handover_view()`
- `GET /api/hollow?q=...&label=...&text_only=1` -> `db.search_hollow(...)`
- `GET /api/report` -> `db.get_weekly_report()`
- `GET /api/guardrails` -> `guardrails.run_all_guardrails(...)`
- `POST /api/reset` -> resets demo DB and returns `StateSummary`
- `GET /api/pdf/card/<station_id>` -> `application/pdf` (409 JSON `{"error": "..."}` if blocked!)
- `GET /api/pdf/stop/<station_id>` -> `application/pdf`
- `GET /api/pdf/walk` -> `application/pdf`
- `GET /api/pdf/strip` -> `application/pdf`

Errors always return clean HTTP 400 / 403 / 404 / 409 JSON `{"error": "Plain human sentence explaining why and what to do."}`.

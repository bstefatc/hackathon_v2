open: H=0 M=4 L=5

# Review 2 (change run 1)

Scope: the REQ IDs in `## Impact` of `output/changes/change-1.md` and the files of slices C1.1 to C1.7. Outside that scope only High findings were looked for, and none were found. I read the backend domain, API and models, the frontend pages for roles, positions, questionnaire, requests, notes and shell, the change-1 tests and the README. I took the suite status (347 pytest, 157 Vitest, build and smoke passed) from `output/test-report.md` and did not re-run it.

Checked and clean: card status order and the history row on every status write; printing blocked in `needs_update` (language 422 first, then 409); equal step counts per language (revision save deletes stale texts, D-73); the R1-53 event (a language new to the station, checked before placement, moves only `current` cards, writes one history row with `language`, leaves the revision unchanged, closed requests stay closed, remove changes no card); the select check order (401, 403 role, 404, 403 hall scope, then 422/404/409); remove for santa and the halls administrator only; one-elf-one-position (unique `worker_id`); the free-elf ordering independent of years and preference; the request ticks (D-69 order, `needs_update` refused, other cards stay current, one transaction); the confirm closing a request in its own transaction; the questionnaire order (D-83), email uniqueness and address rules (the same as the prototype); no email, address or contact method in any response, log line or screen; sessions holding token and role only; no name, author, shift or time of day on any new column.

## Findings

### Medium

**F-1 | Request form keeps stale card statuses after a request is filed** (basis: ux.md Requests, "Card box | status needs_update | disabled, suffix (already under a STOP card)"; R1-55 "a card already under a STOP card cannot be ticked again"; REQ R1-55)
- File and line: `app/frontend/src/pages/Requests.tsx:36-50` and `:96-103`. The options are read once on mount. After a successful filing only the list row is added and the form is reset.
- Problem: the cards just ticked are now `needs_update`, but the boxes stay enabled, so the technician can pick the same card again. The server then answers 409 `CARD_ALREADY_UNDER_STOP_CARD`. The disabled state and the suffix shown on a later pick are wrong until a page reload. No Vitest test covers this.
- Expected: after a filing, the form's card list shows the new statuses (the just-filed cards disabled with the suffix) without a reload. A test pins it.

**F-2 | README "Stored fields and readers" table states storage that no longer exists** (basis: D-72, which makes this table the R1-45 record of what is stored and who reads it; D-71 and D-73 removed translations and `station_language`; REQ R1-45, R1-18)
- File and line: `app/README.md:152-176`.
- Problem: the table was only extended with `worker` and `position`. Its other rows are stale:
  - `guide_question_text` is listed with corrected translations, but the table was removed by D-71.
  - `station_language` is listed, but languages are derived (D-73).
  - `hall` is given a `responsible_role_id` column that the model does not have.
  - `language` is given `id`, while the columns are `code`, `name` and `sort`.
  - `card_history` names `request_id`, while the column is `change_request_id`.
  - `station_role` is missing.
- The document meant for the Works Council therefore says things that are not true about what is stored. `test_readme_lists_questionnaire_fields_readers_retention` pins only the `worker` row, so nothing fails.
- Expected: every table in the model appears with its real columns and readers, and no removed table appears. The test checks the table names against the models.

**F-3 | R1-38 "every other page sends them back" has no component-level test** (basis: R1-38 row; ux.md Shell, "A route outside the role's visibility redirects to the landing route"; D-90; REQ R1-38)
- File and line: `app/frontend/src/components/RequireRole.tsx`, `app/frontend/src/pages/NotFound.tsx`. Tests exist only for the `canOpen` table (`lib/roles.test.ts`) and for the Hall and Notes 403 redirects.
- Problem: no test fails if `RequireRole` stops redirecting, or if the technician or the seasonal elf can open `/halls`, `/report` or `/stations/:id/positions`, or if an unknown route stops redirecting for them. The backend still returns 403, so the damage is a screen that loads and shows an error.
- Expected: a test per restricted role (technician, seasonal elf, Electronics hall responsible on another hall) that opens a forbidden route and ends on that role's landing page, and one for the unknown route and `/stations/:id/workers`.

**F-4 | A request closing on a partial tick is untested** (basis: R1-09 "a request closes with its last card"; R1-55; Constitution Working rules; REQ R1-09, R1-55)
- File and line: `app/backend/tests/test_confirm.py` and `test_requests.py`. Every confirm and close test uses a request that names every card of its board. `test_request_flags_only_ticked_cards` does not confirm anything.
- Problem: `close_finished_requests` correctly looks at the request's own ticked cards. If it were changed to look at all of the board's cards at the station, no test fails, because the unticked cards are `current` in every test.
- Expected: a test with a request that ticks some of a board's cards while another card of that board stays `needs_update` or `needs_replacement` under a different request. When the last ticked card is confirmed the request closes, in the same transaction, and the other card does not hold it open.

### Low

**F-5 | Request table shows card codes as links to the technician** (basis: ux.md Requests table, "card codes as links for santa, plain text for the technician"; REQ R1-38, R1-55)
- File and line: `app/frontend/src/pages/Requests.tsx:286-294`.
- Problem: the technician can open no card page, so each link sends them back to Requests. No test covers it.
- Expected: plain text for the technician, links for Santa.

**F-6 | README prose and API summary are stale** (basis: Constitution Output layout, "README: setup, run, test, demo roles, architecture"; D-82, D-84; REQ SG-05, R1-41)
- File and line: `app/README.md:3`, `:46`, `:73-80`, `:89-130`.
- Problem:
  - Line 3 says "R1-01 to R1-36".
  - Line 46 says "question in any language" (SG-05 is now one language).
  - Architecture does not mention positions or the questionnaire.
  - The API table lists the removed `GET /api/guide/machine-translations`.
  - The API table has wrong guide paths and verbs (`POST /api/guide/questions`, `POST .../answer`, `POST .../talk`, `show-sheet`, `print-binder`).
  - The API table omits `GET /api/stations/{id}/positions`, `POST /api/positions/{id}/select`, `POST /api/positions/{id}/remove` and `GET`/`POST /api/questionnaire`.
  - The error-code list lacks the new codes.
- Expected: the README matches the routes and rules of `output/plan.md`.

**F-7 | Role picker drifts from ux.md tokens** (basis: ux.md Tokens "role buttons `rounded-xl`" and Role picker "label bold 20, border 2.5px, 5 Skeleton buttons"; REQ R1-38)
- File and line: `app/frontend/src/pages/RolePicker.tsx:51-53` and `:63-69`.
- Problem: eight skeleton buttons are drawn while loading (five roles). The buttons are `rounded-lg`, with the default label size and border.
- Expected: five skeletons, `rounded-xl`, 20px bold label, 2.5px border.

**F-8 | Dead code and duplicated checks in the new backend** (basis: review brief, code quality)
- File and line:
  - `app/backend/server/auth.py:36-44`: `require_roles` is never used.
  - `app/backend/server/domain/positions.py:58-59`: `can_place` repeats `Policy.may_read_notes` and `can_act_at`'s reader-plus-hall test; `Policy.require_placer` (`roles.py:114`) only calls `require_station`.
  - `positions.py:89` and `:119`: `select_elf` and `remove_elf` take a `role` they never read.
  - `AppError` is imported but unused in `positions.py` and `questionnaire.py`.
- Expected: one named check for "may read or place at this station"; no unused function, parameter or import.

**F-9 | Two small edges of select are untested** (basis: R1-47 order "401, 403, 404"; R1-53 "every current card"; REQ R1-47, R1-53)
- File and line: `app/backend/tests/test_select.py`.
- Problem:
  - A role that may not place (technician, seasonal elf) calling select on an unknown position id is never tried, so a 404-before-403 regression passes.
  - A new language placed at a station with no `current` card is tested only in the frontend dialog. The backend answer (`new_language` set, `cards_to_replace` 0, no history row) is not pinned.
- Expected: one test for each.

## Accepted cuts

- D-66 to D-68, D-80, D-90: five login roles, with no login as a station role. Santa, the halls administrator and the Electronics hall responsible act for stations. This is the reading of R1-38's own row.
- D-69, D-86: ticks and the options endpoint. D-70: the seed keeps the flow data and adds clean people data.
- D-71, D-81, D-82: guide in English only, translation only at print time, flat question shape.
- D-72, D-73, D-83, D-84, D-85, D-87, D-88: worker and position model, derived languages, questionnaire and positions API forms. D-75, D-76: closed requests stay closed; the tick text and its single code.
- D-74: R1-40, R1-45 and R1-57 skipped as NPE or paper-process decisions, with the guards that were built.
- D-77, D-78, D-79: questionnaire roles and count, "waiting for" copy, seed codes. D-91: dialog component.
- D-89, D-92, D-93, D-94, D-95, D-97: test-change rules and small accepted deviations from the plan's test list.
- D-96 (parked area): I checked it. Without the `vite.config.ts` transform, the production bundle contains the `radix-ui.com` documentation string from the Dialog title warning. With it, the R1-35 host grep passes. Nothing fetches the URL, so R1-35 holds. This is not a finding.
- The Notes page info copy ("Only the <station role> sees this page") is as `ux.md` specifies, even though D-68 and the R1-32 row make the readers santa, the halls administrator and the Electronics hall responsible. The copy follows the spec file.

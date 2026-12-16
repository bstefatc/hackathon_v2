open: H=1 M=4 L=7

# Review round 1

Scope: all of `app/` against the two requirement files, `output/spec/`, D-1..D-62 and the plan. Verify run used: `output/test-report.md` (green: 211 pytest, 110 Vitest, build, smoke). Tests were judged by whether they would fail if the rule broke.

Checked and clean (no finding): card status order and the forbidden transitions (409 codes and their order), printing blocked for `needs_update` (API and UI), the same step count in every language, the STOP-card tick on filing and on confirming, history rows with request ids, bells and counts computed at read time, the guide state machine (open, closed, printed and back), privacy of the schema (no name, author, shift, asker, time of day on any row except the spec'd history and session timestamps), notes readable only by the station's role (403 for everyone at a station with no role), report only by hall and month, role checks done server-side on every route, and the `{detail, code}` error shape.

## High

### F-1 No test pins that a request closes in the same transaction as its last card turning current
- Basis: R1-09 AC ("on the confirm that makes the last of its cards current, `closed_at` is set in the same transaction"); R1-04 AC (history row "in the same transaction"); Constitution Writes ("a request closes in the same transaction that makes its last card current"). Also the review check "atomicity of each state change".
- REQ: R1-09, R1-04, R1-12
- Files: `app/backend/tests/test_confirm.py:47-55` (`test_confirm_closes_request_in_same_transaction` only asserts that the close time equals the history time); `app/backend/server/domain/cards.py:117-129`; `app/backend/server/domain/requests.py:76-90`.
- Problem: the one test named for atomicity would still pass if the request were closed in a second transaction, or if a failure after the status change left the card `current` with its request open. No test forces a failure part-way through a state change (confirm, revision save, filing a request) and checks that status, revision, history rows and `closed_at` are all unchanged. The refused-call tests (`test_refused_confirm_writes_no_history`, `test_refused_save_changes_nothing`) only cover refusals raised before any write.
- Expected: a test must fail if a confirm, revision save or request filing can leave a card status, a history row and a request's closed state out of step after an error mid-change.

## Medium

### F-2 The checking role has no default in the API
- Basis: SG-06 Input ("`checked_by_role` (one of the five station roles; default: the station's role, else `setup_technician`)"); SG-06 edge case ("a station with no role defaults the checking role to `setup_technician`").
- REQ: SG-06
- Files: `app/backend/server/schemas.py:71` (`checked_by_role: str = ""`); `app/backend/server/domain/guide.py:188-189`; `app/backend/tests/test_guide_write.py:274-281` pins `""` as `INVALID_ROLE`.
- Problem: the default exists only as a preselected value in the answer form (`default_checked_by`). A save that leaves the role out is refused with 422 `INVALID_ROLE`, although the spec gives the field a default. The test checks the read default only, never a save without the field.
- Expected: a save that omits the checking role stores the station's role, or `setup_technician` where the station has none. An explicit empty or unknown value is still `INVALID_ROLE`.

### F-3 The station tile shows a per-station near-miss count
- Basis: R1-32 AC ("Counts: only in the Report, per hall and month (R1-34)"); Constitution Privacy ("Every count leaves the system by hall and month only"). D-6 and ux.md add the count, so D-6 contradicts the requirement.
- REQ: R1-32, R1-34
- Files: `app/backend/server/domain/halls.py:62-72` (`open_notes`); `app/frontend/src/pages/Hall.tsx:78-84` ("Near-miss notes: n"); decision D-6.
- Problem: the number of open notes at one station is a count by station, not by hall and month. It is shown only to the station's role, which also reads the notes, so the exposure is small, but the requirement says counts appear only in the Report.
- Expected: no per-station note number on the tile or in the hall API. The station's role can still reach the notes page (a link without a count, or a link shown for the station's role only). Decide with the orchestrator whether D-6 is amended.

### F-4 Authorization tests missing for guide removal and for hall scope of the whole-binder print
- Basis: SG-09 AC ("Role: `hall_responsible` of the hall"); SG-08 and SG-07 AC (same role line); Global auth rules (401, 403).
- REQ: SG-09, SG-08, SG-06
- Files: `app/backend/tests/test_guide_review.py:41-80` (removal tests use only the hall responsible); `app/backend/tests/test_guide_print.py:138-145`; `app/backend/server/api/guide.py:106-113`, `85-92`.
- Problem: no test calls `DELETE /api/guide/questions/{id}` as another role or without a session, and the destructive route would still pass every test if its role check were removed. Confirm is tried only as Santa. The whole-binder print is not tried as a hall responsible against a station outside Electronics (only an unknown station, 404). Saving an answer is not tried as another hall responsible either; at present only Electronics has a hall responsible, so this one needs a station route.
- Expected: a test fails if removal, confirm, whole-binder print or the answer save is allowed for a role other than the hall responsible of that hall, or without a session; the hall-scope 403 for station routes (`print` of the binder) is pinned.

### F-5 Report month boundaries and cross-month closing are untested
- Basis: R1-34 edge cases ("a request closed in a different month from its creation counts in the month of closing"; "a month appears when it has any count or is the current month"); Constitution Time (UTC month, frozen clock); skill checklist (UTC month boundary).
- REQ: R1-34, SG-11
- Files: `app/backend/tests/test_report.py:48-58`, `88-108`; `app/backend/server/domain/report.py:23-31`.
- Problem: the only closed request (R-4) is created and closed in the same month, so grouping by `closed_at` instead of `created_at` would pass every test. No test closes a request just after midnight UTC on the 1st, or checks the average over two requests closed in one month.
- Expected: a test fails if days are grouped by the month of creation, if the month of closing is taken in local time, or if two requests in one hall-month are not averaged.

## Low

### F-6 Waiting list headings differ from ux.md
- Basis: ux.md "Cards waiting" (headings "1. Update the digital card: a STOP card hangs (n)" and "2. Print the paper card and hang it in place of the STOP card (n)"); R1-15 names the split "update the card" / "replace the paper".
- REQ: R1-15
- File: `app/frontend/src/pages/Waiting.tsx:85-86` (headings "Update the card" and "Replace the paper"); `Waiting.test.tsx:30` asserts the short form.
- Problem: copy drift from ux.md.
- Expected: the panel headings read as in ux.md with the numbered prefix and the count.

### F-7 Crumb "Halls" is a link even where the role may not open it
- Basis: ux.md Shell ("a crumb is a link only if the role may open it").
- File: `app/frontend/src/pages/Guide.tsx:203`, `Answer.tsx:126`, `Review.tsx:91`, `Notes.tsx:53`, `CardEdit.tsx:63` (`Hall.tsx:34` and `StationCards.tsx:82` do it right).
- Problem: for the hall responsible, the link leads to a route that redirects away.
- Expected: one shared crumb rule: plain text where the role cannot open Halls.

### F-8 Tab counts stay stale after an action on the same screen
- Basis: R1-14 / D-43 ("Cards (n)", "Requests (n)" computed at read time); skill check "bells and counts re-read after each write".
- File: `app/frontend/src/components/Shell.tsx:27-30` (nav reloads only when the path changes).
- Problem: after filing a request on `/requests` or confirming a paper card, the tab number shows the old value until the user navigates.
- Expected: the tab counts follow the state after every successful write.

### F-9 Dead code and unclear structure
- Basis: review scope "code quality".
- Items: `app/frontend/src/pages/Placeholder.tsx` is unused, and the comment at `App.tsx:24` still refers to it; `landingFor` in `lib/roles.ts:13` is unused; `is_owner` (`domain/halls.py:99`, `types.ts:87`) is sent but never read by the UI (`can_edit` is used); `_month_key` in `domain/report.py:11` only wraps `month_of`; `require_station_role` is run twice on revision and confirm (`api/cards.py:64,74` and again in `_owned`, line 54); `domain/cards.py` calls the private `change_requests._set_status` and `guide_print.py` imports the private `_codes`; `api/notes.py:14` puts an import out of order; two blank lines in `api/guide.py:71-73`; `id="near-miss-title"` in `NoteForm.tsx:29` is unused.
- Expected: unused code removed, one place for each check, no cross-module use of private names.

### F-10 README claim contradicts its own table
- Basis: R1-30 / D-15 (README "Stored fields and readers" for the Works Council); Constitution Privacy.
- File: `app/README.md` ("no name, author, user, worker, shift, time of day or address is stored anywhere") against the table rows for `card_history` ("time of the change"), `session.created_at` and `change_request`.
- Problem: the history, request and session rows hold timestamps (required by R1-04, R1-09), so "no time of day stored anywhere" is untrue and could mislead the Council.
- Expected: the README says exactly which timestamps are stored and that none is tied to a person.

### F-11 A printed sheet can label a mixed translation "machine"
- Basis: SG-07 AC ("each translation marked machine or corrected").
- REQ: SG-07, SG-12
- File: `app/backend/server/domain/guide_print.py:32-33`.
- Problem: the label follows the answer's kind. A language whose question was corrected by hand but whose answer is still machine text prints as "machine translation".
- Expected: a block with any corrected part says "corrected translation", or the rule is stated in the spec.

### F-12 Tests coupled to implementation
- Basis: skill step 5.
- Files: `app/backend/tests/test_infra.py` scans source for import names (hence the comment in `domain/cards.py:12`); `test_report.py:110-119` checks key names with a word list; frontend tests find print output by element id.
- Problem: brittle; a rename breaks them while the rule still holds.
- Expected: tests pin behaviour (no outbound call, no per-station figure in the report body), not names.

## Accepted cuts

Cuts and simplifications that the requirements do not require, or that follow the Constitution's "Requirements vs prototype" rule. Not findings.

- D-1 (R1-06 partial, one station per request), D-2 (R1-31 review dates), D-10 (R1-13 night view), D-7, D-8, D-9 (R1-20, R1-28, R1-36, NPE decisions), D-15 (R1-30 as a README section), D-17 (R1-33 not enforced).
- D-3 (no worker list) follows R1-19, which wins over the prototype.
- D-11, D-12 (R1-24 partial, R1-21 and R1-22 not enforced): the rows say "partial" or "not enforced".
- D-13, D-14, D-22, D-26, D-28, D-31, D-44, D-46 (no external host, simplified log, hand-written shadcn, no decoration).
- D-20, D-59 (narrow privacy filter): rows say "Partly" and no stronger filter is specified. A version number such as "1.20" is refused as a clock time; same decision.
- D-34, D-53 (a malformed body gets 422 before the role check): a recorded order decision; no data leaks.
- D-18, D-19, D-23, D-32, D-36, D-37, D-38, D-39, D-40, D-41, D-42, D-47 to D-52, D-54 to D-58, D-60 to D-62: simplifications within the spec.
- D-4, D-5, D-24, D-25, D-33, D-43 tighten or settle roles and order; they do not contradict a requirement.
- D-6 is mostly accepted (note text only for the station's role, no counts for other roles); only the per-station count is raised in F-3.

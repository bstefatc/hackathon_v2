# Requirements

Working spec for the station-card flow (`R1-01` … `R1-57`) and the station guide (`SG-01` … `SG-14`). Source: the two requirement files; where a row's Prototype column records a later team change, the prototype's behaviour is built and a D-n in `output/DECISIONS.md` marks it. Finding IDs (`HAL-51`) are citations. A section touched by change 1 carries a `**Change:** 1` line.

## Global rules (apply to every ID below)

- **Auth:** every `/api` call except `GET /api/health`, `GET /api/roles` and `POST /api/session` needs `Authorization: Bearer <token>`; none or unknown token: 401 `UNAUTHENTICATED`. Wrong role: 403 `FORBIDDEN_ROLE`. Unknown id: 404 `HALL_NOT_FOUND`, `STATION_NOT_FOUND`, `CARD_NOT_FOUND`, `BOARD_NOT_FOUND`, `REQUEST_NOT_FOUND`, `NOTE_NOT_FOUND`, `QUESTION_NOT_FOUND`, `ROLE_NOT_FOUND`, `POSITION_NOT_FOUND`, `ELF_NOT_FOUND`. Malformed body: 422 `VALIDATION_ERROR`. Every error body is `{"detail": "<message for people>", "code": "<CODE>"}`.
- **Check order on writes:** 401, 403 (role), 404, 422 (input), 409 (state). Exceptions are stated per ID.
- **Roles (D-66):** five login roles: `santa`, `halls_administrator`, `hall_responsible` (the Electronics hall responsible; Electronics only), `electronics_technician`, `seasonal_elf`. A **station role** is one of the five responsible roles a station's data names (`setup_technician`, `shift_lead`, `quality_technician`, `repair_technician`, `intake_technician`): station data only, nobody logs in as one. "The station's role" = the station's responsible role. Matrix in `domain.md`.
- **Privacy:** no author, user or worker name on any row; sessions hold a token and a role only, no time of login (R1-37); the questionnaire's email or postal address is stored (R1-42) but no API response or screen returns it (D-72); counts leave by hall and month only (R1-18, R1-32, SG-11).
- **Time:** UTC; month = `YYYY-MM`; API timestamps ISO 8601 with `Z`; one injectable clock.
- **Writes:** one `serialized_write()` per state change.
- **Trim:** free text is trimmed before length checks.

---

## R1-01
**Requirement:** NPE is held as hall → station → position with no factory record. Each station has its own boards and each board its own cards. Each position holds at most one elf (R1-46). **Priority:** Must. **Status:** built; changed by change 1 (positions replace D-3's language set).
**Change:** 1
**Acceptance:**
- Six halls and their stations are listed (seed: Electronics 9, Woodcraft 3, Textiles 3, Books & Games 3, Assembly & Wrapping 3, Repair & Refurbish 3).
- A station belongs to exactly one hall; station names are unique within a hall.
- A station has positions numbered 1…n (seed: 58 in all, counts in `domain.md`); (station, number) is unique; a position holds at most one elf (R1-46, R1-48).
- A board (code, name) can have cards at many stations: seeded EL-03 has cards at six Electronics stations; each card belongs to one station and one board.
- A station's languages are never stored: they are derived from the elves in its positions (R1-50, D-73).
- No entity "factory". No API creates, renames or deletes halls, stations, positions, boards (D-23).
**Preconditions:** seed run. **Edge cases:** a hall with no stations shows "No stations."; a station with no positions shows "Positions: 0 of 0 filled". **Errors:** unknown hall 404 `HALL_NOT_FOUND`.

## R1-02
**Requirement:** Every card has a code, a board, a station, a revision number, a status and numbered steps. **Priority:** Must. **Status:** built.
**Acceptance:**
- Card fields: `code` (unique, e.g. `K-014`), `title` (per language), `board`, `station`, `revision` (integer, starts at 1, never decreases), `status`, `steps` (ordered, numbered from 1, per language), sample image placeholder.
- The card screen shows the code, board code and name, "Revision n" and the status badge; steps are numbered 1…n.
- Seeded codes: K-014, K-015, K-021, K-116 (Flashing, EL-01 "Flash the controller") and generated `K-100…` upward for the rest as in the prototype (`K-<nextCard>`).
**Edge cases:** a card with one step; long step text wraps. **Errors:** unknown code 404 `CARD_NOT_FOUND`; a code that belongs to another station than the URL's station 404 `CARD_NOT_FOUND`.

## R1-03
**Requirement:** Status is exactly one of three: current, needs update, paper to replace. **Priority:** Must. **Status:** built.
**Acceptance:**
- API values `current`, `needs_update`, `needs_replacement`; labels "Current", "Needs update", "Replace the paper card"; badge classes green / red / amber.
- Any other value is impossible (check constraint); transitions in `domain.md`.
- Only the transitions in the table of `domain.md` succeed; others return 409 (see R1-10, R1-12).
**Edge cases:** an unknown status in a write is refused by the check constraint (never reachable through the API); a card is never in two statuses at once.

## R1-04
**Requirement:** Every status change is written to the card's history with revision, time and request; no person. **Priority:** Must. **Status:** built; extended by R1-53.
**Change:** 1
**Acceptance:**
- A history row is written, in the same transaction, on: request flags the card (`needs_update`, request id), revision saved (`needs_replacement`, latest open request containing the card or none), paper confirmed (`current`, same rule), and a new language arriving at the station (`needs_replacement`, no request, `language` set, R1-53).
- Row = card, revision, status, request (nullable), language (nullable), `at`. No user, role or session on the row.
- `GET` history returns newest first; equal times: later row first. Screen columns: When, Revision, Event, Request. Event copy: `current` "Current (paper in place)"; `needs_update` "Board changed, STOP card hangs"; `needs_replacement` "New revision, paper waiting to be replaced"; a row with a language "New language at the station (<Language>), paper waiting to be replaced". Request column "R-n" or "—".
- Seed: every card has a first row "current", revision 1, at now−85d+1h (prototype 2026-09-20 10:00); K-014, K-015 and R-4's card keep the rows `domain.md` lists.
**Edge cases:** a card never changed shows its one row; a removal of an elf writes no row (R1-54). **Errors:** none new.

## R1-05
**Requirement:** Anyone in an agreed role can file a change request for a board, saying what changed. **Priority:** Must. **Status:** built (D-69: agreed roles are `electronics_technician` and `santa`; supersedes D-5 for filing).
**Change:** 1
**Acceptance:**
- Input: `station_id`, `board_id`, `card_ids` (the ticked cards, R1-55), `reason`, `stop_card_hung`. Result: request `R-<id>` with created time; the response lists the flagged (ticked) cards.
- `reason` shorter than 5 characters: 422 `REASON_TOO_SHORT` ("Describe what changed (a few words at least).").
- The station has no card for the board: 409 `NO_CARDS_FOR_BOARD` ("This station has no cards for this board.").
- Card rules and the STOP tick: R1-55, R1-08. Validation order: 404s, reason, no cards for the board, then the R1-55 checks, then the tick (listed in R1-55).
- Other roles (`halls_administrator`, `hall_responsible`, `seasonal_elf`): 403 `FORBIDDEN_ROLE`.
- The list of requests and the form options (`GET /api/requests`, `GET /api/requests/options`: halls with their stations, each station's boards with that station's cards and their statuses) are readable by `santa` and `electronics_technician` only; `halls_administrator`, `hall_responsible`, `seasonal_elf`: 403. The technician sees every hall in the options (D-69).
- Seed requests: R-1 (EL-01 at Soldering), R-5 (EL-01 at Flashing), R-2 (EL-02 at Soldering), R-3 (EL-04 at Board repair), R-4 (WC-01 at Cutting, closed); next id 6 (D-70). Texts as in `domain.md`.
**Edge cases:** reason of 5 spaces is too short; very long reason wraps; a malformed body from any role is 422 `VALIDATION_ERROR` first (D-53). **Errors:** above.

## R1-06
**Requirement:** A request marks every card for the board on every station and hall as needing an update. **Priority:** Must. **Status:** partial (D-1, R1-55): one request flags the ticked cards of one board at one station.
**Change:** 1
**Acceptance:**
- A request flags exactly the ticked cards of the named board at the named station (status `needs_update`, one history row each).
- The board's unticked cards at that station stay as they are. Other stations' cards for the same board are unchanged and nothing warns about them.
- A card already in `needs_update` cannot be ticked again (R1-55, D-69); a card in `needs_replacement` can (it returns to `needs_update`).
- Seed consequence: one Glowbot (EL-03) revision needs six requests (R1-33).
**Edge cases:** a board with cards at only some stations flags only the named station; a station with no card for the board: 409 `NO_CARDS_FOR_BOARD` and nothing is flagged; a refused request flags nothing.

## R1-07
**Requirement:** An out-of-date card cannot be printed. **Priority:** Must. **Status:** built.
**Acceptance:**
- The print operation for a card in `needs_update` fails: 409 `CARD_NEEDS_UPDATE` ("Printing is not available: first update the card for the new board.").
- For `current` and `needs_replacement` it returns the print payload (title and steps in the chosen language, code, board, station, revision, print time) and records nothing.
- The UI disables "Print card" for `needs_update` and shows the same sentence in red under the buttons.
**Edge cases:** the card changes to `needs_update` between page load and print: the API answers 409 and the UI shows the message.

## R1-08
**Requirement:** When a board changes, the technician who changes it takes down at once each card the change affects (R1-55) and hangs a STOP card in its place ("do not guess, ask"), on every station; a STOP card names no role; never an empty hook. **Priority:** Must. **Status:** built (D-18).
**Change:** 1
**Acceptance:**
- The request form shows a large red tick box "STOP card hung in place of each selected card, at every position"; the button "Board replaced" is hidden until it is ticked and hides again if the tick is removed.
- The server refuses a request without `stop_card_hung: true` (R1-05): 422 `STOP_CARD_TICK_REQUIRED` ("Tick that a STOP card hangs in place of each selected card at every position.").
- A card in `needs_update` shows the note: heading "The board changed: a STOP card hangs at the positions", then "Board <code>, request <R-n>: <reason>" and "Update the card so the STOP card can be replaced with the new one."
- No station is marked hazardous; no STOP-card print exists; the app never prints a STOP card; the STOP card names no role.
**Edge cases:** the card has no open request (flagged data only): the note omits the request part; unticked cards of the board get no STOP card and no note.

## R1-09
**Requirement:** A request closes by itself once every card it flagged is current. **Priority:** Must. **Status:** built.
**Acceptance:**
- A request stores the cards it flagged. It is open while any of them is not `current`.
- On the confirm that makes the last of its cards current, the request's `closed_at` is set in the same transaction.
- A request listing shows "Open" (amber badge) or "Closed" (green badge) and progress "1. Board changed, STOP cards up", "2. Updated a/n" (cards no longer `needs_update`), "3. Paper replaced a/n" (cards `current`).
- If a card of a closed request is later flagged again, the closed request stays closed.
**Edge cases:** one confirm closes several requests that contain the same cards.

## R1-10
**Requirement:** The role that answers for the station writes the new revision; saving raises the revision number. **Priority:** Must. **Status:** built, role rule D-67 (supersedes D-4's role part).
**Change:** 1
**Acceptance:**
- Input: `steps` for every station language (`{ "en": [...], ... }`; station languages are R1-50). Saving sets `revision = revision + 1`, `status = needs_replacement`, writes a history row.
- Allowed from `current`, `needs_update` and `needs_replacement`.
- Nobody logs in as a station's responsible role (R1-38), so the roles that act for the station are `santa`, `halls_administrator` and `hall_responsible` (Electronics stations only) (D-67). `electronics_technician`, `seasonal_elf`: 403 `FORBIDDEN_ROLE`; `hall_responsible` at a station outside Electronics: 403.
- Station has no responsible role: 409 `STATION_NOT_ASSIGNED` ("No responsible is assigned to this station, so its cards cannot be updated.").
- Lines are trimmed and empty lines dropped. English empty: 422 `ENGLISH_STEPS_EMPTY` ("The English instruction cannot be empty."). A station language missing from the input or a language the station does not read: 422 `LANGUAGE_MISMATCH`.
- Step counts differ from English: 422 `STEP_COUNT_MISMATCH` ("Every language must have as many steps as the English (n).").
- On save, stored texts of languages the station does not read are deleted, so no stored text has a different step count from the English (D-73).
- The edit form shows the D-12 hint and one textarea per station language, one step per line, prefilled with the current steps.
**Check order:** 401, 403 role, 404 station/card, 403 hall scope, 409 `STATION_NOT_ASSIGNED`, then the 422s.
**Edge cases:** two saves in a row raise revision twice; failure keeps the typed text; a station that reads English only shows one textarea; a revision saved while the card waits for a new language (R1-53) clears the new-language marker.

## R1-11
**Requirement:** A new revision can be printed as soon as it is saved. **Priority:** Must. **Status:** built.
**Acceptance:** after the save, status is `needs_replacement` and the print operation succeeds (R1-07) with no extra step, approval or wait. The card shows the note headed "Print revision n and replace the paper card" (copy in ux.md).
**Edge cases:** the revision is saved while the card is `needs_replacement` already: it stays printable and the revision rises again; print right after a failed save prints the old revision (nothing changed); a save refused by validation leaves status and revision as they were.

## R1-12
**Requirement:** The replacement is confirmed by hand, only after the new revision is saved, and only with a tick that the old card is gone from every position; one step. **Priority:** Must. **Status:** built (D-67 for the role, D-76 for the tick copy).
**Change:** 1
**Acceptance:**
- Confirm works only on `needs_replacement`; result `current`, history row, requests closed per R1-09, in one call.
- Card is `needs_update`: 409 `CARD_NOT_UPDATED` ("Update the digital card before confirming the paper replacement."). Card is `current`: 409 `CARD_NOT_AWAITING_PAPER`.
- No tick: 422 `STOP_CARD_REMOVAL_TICK_REQUIRED` ("Tick that the STOP card is taken down at every position and the new card hangs."). When the card waits because a new language arrived (R1-53) the detail reads "Tick that the card in every language of the station hangs at every position." (same code).
- Role rules as R1-10 (403 roles and hall scope, 409 `STATION_NOT_ASSIGNED`).
- UI: checkbox label "STOP card taken down at every position, the new card hangs" (the STOP card hung in place of the old card, so the old card is gone), or "The card in every language of the station hangs at every position" for a new-language card; button "Confirm replacement"; shown only for `needs_replacement` and only to roles that may confirm.
**Check order:** role, 404, hall scope, 409 `STATION_NOT_ASSIGNED`, 409 state, then tick 422 (state before tick, so the screen never asks to tick on a card that cannot be confirmed).
**Edge cases:** two confirms in a row: the second gets 409 `CARD_NOT_AWAITING_PAPER`; a confirm that makes the last card of two requests current closes both; a confirm refused (role, state, tick) changes nothing and writes no history row.

## R1-13
**Requirement:** The night shift sees which cards changed during the day. **Priority:** Should. **Status:** skipped (D-10).
**Change:** 1

## R1-14
**Requirement:** Each hall bell shows the number of its open board requests; each station bell the number of its cards not current. **Priority:** Must. **Status:** built.
**Change:** 1
**Acceptance:**
- Hall bell (red) = open requests whose station is in the hall (computed at read time). Station bell (red) = its cards with status ≠ `current`, including cards sent to paper replacement by a new language (R1-53). Zero: no bell.
- Seed (D-70): Electronics hall bell 4 (R-1, R-2, R-3, R-5 are open). Station bells: Soldering 2 (K-015 `needs_replacement`, K-021 `needs_update`), Flashing 1 (K-116 under R-5), Board repair 3 (EL-04 cards under R-3); all others 0. Woodcraft 0 (R-4 closed).
- Bells have tooltips "Cards need to be updated" and accessible name "Cards need to be updated: n". A yellow bell shows open guide questions (SG-14).
- A hall bell counts a request once even if it flagged several cards.
**Edge cases:** a closed request is not counted, and stays closed when one of its cards later goes to paper replacement for a new language (D-75), which raises the station bell only; a request whose cards are all current but `closed_at` unset cannot exist (R1-09); a hall with no stations or a station with no cards shows no bell; counts above 99 are shown in full.

## R1-15
**Requirement:** One list shows every card waiting for action across the factory, split into "update the card" and "replace the paper", with station and role. **Priority:** Must. **Status:** built.
**Change:** 1
**Acceptance:**
- Two tables: `needs_update` cards and `needs_replacement` cards, each with Card (link), Board code, Where ("Hall › Station"), Responsible (the station's role or red "not assigned"), Revision. Counts in the headings.
- Empty copy: "Every digital card matches its board." and "No paper card is waiting to be replaced."
- Readable by `santa` and `halls_administrator`; `hall_responsible`, `electronics_technician`, `seasonal_elf` get 403 (the tab is hidden).
**Edge cases:** both lists empty: both empty texts show; a card at a station with no role shows red "not assigned"; the lists are not paged; long hall or station names wrap; a card that waits for a new language is listed under "replace the paper".

## R1-16
**Requirement:** A station with no role shows "not assigned" and its cards cannot leave "needs update". **Priority:** Must. **Status:** built, enforced (D-4).
**Acceptance:**
- Station tile: red "No responsible assigned"; card list: red "not assigned"; notes page: the notice "No responsible assigned / Nobody reads these notes."
- Revision save and confirm at such a station: 409 `STATION_NOT_ASSIGNED`.
- Seed: Lathe, Stuffing, Ribbons and bows have no role.
**Edge cases:** a request can still be filed at such a station; it stays open and counts in the report's "open requests with no role".

## R1-17
**Requirement:** Whoever answers for a station is a role, never a named elf. **Priority:** Must. **Status:** built.
**Change:** 1
**Acceptance:** `Station.responsible_role_id` references one of the five station roles only; no name column exists anywhere; displayed as "Responsible: <role label in lower case>". The station roles are data: none of them is a login role (R1-38).
**Edge cases:** a station with no role stores null, never an empty string; a role id that is not one of the five station roles cannot be stored.

## R1-18
**Requirement:** Nothing records which elf read, printed, confirmed or followed a card; no count per bench, shift or elf. **Priority:** Must. **Status:** built.
**Change:** 1
**Acceptance:**
- No table or log has a user, name, author, shift, bench or per-card read/print counter. Print and read operations change nothing.
- Sessions hold only `token` and `role_id` (R1-37).
- A test inspects the schema for forbidden column names (`user`, `author`, `name` on every table that is not hall, station, board, language or a role table, `shift`, `bench`, `asker`, `login_at`, `created_at` on `session`). The `worker` and `position` tables are allowed with exactly the columns of `domain.md` (D-72).
**Edge cases:** a print or read call made twice leaves every table unchanged; the session token is the only per-visit record and carries no name or time; an extra column added to a table fails the schema test.

## R1-19
**Requirement:** No data from ElfHR. (The earlier "no list of elves and no surveys" was withdrawn for the questionnaire, R1-41 to R1-45.) **Priority:** Must. **Status:** built; supersedes D-3.
**Change:** 1
**Acceptance:** no ElfHR call, import, file or configuration; every elf comes from the questionnaire (R1-41) or the seed (invented). The conditions that moved to R1-45 are met by D-72 (no name; email and postal address never returned) and the README.
**Edge cases:** a request to a removed workers route returns 404 (no API route `/api/.../workers` exists; the UI route `/stations/:id/workers` redirects to positions, R1-46); a worker row never holds a name.

## R1-20
**Requirement:** The confirming role has rostered hours outside October and the say to pull a wrong card. **Priority:** Should. **Status:** skipped (D-7).
**Change:** 1

## R1-21
**Requirement:** A card says how to check a board's marking, never what a revision means or whether a board is a reject. **Priority:** Must. **Status:** partial (D-12).
**Change:** 1
**Acceptance:** the edit form shows the hint of D-12; seeded steps follow it (first step "Check the <code> (<name>) marking").
**Edge cases:** text that breaks the rule (for example a step saying a board is a reject) is saved unchanged; the hint is the only guard (D-12).

## R1-22
**Requirement:** Anything that can hurt someone points to a person. **Priority:** Must. **Status:** partial (D-12).
**Acceptance:** hint shown on the edit form; seeded cards end with "…call the station's responsible"; no backend check.
**Edge cases:** a step with a hazard but no pointer to a person is saved unchanged (not enforced); a card whose last step does not name the responsible is still valid.

## R1-23
**Requirement:** Every language of a card has the same number of steps as the original. **Priority:** Must. **Status:** built (D-11, D-73).
**Change:** 1
**Acceptance:**
- A card is shown in every language of its station (R1-50: English first, then Polski, Українська, Français as read by the placed elves; tabs only for those languages; none when English only).
- The same-steps rule is enforced on save (R1-10, `STEP_COUNT_MISMATCH`); a stored non-English text never has a different step count from the English (texts of languages the station no longer reads are deleted on save, D-73).
- A language with no stored text, or text equal to the English, shows the English steps with the label "Machine translation" (simulated; nothing is called).
- The title is shown in the tab language when stored, else English.
**Edge cases:** French at Board intake has no seeded text: shown as English, labelled machine translation, once a French elf is placed.

## R1-24
**Requirement:** A translation goes up only after a reader has checked it, with the dated original beside it. **Priority:** Should. **Status:** partial (D-11).
**Acceptance:** a printed non-English card whose text is a machine translation carries the line "Machine translation (not checked by a reader)" under the title; the English print carries the dated original (revision and print date in the code line and foot). No reader step, no approval state.
**Edge cases:** a card whose language text equals the English is labelled machine translation although a person typed it (equality is the test, D-11); the English print has no machine-translation line; a French print at a station without French is not offered.

## R1-25
**Requirement:** The printed card is readable with gloves at arm's length and shows its code, revision and print date. **Priority:** Must. **Status:** built.
**Acceptance:**
- `@media print` shows only the print area: 3 px black border, title 22 pt, code line, steps 16 pt numbered, foot "Printed <date time UTC>. It hangs until a new revision arrives. Take the old card down and throw it away."
- Code line: `<code> · <board code> · <station> · Revision <n>`.
- Language = the language tab selected on screen.
- Nothing from the app shell is printed.
**Edge cases:** a long title or step wraps inside the border and may run to a second page; a card with many steps keeps the 16 pt size; printing a `needs_update` card is blocked (R1-07) so a stale card never reaches paper; the language is the tab selected at the moment of print.

## R1-26
**Requirement:** The tool runs in the hall office; the bench gets paper only (no screens or phones at stations). **Priority:** Must. **Status:** built.
**Change:** 1
**Acceptance:** one web app; printing is the browser's print (`window.print`); no device, phone or screen assumption at stations; the app never talks to a printer.
**Edge cases:** no print dialog is available (browser blocks it): the user sees the browser's own message, the app shows nothing extra; the screen works at 390 px width though no device is assumed.

## R1-27
**Requirement:** Touches no core system (FORGE, ElfHR, LISTA, StockKeeper) and needs no change during the season freeze. **Priority:** Must. **Status:** built.
**Change:** 1
**Acceptance:** no integration code or configuration for them; backend makes no outbound network call (the questionnaire sends no email and prints no letter, R1-52).
**Edge cases:** the backend is started with no network: every operation still works; a configuration key for any of the four systems is ignored if present (none is read).

## R1-28
**Requirement:** Before a pilot NPE names hosting, January care and owner. **Priority:** Should. **Status:** skipped (D-8).

## R1-29
**Requirement:** Any technical log holds nothing that points to an elf, is kept briefly, and is written down for the Council. **Priority:** Should. **Status:** partial (D-14).
**Change:** 1
**Acceptance:** access log disabled; no token, body, email, postal address or client address logged; README lists what is logged.
**Edge cases:** an unhandled error logs the exception type and stack but not the request body or token; startup with the log level raised still logs no access line.

## R1-30
**Requirement:** The Works Council sees stored fields, readers and design before launch. **Priority:** Should. **Status:** skipped (D-15); README has "Stored fields and readers".

## R1-31
**Requirement:** Every card carries a next-review date. **Priority:** Should. **Status:** skipped (D-2).

## R1-32
**Requirement:** Anyone can leave an anonymous near-miss note on a card; it keeps the card and month only; only the station's role reads the text; counts leave by hall and month. **Priority:** Should. **Status:** built; readers differ from the requirement (D-68, supersedes D-6, D-37), as the row records: nobody logs in as a station's role.
**Change:** 1
**Acceptance:**
- Leave a note: input `text`. Stored: card, month (UTC `YYYY-MM` from the clock), text, `handled=false`. Nothing else (no time, shift, author).
- Under 10 characters: 422 `NOTE_TOO_SHORT` ("Describe briefly what happened (a few words at least)."). Text naming a clock time or a shift (D-20 pattern): 422 `NOTE_NAMES_TIME_OR_SHIFT` ("Do not give a time or a shift: the note must be anonymous."); the typed text stays in the box.
- Success copy: "Note left. Thank you."
- Who may leave a note: every role that can see the card's station (`santa`, `halls_administrator`, `hall_responsible` in Electronics). `electronics_technician`, `seasonal_elf`: 403.
- Read notes of a station and mark one handled: `santa`, `halls_administrator`, `hall_responsible` (Electronics stations only; elsewhere 403); `electronics_technician`, `seasonal_elf`: 403. A station with no role: 403 for everyone (nobody reads these notes, R1-16). Result: month, card code and title, text, handled; sorted unhandled first, then newest month first. No per-station count leaves the API (D-63).
- Mark handled: result `handled=true`; repeating is a no-op 200. Handled notes are greyed and labelled "dealt with".
- Counts: only in the Report, per hall and month (R1-34).
- Seed: four notes as in the prototype (three open, "Mark the blank" handled), months relative to the clock (now−1, now, now−1, now−2 months).
**Edge cases:** a note on a card of a station the caller cannot see: 403; the notes link on a station tile shows only to roles that may read the notes and only when the station has a role.

## R1-33
**Requirement:** The first pilot covers Glowbot-board Electronics stations, February to August. **Priority:** Should. **Status:** partial (D-17).
**Change:** 1
**Acceptance:** seed has EL-03 "Glowbot panel" cards at Component fitting, Soldering, Flashing, Module assembly, Calibration, Board repair, so one Glowbot revision needs six requests (R1-06).
**Edge cases:** a pilot station list is not enforced: other boards and halls work the same; deleting the seed and re-running it restores the six stations.

## R1-34
**Requirement:** The tool produces, by hall and month only, the counts the measures need. **Priority:** Should. **Status:** built (D-16).
**Change:** 1
**Acceptance:**
- Report operation readable by `santa` only (others 403).
- Per hall: "Stations with a role" (`x of y`), "Open requests with no role", per month "Days from request to paper replaced, average" with "(n requests)" or "—", and per month "Notes <month>".
- A request's days = `closed_at − created_at` in days, one decimal, grouped by the UTC month of `closed_at`.
- Seed check: Woodcraft shows 2.1 days for R-4 in the month of its close (now−25d).
- Note: "Hall and month only. No figure per position, shift or elf. Who confirmed a card or left a note is not stored. No minimum group size is set yet: that is for the Elf Works Council to decide."
- No per-station, per-bench, per-shift or per-person figure exists in any response. The report has no returner count and no questionnaire count (R1-57, R1-44).
**Edge cases:** a hall with no closed request in a month shows "—" for days; a month with zero notes shows 0; a hall with no stations shows "0 of 0"; a month appears when it has any count or is the current month; a request closed in a different month from its creation counts in the month of closing.

## R1-35
**Requirement:** Runs in the North Pole data centre or a hall office PC and sends nothing to an outside service. **Priority:** Must. **Status:** built (D-13).
**Change:** 1
**Acceptance:** the built frontend references no external host (fonts, scripts, images, analytics); a test greps `dist/` for `http://` / `https://` hosts other than `localhost`/XML namespaces.
**Edge cases:** a dependency that loads a font or script from a CDN fails the grep test; the page works with no network after the files are served; the `xmlns` URLs of SVG are allowed.

## R1-36
**Requirement:** Under EUR 50,000 and budget owner named. **Priority:** Should. **Status:** skipped (D-9).

## R1-37
**Requirement:** Nothing opens before a role is picked on a login page. The tool keeps only the role, never the name of the elf who logged in, and no time of login. **Priority:** Must. **Status:** built; no password (demo).
**Change:** 1
**Acceptance:**
- `POST /api/session {"role_id"}` creates a `Session` row with `token` and `role_id` only (no time, name, address, user agent) and returns `{token, role}`. Unknown role id: 404 `ROLE_NOT_FOUND`; missing: 422 `VALIDATION_ERROR`; a station role id (for example `setup_technician`): 404 `ROLE_NOT_FOUND`. No password field exists.
- Every other `/api` call (except health, roles) without a valid token: 401 `UNAUTHENTICATED`.
- The UI shows nothing but the role picker until a session exists; every other route redirects to it (screen in `ux.md`).
- Tokens do not expire (D-39); they end on logout (R1-39) or a reseed.
**Edge cases:** picking a role while a session exists starts a new session (the client first deletes the old one); the session row has no timestamp, so a test lists its columns: `token`, `role_id`.

## R1-38
**Requirement:** Five login roles; the role decides what opens. **Priority:** Must. **Status:** built (D-66).
**Change:** 1
**Acceptance:**
- `GET /api/roles` returns five objects `{id, label, can}` in this order: `santa` "Santa" ("Superadmin: sees everything"); `halls_administrator` "Halls administrator" ("Sees halls and cards; selects elves for positions and removes them"); `hall_responsible` "Electronics hall responsible" ("Sees only the Electronics hall; fills its positions and keeps its station guides"); `electronics_technician` "Electronics technician" ("Changes boards and files board requests: sees only requests"); `seasonal_elf` "Seasonal elf" ("Fills in the questionnaire before the season").
- Landing route after login: `santa`, `halls_administrator` `/halls`; `hall_responsible` `/halls/1`; `electronics_technician` `/requests`; `seasonal_elf` `/questionnaire`. Any page outside the role's visibility redirects there; the API answers 403 `FORBIDDEN_ROLE`.
- **Santa:** everything, including filing requests, selecting and removing elves, saving revisions and confirming cards (D-67), the Report, the Cards list and the questionnaire with its count. The guide is read-only for Santa: only the hall responsible writes it.
- **Halls administrator:** halls, halls' stations, cards, positions, notes, guides (read), Cards list; selects and removes elves at any station; leaves and reads notes; saves revisions and confirms cards (D-67). No Requests, Report, questionnaire or guide writes.
- **Hall responsible:** only the Electronics hall and its stations (cards, positions, notes, guide with writes); selects elves at Electronics stations but cannot remove; no `GET /api/halls` list (403), Cards list, Requests, Report or questionnaire.
- **Electronics technician:** only the Requests tab and its API (R1-05, R1-55); everything else 403 and redirected to `/requests`.
- **Seasonal elf:** only the questionnaire (R1-41); everything else 403 and redirected to `/questionnaire`.
- The stations' data still names their own responsible roles (R1-17); nobody can log in as one.
**Edge cases:** the full matrix is in `domain.md`; a station route for a hall the role cannot see redirects to the landing route; an unknown route shows "Not found" with link "To the halls" (or, for a role with no Halls page, redirects to the landing route).

## R1-39
**Requirement:** A "Log out" button beside the role in the header ends the session and goes back to the login page; switching role only by logging out. **Priority:** Must. **Status:** built.
**Change:** 1
**Acceptance:**
- The header shows "Working as <role label>", the role's `can` text and a "Log out" button; there is no role list or select in the header.
- "Log out": `DELETE /api/session` (204 or 200), the client forgets the token, the role picker shows. The old token then gets 401 `UNAUTHENTICATED`.
- The header's tabs and role block are hidden on the role picker.
**Edge cases:** logging out with a token that is already unknown: 401, and the client still clears its token and shows the picker; a hall-office PC keeps no role after logout (nothing is stored but the token key, which is removed).

## R1-40
**Requirement:** Before a pilot NPE names how a role is proved at login, and who gives each role. **Priority:** Should (before a pilot). **Status:** skipped (D-74).
**Change:** 1

## R1-41
**Requirement:** Before the season every elf fills in a questionnaire once, on the Questionnaire tab: hall, then the station in that hall with most experience, years there, the language read best, and how the working details reach them (by email, or by post), plus an optional preferred station. **Priority:** Must. **Status:** built.
**Change:** 1
**Acceptance:**
- Roles: `seasonal_elf` and `santa` open and submit it (D-77); every other role 403 (UI hides the tab).
- Fields: hall (UI only, chooses the station list), `experience_station_id` (a station of that hall), `years` (whole number 0–99), `language` (`en`, `pl`, `uk`, `fr`), `contact_by` (`email` or `post`) with `email` or `postal_address` (R1-56), optional `preferred_station_id` (any station).
- Errors in order (all 422 unless stated): no station `STATION_REQUIRED` ("Choose the station you have most experience with."); years not `^\d{1,2}$` `YEARS_INVALID` ("Years of experience is a whole number, from 0 to 99."); no language `LANGUAGE_REQUIRED` ("Choose the language you read best."); contact method missing `CONTACT_METHOD_REQUIRED` ("Choose how your working details should reach you: by email or by post."); then the R1-56 checks. Unknown station ids: 404 `STATION_NOT_FOUND`. The client also checks "Choose the hall you have most experience in." before the station.
- Success: creates a free elf (R1-42) and returns its `code` and `contact_by`. The form keeps its values on refusal and empties on success.
- Thank-you (R1-52, R1-56): "Thank you. Your worker code is ELF-3185." then "You will receive your working details by email a few days before the season starts." (or "by post").
- Station choices depend on the hall; changing the hall clears the station.
**Edge cases:** `years` with spaces is trimmed; "03" is accepted as 3; the preferred station may equal the station of experience; sending twice with the same email is refused (R1-42); every field but the preferred station is required.

## R1-42
**Requirement:** Each answer creates a free elf: a worker in no position, with a new worker code, the station of most experience, the years, the language, the email or the postal address, and the preferred station. No name is asked or stored. One answer per email; a postal address may repeat. **Priority:** Must. **Status:** built.
**Change:** 1
**Acceptance:**
- A `worker` row is created with `code` = "ELF-" + (largest numeric part of any code, at least 1000, plus 1) (seed codes run to ELF-3184, so the first answer is ELF-3185), `experience_station_id`, `years_experience`, `language`, `contact_by`, exactly one of `email` or `postal_address`, `preferred_station_id`. No position row is touched: the elf is free.
- No name, hall, author, time or session is stored on the worker.
- A repeated email (compared case-insensitively, trimmed) is refused: 409 `EMAIL_TAKEN` ("This email has already filled in the questionnaire."). A postal address is never checked for repeats (elves sharing a home).
- No API response and no screen returns `email` or `postal_address` (D-72); a test greps every response model for them.
**Edge cases:** two parallel answers with the same email: the second gets 409; the new elf appears in every station's free list (R1-47) at once; an answer with `contact_by: "email"` and a postal address is 422 `VALIDATION_ERROR`.

## R1-43
**Requirement:** The preferred station is a wish, not an assignment: shown to whoever fills positions, never used to sort or to place. **Priority:** Must. **Status:** built.
**Change:** 1
**Acceptance:**
- A free elf with a preferred station shows "· prefers <Hall> › <Station>" in the dropdown option (R1-47); nothing else shows it.
- The order of the dropdown (R1-49) and every other list is identical whether or not elves have a preference; no operation places an elf by a preference (a test creates elves with preferences and checks the order and the free list are unchanged).
**Edge cases:** a preference for the station being filled does not move the elf up; a preference never changes a card, a language or a count.

## R1-44
**Requirement:** Every elf answers before the season starts, and the tool shows how many have answered. **Priority:** Should. **Status:** built as the count only (Santa sees it); no deadline, reminder or list of who has not answered.
**Change:** 1
**Acceptance:**
- The questionnaire read operation returns `answers` = the number of workers with `contact_by` set (seed workers have none: 0) for `santa` only; for `seasonal_elf` it is null and never shown (D-77).
- Santa's questionnaire page shows a panel "Answers so far": "<n elf has|elves have> filled in the questionnaire. Each answer is a free elf until a station's responsible selects them for a position."
- No deadline, no reminder, no list of non-answerers, and no count in the Report (R1-34, R1-57).
**Edge cases:** 0 reads "0 elves have", 1 reads "1 elf has"; a refused answer does not change the count.

## R1-45
**Requirement:** Before any real answer is collected, the Works Council sees the questionnaire: fields, who can read email, postal address and preferred station, how long kept, what for. **Priority:** Must (before a pilot). **Status:** skipped as a process step (D-74); guards built.
**Change:** 1
**Acceptance (guards):**
- `app/README.md` "Stored fields and readers" lists the questionnaire fields (station of most experience, years, language, email or postal address, preferred station), who reads each (email and postal address: nobody in the app, no screen or API returns them; station of most experience, years, language and preferred station: whoever fills positions, R1-47), retention (kept until a reseed; no retention rule is set) and purpose (R1-52).
- No API response or screen contains an email or a postal address (R1-42).
**Edge cases:** the Council's approval is not modelled; nothing in the app says the questionnaire has been approved.

## R1-46
**Requirement:** A station shows its positions, not a list of workers; each position is free or holds one elf. **Priority:** Must. **Status:** built.
**Change:** 1
**Acceptance:**
- A positions read operation for a station returns its positions in number order: `id`, `number`, `elf` (null, or `{code, years, language}`), plus `can_place`, `can_remove`, the free-elf choices (R1-47, only for a caller who can place), the station's `languages` (R1-50) and `current_cards` (the number of the station's cards that are `current`, for the R1-53 warning).
- Roles: `santa`, `halls_administrator`, `hall_responsible` (Electronics stations); others 403.
- The station tile shows a link "Positions: n of m filled" (n filled, m positions) to `/stations/:id/positions`; a second link "Cards: n".
- A filled position shows "Position n", the elf's code, "<years> year(s)" ("1 year") and the language name; no name and no contact detail.
- The old `/stations/:id/workers` UI route redirects to positions. There is no Workers screen.
**Edge cases:** a station with no free elves left shows "Free: no free elves left" in each free position; positions never reorder when an elf is added or removed.

## R1-47
**Requirement:** A few days before the season starts, the station's responsible fills its positions so each elf can be sent their station and position (R1-52, R1-56). A filled position shows code, years, language. A free position shows a dropdown of all free elves (code, years, language, station of most experience, preferred station) and a Select button. The Electronics hall responsible selects at Electronics stations, the halls administrator and Santa at any station; anyone else sees "waiting for" them. **Priority:** Must. **Status:** built.
**Change:** 1
**Acceptance:**
- Select: `POST` on a position with `worker_id`. Allowed: `santa`, `halls_administrator` (any station), `hall_responsible` (Electronics stations; others 403). `electronics_technician`, `seasonal_elf`: 403.
- No elf chosen: 422 `ELF_REQUIRED` ("Choose a free elf from the list first."). Unknown elf 404 `ELF_NOT_FOUND`. Position already holds an elf: 409 `POSITION_TAKEN` ("This position is already filled."). Elf already in a position: 409 `ELF_NOT_FREE` ("That elf is no longer free."). Order: 401, 403, 404 position, 403 hall scope, 422, 404 elf, 409 `POSITION_TAKEN`, 409 `ELF_NOT_FREE`.
- Success: the position holds the elf; the response gives the position and the new-language outcome (R1-53: `new_language`, `cards_to_replace`). One `serialized_write()`.
- Dropdown option text: "<code> · <n year(s)> · <Language>" plus " · prefers <Hall> › <Station>" when set. Placeholder "— choose a free elf (n) —". Select button "Select" (primary).
- A caller without the right to place sees, in a free position, "Free: waiting for the Electronics hall responsible or the halls administrator" (Electronics stations) or "Free: waiting for the halls administrator" (other halls) and no dropdown. `can_place` is false for them.
- Positions page copy (can place): "A few days before the season starts, fill each free position with an elf from the questionnaire. Each elf gets their working details by email or by post. The list shows elves whose most experience is at this station first. A selected elf is no longer free." Others: "Only the Electronics hall responsible and the halls administrator fill these positions." (Electronics) or "Only the halls administrator fills these positions."
**Edge cases:** pressing Select with no elf chosen shows the 422 message as an alert and changes nothing; two callers selecting the same elf: the second gets 409 `ELF_NOT_FREE`; the confirmation dialog (R1-51) stands between the press and the call.

## R1-48
**Requirement:** A selected elf is no longer free: they leave the dropdown at every station, and an elf holds at most one position. **Priority:** Must. **Status:** built.
**Change:** 1
**Acceptance:**
- `position.worker_id` is unique: an elf is in at most one position (database constraint plus the 409 `ELF_NOT_FREE` check).
- The free-elf list (every station's dropdown) excludes every elf in any position; after a removal (R1-54) the elf is in every station's list again.
**Edge cases:** the same elf offered in two open pages: the second select gets 409; an elf in a position at one station is absent from the dropdown at the other stations in the same read.

## R1-49
**Requirement:** The dropdown lists first the free elves whose most experience is at this station, then the rest grouped by the station of their most experience, in hall and station order. **Priority:** Must. **Status:** built.
**Change:** 1
**Acceptance:**
- The free-elf choices are returned already ordered: group 1 = elves whose `experience_station_id` is this station; then one group per other experience station in (hall id, station id) order. Inside a group, by code ascending. A group is headed "Most experience: <Hall> › <Station>" (an optgroup label).
- The order ignores years, language and preference (R1-43).
**Edge cases:** no elf has most experience here: the first group is the next station's; a station whose elves are all placed has no group; groups with zero free elves are omitted.

## R1-50
**Requirement:** A station's card and guide languages come from the elves in its positions, plus English. **Priority:** Must. **Status:** built (D-73, supersedes D-3's stored language set).
**Change:** 1
**Acceptance:**
- `languages` of a station = `en` plus the language of every elf placed in one of its positions, ordered en, pl, uk, fr. Computed at read time; no table stores it.
- Card tabs, the edit form, the card print choice, guide sheets and the contents page, and the guide note ("Station languages: …") follow this list.
- Placing an elf adds their language at once; removing one drops it when no other placed elf reads it (R1-54); a removal changes no card.
- Seed (D-70, D-79): every position is empty, so every station reads English only.
**Edge cases:** an English-reading elf adds nothing; a language outside en, pl, uk, fr cannot exist (the questionnaire accepts only those four); two elves with the same language count once.

## R1-51
**Requirement:** Selecting an elf is one-way. Before it is saved, a dialog names the elf and the position and says "This is a one-way action. Are you sure you want to select this elf?"; only "Yes, select" saves; Cancel or Esc leaves the position free. **Priority:** Must. **Status:** built.
**Change:** 1
**Acceptance:**
- Pressing Select with an elf chosen opens a modal dialog: heading "Select this elf?"; bold "This is a one-way action." then " Are you sure you want to select this elf?"; muted line "<code> · <n year(s)> · <Language> → Position n"; the R1-53 warning when it applies; buttons "Yes, select" (primary) and "Cancel" (focused first).
- Only "Yes, select" calls the API; "Cancel" and Esc close the dialog and leave the position free and the choice unchanged.
- There is no API or UI that undoes a selection for the station's responsible; only `halls_administrator` and `santa` can free the position (R1-54).
**Edge cases:** the elf was placed elsewhere while the dialog was open: the call returns 409 `ELF_NOT_FREE` and the page shows "That elf is no longer free."; the dialog focus returns to the Select button on close.

## R1-52
**Requirement:** The email, or the postal address (R1-56), is for sending the elf their working details a few days before the season starts (after R1-47). The thank-you message says so; the form says so beside the field, says the email or address is very important, asks for an email they read or the full address where they will be, and to check it. **Priority:** Must. **Status:** partial: the explanation is on the form; nothing is sent.
**Change:** 1
**Acceptance:**
- Beside the contact field a note (id `q-contact-why`, the field's `aria-describedby`) reads, by choice: none yet: bold "Your email or postal address is very important" and "You will receive your working details for the season there, such as the station and position you are selected for. Choose email if you read one; choose post if you do not."; email: bold "Your email is very important" and "You will receive your working details for the season at this email, such as the station and position you are selected for. Write an email you read, and check it for mistakes."; post: bold "Your postal address is very important" and "You will receive your working details for the season at this address, such as the station and position you are selected for. Write the full address where you will be before the season, and check it for mistakes."
- The thank-you message (R1-41) names the way chosen and the timing.
- The app sends no email and prints no letter, and makes no network call; which system would send either is not decided.
**Edge cases:** the note changes as the radio choice changes; the email or address is never shown back to the elf after sending.

## R1-53
**Requirement:** When an elf placed in a position reads a language nobody at the station read before, every current card of the station goes to "Replace the paper card", without a new revision. The card says which language arrived and the confirmation tick reads "The card in every language of the station hangs at every position". Cards already waiting keep their status. The selection dialog warns before "Yes, select". **Priority:** Must. **Status:** built; the translation is not checked (R1-24, D-11).
**Change:** 1
**Acceptance:**
- In the select transaction (R1-47): if the elf's language is not `en` and no other placed elf at the station reads it, every card of the station in `current` goes to `needs_replacement`; revision unchanged; one history row each with `language` set and no request (R1-04). Cards in `needs_update` or `needs_replacement` keep their status and get no row.
- A card shows `new_language` = the `language` of its latest history row when that row is `needs_replacement` (null otherwise; a saved revision or a confirm clears it).
- Card note for such a card: bold "A new language at the station: <Language>", then "An elf who reads <Language> joined the station, so the paper card is missing a language. Print revision n in every language of the station and replace the paper card at all <n position(s)>, then confirm below."
- Confirm tick for it: "The card in every language of the station hangs at every position" (R1-12).
- Dialog warning (R1-51): a note "<Language> is new at this station." and either "Its n current card(s) will need new paper in every language: they go to "Replace the paper card"." or "No card is current, so none changes now."
- A language with no stored text prints the English (R1-23, D-11).
**Edge cases:** an English elf or a second reader of a language: nothing changes; a station with no current card: nothing changes; closed requests stay closed (D-75) and the station bell rises; removing an elf (R1-54) changes nothing; the same language arriving again after a removal triggers again.

## R1-54
**Requirement:** The halls administrator can remove an elf from a position, at any station; the elf becomes free and is in every station's dropdown. A dialog names the elf, the position and the station before "Yes, remove"; Cancel keeps the elf. The station's responsible cannot remove. Removing changes no card's status. **Priority:** Must. **Status:** built; Santa can remove too.
**Change:** 1
**Acceptance:**
- Remove: `POST` on a position. Allowed: `halls_administrator`, `santa`; `hall_responsible`, `electronics_technician`, `seasonal_elf`: 403 `FORBIDDEN_ROLE`. Position without an elf: 409 `POSITION_FREE` ("This position has no elf to remove."). Unknown position 404 `POSITION_NOT_FOUND`.
- Result: `worker_id` null; the elf is free; no card, history row or request changes.
- UI: a "Remove" button (outline) on a filled position for `can_remove` only; dialog heading "Remove this elf from the station?", text "The elf becomes free again, and any station's responsible can select them.", muted "<code> · <n year(s)> · <Language> ← Position n, <Station>", buttons "Yes, remove" (primary) and "Cancel" (focused first).
**Edge cases:** removing the only reader of a language drops the language from the station but leaves cards in their status; removing, then selecting the same elf elsewhere works; `can_remove` is false for `hall_responsible`.

## R1-55
**Requirement:** The technician who files a request picks the hall, the station and the board, then ticks which of that board's cards at the station changed. Only the ticked cards go to "Needs update" and get a STOP card; the others stay. At least one card must be ticked. A card already under a STOP card cannot be ticked again. **Priority:** Must. **Status:** built (D-69).
**Change:** 1
**Acceptance:**
- Request input carries `card_ids` (R1-05). Checks after reason and `NO_CARDS_FOR_BOARD`, in order: none ticked 422 `NO_CARDS_TICKED` ("Tick the cards that changed: at least one."); a ticked id that is not a card of this board at this station 422 `CARD_NOT_OF_REQUEST` ("A ticked card does not belong to this board at this station."); no STOP tick 422 `STOP_CARD_TICK_REQUIRED`; a ticked card already in `needs_update` 409 `CARD_ALREADY_UNDER_STOP_CARD` ("A ticked card already has a STOP card: it cannot be ticked again."). Unknown card id: 404 `CARD_NOT_FOUND`.
- A refused request changes nothing. A request stores exactly the ticked cards (`ChangeRequestCard`).
- Form: after the board is chosen a fieldset "Cards that changed: a STOP card hangs in place of each" lists the station's cards of that board as checkboxes "K-014 · Solder the connector"; a card in `needs_update` is disabled with " (already under a STOP card)"; a card in `needs_replacement` can be ticked.
- Choosing a different hall, station or board clears the ticks (station and board lists reset as before, R1-05).
- Progress counts on the request list use the ticked cards (R1-09): "Updated a/n", "Paper replaced a/n".
**Edge cases:** all of the board's cards under STOP cards: every box disabled, nothing can be sent (client message "Tick the cards that changed: at least one."); ticking one of three cards flags one and leaves the other two `current`, printable and unmarked.

## R1-56
**Requirement:** The elf chooses how the working details reach them, by email or by post. The choice is required, and only the field for it shows: an email, checked for its form and refused if it has answered already, or a postal address with a number and at least two parts. The thank-you names the way chosen. **Priority:** Must. **Status:** built.
**Change:** 1
**Acceptance:**
- UI: two radio buttons "By email" and "By post" under the legend "How should your working details reach you?"; choosing one shows only its field (an input "Email", placeholder "elf@npe.example", or a textarea "Postal address", placeholder "House, street, village, postcode") and moves focus to it.
- Email must match `^[^\s@]+@[^\s@]+\.[^\s@]+$`: else 422 `EMAIL_INVALID` ("Write a valid email, like elf@npe.example."). Already used (case-insensitive): 409 `EMAIL_TAKEN`.
- Postal address (trimmed) must be at least 10 characters, contain a digit and have at least two non-empty parts when split at line breaks and commas: else 422 `POSTAL_ADDRESS_INVALID` ("Write your full postal address: house or number, street, village or town, and postcode, on separate lines or with commas."). Not checked against any register; repeats are allowed.
- Exactly one of email and postal address is stored, matching `contact_by` (database check).
- No choice: 422 `CONTACT_METHOD_REQUIRED` (R1-41).
**Edge cases:** switching the radio keeps the other typed values on screen but only the chosen field is sent; a one-line address with a comma-separated postcode passes if it has two parts and a digit; "12" alone fails the length rule.

## R1-57
**Requirement:** Returners are measured as S3 "First weeks felt better": anonymous tea-break slips counted by hall only after Council review; Santa's December check by conversation, never stored as fields. **Priority:** Should. **Status:** skipped (D-74).
**Change:** 1

---

## SG-01
**Requirement:** Each station has one guide. A question holds only station, topic, question text, answer (one language), the checking role, and the check date. **Priority:** Must. **Status:** built (D-71).
**Change:** 1
**Acceptance:**
- Fields: `station`, `topic` (one of "Places and materials", "How the work goes", "When something is wrong"), `question`, `answer` (null while open), `state`, `checked_by_role` (a station-role id, null while open), `checked_at` (UTC date). Question and answer are in English, the working language (SG-13); there is no stored translation and no corrected translation per language.
- No asker, time asked, shift or bench field exists.
- Seed (D-70): 26 questions across the nine Electronics stations exactly as in the prototype's `seedGuide` states (Flashing six: four printed, one closed, one open); guides outside Electronics are empty; `checked_at` = prototype dates relative to the clock; checking role = the station's role (setup technician where none).
**Edge cases:** a station with no questions has an empty guide (three groups with "None."); question text of 1 000 characters wraps.

## SG-02
**Requirement:** A question is open, closed or printed. **Priority:** Must. **Status:** built.
**Acceptance:** states `open` (no answer), `closed` (answered, not printed), `printed`; transitions in `domain.md`; labels "Open: no answer", "Closed: answered", "Printed: in the binder". Constraint: answer is null if and only if state is `open`.
**Edge cases:** an `open` question with an answer, or a `closed` or `printed` one without, is refused by the constraint; the three labels are the only ones shown.

## SG-03
**Requirement:** The responsible searches a station's guide by words from the question or answer; every word must match; with no match the screen says so and copies the search into the new-question form. **Priority:** Must. **Status:** built (D-21, D-71).
**Change:** 1
**Acceptance:**
- `q` splits on whitespace; each word must be a case-insensitive substring of the question or the answer (English); empty `q` returns all.
- Example: "cable" returns two sheets at Flashing; "after flashing" returns none.
- No match: text "Not in the binder. Write the new question down below." and the search text is copied into the new-question box when that box is empty or still holds a previous copy.
**Edge cases:** only spaces equals empty; the list keeps its three groups with "None." for empty ones; the guide list is English only (D-71), so a word that exists only in a printed translation finds nothing.

## SG-04
**Requirement:** For a found printed question, one press shows which sheet to point to and adds one to the hall's "already in the guide" count for the month. **Priority:** Must. **Status:** built.
**Acceptance:**
- "Already in the binder: show the sheet" is offered only on printed questions. The call adds 1 to `repeat` for (hall, current UTC month) and returns topic and question.
- Message: `Counted as "already in the binder". Show the newcomer the sheet "<question>" under "<topic>".`
- Question not printed: 409 `QUESTION_NOT_PRINTED`. Role: `hall_responsible` of that hall only (403 otherwise).
- Nothing is recorded about asker, station or time.
**Edge cases:** the same printed question counted twice adds 2 (each press counts); a question removed between load and press: 404 `QUESTION_NOT_FOUND`; the count goes to the month of the UTC clock, so a press just after midnight on the 1st counts in the new month; a hall responsible of another hall gets 403.

## SG-05
**Requirement:** Recording a new question adds one to the hall's "new" count for the month; refused if too short, holds a time, a shift or a person's name, or duplicates the guide; typed text stays. **Priority:** Must. **Status:** built; the filter limits are D-20.
**Change:** 1
**Acceptance:**
- Input: `topic`, `question` (English).
- Errors, in order: empty 422 `QUESTION_EMPTY` ("Write the question."); under 8 characters 422 `QUESTION_TOO_SHORT` ("Describe the question (a few words at least)."); time, shift or named person 422 `TEXT_NAMES_PERSON_TIME_OR_SHIFT` ("Remove the name, shift or time: we record only the question itself."); same text (case-insensitive) already at the station 409 `DUPLICATE_QUESTION` ("This question is already in the binder. Find it with the search."); unknown topic 422 `INVALID_TOPIC`.
- Success: state `open`, `new` +1 for (hall, month). Refusals add nothing.
- Message: "Recorded. The question waits for the veteran: take it in the batch at the end of the shift, or at once together with the newcomer if they are standing without work."
- Role: `hall_responsible` of the hall. The button "Record the question" is disabled until the box has text.
**Edge cases:** a text of exactly 8 characters is accepted, 7 is too short; the duplicate check ignores case and surrounding spaces; two refusals in a row add nothing; a name that does not follow "elf", "veteran" or "newcomer" passes the filter, as does a time word the pattern does not list (D-20); a duplicate of a question in another station is allowed.

## SG-06
**Requirement:** The responsible enters the veteran's answer in one language, picks the veteran's role, and must tick the read-back; without the tick nothing is saved; one button fills the fixed answer. **Priority:** Must. **Status:** built (D-71, D-64).
**Change:** 1
**Acceptance:**
- Input: `question` (English), `answer` (English), `checked_by_role` (one of the five station roles; omitted or null: the station's role, else `setup_technician`), `read_back_confirmed`.
- Errors in order: question under 8 characters 422 `QUESTION_TOO_SHORT` ("Describe the question in English (a few words at least)."); privacy in question 422 `TEXT_NAMES_PERSON_TIME_OR_SHIFT` ("Remove the name, shift or time from the question."); another question at the station with the same text 409 `DUPLICATE_QUESTION` ("Another question in the binder already says this."); answer under 5 characters 422 `ANSWER_TOO_SHORT` ("Enter the veteran's answer."); privacy in the answer 422 `TEXT_NAMES_PERSON_TIME_OR_SHIFT` ("Remove the name, shift or time from the answer."); no tick 422 `READ_BACK_REQUIRED` ("Tick that the answer was read back to the veteran and the veteran confirmed it."); bad role 422 `INVALID_ROLE`.
- Success: state `closed`, `checked_at` = today (UTC), checking role set; message `Answer saved. The question "<q>" is closed: print the sheet and the new contents page.`; the typed text stays on any refusal.
- Allowed from `open`, `closed`, `printed` (a printed one returns to `closed`).
- Fixed line (button "The veteran shows this"): "A veteran shows this at the station. Call them." fills the answer.
- Role: `hall_responsible` of the hall.
**Edge cases:** answer of exactly 5 characters is accepted; editing a question to its own text is not a duplicate; a station with no role defaults the checking role to `setup_technician`; a refusal keeps every typed field and the tick state; there is no translation field to fill or correct.

## SG-07
**Requirement:** Printing a closed question prints its sheet and a new contents page; the question becomes printed; the sheet shows the question and answer in every station language, machine translations marked as such, plus checking role and date. **Priority:** Must. **Status:** built, translation simulated (SG-12).
**Change:** 1
**Acceptance:**
- Print on a `closed` question sets `printed` and returns the sheet and contents payload; other states: 409 `QUESTION_NOT_CLOSED`.
- Sheet: "<Station> · <Topic>", the English question as heading, then the English answer; then one block per other station language (R1-50): the question and the answer in that language from the fixed table (SG-12) with "(<Language>, machine translation)", or "Translation to come." for a text the table lacks; foot "Checked by: <role>, <date>. Printed <date time>. Put it in place of the earlier sheet with this question."
- Contents: "Station guide: <station>", "Contents. Look here first, then go to the hall's responsible.", questions grouped by topic (topics with no printed question omitted), each with its translations in small type where the table has them; foot "Contents printed <date time>. Replace the earlier contents page."
- Message: "The sheet and the new contents page are printed. Put them in the station's binder in place of the old ones."
- Role: `hall_responsible` of the hall.
**Edge cases:** printing a question that another call just printed: 409 `QUESTION_NOT_CLOSED`; a guide with one printed question gives a contents page with one topic; a station that reads English only prints no translation block; unknown question id 404 `QUESTION_NOT_FOUND`.

## SG-08
**Requirement:** The whole guide can be printed at once. **Priority:** Should. **Status:** built.
**Acceptance:** one call marks every `closed` question `printed`, returns the contents page and every closed or printed sheet; no such question: 409 `GUIDE_EMPTY`. Button "Print the whole binder" is disabled when there are none. Message: "The whole binder is printed: the contents and every sheet. Replace the old binder."
**Edge cases:** only `printed` questions exist: 409 `GUIDE_EMPTY` is not raised if any closed or printed sheet exists (the sheets of printed ones are returned again); only `open` questions: 409 `GUIDE_EMPTY`; the call is repeatable and changes nothing the second time.

## SG-09
**Requirement:** The January review lists every closed and printed sheet with confirmed, corrected, removed (after a second press). **Priority:** Must. **Status:** built.
**Acceptance:**
- Confirmed: sets `checked_at` = today, state unchanged; message `"<q>": confirmed, new check date <date>.`. On an open question 409 `QUESTION_OPEN`.
- Corrected: opens the answer screen (SG-06); saving returns the question to `closed`.
- Removed: first press shows "Remove for good" and "No"; the second press deletes the question (409 `QUESTION_OPEN` on an open one); message `"<q>" is removed from the binder. It will not be in the next print.` The counts do not change.
- Empty list: "The binder is empty."
- Role: `hall_responsible` of the hall.
**Edge cases:** removing a question twice: the second call 404 `QUESTION_NOT_FOUND`; "No" after the first press returns to the buttons and deletes nothing; confirming a printed question keeps it `printed`; a list of open questions only shows "The binder is empty."

## SG-10
**Requirement:** The January talk is three answers written by the responsible; one per station and season; text naming a time, shift or person is refused. **Priority:** Should. **Status:** built (D-20).
**Change:** 1
**Acceptance:**
- Input `changed`, `missing`, `wrong`. All three empty: 422 `TALK_EMPTY` ("Write down at least one of the veteran's answers."). Privacy: 422 `TEXT_NAMES_PERSON_TIME_OR_SHIFT` ("Remove names, shifts and times: we record only the station.").
- Season = UTC year of now, minus 1 when the month is before September. Saving replaces the station's talk for that season. Message "Talk saved."
- Read returns the current season's talk or empty fields.
- Role: `hall_responsible` writes; readers as for the guide.
**Edge cases:** two saves in the same season replace, never add; a talk for a station in September is a new season while August still reads the previous one; fields over 2 000 characters wrap and are stored whole; one non-empty field is enough; the filter's limits are D-20.

## SG-11
**Requirement:** The hall report shows per hall and month new and already-in-guide questions, then sheets in guides and open questions; nothing per station, shift or person; the limit is shown. **Priority:** Must. **Status:** built (D-16).
**Change:** 1
**Acceptance:**
- Per hall: for each month with data (and the current month) "New" and "Already there"; then "Sheets in binders" (printed) and "Open questions" (current).
- Seed counts (months relative to now: −2, −1, 0): Electronics 14/5, 7/16, 2/9; other halls 0.
- Limit text shown under the table: "Only questions put to the responsible are counted, not those put to a veteran directly. Fewer new questions is not yet success: newcomers may simply not dare to ask."
- Readable by `santa` only (others 403).
**Edge cases:** a hall with no data shows the current month with 0 and 0; counts removed by deleting a question do not change (SG-09); a month with only one of the two counts shows 0 for the other.

## SG-12
**Requirement:** Answers are written in one language and translated into the station's languages at print time. **Priority:** Must. **Status:** built, simulated (D-71).
**Change:** 1
**Acceptance:**
- Simulation = the fixed English→Polish/Ukrainian table of the prototype's `TR` (topics, the fixed "veteran shows this" line and the demo questions and answers), trimmed of a trailing full stop for lookup. Nothing is stored: the lookup runs when a sheet or contents page is printed.
- A text the table lacks, and every French text, prints "Translation to come." (not a copy of the English).
- There is no corrected translation: no translation field exists on the question, the answer screen or the API.
- No outside call is made.
**Edge cases:** a text that matches the table only after trimming a trailing full stop is translated; the same text with a trailing question mark prints "Translation to come."; a station that reads English only prints no translation block; a language arriving later (R1-50) is translated at the next print.

## SG-13
**Requirement:** Each station lists its languages. **Priority:** Must. **Status:** built (D-73): the list comes from Elf People when elves are hired; in the demo from the language each elf gives in the questionnaire, once the elf is placed at the station (R1-41, R1-50).
**Change:** 1
**Acceptance:** `languages` of a station = English plus the languages of the placed elves (R1-50), English first then pl, uk, fr; with the seed every station is English only; English is the language answers are written in. The guide note lists them ("Station languages: English, Polski"); sheets and the contents page follow the list.
**Edge cases:** a station with only English shows no language tabs anywhere; a language outside en, pl, uk, fr cannot be stored; placing an elf with a new language adds a translation block to the next printed sheet only (the guide's stored text never changes).

## SG-14
**Requirement:** Station tiles link to the station's guide with the number of printed sheets and open questions. **Priority:** Must. **Status:** built.
**Acceptance:** each tile has a link "Station guide: n sheets" (singular "1 sheet") plus " · n open question(s)" when n > 0 ("1 open question"); the yellow station bell shows open questions; the hall tile's yellow bell shows the sum over its stations.
**Edge cases:** zero printed sheets: "Station guide: 0 sheets"; zero open questions: no suffix and no yellow bell; a hall with no open question shows no yellow bell; counts update after a print or a new question without reload of the page's data (reloaded on navigation).

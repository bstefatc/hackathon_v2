# Domain

Reference: `$INPUT/domain-schema.sql` (a reference, not a contract). Differences: `responsible` becomes `StationRole`; sessions and login roles added (Constitution, Identity); `change_request_card` added and holds the ticked cards (R1-55); `closed_at` stored on requests; `card_history.language` added (R1-53); `worker`, `position` and the questionnaire (R1-41…R1-56) are in (D-72, change 1); the schema's `station_language` view is computed, not stored. Triggers become domain-layer code inside `serialized_write()`; bells, counts, languages and report figures are computed at read time, never stored.

## Entities

| Entity | Fields | Relations / notes |
| --- | --- | --- |
| Role | `id` (`santa`, `halls_administrator`, `hall_responsible`, `electronics_technician`, `seasonal_elf`), `label`, `can` (text for the picker), `hall_id` (nullable scope; `hall_responsible` = Electronics) | The five login roles (D-66). Seeded, read-only. `GET /api/roles` lists id, label, can in picker order. |
| StationRole | `id` (`setup_technician`, `shift_lead`, `quality_technician`, `repair_technician`, `intake_technician`), `label` | The five roles that answer for stations. Station data only: nobody logs in as one (R1-38). |
| Session | `token` (opaque random, PK), `role_id` | Nothing else: no name, address, user agent or time (R1-18, R1-37). |
| Hall | `id`, `name` (unique), `icon` (chip, saw, sew, book, gift, gear) | 1..n Station. |
| Station | `id`, `hall_id`, `name` (unique in hall), `responsible_role_id` (nullable, a StationRole) | NULL = "No responsible assigned" (R1-16). 1..n Position. |
| Position | `id`, `station_id`, `number` (≥1), `worker_id` (nullable, unique) | Unique (station, number). Free while `worker_id` is null. R1-46, R1-48. |
| Worker | `id`, `code` (unique, `ELF-nnnn`), `experience_station_id`, `years_experience` (0..99), `language` (en, pl, uk, fr), `contact_by` (null, `email`, `post`), `email` (nullable, unique case-insensitively), `postal_address` (nullable), `preferred_station_id` (nullable) | An elf from the questionnaire (R1-42): no name, no hall column, no position column. Check: `contact_by` null ⇒ email and address null; `email` ⇒ email set, address null; `post` ⇒ address set, email null. Seed workers have no contact and no preference. A worker is free when no Position holds it. `email` and `postal_address` are never returned by any API (D-72). |
| Language | `code` (en, pl, uk, fr), `name` (English, Polski, Українська, Français) | Seeded. |
| Board | `id`, `code` (unique, EL-01), `name` | Used at many stations through cards. |
| Card | `id`, `code` (unique), `station_id`, `board_id`, `revision` (≥1), `status` | One station, one board. Sample picture is a fixed placeholder, not stored. |
| CardText | `card_id`, `language`, `title`, `steps` (JSON list of strings, ≥1) | PK (card, language). `en` row always exists. No row, or steps equal to English, reads as machine translation (R1-23, D-11). Texts of languages a station does not read are deleted when a revision is saved (D-73), so every stored text has the English step count. |
| ChangeRequest | `id` (code `R-<id>`), `station_id`, `board_id`, `reason`, `created_at`, `closed_at` (nullable) | Open while `closed_at` is null (R1-09). |
| ChangeRequestCard | `request_id`, `card_id` | The cards the technician ticked (R1-55), all of the request's board and station. |
| CardHistory | `id`, `card_id`, `revision`, `status`, `change_request_id` (nullable), `language` (nullable), `at` | Append-only (R1-04). `language` is set on the row a new language writes (R1-53). No person. |
| NearMissNote | `id`, `card_id`, `month` (`YYYY-MM`), `text` (≥10), `handled` (bool) | No author, shift or time (R1-32). |
| GuideQuestion | `id`, `station_id`, `topic`, `question` (English), `answer` (English, null if open), `state`, `checked_by_role_id` (nullable, a StationRole), `checked_at` (date, nullable) | Topic one of the three fixed topics. Check: answer null ⇔ state open. No per-language field (SG-01, D-71). |
| GuideAskCount | `hall_id`, `month`, `new`, `repeat` | PK (hall, month). Hall and month only (SG-11). |
| GuideReviewTalk | `station_id`, `season`, `changed`, `missing`, `wrong` | PK (station, season). |

Removed by change 1: `StationLanguage` (languages are derived), `GuideQuestionText` (no corrected translation, D-71).

Derived at read time: **station languages** = `en` plus the language of each Worker in one of the station's Positions, ordered en, pl, uk, fr (R1-50); **free elves** = Workers in no Position; **card `new_language`** = `language` of the card's latest history row when that row is `needs_replacement`; **questionnaire count** = Workers with `contact_by` set (R1-44); bells and report counts.

Ids are integers. API timestamps are ISO 8601 `Z`; `checked_at` and `season` are plain date and year string. Seed timestamps = prototype timestamp (`DEMO_NOW` 2026-12-14 09:00) offset from the passed-in now.

## Card statuses and transitions

| From | To | Trigger | Writes history | Notes |
| --- | --- | --- | --- | --- |
| current | needs_update | change request that ticks the card | yes (request id) | R1-06, R1-55 |
| needs_replacement | needs_update | change request that ticks the card | yes | D-19 (kept for this status) |
| needs_update | needs_update | a request that ticks it again | no | refused 409 `CARD_ALREADY_UNDER_STOP_CARD` (R1-55, D-69; supersedes D-19 for this status) |
| current / needs_update / needs_replacement | needs_replacement | an allowed role saves a revision (revision+1) | yes | R1-10; role rules D-67, no-role rule D-4 |
| current | needs_replacement | an elf with a language new to the station is placed (R1-53) | yes (`language`, no request, revision unchanged) | cards in other statuses are untouched |
| needs_replacement | current | an allowed role confirms with the tick | yes | R1-12; may close requests (R1-09) |
| needs_update | current | never | no | 409 `CARD_NOT_UPDATED` |
| current | current | never | no | 409 `CARD_NOT_AWAITING_PAPER` |

Print (R1-07): allowed in `current`, `needs_replacement`; 409 in `needs_update`. Removing an elf (R1-54) changes no card.

## Guide question states

| From | To | Trigger |
| --- | --- | --- |
| (new) | open | responsible records a question (new +1) |
| open | closed | answer saved with read-back tick |
| closed | closed | answer changed; January "confirmed" (new date only) |
| closed | printed | single-sheet print, or whole-binder print |
| printed | printed | whole-binder print |
| printed | closed | answer changed (SG-06) |
| closed / printed | deleted | January "removed" |
| open | printed, deleted | never (409) |

## Invariants

| Invariant | REQ |
| --- | --- |
| Hall → station → position → card structure; no factory entity | R1-01 |
| A position holds at most one elf; an elf holds at most one position (unique `worker_id`) | R1-46, R1-48 |
| A worker has no name; exactly one of email and postal address matches `contact_by`; one answer per email (case-insensitive), addresses may repeat | R1-42, R1-56 |
| No API response or screen returns a worker's email or postal address | R1-42, R1-45 |
| The preferred station never sorts a list or places an elf | R1-43 |
| The free-elf list is ordered: this station's experience group first, then by (hall, station) of experience | R1-49 |
| Station languages = English + languages of placed elves; never stored | R1-50, SG-13 |
| Placing an elf whose language is new to the station sends the station's `current` cards to `needs_replacement` (no revision change, one history row with `language`); removing an elf changes no card | R1-53, R1-54 |
| Select needs a role that may place (santa, halls administrator, Electronics hall responsible at Electronics); remove only santa and halls administrator | R1-47, R1-54 |
| Card status is one of three; revision only increases | R1-02, R1-03 |
| Every status change writes a history row in the same transaction; rows carry no person | R1-04 |
| A request flags only the ticked cards of its board at its station; at least one; none already `needs_update`; needs reason ≥5 and the STOP tick | R1-05, R1-06, R1-08, R1-55 |
| `needs_update` cards are never printable | R1-07 |
| A request closes in the same transaction that makes its last card current; a closed request stays closed | R1-09, D-75 |
| Revision and confirm: only santa, halls administrator, Electronics hall responsible (Electronics); no station role → 409 | R1-10, R1-12, R1-16 |
| Confirm only from `needs_replacement` and with the tick | R1-12 |
| Every stored language text has as many steps as English | R1-23 |
| Sessions hold token and role only; no time of login; no table holds a name, author, shift, time of day, asker or per-bench counter | R1-17, R1-18, R1-32, R1-37, SG-01 |
| Near-miss text refused if it names a time or shift; only month kept; read by santa, halls administrator, Electronics hall responsible, never at a station with no role | R1-32 |
| Counts leave only by hall and month (notes, guide asks, report); the questionnaire count is Santa's, never in the report | R1-34, R1-44, SG-11 |
| Guide question: answer null ⇔ open; topics fixed; duplicates refused per station (case-insensitive); English only, no stored translation | SG-01, SG-02, SG-05, SG-12 |
| Answer saved only with read-back tick; printed question whose answer changes becomes closed | SG-06 |
| Print of a closed question sets printed; whole-binder print needs ≥1 closed/printed | SG-07, SG-08 |
| One review talk per station and season | SG-10 |
| Bells and counts are computed at read time | R1-14, SG-14 |
| No outbound network call, no core-system link, nothing is sent to an elf | R1-27, R1-35, R1-52 |

## Roles (the "Working as" page)

Picker order: Santa, Halls administrator, Electronics hall responsible, Electronics technician, Seasonal elf. No password, no name (R1-37, D-66). Log out ends the session (R1-39).

| Role id | Label / `can` text | Landing | Sees | May do |
| --- | --- | --- | --- | --- |
| `santa` | Santa: "Superadmin: sees everything" | `/halls` | everything: halls, stations, cards, positions, notes, guides (read), Cards list, Requests, Report, questionnaire and its count | file requests; save revisions, confirm; select and remove elves; leave and read notes; submit the questionnaire; open Report. Cannot write guides |
| `halls_administrator` | Halls administrator: "Sees halls and cards; selects elves for positions and removes them" | `/halls` | halls, hall, station, card, positions, notes pages, guides (read), Cards list | select and remove elves at any station; save revisions, confirm; leave and read notes. No Requests, Report, questionnaire; no guide writes |
| `hall_responsible` | Electronics hall responsible: "Sees only the Electronics hall; fills its positions and keeps its station guides" | `/halls/1` | the Electronics hall and its stations: cards, positions, notes, guides | select elves at Electronics stations (not remove); save revisions, confirm; leave and read notes; record, answer, print, review the guides. No Halls list, Cards list, Requests, Report, questionnaire |
| `electronics_technician` | Electronics technician: "Changes boards and files board requests: sees only requests" | `/requests` | Requests tab only (list and form options for every hall) | file requests |
| `seasonal_elf` | Seasonal elf: "Fills in the questionnaire before the season" | `/questionnaire` | the questionnaire only (no count) | submit the questionnaire |

A role outside its visibility gets 403 `FORBIDDEN_ROLE` on the API; the UI hides the tab and redirects to the role's landing route. Station roles (list above) are not login roles and never appear in the picker.

Station responsible roles in seed (from the prototype): Board intake intake technician; Component fitting, Soldering, Flashing, Calibration setup technician; Module assembly, Final check shift lead; Testing quality technician; Board repair repair technician; Woodcraft: Cutting shift lead, Lathe none, Sanding setup technician; Textiles: Fabric cutting shift lead, Sewing setup technician, Stuffing none; Books & Games: Printing setup technician, Binding shift lead, Game packing shift lead; Assembly & Wrapping: Set assembly shift lead, Wrapping shift lead, Ribbons and bows none; Repair & Refurbish: Intake repair technician, Repair repair technician, Check quality technician.

## Seed

Deterministic from the prototype's `seed()` and `seedGuide()` with ids fixed in creation order, relative to the passed-in now (D-70, D-79).

- **People and positions (the prototype's clean start):** 58 positions, all empty: Board intake 2, Component fitting 4, Soldering 3, Flashing 2, Module assembly 3, Calibration 2, Testing 3, Board repair 2, Final check 2; Cutting 2, Lathe 2, Sanding 2; Fabric cutting 2, Sewing 3, Stuffing 2; Printing 2, Binding 2, Game packing 2; Set assembly 3, Wrapping 4, Ribbons and bows 2; Intake 2, Repair 3, Check 2. 60 free workers, none with contact or preference: one per position in creation order (index `i` from 0, station ids 1–9 Electronics, then 10… in hall order), `code` = `ELF-` + (1001 + 37·i), `years` = 1 + ((29·i + 7·stationId) mod 58), `language` = `[pl,uk,en,uk,pl,pl,uk,en,pl,uk,uk][(3·i + 10·stationId) mod 11]`, experience station = the station of that position. Two more free workers follow the 23 Electronics ones (i = 23 and 24), experience station Board intake, languages pl and fr. The last code is ELF-3184. Every station therefore reads English only.
- **Flow data (kept so every status appears, Constitution Seed):** six halls, 14 boards, stations and cards (titles and steps in en, pl, uk as in `index.html`; French has no text), requests R-1…R-5 (R-4 closed), history rows as in the prototype (K-014 revision 2 current; K-015 revision 2 `needs_replacement`; R-4's card revision 2 current, closed 2.1 days after request), each request naming every card of its board at its station, four notes, 26 guide questions with their prototype states (open, closed, printed) and the `TR` translation table, ask counts for months now−2, now−1, now. All three card statuses, open and closed requests and all three question states appear.
- No Questionnaire answers exist at seed; the count reads 0.

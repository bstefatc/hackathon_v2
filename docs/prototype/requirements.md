# Requirements: station cards and station guide

> **Status:** draft by Claude Code (Sofia, product owner persona), 15 December 2026. **Not reviewed by the team.** No team decision adopts it (AGENTS.md rule 7 names `decisions.md`; that file is not in the tree on 15 December 2026, so no decision is recorded). It is written for grilling and later decomposition into stories. It is a proposal file: nothing in it is evidence, and no stakeholder has approved anything in it (AGENTS.md rules 2 and 5).

## 0. How to read this

**Sources used, and only these** (per the request): the prototype ([`prototype/README.md`](README.md), [`prototype/app/README.md`](app/README.md), [`prototype/app/index.html`](app/index.html), [`prototype/domain-schema.sql`](domain-schema.sql), [`prototype/screens/`](screens/)), the stakeholder profiles in [`knowledge/stakeholders/`](../knowledge/stakeholders/README.md) with the finding rows they cite in [`knowledge/findings.csv`](../knowledge/findings.csv), and the organisers' synthetic files in [`sample_data/`](../sample_data/) (the team's counts are the `DAT` rows). Not consulted: the business statement, the technical solution overview, `prototype/gate-1-pack.md`, and both `prototype/*/business_requirements.md`.

**Citation keys.**
- `HAL-03`, `EIR-14`, `DAT-11` … a finding row in `knowledge/findings.csv`. Its limit is carried where it changes the meaning.
- `PROTO:<area>` behaviour of the prototype (`index.html` / `domain-schema.sql`). A prototype is a draft built from the team's mockups; it is a design choice, not evidence of need.
- `SD:<file>` a count made from a sample file for this document. Synthetic data, not NPE's records.

**Status of a requirement.**
- **Confirmed**: a stakeholder stated the need or condition (finding ID given), and the prototype implements or is consistent with it. "Confirmed" means *stated*, never *approved* (rule 5).
- **Inferred**: implemented in the prototype or implied by the data model, with no stakeholder asking for it; or derived from a stated need by the team.
- **Unresolved**: a stakeholder condition, contradiction or open choice blocks it. Linked to an `OQ` below.

**Open questions** are `ROQ-nn` (requirements open questions), not the `OQ-nn` of `knowledge/open-questions.md`. Priority 1 blocks the core flow or a Council/IT gate; Priority 2 changes scope or the data model; Priority 3 is detail.

---

## 1. Business objectives and capabilities

### Objectives

| ID | Objective | Evidence | Status |
|---|---|---|---|
| OBJ-01 | Shorten the time a station card that no longer matches its board stays in use at the station. | Out-of-date cards are found only when followed (`HAL-39` group, `BRA-20`, `MIR-36`); a card left up after a change is "worse than none" (`HAL-36`); Santa would care that nobody is hurt "because a card said something that stopped being true" (`SAN-08`). No count of stale cards exists (`HAL-17`, `HAL-39`). | Confirmed |
| OBJ-02 | Give every card a responsible role that is told when its board changes and confirms the replacement. | Checking a corrected card is nobody's job (`BRA-41`, `HAL-24` group); nobody can name a card owner (`BRA-20`, `MRS-01`, `SAN-13`); an owner must be there the morning a revision changes and findable a year later (`HAL-42`). | Confirmed (need); owner itself Unresolved (ROQ-01) |
| OBJ-03 | Let elves who read neither English nor German read their station's cards and guide. | About 30% of new elves prefer neither language (`SAG-07`, proxy); 393 of 1,237 first-season elves in the sample (`DAT-02`); cards and course are English or German only (`SAG-39`, `HAL-10`); "training in my language" missing for 92 respondents (`DAT-09`). | Confirmed |
| OBJ-04 | Answer a newcomer's repeat question from a station binder before it reaches the veteran. | About 25 questions make about 70% of about 1,100 marks (`HAL-03`, one person, tally not seen); a sheet "might cut the third time I'm asked, not the first" (`HAL-36`); "asking the same veteran 100 times" helped 135 respondents (`SD:exit_survey`). | Confirmed (need), Inferred (binder as answer) |
| OBJ-05 | Record near misses that involve a card without identifying any elf. | No near-miss form anyone has seen (`HAL-24` group, `BRA-15` group); near misses not in the incident log (`SAG-08`); 3 of 190 sample incidents record a near miss (`DAT-11`). | Confirmed |
| OBJ-06 | Report progress at hall and month level only, inside the Works Council agreement. | Team and hall measures are fine, nothing tracks or ranks individual elves (company §6); hall-level card counts are "a record about equipment and about the hall" (`EIR-49`, alone, a description). | Confirmed (condition) |

**Explicit non-objectives** (said by stakeholders, carried as boundaries): the tool does not claim elves learn faster (`SAN-10`, `SAN-14`); it does not assess any elf's readiness (`EIR-15`, `EIR-19`, `HAL-28` group); it does not touch live stations, lines or veterans before the Night (`BRA-06`).

### Capabilities

| ID | Capability | Requirement groups |
|---|---|---|
| CAP-01 | Hall and station register: halls, stations, responsible role, workers' reading languages | §5 FR-REG |
| CAP-02 | Station cards: boards, cards, revisions, text per language, print | §5 FR-CARD |
| CAP-03 | Change requests and the STOP-card flow to replace a card on the floor | §5 FR-REQ |
| CAP-04 | Work queues and bells: what waits for action, where | §5 FR-Q |
| CAP-05 | Card change history | §5 FR-HIST |
| CAP-06 | Anonymous near-miss notes on a card | §5 FR-NM |
| CAP-07 | Station guide: questions, veteran answers, printed binder, January review | §5 FR-GUIDE |
| CAP-08 | Hall-and-month report | §5 FR-RPT |
| CAP-09 | Working-as role switch (demo) and future access control | §8 PERM |

---

## 2. Actors and responsibilities

"Role" means a job title shown on screen. No actor is stored by name (see INV-01). Who fills each role at NPE is not settled.

| ID | Actor | Responsibility in the tool | Evidence | Status |
|---|---|---|---|---|
| ACT-01 | Board changer ("Setup technician" in the prototype's Working-as switch, described as "Changes boards: sees only requests"; the prototype README calls this person the mechanic) | Takes the old card down at every position, hangs a STOP card, files the change request. | `PROTO:roles`, `PROTO:requests`. Bench technicians hear a revision first, by sound (`BRA-36`, `HAL-51`). Nobody could name who decides or announces revisions (`HAL-35`, `BRA-15` group, `TOV-02`). **No stakeholder said the board changer would file requests.** | Unresolved (ROQ-02) |
| ACT-02 | Station responsible (a role per station: setup, intake, quality or repair technician, shift lead) | Writes the new card revision in every station language; reads the station's near-miss notes; answers and checks guide questions; confirms paper replaced. | `PROTO:station.resp`. Halvard writes cards at his stations unassigned (`HAL-34`, `HAL-39`); wants to sign off his own corrected cards (`HAL-55`); a confirming role needs rostered hours outside October, years at the stations and the say to pull a card the same day (`BRA-23`, alone); role, not name (`EIR-14`). In the prototype no Working-as role is the station responsible: the halls administrator does the edits. | Inferred (role); holder Unresolved (ROQ-01) |
| ACT-03 | Halls administrator | Opens halls, stations, cards, workers, notes, guide and the Cards queue; edits cards and confirms replacements in the prototype. Cannot open Requests or Report. | `PROTO:roles`. No stakeholder volunteered to administer a system (`HAL-45`, `BRA-30`, `SAG-43`, all group); Pip: "I already am, more or less" (`PIP-25` group). | Unresolved (ROQ-05) |
| ACT-04 | Hall responsible | Sees one hall only (Electronics in the demo) and its stations; searches the station guide for a newcomer, records new questions, runs the January review. | `PROTO:roles`, `PROTO:guide`. One named owner per hall list (`SAG-35`, reaction). | Inferred |
| ACT-05 | Santa | Superadmin in the prototype: sees and does everything. | `PROTO:roles`. Santa wants results across more than one hall (`SAN-16`) and nobody "ranked or watched" (`SAN-11`). | Inferred |
| ACT-06 | Any elf at the station | Reads the paper card and guide; may leave an anonymous near-miss note. | Cards are paper on hooks; no screens or phones on the floor (`HAL-10`, `HAL-57`, `MIR-18`). | Confirmed (reader); note-writer Inferred |
| ACT-07 | Quality | Not an actor in the flow. Wants quick notice of changed boards for batch release; has not been told card checks are Quality's (`TOV-01`–`TOV-03`, groups, leading questions). | — | Unresolved (ROQ-04) |
| ACT-08 | Works Council | Sees the design in writing before it runs; sets the minimum group size (`EIR-04`, `EIR-05`, `EIR-07`). | — | Confirmed (condition) |
| ACT-09 | IT (Pip Kettleby) | Hosts inside the North Pole data centre; must not be blamed for wrong content; needs a named owner (`PIP-14`, `PIP-18`, `PIP-29`, `PIP-32`). | — | Confirmed (condition) |
| ACT-10 | Elf People (Saga Mistel) | Owns ElfHR and rosters; would not want Elf People recording which elf speaks which language (`SAG-36`). | — | Confirmed (condition) |
| ACT-11 | Translator / language reader | Reads a translation who reads the language and knows the station (`SAG-36`). Today whoever is nearby (`HAL-59`, `MIR-21`). | — | Unresolved (ROQ-07) |

---

## 3. Data inputs (sample data) and what they support

All counts describe the organisers' synthetic sample, not NPE (brief §6). Hall names need the team's mapping of 45 spellings (`DAT-05`); a different mapping changes every hall count.

| ID | Input | Shape | What it supports | Limits |
|---|---|---|---|---|
| DIN-01 | `elfhr_seasonal_extract.csv` | 3,000 rows: elf_key, department, hall_or_team (45 spellings), role, seasons_worked, previous_hall_or_team (1,863 blank), contract dates, left_early (Y/yes/N/blank), onboarding_completed, course_attended, preferred_language (30 spellings, e.g. `English`/`EN`). | Station-language demand: languages present per hall (`DAT-02`); seed for worker language mix in demo data. No station field (`SAG-01`). | Language is a preference, not reading ability (`DAT-02`). Recording which elf reads which language is contested (`SAG-36`, ROQ-06). |
| DIN-02 | `exit_survey.csv` | 2,500 rows, no elf key or hall (`DAT-10`); fixed-string answers. | Guide question seeds: "which board revision is which" 89, "who to ask when the veteran is busy" 83, "how to use my station" 84, "how to log rejects in FORGE" 84, "where things are kept (battery trays!)" 54, "a map of the hall" 72 (`DAT-09`, `SD:exit_survey`). "The laminated cards at the station" helped 142 (`SD:exit_survey`). | Finishers only (`SAG-04`); no theme coding. |
| DIN-03 | `workplace_incident_log.csv` | 190 rows: id, date, hall (18 spellings), equipment (21), seasons_worked, weeks_since_start (24 blank), severity (minor/first aid/lost time/serious), description. | Safety topics for guide answers "shown by the veteran" (e.g. soldering station 31 rows, lathe 32: `SD:incidents`); station hazard evidence. No description names a card, revision or whiteboard (`DAT-12`). | Counts, not rates (`DAT-11`). No cause field. |
| DIN-04 | `hollow_page_index.csv` | 9,000 pages: id, title, space, author, owner (1,223 blank, 198 deactivated), created, last_edited, views. 510 titles start "Station setup:" (`SD:hollow_index`). | Shows why card content cannot be imported from The Hollow as truth (`DAT-16`, `DAT-17`). | No station, revision or language field (`PIP-07`). |
| DIN-05 | `hollow_page_texts.csv` | 203 texts; 165 are placeholders or pointers (`DAT-18`); conflicting answers on rev D, battery trays, rejects logging. | Guide questions that must stay **open** until a veteran answers (prototype keeps them open rather than copying The Hollow). | Selection method unknown (`PIP-03`). |
| DIN-06 | `onboarding_course_slides.csv` | 112 slides, last revised 2021–2022; no slide names a hall or machine (`DAT-14`); flagged stale notes, e.g. incident reporting to Building 2 "closed in 2023? Check" (`DAT-15`). | "Where do I report a burn?" stays open (`DAT-15`). Course carries no station content, so the station is the place for it. | Slide text is not what a trainer says. |

**Output datasets of the tool** are defined in §6 (entities) and §5 FR-RPT (report). The tool imports none of the sample files at run time; they seed demo content only (Inferred, `PROTO:seed`).

---
## 4. Invariants and business rules

### Invariants (bind every requirement)

| ID | Invariant | Evidence | Status |
|---|---|---|---|
| INV-01 | The system shall store no elf's name; every responsible, checker and confirmer is a role. | `EIR-14` (owner a role, never one blamed elf); `EIR-31` (a kept name is not anonymous); company §6. | Confirmed (condition) |
| INV-02 | The system shall record no author, shift, time of day or reader for a near-miss note, guide question or review talk. | `EIR-14`, `EIR-18` (no log of who read what), `EIR-26` (no log of an individual's questions). | Confirmed (condition) |
| INV-03 | Every count that leaves a station page shall be grouped by hall and month only, never by bench, shift, elf or role holder. | `EIR-21`, `EIR-42`, `EIR-49`, `EIR-50`; company §6. | Confirmed (condition) |
| INV-04 | The system shall not feed contracts, rehiring, pay, promotion, rostering or readiness judgements. | `EIR-02`, `EIR-15`, `EIR-19`, `EIR-20`, `EIR-23`. | Confirmed (condition) |
| INV-05 | The system shall not join its data with ElfHR rows, the incident log or IT access logs. | `EIR-26`, `EIR-39`(b), `PIP-11`. | Confirmed (condition) |
| INV-06 | English shall be the source text of every card and guide sheet; every other language is a translation of it. | `PROTO:langsOf`, `domain-schema.sql` card_text. Saga wants the dated original beside a translation (`SAG-36`). | Inferred |
| INV-07 | The system shall not permit a paper card to be printed while it is known not to match its board. | `PROTO:printCard`. A card left up after a change is "worse than none" (`HAL-36`). | Inferred (rule); need Confirmed |

### Business rules and calculations

| ID | Rule | Evidence | Status |
|---|---|---|---|
| BR-01 | A card has exactly one status: `current`, `needs_update` or `needs_replacement`. | `PROTO:STATUS`, schema `card.status` CHECK. | Inferred |
| BR-02 | A change request covers one board at one station; it flags every card of that board at that station and no other card. | `PROTO:request` (since 15 Dec 2026, at a team member's request). Nobody can count how many stations a revision touches (`HAL-17`). | Inferred; scope Unresolved (ROQ-08) |
| BR-03 | A request is **open** while any card it flagged is not `current`; otherwise **closed**. Request state is derived, not stored. | `PROTO:reqOpen` L357, schema `hall_tile`. | Inferred |
| BR-04 | Saving a card edit increments the revision by 1 and sets status `needs_replacement`. | `PROTO` L979–986; schema trigger `new_revision_needs_replacement`. | Inferred |
| BR-05 | A card moves to `current` only from `needs_replacement`, and only by a manual confirmation that the STOP card is down and the new paper hangs at every position. | `PROTO` L997–1001; schema trigger `confirm_only_after_update`. Nobody checks a corrected card today (`HAL-24` group, `BRA-41`). | Inferred; confirmer Unresolved (ROQ-01) |
| BR-06 | Station red bell = count of the station's cards whose status ≠ `current`. Shown only when > 0. | `PROTO` L356, schema `station_tile.bell`. | Inferred |
| BR-07 | Hall red bell = count of open requests with at least one flagged card in the hall. Shown only when > 0. | `PROTO` L358, schema `hall_tile.bell`. | Inferred |
| BR-08 | Yellow bell = count of `open` guide questions (station), or their sum over the hall's stations (hall). | `PROTO` L420, schema `station_tile.yellow_bell`. | Inferred |
| BR-09 | Station languages = English plus every language read by at least one worker at the station, in a fixed language order. | `PROTO:langsOf` L368, schema `station_language`. Recording each worker's language is contested (`SAG-36`, `EIR-11`). | Unresolved (ROQ-06) |
| BR-10 | Every station language version of a card shall have the same number of steps as the English. | `PROTO` L982–983. | Inferred |
| BR-11 | A language with no stored translation shows the machine translation of the English, labelled as such. | `PROTO:stepsIn`, `autoTr`; schema `card_text` comment. Saga wants a translation read by someone who knows the language and the station (`SAG-36`); nobody checks translated safety text today (`HAL-58`). | Unresolved (ROQ-07) |
| BR-12 | Request progress = three counts over its n flagged cards: (1) STOP cards up (always done), (2) updated = cards whose status ≠ `needs_update`, (3) paper replaced = cards `current`. A step is complete when its count = n. | `PROTO` L542. | Inferred |
| BR-13 | Days from request to paper replaced, per request and hall = (latest `current` history time among its cards in the hall, linked to that request − request time) / 1 day; defined only when all those cards are `current`. Hall value = mean over closed requests, 1 decimal, with the request count. | `PROTO:closedAt` L566–582. Baseline unknown: Halvard's accounts range from "wasn't weeks" to "a week or more" (`HAL-02`, `HAL-35`). | Inferred |
| BR-14 | A near-miss note keeps only the card, the month (`YYYY-MM`) and the text, plus a dealt-with flag. | `PROTO` L326, schema `near_miss_note`; `EIR-14`. | Confirmed (condition) |
| BR-15 | A guide question is `open` (no answer), `closed` (answered, not printed) or `printed` (in the binder); `open` ⇔ answer is empty. | Schema `guide_question` CHECK; `PROTO:QA_STATE`. | Inferred |
| BR-16 | Guide asks are counted per hall and month: a search answered by a printed sheet adds 1 to *repeat*; recording a new question adds 1 to *new*. | `PROTO` L711, schema `guide_ask_count`. | Inferred |
| BR-17 | Season = calendar year of today, minus 1 if the month is before September. | `PROTO` L794, L923; schema comment "2026 = the season starting in September 2026". | Inferred |
| BR-18 | At most one January review talk is kept per station and season; a new save replaces it. | `PROTO` L927, schema `guide_review_talk` PK. | Inferred |
| BR-19 | Answers about things that can hurt someone use the fixed answer "A veteran shows this at the station. Call them." | `PROTO:HANDS`. Mira will not trust paper on anything that can hurt someone (`MIR-20`, one worker); a returner must never teach soldering (`HAL-52`). | Confirmed (need), Inferred (wording) |

---
## 5. Functional requirements

Format: **ID — requirement.** Source · Acceptance criteria (AC, Given/When/Then, testable) · Depends on · Status.

### FR-REG — Halls, stations and workers (CAP-01)

**FR-REG-01 — The system shall list every hall with its station count, red bell and yellow bell.**
- Source: `PROTO:viewHalls`; six production halls (company §4, §9).
- AC: Given 6 halls, when the halls page opens, then 6 tiles show name and "N stations"; a bell shows only when its count (BR-07, BR-08) > 0.
- Depends on: BR-07, BR-08. Status: Inferred.

**FR-REG-02 — The system shall list a hall's stations, each with workers count, cards count, responsible role, open near-miss notes count, guide sheet and open-question counts, and bells.**
- Source: `PROTO:viewHall`, schema `station_tile`.
- AC: Given a station with no responsible, then the tile shows "No responsible assigned" in the warning style. Given 0 open notes, then no notes link shows. Given 0 open questions, then only the sheet count shows.
- Depends on: BR-06, BR-08, FR-NM-04. Status: Inferred.

**FR-REG-03 — The system shall allow a station to have no responsible role and shall show that gap wherever the station's work is listed.**
- Source: nobody could name a card owner (`BRA-20`, `MRS-01`, `SAN-13`); `PROTO` stations Lathe, Stuffing, Ribbons and bows.
- AC: Given a station with no responsible, then the station tile, Cards queue ("not assigned"), notes page banner and report column (FR-RPT-02) each show it.
- Depends on: —. Status: Confirmed (gap), Inferred (display).

**FR-REG-04 — The system shall store a station's workers as code, years of experience and reading language, without names.**
- Source: `PROTO:viewWorkers`, schema `worker`. Conditions against: `SAG-36` (Elf People should not record who speaks which language), `EIR-11` (prior seasons in front of a lead not approved by default, group), `EIR-23`.
- AC: Given the workers page, then each row shows code, years and language only; no name field exists in the data model.
- Depends on: INV-01. Status: **Unresolved (ROQ-06)**.

**FR-REG-05 — The system shall let an administrator create, edit and retire halls, stations, boards, responsible roles and workers.**
- Source: none in the prototype (seed only, no edit screens); needed for any real use.
- AC: Given the administrator, when a station is added to a hall, then it appears on the hall page with 0 cards. Given a station with cards, when retire is attempted, then the system refuses or requires the cards to move first (rule to be set).
- Depends on: PERM-01. Status: Inferred; owner Unresolved (ROQ-05).

### FR-CARD — Station cards (CAP-02)

**FR-CARD-01 — The system shall show a station's cards grouped by board, each card marked when its status is not `current`.**
- Source: `PROTO:viewCards`.
- AC: Given Soldering with boards EL-01 and EL-02, then the side list shows both boards with their cards; a non-current card carries a bell icon. Given no card code in the route, then the first card opens. Given a card of another station in the route, then "Not found" shows.
- Depends on: BR-01. Status: Inferred.

**FR-CARD-02 — The system shall show a card's title, status, code, board, revision and numbered steps in any station language the viewer selects.**
- Source: `PROTO:viewCards`; `SAG-07`, `DAT-02`.
- AC: Given a station with languages en, pl, uk, then three language tabs show. Given a selected language the station does not offer, then English shows.
- Depends on: BR-09, BR-11. Status: Inferred.

**FR-CARD-03 — The system shall let the station responsible save a new revision with steps in every station language.**
- Source: `PROTO` edit L979–986; Halvard writes and fixes cards himself (`HAL-34`, `HAL-63`).
- AC: Given a card at revision n, when every language has the same step count as English and the edit is saved, then revision = n+1, status = `needs_replacement`, and a history row is written (FR-HIST-01). Blank lines are dropped and lines trimmed before counting.
- Depends on: BR-04, BR-10, PERM-02. Status: Inferred.

**FR-CARD-04 — The system shall refuse an edit whose English text is empty or whose language versions differ in step count.**
- Source: `PROTO` L982–983.
- AC: Given empty English, then "The English instruction cannot be empty." Given English 4 steps and Polish 3, then "Every language must have as many steps as the English (4)." and nothing is saved.
- Depends on: FR-CARD-03. Status: Inferred.

**FR-CARD-05 — The system shall print a card in the selected language with code, board, station, revision, print time and a take-down instruction.**
- Source: `PROTO:printCard` L1020–1025; cards are laminated paper on hooks (`HAL-57`); cards are not always dated (`HAL-44`).
- AC: Given a `current` card, when Print is pressed, then the print area holds only that card: title, steps, "code · board · station · Revision n", "Printed <date time>" and "Take the old card down and throw it away".
- Depends on: INV-07. Status: Inferred. Open: one language per sheet or several (ROQ-10).

**FR-CARD-06 — The system shall disable printing of a card in status `needs_update` and say why.**
- Source: `PROTO` L1021; INV-07.
- AC: Given K-116 in `needs_update`, then Print is disabled with "Printing is not available: first update the card for the new board."; a direct call to print also does nothing.
- Depends on: INV-07. Status: Inferred.

**FR-CARD-07 — The system shall show on a `needs_update` card that a STOP card hangs, with the board, the request and the instruction to update the card.**
- Source: prototype README flow step 1; `HAL-51` (alone, reaction to a described design).
- AC: Given a card flagged by R-1, then its page reads "Needs update", names the board and R-1, says a STOP card hangs at the positions, and offers "Update card".
- Depends on: FR-REQ-02. Status: Inferred.

**FR-CARD-08 — The system shall show each card's "Sample" picture.**
- Source: schema `card.sample_image`; Mira's card showed the finished bow, not the steps (`MIR-02`, `MIR-06`). Prototype uses one fixed drawing for every card.
- AC: Given a card with a sample image, then it shows beside the steps; given none, then a placeholder states that no sample exists.
- Depends on: —. Status: Inferred.

**FR-CARD-09 — The system shall let the station responsible create a card for a board at a station and retire a card no longer used.**
- Source: none in the prototype (65 seeded cards, no create or retire screen). "Nobody keeps a list of the cards" (`HAL-49`, `BRA-20`); card counts per hall never made (`HAL-55`, `BRA-39`).
- AC: Given a new card saved with English title and ≥ 1 step, then it gets a unique code, revision 1, status `needs_replacement` (paper not yet hung) and a history row. A retired card leaves every list and bell but keeps its history.
- Depends on: FR-CARD-03, FR-HIST-01. Status: Inferred; initial status Unresolved (ROQ-23).

### FR-REQ — Change requests and STOP cards (CAP-03)

**FR-REQ-01 — The system shall let the board changer file a change request naming hall, station, board and what changed.**
- Source: `PROTO:viewRequests` L1007–1017. No revision notice reaches the hall today (`HAL-35`, `BRA-15` group, `TOV-03`).
- AC: Given the request form, then station is disabled until a hall is chosen and board until a station is chosen; changing hall clears station and board; the board list shows only boards with cards at that station, each with "(n cards)".
- Depends on: BR-02, PERM-03. Status: Inferred; filer Unresolved (ROQ-02).

**FR-REQ-02 — The system shall, on saving a request, set every card of that board at that station to `needs_update` and log it with the request.**
- Source: `PROTO`, schema trigger `request_outdates_cards`.
- AC: Given Testing with board EL-05 (3 cards) and EL-05 also at Calibration, when a request for EL-05 at Testing is saved, then the 3 Testing cards are `needs_update` with history rows citing the request, and Calibration's EL-05 cards stay `current`.
- Depends on: BR-02, FR-HIST-01. Status: Inferred.

**FR-REQ-03 — The system shall not offer the save action until the filer ticks that a STOP card hangs at every position.**
- Source: `PROTO` L553, L1004; `HAL-51` (empty hook sends the elf to the veteran; a wrong card stays up until the owner arrives).
- AC: Given the tick unticked, then "Board replaced" is hidden; ticked, shown; unticked again, hidden. A submit without the tick is refused with "Tick that a STOP card hangs…".
- Depends on: FR-REQ-01. Status: Inferred; whether every station needs a STOP card is Unresolved (ROQ-03).

**FR-REQ-04 — The system shall refuse a request without hall, station, board, or with a reason under 5 characters.**
- Source: `PROTO` L1007–1017.
- AC: Each missing field gives its own message ("Choose a hall." / "Choose a station." / "Choose a board." / "Describe what changed (a few words at least).") and nothing is saved.
- Depends on: FR-REQ-01. Status: Inferred.

**FR-REQ-05 — The system shall list all requests newest first with code, where (hall › station), board, reason, time, open/closed state and three-step progress.**
- Source: `PROTO` L537, L542.
- AC: Given R-1 with 2 cards, one `current` and one `needs_replacement`, then R-1 shows "Open", "2. Updated 2/2" complete and "3. Paper replaced 1/2" incomplete.
- Depends on: BR-03, BR-12. Status: Inferred.

**FR-REQ-06 — The system shall close a request automatically when all its flagged cards are `current`.**
- Source: prototype README; BR-03.
- AC: Given R-2 with one card, when that card is confirmed `current`, then R-2 shows "Closed" and the hall bell drops by 1.
- Depends on: BR-03, FR-CONF-01. Status: Inferred.

**FR-REQ-07 — The system shall define what happens when a request flags a card already under another open request.**
- Source: `PROTO` allows it and pushes a `needs_replacement` card back to `needs_update` (agent read of L1007–1017). No rule stated anywhere.
- AC: To be written once ROQ-09 is settled.
- Depends on: BR-02. Status: **Unresolved (ROQ-09)**.

### FR-CONF — Confirming the paper replacement

**FR-CONF-01 — The system shall let the station responsible confirm that the STOP card is down and the new card hangs at every position, setting the card `current`.**
- Source: `PROTO` L997–1001; schema trigger `log_replacement`; nobody checks a corrected card today (`BRA-41`).
- AC: Given a `needs_replacement` card, when the tick is set and confirm pressed, then status = `current` and a history row cites the request. Without the tick: "Tick that the STOP card is taken down at every position and the new card hangs." and no change.
- Depends on: BR-05, PERM-02. Status: Inferred; confirmer Unresolved (ROQ-01).

**FR-CONF-02 — The system shall refuse to set a `needs_update` card to `current`.**
- Source: schema trigger `confirm_only_after_update`.
- AC: Given a `needs_update` card, then no confirm control shows, and a direct status change is rejected with "update the digital card before confirming the paper replacement".
- Depends on: BR-05. Status: Inferred.

### FR-Q — Work queues and bells (CAP-04)

**FR-Q-01 — The system shall list, factory-wide, cards in `needs_update` ("update the digital card") and cards in `needs_replacement` ("print and hang the paper card") in two separate lists.**
- Source: `PROTO:viewTodo`; Bram learns a card was wrong when an elf does it the wrong way round (`BRA-20`).
- AC: Each row shows card (link), board, hall › station, responsible ("not assigned" if none), revision. Empty lists show "Every digital card matches its board." / "No paper card is waiting to be replaced."
- Depends on: BR-01. Status: Inferred.

**FR-Q-02 — The system shall show in the navigation the count of non-current cards and the count of open requests, hiding a count of 0.**
- Source: `PROTO:tabs` L423.
- AC: Given 6 non-current cards and 4 open requests, then tabs read "Cards (6)" and "Requests (4)".
- Depends on: BR-03, BR-06. Status: Inferred.

**FR-Q-03 — The system shall notify the station responsible when a request flags a card at their station.**
- Source: an owner must be told of revisions (`HAL-29` group, `HAL-42`); prototype shows bells only, no notification. Floor has no screens or phones (`HAL-10`, `MIR-18`).
- AC: To be written once the channel is chosen (ROQ-11).
- Depends on: FR-REQ-02. Status: **Unresolved (ROQ-11)**.

### FR-HIST — Change history (CAP-05)

**FR-HIST-01 — The system shall append a history row (time, revision, status, request) on every card status change, and never edit or delete one.**
- Source: `PROTO:log` L342; schema `card_history`.
- AC: Given K-021 through the full flow, then history reads, newest first: current; replace paper (rev 2); "Board changed, STOP card hangs" (rev 1, R-2); current (rev 1).
- Depends on: BR-01. Status: Inferred.

**FR-HIST-02 — The system shall show a card's history with When, Revision, Event and Request.**
- Source: `PROTO:historyHTML`.
- AC: Event labels are "Current (paper in place)", "Board changed, STOP card hangs", "New revision, paper waiting to be replaced".
- Depends on: FR-HIST-01. Status: Inferred.

**FR-HIST-03 — The system shall keep each revision's text so a past revision can be read.**
- Source: Saga wants the hall's dated original kept beside a translation (`SAG-36`); an owner must be findable a year later (`HAL-42`). Prototype keeps only the latest text.
- AC: Given K-014 at revision 2, then revision 1's steps in every language can be opened from its history row.
- Depends on: FR-HIST-01. Status: Inferred.

### FR-NM — Anonymous near-miss notes (CAP-06)

**FR-NM-01 — The system shall let anyone leave a near-miss note under a card, storing only card, current month and text.**
- Source: `PROTO` L988–994; schema `near_miss_note`; `EIR-14` (notes must not point at someone by shift and station). Halvard caught a stale-card setup by ear and did not log it (`HAL-11`, one account).
- AC: Given a valid note, then a row is stored with card, `YYYY-MM` and text, and "Note left. Thank you." shows. No author, time or shift is stored.
- Depends on: INV-02, BR-14. Status: Confirmed (condition), Inferred (form).

**FR-NM-02 — The system shall refuse a note shorter than 10 characters after trimming, keeping the typed text.**
- Source: `PROTO`, schema CHECK `length(text) >= 10`.
- AC: Given "Hot", then "Describe briefly what happened (a few words at least)." and the text stays in the box.
- Depends on: FR-NM-01. Status: Inferred.

**FR-NM-03 — The system shall refuse a note that names a clock time or a shift, keeping the typed text.**
- Source: `PROTO:SHIFT_OR_TIME` L715; `EIR-14`, `EIR-21`.
- AC: Given "at 14:30 on the night shift the guard…", then "Do not give a time or a shift: the note must be anonymous." Matches: `h:mm`/`h.mm`; "night|evening|morning|day|early|late shift"; "on the/my/this/that shift"; "yesterday", "tonight", "this morning".
- Depends on: FR-NM-01. Status: Inferred. Open: whether names must also be refused here as in the guide (ROQ-13).

**FR-NM-04 — The system shall show a station's notes, open first then newest month first, to the station's responsible role only, with a "dealt with" action.**
- Source: `PROTO:viewNotes` L558–562; prototype does not enforce the role.
- AC: Given Testing with 2 notes, one dealt with, then the open note is first; marking it dealt with greys it out; dealt-with cannot be undone. Given a station with no responsible, then a banner says "No responsible assigned. Nobody reads these notes."
- Depends on: PERM-02, FR-REG-03. Status: Inferred.

**FR-NM-05 — The system shall decide whether notes are allowed at stations small enough that a card and month point to one elf.**
- Source: prototype README point 8; `EIR-14`, `EIR-21`, `EIR-33` (a role identifies an elf when one person holds it on a shift).
- AC: To be written after the Council's answer.
- Depends on: ROQ-12. Status: **Unresolved (ROQ-12)**.

### FR-GUIDE — Station guide (CAP-07)

**FR-GUIDE-01 — The system shall keep one guide per station of questions with an English question, optional English answer, topic, state, checking role and check date.**
- Source: schema `guide_question`; `HAL-03` (about 25 questions are about 70% of marks; one person, tally not seen); exit-survey gaps (`DAT-09`).
- AC: Topics are exactly "Places and materials", "How the work goes", "When something is wrong". An `open` question has no answer; a `closed` or `printed` one has one.
- Depends on: BR-15, INV-06. Status: Inferred.

**FR-GUIDE-02 — The system shall search a station's guide, showing a question when every typed word appears in its question or answer in any stored language, case ignored.**
- Source: `PROTO` L841–849.
- AC: Given "cable", then only questions containing "cable" show. Given words with no match, then "Not in the binder. Write the new question down below." shows and the search text is copied into an empty new-question field.
- Depends on: FR-GUIDE-01. Status: Inferred.

**FR-GUIDE-03 — The system shall count a repeat ask when the hall responsible opens a printed sheet from the search ("Already in the binder").**
- Source: `PROTO`; BR-16.
- AC: Given Electronics December repeat = 9, when "Already in the binder: show the sheet" is pressed, then it reads 10.
- Depends on: BR-16. Status: Inferred.

**FR-GUIDE-04 — The system shall record a new question as `open` in any one language and count it as a new ask for the hall and month.**
- Source: `PROTO` L876–891.
- AC: Given no language filled, then submit is disabled. Each filled language needs ≥ 8 characters. A question equal (case ignored) to an existing one at the station is refused with "This question is already in the binder. Find it with the search." A question in English is stored as the English; otherwise the wording is kept as that language's text and English is pending (see ROQ-14).
- Depends on: BR-16, FR-GUIDE-07. Status: Inferred.

**FR-GUIDE-05 — The system shall save a veteran's answer only after the recorder ticks that they read it back to the veteran, setting state `closed`, checking role and today's date.**
- Source: `PROTO` L903–918. Halvard wants to sign off his own corrected text; rough notes stay private until he signs (`HAL-55`). A confirmer who never stood at the station confirms a wrong answer (`HAL-36`, `HAL-61`).
- AC: Answer ≥ 5 characters; without the tick, refused and text kept. Checking role defaults to the station's responsible, else "setup technician". Answering a `printed` question warns that the sheet must be reprinted and sets it `closed`.
- Depends on: INV-01, FR-GUIDE-07. Status: Inferred.

**FR-GUIDE-06 — The system shall offer "The veteran shows this" to fill the fixed hands-on answer in every language.**
- Source: BR-19; `MIR-20`, `HAL-52`, `HAL-06`.
- AC: When pressed, then the English answer and each translation are set to the fixed text and its translations.
- Depends on: BR-19. Status: Confirmed (need), Inferred (control).

**FR-GUIDE-07 — The system shall refuse a question, answer, translation or review note that names a person, a shift or a time.**
- Source: `PROTO:PRIVACY` L716 (shift/time pattern of FR-NM-03, plus "newcomer|new elf|veteran|elf" followed by a capitalised word); `EIR-26`.
- AC: Given "Ask veteran Halvard", then refused with "Remove the name, shift or time…" and the text kept.
- Depends on: INV-01, INV-02. Status: Inferred. Limit: pattern-based; a bare name passes (see EX-09).

**FR-GUIDE-08 — The system shall print one sheet, or the whole binder, with a contents page by topic and each sheet in every station language, setting the printed questions to `printed`.**
- Source: `PROTO` L817–835; Saga: language named on the sheet, dated original beside it (`SAG-36`).
- AC: Each sheet starts a new page with station · topic, English question, then per language the question and answer labelled "(Language, corrected translation)" or "(Language, machine translation)", or "Translation to come." when empty. Footer: "Checked by: <role>, <date>. Printed <date time>." "Print the whole binder" is disabled when no question is `closed` or `printed`.
- Depends on: BR-11, FR-GUIDE-05. Status: Inferred.

**FR-GUIDE-09 — The system shall keep a hand-corrected translation separately from the machine translation and store it only when it differs.**
- Source: `PROTO` L887, L914–915, `data-auto`; schema `guide_question_text`.
- AC: Given the English answer is typed while a translation field is untouched, then that field follows the machine translation; once edited by hand, it no longer follows; on save, a translation equal to the machine one is not stored.
- Depends on: BR-11. Status: Inferred; who may correct is Unresolved (ROQ-07).

**FR-GUIDE-10 — The system shall run a January review per station and season: record what the veteran said changed, is missing or is wrong, then confirm, correct or remove each sheet.**
- Source: `PROTO:viewReview` L792; schema `guide_review_talk`. Veterans' time January–August could be rostered (`BRA-24`); even 20–30 minutes of rostered off-season time triggers scheduling consultation (`EIR-37`).
- AC: The talk needs at least one of the three fields and passes FR-GUIDE-07. "Confirmed" sets the check date to today without changing state. "Remove" needs a second press ("Remove for good") and deletes the question.
- Depends on: BR-17, BR-18. Status: Inferred; scheduling Unresolved (ROQ-15).

### FR-RPT — Hall-and-month report (CAP-08)

**FR-RPT-01 — The system shall report, per hall: stations with a role ("x of y"), open requests at stations with no role, average days from request to paper replaced, and near-miss notes per month.**
- Source: `PROTO:viewReport` L566–582; `EIR-49` (hall-level card counts, alone, description); `BRA-23` (stop if no role gets hours).
- AC: Given R-4 at Woodcraft closed 2.1 days after it opened, then Woodcraft shows "2.1 (1 request)"; halls with no closed request show "—". Notes columns count all notes, dealt with or not.
- Depends on: BR-13, INV-03. Status: Inferred.

**FR-RPT-02 — The system shall report guide asks per hall and month (new, already there), printed sheets and open questions.**
- Source: `PROTO:guideReportHTML` L936.
- AC: The table carries the limit text "Only questions put to the responsible are counted… Fewer new questions is not yet success: newcomers may simply not dare to ask."
- Depends on: BR-16, INV-03. Status: Inferred.

**FR-RPT-03 — The system shall suppress any report cell below the Works Council's minimum group size.**
- Source: `EIR-05`, `EIR-39`(d), `EIR-42`, `EIR-45`; prototype shows small counts as they are, with "No minimum group size is set yet".
- AC: Given a minimum k and a cell count 0 < c < k, then the cell shows a suppression mark, and no other cell lets c be derived by subtraction (`EIR-42`).
- Depends on: ROQ-16. Status: **Unresolved (ROQ-16)**.

**FR-RPT-04 — The system shall not show halls side by side to any role until the Council says who may.**
- Source: `EIR-30` (not decided), `EIR-51` (counts must not judge a hall's people), `BRA-17` group.
- AC: To be written after ROQ-17.
- Depends on: ROQ-17. Status: **Unresolved (ROQ-17)**.

---
## 6. Business entities and relationships

Source: [`domain-schema.sql`](domain-schema.sql) and `PROTO` state. One factory, so no factory entity.

```mermaid
erDiagram
  HALL ||--o{ STATION : has
  RESPONSIBLE_ROLE |o--o{ STATION : "answers for"
  STATION ||--o{ WORKER : "has (no names)"
  STATION ||--o{ CARD : has
  BOARD ||--o{ CARD : "is described by"
  CARD ||--o{ CARD_TEXT : "per language"
  CARD ||--o{ CARD_HISTORY : logs
  CHANGE_REQUEST ||--o{ CARD_HISTORY : "cited by"
  STATION ||--o{ CHANGE_REQUEST : "one station"
  BOARD ||--o{ CHANGE_REQUEST : "one board"
  CARD ||--o{ NEAR_MISS_NOTE : "under"
  STATION ||--o{ GUIDE_QUESTION : binder
  GUIDE_QUESTION ||--o{ GUIDE_QUESTION_TEXT : "per language"
  HALL ||--o{ GUIDE_ASK_COUNT : "per month"
  STATION ||--o{ GUIDE_REVIEW_TALK : "per season"
  LANGUAGE ||--o{ WORKER : reads
```

| ID | Entity | Key fields | Rules | Status |
|---|---|---|---|---|
| ENT-01 | Hall | name (unique) | Six production halls (company §4). Names differ across NPE systems; no lookup table (`SAG-50`, `DAT-05`). | Confirmed (halls), Inferred (entity) |
| ENT-02 | Responsible role | role (unique text) | No person's name (INV-01). Pip wants a named person behind a role at any time (`PIP-30`): conflicts with INV-01 (ROQ-01). | Unresolved |
| ENT-03 | Station | hall, name (unique in hall), responsible role (nullable) | Null = nobody named (FR-REG-03). | Inferred |
| ENT-04 | Worker | code (unique), station, years_experience ≥ 0, language | One worker per workplace (schema comment). Contested (ROQ-06). | Unresolved |
| ENT-05 | Language | code, name | Prototype: en, pl, uk, fr. Sample has 30 spellings of ~20 languages (`SD:elfhr`). | Inferred |
| ENT-06 | Board | code (unique), name | Prototype also stores a hall but does not use it. | Inferred |
| ENT-07 | Card | code (unique), station, board, revision ≥ 1, status, sample image | BR-01, BR-04, BR-05. | Inferred |
| ENT-08 | Card text | card, language, title, steps | BR-10, BR-11. Past revisions not kept in schema (FR-HIST-03). | Inferred |
| ENT-09 | Change request | station, board, reason, created_at | BR-02, BR-03. No filer stored. | Inferred |
| ENT-10 | Card history | card, revision, status, request (nullable), at | Append-only (FR-HIST-01). | Inferred |
| ENT-11 | Near-miss note | card, month, text (≥ 10), handled | BR-14, INV-02. | Confirmed (condition) |
| ENT-12 | Guide question | station, topic (3 values), question, answer, state, checked_by_role, checked_at | BR-15. | Inferred |
| ENT-13 | Guide question text | question, language ≠ en, question, answer | FR-GUIDE-09. | Inferred |
| ENT-14 | Guide ask count | hall, month, new, repeat | BR-16, INV-03. | Inferred |
| ENT-15 | Guide review talk | station, season, changed, missing, wrong | BR-18. Veteran not named. | Inferred |

**Workplace gap.** The prototype assumes every card of a station hangs at every workplace, so "every position" means all of them. If cards hang at particular workplaces, a Workplace entity is needed (prototype README point 3). Unresolved (ROQ-18).

---

## 7. Workflows and state transitions

### WF-01 Card replacement on the floor

```mermaid
stateDiagram-v2
  [*] --> current
  current --> needs_update: change request saved (board changer, STOP tick)
  needs_replacement --> needs_update: another request for same board+station (prototype; ROQ-09)
  needs_update --> needs_replacement: new revision saved (responsible)
  current --> needs_replacement: edit without request (prototype allows; ROQ-19)
  needs_replacement --> needs_replacement: edit again (revision+1)
  needs_replacement --> current: confirm paper replaced (tick)
```

| ID | Transition | Actor | Guard | Effect | Status |
|---|---|---|---|---|---|
| ST-01 | any → `needs_update` | Board changer | Hall, station, board, reason ≥ 5, STOP tick | Request created; history row with request | Inferred |
| ST-02 | `needs_update` → `needs_replacement` | Station responsible | Step parity in every language | revision+1; history row with open request | Inferred |
| ST-03 | `needs_replacement` → `current` | Station responsible | Tick "STOP card down, new card hangs" | History row with request; request may close | Inferred |
| ST-04 | `needs_update` → `current` | — | Forbidden | Error (FR-CONF-02) | Inferred |
| ST-05 | `current` → `needs_replacement` (edit with no request) | Station responsible | Step parity | revision+1; history row, no request | Unresolved (ROQ-19) |

Printing never changes state; it is blocked only in `needs_update` (FR-CARD-06).

### WF-02 Change request lifecycle

Open (derived) while any flagged card ≠ `current` → Closed (derived) when all are `current` (BR-03). No cancel or withdraw exists; a request filed in error cannot be closed except by updating and confirming every card (EX-03, ROQ-20).

### WF-03 Guide question

```mermaid
stateDiagram-v2
  [*] --> open: recorded (new ask +1)
  open --> closed: answer saved + read-back tick
  printed --> closed: answer changed (reprint warning)
  closed --> printed: sheet or binder printed
  printed --> printed: found in search (repeat ask +1) / confirmed in January review
  closed --> [*]: removed in January review (2 presses)
  printed --> [*]: removed in January review (2 presses)
  open --> [*]: removed in January review (2 presses)
```

### WF-04 Near-miss note

Open → Dealt with (station responsible). One way; no reopen (FR-NM-04).

---

## 8. Permissions

The prototype has a "Working as" switch with no sign-in, stored in the browser; it gates pages, not actions. Real access control is not designed: Pip refuses shared role sign-ins (`PIP-33`), individual logins hidden from the tool need IT, the Council and Helga to agree (`PIP-33`), and Eira refuses any log of who read what (`EIR-18`). Every PERM row below beyond the demo switch is therefore **Unresolved (ROQ-21)**.

| ID | Permission | Santa | Board changer | Halls administrator | Hall responsible | Station responsible | Anyone at station | Source / Status |
|---|---|---|---|---|---|---|---|---|
| PERM-01 | Open halls, stations, cards, workers, guide, Cards queue | all | — | all | own hall | (not a demo role) | paper only | `PROTO:canSee` · Inferred |
| PERM-02 | Edit card, confirm replacement, read and handle near-miss notes, answer guide questions | yes | — | yes (demo) | own hall | intended holder | — | `PROTO` (no action gating); README: "only the station's role reads them" · Unresolved |
| PERM-03 | File change request; see requests list | yes | yes (only page; card codes not links) | — | — | — | — | `PROTO:canSee` · Inferred |
| PERM-04 | See report | yes | — | — | — | — | — | `PROTO:canSee` · Inferred; side-by-side halls Unresolved (ROQ-17) |
| PERM-05 | Leave near-miss note | yes | — | yes | yes | yes | intended, but no floor screen exists (ROQ-22) | `PROTO`, `HAL-10` · Unresolved |
| PERM-06 | Leaving a page the role may not see redirects to the role's landing page; breadcrumbs to forbidden pages are plain text | — | — | — | — | — | — | `PROTO` L432, L955 · Inferred |

**PERM-07 — The system shall check each action against the actor's role on the server, not only hide pages.** Source: prototype has no action gating (agent read of L385, L562). AC: Given a role without PERM-02, when it posts a card edit, then the request is refused. Status: Inferred (needed before any real use); mechanism Unresolved (ROQ-21).

---
## 9. Exceptions and edge cases

| ID | Case | Expected behaviour | Source | Status |
|---|---|---|---|---|
| EX-01 | Board used at several stations; request filed at one | Only that station's cards flag; others stay `current` with no warning. | `PROTO` (BR-02); `HAL-17` | Unresolved (ROQ-08) |
| EX-02 | Second request for a board+station whose cards are not yet `current` | Prototype re-flags them and pushes `needs_replacement` back to `needs_update`; request progress of the first request goes back. | `PROTO` | Unresolved (ROQ-09) |
| EX-03 | Request filed by mistake | No cancel; only way out is a revision and a confirmation per card, which raises revisions with no real change. | `PROTO` | Unresolved (ROQ-20) |
| EX-04 | Station has no responsible role | Request still flags cards; nobody is named to update or confirm; report counts it under "open requests with no role". | `PROTO`, `P-06` gap via `BRA-20`, `SAN-13` | Inferred |
| EX-05 | Worker reads a language with no translation stored | Card shows a copy of the English labelled as machine translation; guide prints "Translation to come." or the machine text. | `PROTO` | Unresolved (ROQ-07) |
| EX-06 | Station has no workers | Station languages = English only. | `PROTO:langsOf` | Inferred |
| EX-07 | Selected language is not a station language | Falls back to English. | `PROTO` L478, L723 | Inferred |
| EX-08 | Card edited while `current` (no request) | Revision+1, `needs_replacement`, history row with no request. | `PROTO` L979–986 | Unresolved (ROQ-19) |
| EX-09 | Free text names a person without the trigger words ("Ask Halvard") | Passes the privacy check. | `PROTO:PRIVACY` pattern | Unresolved (ROQ-13) |
| EX-10 | Near-miss note on a station with one or two benches | Month + card may point to one elf. | README point 8; `EIR-21`, `EIR-33` | Unresolved (ROQ-12) |
| EX-11 | Browser storage blocked | Demo keeps state in memory until reload. Not a requirement for a real system. | `PROTO` | Inferred (demo only) |
| EX-12 | Answer to a `printed` guide question changed | Sheet goes back to `closed` with a reprint warning; the old sheet stays in the binder until reprinted. | `PROTO` | Inferred |
| EX-13 | Unknown hall, station, card or question in the address | "Not found" with a link to halls. | `PROTO:notFound` | Inferred |
| EX-14 | Night shift finds a STOP card or empty hook | No night view; slips sit in an office tray until morning. | `HAL-57`, `HAL-10` | Unresolved (ROQ-24) |
| EX-15 | Board revision stamp unreadable or guidance conflicts | Elf stops and calls the shift's setup lead (today's practice). | `HAL-15` | Confirmed (practice) |
| EX-16 | Spare copies of a card left in drawers or aprons | Not tracked; numbered slips and blocking until all copies return "backfire". | `HAL-57` | Confirmed (constraint) |
| EX-17 | System clock vs demo date | Prototype uses the real clock (`DEMO_NOW` unused), so months, seasons and request times follow today's date. | `PROTO` L232, L343 | Inferred |

---

## 10. Non-functional requirements (evidence-backed only)

| ID | Requirement | AC | Source | Status |
|---|---|---|---|---|
| NFR-01 | The paper card and paper guide shall be the only things read at the station; no screen or phone is needed on the floor. | Every station-facing output has a print layout; no flow step needs a device at the bench. | `HAL-10`, `HAL-21` group, `MIR-02`, `MIR-18`; `PIP-08` | Confirmed |
| NFR-02 | The system shall run inside the North Pole data centre, alongside core systems, touching none of LISTA, FORGE, StockKeeper, Compass or ElfHR. | Deployment has no outbound data flow and no integration with those systems. | `PIP-14`, `PIP-17`, `PIP-18`, `PIP-24` | Confirmed (condition) |
| NFR-03 | The system shall keep no read log, page analytics or per-user activity log. | No analytics script; server logs hold nothing that points to an elf; retention written down. | `EIR-18`, `EIR-17`, `EIR-39` | Confirmed (condition); IT security log Unresolved (ROQ-21) |
| NFR-04 | Printed cards shall be legible at the hook: single card per sheet, ≤ 15 cm wide, title ≥ 22 pt, steps ≥ 16 pt, a 3 pt border. | Print preview matches. | `PROTO` print CSS; cards hang where newcomers don't look (`HAL-10`) | Inferred (sizes) |
| NFR-05 | Text shall be short and plain: one card, numbered steps. | Each step is one line; review against a plain-language checklist. | `MIR-19`, `MIR-32`, `BRA-37` (maybe read one page) | Confirmed (need), threshold Unresolved |
| NFR-06 | The office screens shall work from 375 px wide without horizontal page overflow; wide tables scroll inside their panel. | No overflow at 375 px on halls, card and positions screens. | `PROTO` CSS; README "Layout" check | Inferred |
| NFR-07 | Decorative motion shall stop when the user's system asks for reduced motion. | With reduced motion set, no snow canvas. | `PROTO` L1031–1055 | Inferred |
| NFR-08 | A card change shall reach the floor the same day: from request to paper replaced measured in days, not weeks. | FR-RPT-01 shows days per hall. Target value not set. | `HAL-57` ("wrong now, not when the paperwork clears"; card on the wall in ten minutes), `BRA-23` (say to pull a wrong card the same day) | Confirmed (need), target Unresolved (ROQ-25) |
| NFR-09 | The system shall run with no change to live stations, lines or veterans' October–December hours. | Rollout plan schedules no floor change or veteran hours before the Night. | `BRA-06`, `BRA-24`; brief §7 | Confirmed (condition) |
| NFR-10 | Operation and support shall have a written owner, host, patcher, January caretaker and 3 a.m. December contact before go-live. | Document exists and is signed by IT and the content owner. | `PIP-16`–`PIP-18`, `PIP-29`, `PIP-32`; `SAN-18` | Confirmed (condition) |
| NFR-11 | The Works Council shall see the design in writing before it runs, outside the season. | Dated record of the Council receiving the design. | `EIR-04`, `EIR-07`, `EIR-13`, `EIR-20` | Confirmed (condition) |
| NFR-12 | Not tested in the prototype and needed before use: real printing on paper, a screen reader, Safari and Firefox, touch devices, anyone from NPE. | Each checked once and recorded. | Prototype README "Not tested" | Inferred |

---
## 11. Open questions and contradictions (prioritised for grilling)

Each names who can answer. "Team" means a team decision to record in `decisions.md`; a stakeholder name means a live-chat question (check `knowledge/open-questions.md` first).

### Priority 1 — blocks the core flow or a Council/IT gate

| ID | Question | Why it blocks | Positions on record | Blocks | Who answers |
|---|---|---|---|---|---|
| ROQ-01 | Which role updates and confirms a station's cards, and is a named person kept behind that role? | No owner, no flow; Bram would stop if no role gets rostered hours. | Nobody named an owner (`BRA-20`, `MRS-01`, `SAN-13`); confirmer needs hours outside October, years at the station, same-day pull authority (`BRA-23`); Halvard only if it is his job (`HAL-42`) and a roster line (`HAL-48`). **Contradiction:** Pip wants a named person behind each role (`PIP-30`); Eira: a kept name is not anonymous, purpose and access must be written and the Council told (`EIR-31`), and a role is a name when one person holds it on a shift (`EIR-33`). Mrs. Claus will not decide before the retrospective (`MRS-02`). | ACT-02, BR-05, FR-CONF-01, PERM-02, ENT-02 | Bram, Mrs. Claus, Eira, Pip |
| ROQ-02 | Who files the change request when a board changes? | Without a filer nothing flags. | Prototype assumes the board changer ("mechanic"). Nobody could name who decides or announces revisions (`HAL-17` group, `HAL-35`, `BRA-15` group, `BRA-36`, `TOV-02`, `TOV-03`). Bench technicians hear it first (`BRA-36`, `HAL-51`). | ACT-01, FR-REQ-01 | Bram, Halvard; revision owner not yet heard |
| ROQ-03 | Does every station get a STOP card on a board change, or only safety-relevant ones, and who keeps the list? | Decides FR-REQ-03 and stopped work on harmless stations. | Prototype: every station (team member's choice, 15 Dec). Santa: unchecked cards come down at once at safety stations, slower for packing cards; the line is for halls and Quality (`SAN-17`, alone, reaction). Bram: technicians and Quality decide; cannot list the stations (`BRA-44`, `BRA-45`). Halvard separates soldering from a tray shelf (`HAL-66`). Pulling with nothing in place leaves an empty hook (`HAL-51`); new elves won't pull a card (`HAL-60`). | FR-REQ-03, WF-01 | Bram, Halvard, Tove |
| ROQ-06 | May the system store which language each worker at a station reads? | Station languages (BR-09) depend on it. | **Contradiction with the design:** Saga would not want Elf People recording it (`SAG-36`); Eira: individual records in front of a lead not approved by default (`EIR-11` group), first answer on storing an elf's station was no (`EIR-23`). Alternative left open: languages set per station without workers. | FR-REG-04, BR-09, ENT-04 | Team, then Eira and Saga |
| ROQ-16 | What is the Council's minimum group size for every report cell? | FR-RPT-03 cannot be built. | Council as a body sets it; the question offered 5 or 10 (`EIR-05`, leading); applies to every slice (`EIR-39`(d), `EIR-42`, `EIR-45`). | FR-RPT-03, INV-03 | Works Council |
| ROQ-21 | How do people sign in, and what may IT's security log keep? | Every PERM beyond the demo. | Pip refuses shared role sign-ins (`PIP-33`) and wants logs (`PIP-16`) but cannot say what the security log keeps (`PIP-28`). Eira refuses read logs (`EIR-18`) and lists five written conditions on logins and logs (`EIR-39`). Individual logins hidden from the tool need IT, the Council and Helga (`PIP-33`). | PERM-01–07, NFR-03 | Pip, Eira, Helga |
| ROQ-27 | Does this tool need the 1 December freeze sign-off and Helga's written view? | Hosting and go-live. | **Contradiction:** hall-office app touching no core system needs no freeze sign-off (`PIP-17`); a page reachable from phones does (`PIP-16`). Pip wants Helga's view even on internal card text (`PIP-32`) but could not point to the rule (`PIP-35`); Helga reads her remit as family data (`HEL-01`, `HEL-02`; weak source, `HST-04`). | NFR-02, NFR-10 | Pip, Helga |

### Priority 2 — changes scope or the data model

| ID | Question | Positions on record | Blocks | Who answers |
|---|---|---|---|---|
| ROQ-04 | Does Quality take part (notice of changed boards, checking cards)? | Tove wants quick notice for batch release; nobody told Quality cards are theirs (`TOV-01`–`TOV-03`, groups, leading). | ACT-07, FR-Q-03 | Tove |
| ROQ-05 | Who administers halls, stations, roles and workers? | Nobody volunteered (`HAL-45`, `BRA-30`, `SAG-43`, groups); Pip "already am, more or less" (`PIP-25` group); Pip's one "no" is an app with no named owner (`PIP-32`). | ACT-03, FR-REG-05 | Pip, Bram |
| ROQ-07 | Who reads and approves a translation, and may an unchecked machine translation reach the floor? | Saga: read by someone who reads the language and knows the station, language named on the sheet, dated original beside it (`SAG-36`); nobody checks translated safety text (`HAL-58`); translators are whoever is nearby (`HAL-59`, `MIR-21`). | BR-11, FR-GUIDE-09, EX-05 | Saga, Halvard |
| ROQ-08 | Should one request flag a board's cards at every station that uses it? | Prototype changed from all stations to one on 15 Dec (team member's request). Nobody can count stations a revision touches (`HAL-17`). | BR-02, EX-01 | Team |
| ROQ-11 | How is the station responsible told of a new request? | Owner must be told of revisions (`HAL-29` group, `HAL-42`); no screens on the floor (`HAL-10`); seasonal mailboxes unknown (`PIP-08`, `PIP-15`). | FR-Q-03 | Team, Pip |
| ROQ-12 | Are near-miss notes allowed at small stations? | `EIR-14`, `EIR-21`, `EIR-33`; README point 8. | FR-NM-05, EX-10 | Works Council |
| ROQ-15 | Does the January review with a veteran need scheduling consultation? | Even 20–30 minutes of rostered off-season time triggers it (`EIR-37`); January–August hours could be rostered (`BRA-24`); off-season hours compete with production (`BRA-35`). | FR-GUIDE-10 | Eira, Bram |
| ROQ-17 | Who may see two halls side by side? | Not decided by the Council (`EIR-30`); counts must not judge a hall's people (`EIR-51`, `BRA-17` group). | FR-RPT-04, PERM-04 | Works Council |
| ROQ-18 | Do cards hang at particular workplaces, so a Workplace entity is needed? | Prototype assumes every card at every workplace (README point 3). | ENT-04, FR-REQ-03 | Halvard |
| ROQ-22 | Where does an elf leave a near-miss note if there is no screen at the station? | No screens, phones in lockers (`HAL-10`, `MIR-18`); paper slips can identify people by handwriting and drop-box watching (`EIR-43`, `EIR-44`, `MIR-33`); paper custody must be written (`EIR-46`). | PERM-05, FR-NM-01 | Team, Eira |
| ROQ-24 | How does the night shift see a STOP card or a pending change? | Nights thinner (`HAL-10`); handover spoken (`HAL-21`, `HAL-33`); STOP cards must be at hand and seen by nights (`HAL-57`). Night leads not heard (`HST-01`). | EX-14 | Halvard; night leads unreachable |
| ROQ-26 | Should a card carry the board revision marking? | **Contradiction within one speaker:** never (`HAL-37`, and not on a first-hour walk `HAL-53`) vs yes by the markings (`HAL-47`, `HAL-64`), "if somebody keeps the card honest" (`HAL-23` group). | FR-CARD-02 content | Halvard |
| ROQ-28 | What may a card or guide answer contain? | Station order and locations only (`HAL-53`); Mira will not trust paper on hazards, machine-dependent or in-season-changing content or names (`MIR-20`); "once one answer is wrong, I trust none" (`MIR-19`). | BR-19, FR-GUIDE-05 | Halvard, Mira |
| ROQ-29 | Is a periodic check of unchanged cards needed? | Review dates were removed on 15 Dec (team member's request). Out-of-date cards are found only when followed (`HAL-39` group); Santa: unchecked safety cards come down (`SAN-17`). | WF-01 | Team, Bram |

### Priority 3 — detail

| ID | Question | Notes | Blocks |
|---|---|---|---|
| ROQ-09 | What happens when a new request hits cards already under an open request? | EX-02. | FR-REQ-07 |
| ROQ-10 | One language per printed card, or all station languages on one sheet? | Prototype prints the selected language only; guide prints all. Mira wants a line in her own language (`MIR-15`). | FR-CARD-05 |
| ROQ-13 | Must near-miss notes also refuse names, and how are bare names caught? | Guide applies a name pattern, notes do not; bare names pass (EX-09). | FR-NM-03, FR-GUIDE-07 |
| ROQ-14 | When a question is recorded only in Polish or Ukrainian, who writes the English source? | Prototype stores the non-English wording as "English". | FR-GUIDE-04, INV-06 |
| ROQ-19 | May a `current` card be edited without a request? | EX-08; produces a paper replacement with no recorded cause. | ST-05 |
| ROQ-20 | Can a request be withdrawn? | EX-03. | WF-02 |
| ROQ-23 | What status does a newly created card start in? | FR-CARD-09. | FR-CARD-09 |
| ROQ-25 | What target for days from request to paper replaced? | No baseline (`HAL-02`, `HAL-35`, `HAL-44`); Santa set no evidence bar (`SAN-14`). | NFR-08 |

---

## 12. Not covered and why

- **Workers' surveys, readiness, buddying, returner flags**: outside this prototype and blocked by `EIR-11`, `EIR-15`, `EIR-19`.
- **Removed prototype features** (interim card, hazardous-station flag, review dates): screens 11–14 and parts of 02, 04, 06, 10, 16 show an older build; they are not requirements (see ROQ-03, ROQ-29).
- **Import from The Hollow**: excluded as a content source; 165 of 203 sample texts are placeholders (`DAT-18`), 1,421 of 9,000 pages have no live owner (`DAT-16`).
- **Cost and budget**: no figure exists; under €50k nobody is named as signer (`EDW-01` group, `SAN-12`, `BRA-31`); Santa wants whole-year cost and a named owner (`SAN-18`).

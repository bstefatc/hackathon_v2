# Station cards, positions and station guide: requirements

> **Status:** drafted by Maksym Dragomyrov, 16 December 2026. **Updated the same day:** finding IDs linked to their rows; suggested solutions with their rationale (section 14); delivery status per requirement (section 15); next steps (section 16); new sample-data observations (section 17). No source file, finding or team decision changed since the first draft, so no requirement or status in sections 1–12 changed. Not reviewed by the team; nothing in it is approved by NPE.

**Inputs, and only these:** the stakeholder profiles in [`docs/knowledge/stakeholders/`](knowledge/stakeholders/README.md) with the finding rows they cite (`docs/knowledge/findings.csv`), the organisers' sample data in [`docs/sample_data/`](sample_data/) (counted in the `DAT` rows), and the two existing requirement files: [`priority_1/business_requirements.md`](prototype/priority_1/business_requirements.md) (`R1-nn`) and [`repeat_interruptions/business_requirements.md`](prototype/repeat_interruptions/business_requirements.md) (`SG-nn`). Business statements, the technical overview and the Gate 1 pack were not read.

## 0. How to read this

**Status of a requirement.**

| Status | Means |
|---|---|
| Confirmed | Stated in a cited source (a finding row, an organisers' rule, or an existing `R1`/`SG` requirement) and not contradicted by other evidence. *Confirmed is not approved*: it says the requirement is written down somewhere, not that NPE agreed to it (AGENTS rule 5). |
| Inferred | Not stated anywhere; derived here from cited sources because the stated requirements need it to work. |
| Unresolved | Sources conflict, or a decision the requirement needs is missing. The matching `DQ-nn` in section 12 says what to settle. |

**Source tags.** `(alone)` one speaker in the session; `(group)` said in a group round, where answers can echo; `(reaction)` a reaction to a described design, not a request; `(team)` an `R1`/`SG` requirement that rests on a team member's request and on no stakeholder. `brief §n` and `company §n` are the organisers' documents. `DAT-nn` are the team's counts from the synthetic sample data, which is not NPE's records.

**Delivery status** (section 15) says what the prototype does today, taken from the *Prototype* columns of the `R1` and `SG` files as of 16 December 2026. Those columns are their authors' own report; this file did not re-test the prototype. **Completed**: built as the requirement says. **In Progress**: partly built or simulated. **Pending**: not built, and nothing outside the team stops it. **Blocked**: not built, or built differently, until an open question in section 12 is settled.

**IDs.** `OBJ` objective, `CAP` capability, `ACT` actor, `ENT` entity, `FR-<area>-nn` functional requirement, `RULE` business rule or calculation, `ST` state machine, `IN`/`OUT` data, `PERM` permission, `VAL` validation, `EC` edge case, `NFR` non-functional, `DQ` open question. They are new to this file and do not reuse `P-`, `OQ-`, `Q-`, `C-` or `BR-` IDs. `R1-nn` and `SG-nn` are kept verbatim as sources.

**Scope.** The card flow (`R1`), returner and newcomer placement through a pre-season questionnaire (`R1` sections [7a](prototype/priority_1/business_requirements.md#L100) and [7b](prototype/priority_1/business_requirements.md#L114)), the station guide (`SG`), and the reporting and governance they need. Out: the classroom course, late-starter course content, veterans' succession, early-leaver follow-up, incident review, LISTA (`R1` [section 11](prototype/priority_1/business_requirements.md#L162); problems `P-01`, `P-02`, `P-09` to `P-15`).

---

## 1. Business objectives and capabilities

| ID | Objective | Sources | Status |
|---|---|---|---|
| OBJ-01 | When a board changes, the card at every affected station follows quickly and visibly, and a role answers for it. | [`HAL-02`](knowledge/findings.csv#L3), [`HAL-10`](knowledge/findings.csv#L11), [`HAL-17`](knowledge/findings.csv#L18), [`HAL-35`](knowledge/findings.csv#L155), [`BRA-20`](knowledge/findings.csv#L156), [`MRS-01`](knowledge/findings.csv#L131), [`TOV-02`](knowledge/findings.csv#L130) (group), [`SAN-08`](knowledge/findings.csv#L128) (group) | Confirmed |
| OBJ-02 | No elf gets hurt or works wrongly because a card stopped being true. | [`SAN-08`](knowledge/findings.csv#L128) (group), [`SAN-11`](knowledge/findings.csv#L199), [`SAN-17`](knowledge/findings.csv#L280), brief §8 | Confirmed |
| OBJ-03 | A returner arrives at a station where someone already knows they have been there before. | [`SAN-08`](knowledge/findings.csv#L128) (group), [`MIR-14`](knowledge/findings.csv#L111) (group), [`MIR-22`](knowledge/findings.csv#L185) (group), [`MIR-28`](knowledge/findings.csv#L241), [`BRA-29`](knowledge/findings.csv#L205), [`DAT-09`](knowledge/findings.csv#L306) | Confirmed |
| OBJ-04 | An elf knows their station and position before the first shift. | [`MIR-16`](knowledge/findings.csv#L144), [`MIR-18`](knowledge/findings.csv#L153), [`MIR-29`](knowledge/findings.csv#L242), [`SAG-01`](knowledge/findings.csv#L24), [`SAG-32`](knowledge/findings.csv#L147), [R1-47](prototype/priority_1/business_requirements.md#L121), [R1-52](prototype/priority_1/business_requirements.md#L111) (team) | Confirmed |
| OBJ-05 | The same newcomer questions reach the veteran less often, and the veteran is interrupted in batches, not per question. | [`HAL-03`](knowledge/findings.csv#L4), [`HAL-08`](knowledge/findings.csv#L9), [`HAL-19`](knowledge/findings.csv#L20), [`SAN-02`](knowledge/findings.csv#L88), [`MIR-12`](knowledge/findings.csv#L109) (group), [`BRA-14`](knowledge/findings.csv#L113) (group), SG [section 1](prototype/repeat_interruptions/business_requirements.md#L7) | Confirmed |
| OBJ-06 | Nothing tracks, ranks or assesses an individual elf. | company §6, brief §8, [`EIR-02`](knowledge/findings.csv#L78), [`EIR-21`](knowledge/findings.csv#L170), [`EIR-26`](knowledge/findings.csv#L214), [`SAN-11`](knowledge/findings.csv#L199) | Confirmed |
| OBJ-07 | Progress is measured at hall and month level only. | [`EIR-21`](knowledge/findings.csv#L170), [`EIR-49`](knowledge/findings.csv#L332), [`BRA-24`](knowledge/findings.csv#L164), [R1-34](prototype/priority_1/business_requirements.md#L157), [SG-11](prototype/repeat_interruptions/business_requirements.md#L58) | Confirmed |

| ID | Capability | Objectives | Requirement areas |
|---|---|---|---|
| CAP-01 | Hold the factory structure: hall, station, position, board, card | OBJ-01 | FR-ORG |
| CAP-02 | Run a card's lifecycle with revisions and history | OBJ-01, OBJ-02 | FR-CARD |
| CAP-03 | Raise a board change and put up STOP cards | OBJ-01, OBJ-02 | FR-CHG |
| CAP-04 | Write, print and confirm a replacement card | OBJ-01 | FR-UPD |
| CAP-05 | Show what waits for action | OBJ-01 | FR-VIS |
| CAP-06 | Take anonymous near-miss notes per card | OBJ-02 | FR-NM |
| CAP-07 | Collect a pre-season questionnaire from every elf | OBJ-03, OBJ-04 | FR-QST |
| CAP-08 | Fill station positions before the season and tell the elf | OBJ-03, OBJ-04 | FR-POS |
| CAP-09 | Keep each station's languages and translations | OBJ-02, OBJ-05 | FR-LNG |
| CAP-10 | Keep a printed station guide fed by newcomers' questions | OBJ-05 | FR-SG |
| CAP-11 | Report hall-and-month counts for the measures | OBJ-07 | FR-RPT |
| CAP-12 | Log in by role and gate every page by role | OBJ-06 | FR-AUTH |

## 2. Actors and responsibilities

Login roles are the five in `R1-38`. Station-level roles are stored on each station and shown, but nobody logs in as them (`R1-38`).

| ID | Actor | Logs in | Responsibilities in the solution | Sources | Status |
|---|---|---|---|---|---|
| ACT-01 | Santa | Yes | Sees everything; may select and remove elves at any station; sees the questionnaire answer count. | [R1-38](prototype/priority_1/business_requirements.md#L96), [R1-44](prototype/priority_1/business_requirements.md#L109), [R1-54](prototype/priority_1/business_requirements.md#L127) (team) | Confirmed |
| ACT-02 | Halls administrator | Yes | Sees halls and cards; selects elves at any station; the only non-Santa role that removes an elf from a position. | [R1-38](prototype/priority_1/business_requirements.md#L96), [R1-47](prototype/priority_1/business_requirements.md#L121), [R1-54](prototype/priority_1/business_requirements.md#L127) (team) | Confirmed |
| ACT-03 | Hall responsible (Electronics in the demo) | Yes | Sees only own hall; fills its stations' positions; keeps its station guides: searches, records questions, carries them to the veteran once per shift, enters answers, prints sheets, runs the January review. Present on every shift in the season. | [R1-38](prototype/priority_1/business_requirements.md#L96), [R1-47](prototype/priority_1/business_requirements.md#L121), SG [section 1](prototype/repeat_interruptions/business_requirements.md#L7), [`BRA-35`](knowledge/findings.csv#L257), [`HAL-57`](knowledge/findings.csv#L267) | Unresolved (DQ-04: no NPE role named; [`BRA-35`](knowledge/findings.csv#L257) alone) |
| ACT-04 | Technician | Yes | Changes boards; files board change requests; takes down affected cards at once and hangs STOP cards; sees only the Requests tab. | [R1-05](prototype/priority_1/business_requirements.md#L62), [R1-08](prototype/priority_1/business_requirements.md#L66), [R1-38](prototype/priority_1/business_requirements.md#L96), [R1-55](prototype/priority_1/business_requirements.md#L64); [`HAL-35`](knowledge/findings.csv#L155), [`BRA-36`](knowledge/findings.csv#L258) | Unresolved (DQ-03: who may file is not known, [`TOV-02`](knowledge/findings.csv#L130), [`TOV-03`](knowledge/findings.csv#L193) (group)) |
| ACT-05 | Station responsible role (setup technician, shift lead, …) | No (data only) | Answers for a station's cards: writes new revisions, confirms replacements, reads near-miss notes, renews review dates. Stored and shown as a role, never a named elf. | [R1-10](prototype/priority_1/business_requirements.md#L73), [R1-12](prototype/priority_1/business_requirements.md#L75), [R1-17](prototype/priority_1/business_requirements.md#L91), [R1-32](prototype/priority_1/business_requirements.md#L145), [`EIR-14`](knowledge/findings.csv#L125), [`HAL-29`](knowledge/findings.csv#L101), [`HAL-42`](knowledge/findings.csv#L206) | Unresolved (DQ-01: no owner named, [`BRA-20`](knowledge/findings.csv#L156), [`MRS-01`](knowledge/findings.csv#L131); DQ-02: nobody logs in as it; DQ-36: hours) |
| ACT-06 | Seasonal elf | Yes (questionnaire only) | Fills in the questionnaire once; reads paper cards and guide sheets at the station; may leave a near-miss note in the hall office; asks the hall responsible when the guide has no answer. | [R1-32](prototype/priority_1/business_requirements.md#L145), [R1-38](prototype/priority_1/business_requirements.md#L96), [R1-41](prototype/priority_1/business_requirements.md#L106), SG [section 1](prototype/repeat_interruptions/business_requirements.md#L7), [`MIR-02`](knowledge/findings.csv#L46), [`MIR-08`](knowledge/findings.csv#L52) (group) | Confirmed |
| ACT-07 | Veteran | No | Answers recorded questions out loud, once per shift or at once if the newcomer cannot work; confirms the read-back; spends two January days reviewing the guide. Never types, never owns pages. | SG [section 1](prototype/repeat_interruptions/business_requirements.md#L7), [SG-06](prototype/repeat_interruptions/business_requirements.md#L53), [SG-09](prototype/repeat_interruptions/business_requirements.md#L56), [`HAL-42`](knowledge/findings.csv#L206), [`HAL-26`](knowledge/findings.csv#L98) | Confirmed (one technician, alone) |
| ACT-08 | Works Council (via its chair) | No | Sees the stored fields, readers, retention and design in writing before any real data is collected or anything runs; sets the minimum group size. | [R1-30](prototype/priority_1/business_requirements.md#L155), [R1-45](prototype/priority_1/business_requirements.md#L110), [`EIR-04`](knowledge/findings.csv#L80), [`EIR-05`](knowledge/findings.csv#L81), [`EIR-14`](knowledge/findings.csv#L125), [`EIR-19`](knowledge/findings.csv#L157) | Confirmed |
| ACT-09 | Elf People | No | Owns elf records and rosters; consulted on any language list and on questionnaire data. | [`SAG-11`](knowledge/findings.csv#L34), [`SAG-36`](knowledge/findings.csv#L169), [`PIP-11`](knowledge/findings.csv#L118), [`HEL-01`](knowledge/findings.csv#L134) (group) | Confirmed |
| ACT-10 | IT | No | Names hosting, support in January and ownership afterwards; decides outside reachability. | [R1-28](prototype/priority_1/business_requirements.md#L153), [`PIP-15`](knowledge/findings.csv#L149), [`PIP-17`](knowledge/findings.csv#L174), [`PIP-29`](knowledge/findings.csv#L255) | Confirmed |
| ACT-11 | Quality | No | Wants rapid notice of changed boards and of a wrong card that hurt someone; does not check cards. | [`TOV-02`](knowledge/findings.csv#L130) (group) | Confirmed (group only) |
| ACT-12 | Night shift | No | Must learn which cards changed during the day without a screen at the bench. | [R1-13](prototype/priority_1/business_requirements.md#L76), [`HAL-21`](knowledge/findings.csv#L22) (group), [`HAL-57`](knowledge/findings.csv#L267) | Confirmed |

## 3. Business entities and relationships

| ID | Entity | Attributes held | Sources | Status |
|---|---|---|---|---|
| ENT-01 | Hall | name; station-level responsible roles below it | [R1-01](prototype/priority_1/business_requirements.md#L53), company §9 | Confirmed |
| ENT-02 | Station | hall, name, responsible role (or "not assigned"), languages (derived, RULE-06) | [R1-01](prototype/priority_1/business_requirements.md#L53), [R1-16](prototype/priority_1/business_requirements.md#L84), [R1-17](prototype/priority_1/business_requirements.md#L91), [R1-50](prototype/priority_1/business_requirements.md#L124) | Confirmed |
| ENT-03 | Position | station, number, holder: none or one elf | [R1-01](prototype/priority_1/business_requirements.md#L53), [R1-46](prototype/priority_1/business_requirements.md#L120) | Confirmed |
| ENT-04 | Board | code, name; used at one or more stations | [R1-01](prototype/priority_1/business_requirements.md#L53), [R1-33](prototype/priority_1/business_requirements.md#L156) | Confirmed |
| ENT-05 | Card | code, board, station, revision number, status (ST-01), numbered steps, next review date, print date | [R1-02](prototype/priority_1/business_requirements.md#L54), [R1-03](prototype/priority_1/business_requirements.md#L55), [R1-25](prototype/priority_1/business_requirements.md#L139), [R1-31](prototype/priority_1/business_requirements.md#L85) | Confirmed (review date: Unresolved, DQ-09) |
| ENT-06 | Card text per language | card, language, steps (same count as original), checked-by role, checked date, machine-translated flag | [R1-23](prototype/priority_1/business_requirements.md#L137), [R1-24](prototype/priority_1/business_requirements.md#L138), [SG-07](prototype/repeat_interruptions/business_requirements.md#L54) | Confirmed |
| ENT-07 | Card history entry | card, revision, time, change request; never a person | [R1-04](prototype/priority_1/business_requirements.md#L56) | Confirmed |
| ENT-08 | Change request | hall, station, board, what changed, ticked cards, filed time, closed time, state (ST-02) | [R1-05](prototype/priority_1/business_requirements.md#L62), [R1-09](prototype/priority_1/business_requirements.md#L67), [R1-55](prototype/priority_1/business_requirements.md#L64) | Confirmed |
| ENT-09 | Near-miss note | card, month, text; never shift, time of day or writer | [R1-32](prototype/priority_1/business_requirements.md#L145) | Confirmed |
| ENT-10 | Elf (worker) | worker code, station of most experience, years at it, language read best, contact method, email or postal address, preferred station (optional), placement state (ST-04); no name | [R1-41](prototype/priority_1/business_requirements.md#L106), [R1-42](prototype/priority_1/business_requirements.md#L107), [R1-56](prototype/priority_1/business_requirements.md#L112) | Unresolved (DQ-05: Council conditions) |
| ENT-11 | Login role | one of five; no elf name, no login time | [R1-37](prototype/priority_1/business_requirements.md#L95), [R1-38](prototype/priority_1/business_requirements.md#L96) | Confirmed |
| ENT-12 | Station guide | station (one each) | [SG-01](prototype/repeat_interruptions/business_requirements.md#L48) | Confirmed |
| ENT-13 | Guide question (sheet) | station, topic, question text, answer (one language), checked-by veteran role, checked date, state (ST-03) | [SG-01](prototype/repeat_interruptions/business_requirements.md#L48), [SG-02](prototype/repeat_interruptions/business_requirements.md#L49) | Confirmed |
| ENT-14 | January talk | station, season, three answers | [SG-10](prototype/repeat_interruptions/business_requirements.md#L57) | Confirmed |
| ENT-15 | Hall monthly counter | hall, month, new questions, already-in-guide | [SG-04](prototype/repeat_interruptions/business_requirements.md#L51), [SG-05](prototype/repeat_interruptions/business_requirements.md#L52), [SG-11](prototype/repeat_interruptions/business_requirements.md#L58) | Confirmed |

**Relationships.** Hall 1–N Station. Station 1–N Position. Position 0..1 Elf, and an Elf holds 0..1 Position ([R1-48](prototype/priority_1/business_requirements.md#L122)). Station N–M Board, realised through Card: each Card belongs to exactly one Station and one Board, and one Board can have Cards at several Stations ([R1-01](prototype/priority_1/business_requirements.md#L53), [R1-33](prototype/priority_1/business_requirements.md#L156)). Card 1–N Card text per language, 1–N History entry, 1–N Near-miss note. Change request N–M Card through its ticked cards ([R1-55](prototype/priority_1/business_requirements.md#L64)). Station 1–1 Guide; Guide 1–N Question; Station 1–N January talk, at most one per season ([SG-10](prototype/repeat_interruptions/business_requirements.md#L57)). Hall 1–N Monthly counter.

**No entity holds:** an elf's name, which elf read, printed, confirmed or followed a card, any per-bench or per-shift count, any data from ElfHR ([R1-18](prototype/priority_1/business_requirements.md#L92), [R1-19](prototype/priority_1/business_requirements.md#L93), [`EIR-21`](knowledge/findings.csv#L170), [`EIR-23`](knowledge/findings.csv#L178)).

---

## 4. Functional requirements

Acceptance criteria are written *Given / When / Then* in short form. "Shall" applies to the system unless an actor is named.

### 4.1 FR-ORG: structure

| ID | Requirement | Sources | Acceptance criteria | Depends | Status |
|---|---|---|---|---|---|
| FR-ORG-01 | The system shall hold the structure as hall → station → position, with no factory record above halls. | [R1-01](prototype/priority_1/business_requirements.md#L53); [`SAG-01`](knowledge/findings.csv#L24) (ElfHR holds no stations) | Every station belongs to exactly one hall; every position to exactly one station; no other level exists. | — | Confirmed |
| FR-ORG-02 | The system shall let a board have cards at more than one station. | [R1-01](prototype/priority_1/business_requirements.md#L53), [R1-33](prototype/priority_1/business_requirements.md#L156) | Given board EL-03 used at six stations, each station shows its own EL-03 cards. | FR-ORG-01 | Confirmed |
| FR-ORG-03 | The system shall store each station's responsible as a role name, or "not assigned". | [R1-16](prototype/priority_1/business_requirements.md#L84), [R1-17](prototype/priority_1/business_requirements.md#L91), [`EIR-14`](knowledge/findings.csv#L125) | A station record accepts a role from the role list or none; free-text person names are not accepted. | FR-ORG-01 | Confirmed |
| FR-ORG-04 | The station tile shall show "Positions: *n* of *m* filled". | [R1-46](prototype/priority_1/business_requirements.md#L120) | Given 3 positions and 2 holders, the tile reads "Positions: 2 of 3 filled". | FR-POS-01 | Confirmed |
| FR-ORG-05 | The station tile shall link to the station's guide with its printed-sheet and open-question counts. | [SG-14](prototype/repeat_interruptions/business_requirements.md#L61) | Given 5 printed sheets and 1 open question, the tile shows both numbers and opens the guide. | FR-SG-01 | Confirmed |

### 4.2 FR-CARD: card lifecycle

| ID | Requirement | Sources | Acceptance criteria | Depends | Status |
|---|---|---|---|---|---|
| FR-CARD-01 | Every card shall carry a code, board, station, revision number, status and numbered steps. | [R1-02](prototype/priority_1/business_requirements.md#L54), [`HAL-02`](knowledge/findings.csv#L3), [`HAL-44`](knowledge/findings.csv#L217) | A card cannot be saved with any of the six missing. | FR-ORG-02 | Confirmed |
| FR-CARD-02 | A card's status shall be exactly one of: current, needs update, paper to replace. | [R1-03](prototype/priority_1/business_requirements.md#L55), [`HAL-57`](knowledge/findings.csv#L267) | No other value can be stored; transitions follow ST-01 only. | — | Confirmed |
| FR-CARD-03 | The system shall write every status change to the card's history with revision, time and change request, and no person. | [R1-04](prototype/priority_1/business_requirements.md#L56), [`HAL-49`](knowledge/findings.csv#L248), [`EIR-31`](knowledge/findings.csv#L246) | After any transition, one history entry exists with the three fields; no user, role-holder or name field exists. | FR-CARD-02 | Confirmed |
| FR-CARD-04 | The system shall refuse to print a card whose status is needs update. | [R1-07](prototype/priority_1/business_requirements.md#L65), [`SAN-08`](knowledge/findings.csv#L128) (group) | Print is disabled or refused for a needs-update card; it is allowed for current and paper-to-replace. | FR-CARD-02 | Confirmed |
| FR-CARD-05 | The printed card shall show code, revision and print date. | [R1-25](prototype/priority_1/business_requirements.md#L139), [`HAL-44`](knowledge/findings.csv#L217) | Every printout carries the three values. | FR-CARD-01 | Confirmed |
| FR-CARD-06 | The printed card shall be readable with gloves on at arm's length. | [R1-25](prototype/priority_1/business_requirements.md#L139), [`HAL-23`](knowledge/findings.csv#L95), [`BRA-37`](knowledge/findings.csv#L271) | A printed card is read by a gloved tester at arm's length without handling it (test on real paper). | FR-CARD-05 | Confirmed (not yet tested on paper) |
| FR-CARD-07 | A card shall state how to check a board's marking, and shall not state what a revision means or whether a board is a reject. | [R1-21](prototype/priority_1/business_requirements.md#L135), [`HAL-16`](knowledge/findings.csv#L17), [`HAL-37`](knowledge/findings.csv#L160); against [`HAL-47`](knowledge/findings.csv#L238), [`HAL-64`](knowledge/findings.csv#L342) | Content guidance shown on the edit form; review checklist rejects a card that interprets a revision. | FR-UPD-01 | Unresolved (DQ-12: Halvard's accounts conflict) |
| FR-CARD-08 | Card content on anything that can hurt someone or depends on the machine shall point to a person, not to paper steps. | [R1-22](prototype/priority_1/business_requirements.md#L136), [`MIR-20`](knowledge/findings.csv#L166), [`HAL-23`](knowledge/findings.csv#L95), [`HAL-52`](knowledge/findings.csv#L262) | Edit form carries the rule; enforcement method is open. | FR-UPD-01 | Confirmed (not enforceable as free text; DQ-12) |
| FR-CARD-09 | Every card shall carry its next review date, and a review finding nothing wrong shall renew the date without a new revision. | [R1-31](prototype/priority_1/business_requirements.md#L85), [`HAL-24`](knowledge/findings.csv#L96) (group), [`HAL-44`](knowledge/findings.csv#L217), [`PIP-05`](knowledge/findings.csv#L71), [`PIP-16`](knowledge/findings.csv#L150) (reaction) | Renewing sets a new date and leaves the revision number unchanged. | FR-CARD-01 | Unresolved (DQ-09: removed from prototype 15 Dec; interval and hours unset) |
| FR-CARD-10 | The station's role shall see, in the hall office, which cards are past their review date. | [R1-31](prototype/priority_1/business_requirements.md#L85) | Given a card past its date, it is listed for its station's role. | FR-CARD-09 | Unresolved (DQ-09) |

### 4.3 FR-CHG: board change and STOP card

| ID | Requirement | Sources | Acceptance criteria | Depends | Status |
|---|---|---|---|---|---|
| FR-CHG-01 | A technician shall file a change request by choosing hall, station and board and saying what changed. | [R1-05](prototype/priority_1/business_requirements.md#L62), [R1-55](prototype/priority_1/business_requirements.md#L64), [`HAL-35`](knowledge/findings.csv#L155), [`BRA-15`](knowledge/findings.csv#L114) (group), [`TOV-03`](knowledge/findings.csv#L193) (group) | The request form requires all four; filing creates one open request. | FR-ORG-02 | Confirmed |
| FR-CHG-02 | The technician shall tick which of the board's cards at the station changed; at least one shall be ticked. | [R1-55](prototype/priority_1/business_requirements.md#L64) (team) | Submitting with no tick is refused with a message. | FR-CHG-01 | Confirmed |
| FR-CHG-03 | The system shall refuse a tick on a card already under a STOP card. | [R1-55](prototype/priority_1/business_requirements.md#L64) (team) | A needs-update card is shown but not tickable. | FR-CHG-02 | Confirmed |
| FR-CHG-04 | Filing shall move each ticked card to needs update and leave the board's unticked cards current. | [R1-55](prototype/priority_1/business_requirements.md#L64) | After filing, ticked cards are needs update; others unchanged; history written for each ticked card. | FR-CHG-02, FR-CARD-03 | Confirmed |
| FR-CHG-05 | A change to one board shall flag that board's cards at every station and hall that uses it. | [R1-06](prototype/priority_1/business_requirements.md#L63), [`HAL-17`](knowledge/findings.csv#L18) (group) | Given EL-03 at six stations, one filing flags cards at all six. | FR-CHG-04 | Unresolved (DQ-06: prototype narrowed to one station and ticked cards, 15–16 Dec) |
| FR-CHG-06 | The technician shall confirm a STOP card hangs in place of each ticked card before the file button appears. | [R1-08](prototype/priority_1/business_requirements.md#L66), [`HAL-51`](knowledge/findings.csv#L259) (reaction), [`HAL-60`](knowledge/findings.csv#L338), [`SAN-11`](knowledge/findings.csv#L199) | The file button is hidden until the STOP-card tick is set. | FR-CHG-02 | Unresolved (DQ-07: every station vs safety-relevant only) |
| FR-CHG-07 | A STOP card shall read "do not guess, ask", name no role, and never leave an empty hook. | [R1-08](prototype/priority_1/business_requirements.md#L66), [`HAL-51`](knowledge/findings.csv#L259), [`HAL-57`](knowledge/findings.csv#L267) | The printable STOP card has that text and no role field. | FR-CHG-06 | Unresolved (DQ-07, DQ-08: who the elf asks when no one is free, [`BRA-46`](knowledge/findings.csv#L337)) |
| FR-CHG-08 | The system shall close a change request by itself once every card it flagged is current again. | [R1-09](prototype/priority_1/business_requirements.md#L67) | When the last flagged card reaches current, the request state becomes closed with a closed time. | FR-UPD-04 | Confirmed |

### 4.4 FR-UPD: new revision, print, replace

| ID | Requirement | Sources | Acceptance criteria | Depends | Status |
|---|---|---|---|---|---|
| FR-UPD-01 | The station's responsible role shall write the new revision of a needs-update card. | [R1-10](prototype/priority_1/business_requirements.md#L73), [`HAL-29`](knowledge/findings.csv#L101) (group), [`HAL-34`](knowledge/findings.csv#L154), [`HAL-42`](knowledge/findings.csv#L206) | Editing steps is available on needs-update cards to the role allowed by PERM. | FR-CHG-04 | Unresolved (DQ-02: no login for that role) |
| FR-UPD-02 | Saving a new revision shall raise the revision number by one and move the card to paper to replace. | [R1-10](prototype/priority_1/business_requirements.md#L73), [R1-11](prototype/priority_1/business_requirements.md#L74) | Rev 3 saved → rev 4, status paper to replace, history entry written. | FR-UPD-01 | Confirmed |
| FR-UPD-03 | A saved revision shall be printable at once, with no approval step in between. | [R1-11](prototype/priority_1/business_requirements.md#L74), [`HAL-57`](knowledge/findings.csv#L267) (reaction) | Print is enabled immediately after save. | FR-UPD-02 | Confirmed |
| FR-UPD-04 | Confirming replacement shall take one step, be possible only after a new revision is saved, and require a tick that the old card is gone from every position. | [R1-12](prototype/priority_1/business_requirements.md#L75), [`HAL-57`](knowledge/findings.csv#L267), [`BRA-41`](knowledge/findings.csv#L316) | Confirm without tick is refused; with tick, status becomes current and history is written. | FR-UPD-02 | Unresolved (DQ-10: spares in drawers, [`HAL-57`](knowledge/findings.csv#L267); checker who never stood at the station, [`HAL-61`](knowledge/findings.csv#L339); DQ-31: does every position carry the card) |
| FR-UPD-05 | Confirming replacement shall not wait for every spare copy to be returned. | [`HAL-57`](knowledge/findings.csv#L267) (reaction), [`HAL-60`](knowledge/findings.csv#L338) | No field or block for spare copies exists. | FR-UPD-04 | Inferred |
| FR-UPD-06 | The night shift shall be able to see which cards changed during the day without a screen at the bench. | [R1-13](prototype/priority_1/business_requirements.md#L76), [`HAL-21`](knowledge/findings.csv#L22) (group), [`HAL-57`](knowledge/findings.csv#L267), [`HAL-67`](knowledge/findings.csv#L348), [`BRA-40`](knowledge/findings.csv#L274) | A printable day-change list for the hall exists, or an equivalent paper path is defined. | FR-CARD-03 | Unresolved (DQ-11: form not designed) |

### 4.5 FR-VIS: what waits

| ID | Requirement | Sources | Acceptance criteria | Depends | Status |
|---|---|---|---|---|---|
| FR-VIS-01 | Each hall shall show a bell with the number of its open change requests. | [R1-14](prototype/priority_1/business_requirements.md#L82), [`BRA-20`](knowledge/findings.csv#L156) | Given 2 open requests touching the hall, its bell shows 2. | FR-CHG-01 | Confirmed |
| FR-VIS-02 | Each station shall show a bell with the number of its cards not current. | [R1-14](prototype/priority_1/business_requirements.md#L82) | Given 1 needs-update and 1 paper-to-replace card, the bell shows 2. | FR-CARD-02 | Confirmed |
| FR-VIS-03 | One list shall show every card waiting across the factory, split into "update the card" and "replace the paper", with station and role. | [R1-15](prototype/priority_1/business_requirements.md#L83), [`TOV-02`](knowledge/findings.csv#L130) (group) | Needs-update cards in the first group, paper-to-replace in the second; each row shows station and role. | FR-CARD-02 | Confirmed |
| FR-VIS-04 | A station with no role shall show "not assigned". | [R1-16](prototype/priority_1/business_requirements.md#L84), [`BRA-20`](knowledge/findings.csv#L156), [`SAN-13`](knowledge/findings.csv#L235), [`MRS-01`](knowledge/findings.csv#L131) | The tile and list show "not assigned" for such a station. | FR-ORG-03 | Confirmed |
| FR-VIS-05 | Cards at a station with no role shall not leave needs update. | [R1-16](prototype/priority_1/business_requirements.md#L84) | Writing a revision is refused at a "not assigned" station, with the reason shown. | FR-VIS-04, FR-UPD-01 | Unresolved (prototype does not block; DQ-01) |

### 4.6 FR-NM: near-miss notes

| ID | Requirement | Sources | Acceptance criteria | Depends | Status |
|---|---|---|---|---|---|
| FR-NM-01 | Anyone shall be able to leave a near-miss note against a card in the hall office without a name. | [R1-32](prototype/priority_1/business_requirements.md#L145), [`HAL-11`](knowledge/findings.csv#L12), [`HAL-24`](knowledge/findings.csv#L96) (group), [`BRA-15`](knowledge/findings.csv#L114) (group) | The note form has a text field only; no name, role or time input. | FR-CARD-01 | Confirmed |
| FR-NM-02 | The system shall store a note's card and month only, never shift, time of day or writer. | [R1-32](prototype/priority_1/business_requirements.md#L145), [`EIR-14`](knowledge/findings.csv#L125) | Stored record has card, month, text; the timestamp is truncated to month before saving. | FR-NM-01 | Confirmed |
| FR-NM-03 | Only the station's responsible role shall read a note's text, and only to fix the card. | [R1-32](prototype/priority_1/business_requirements.md#L145), [`EIR-14`](knowledge/findings.csv#L125) | Other roles see no text. | FR-NM-02, FR-AUTH-02 | Unresolved (DQ-02: prototype shows notes to hall responsible, administrator and Santa) |
| FR-NM-04 | Note counts shall leave the system by hall and month only. | [R1-32](prototype/priority_1/business_requirements.md#L145), [R1-34](prototype/priority_1/business_requirements.md#L157), [`EIR-21`](knowledge/findings.csv#L170) | No export or screen shows notes per station, bench or shift outside the station role's own view. | FR-NM-02 | Confirmed |

### 4.7 FR-QST: pre-season questionnaire

| ID | Requirement | Sources | Acceptance criteria | Depends | Status |
|---|---|---|---|---|---|
| FR-QST-01 | The seasonal elf shall fill in one questionnaire before the season: hall, station of most experience in that hall, years at it, language read best, contact method, and the contact. | [R1-41](prototype/priority_1/business_requirements.md#L106) (team); [`SAG-36`](knowledge/findings.csv#L169) (no language list exists) | All listed fields are required; station options depend on the chosen hall. | FR-AUTH-01 | Unresolved (DQ-05, DQ-25, DQ-27) |
| FR-QST-02 | The elf may pick a preferred station for this season. | [R1-41](prototype/priority_1/business_requirements.md#L106), [R1-43](prototype/priority_1/business_requirements.md#L108), [`EIR-09`](knowledge/findings.csv#L85), [`MIR-01`](knowledge/findings.csv#L45) | Field is optional; submission works without it. | FR-QST-01 | Unresolved (DQ-05, DQ-14) |
| FR-QST-03 | The elf shall choose "By email" or "By post", and only the matching field shall show. | [R1-56](prototype/priority_1/business_requirements.md#L112), [`SAG-34`](knowledge/findings.csv#L148), [`MIR-16`](knowledge/findings.csv#L144) | Selecting email hides postal address and vice versa; one choice is required. | FR-QST-01 | Confirmed |
| FR-QST-04 | Each answer shall create a free elf with a new worker code and no name. | [R1-42](prototype/priority_1/business_requirements.md#L107) | After submit, one elf record exists in no position with a unique code; no name field exists. | FR-QST-01 | Confirmed |
| FR-QST-05 | The form shall say beside the contact field that it is used to send the season's station and position, and ask the elf to check it. | [R1-52](prototype/priority_1/business_requirements.md#L111) (team) | The text is visible beside the field. | FR-QST-03 | Confirmed |
| FR-QST-06 | The thank-you message shall name the contact method chosen and what it will be used for. | [R1-52](prototype/priority_1/business_requirements.md#L111), [R1-56](prototype/priority_1/business_requirements.md#L112) | After submit, the message names email or post and the purpose. | FR-QST-03 | Confirmed |
| FR-QST-07 | The system shall show Santa how many elves have answered. | [R1-44](prototype/priority_1/business_requirements.md#L109) (team) | Santa's view shows the current count. | FR-QST-04 | Confirmed |
| FR-QST-08 | The system shall make every elf answer before the season starts. | [R1-44](prototype/priority_1/business_requirements.md#L109) (team); [R1-19](prototype/priority_1/business_requirements.md#L93) (no ElfHR list) | A deadline, reminder and "not yet answered" list exist. | ElfHR list | Unresolved (DQ-15: needs the full elf list, which [R1-19](prototype/priority_1/business_requirements.md#L93) forbids) |
| FR-QST-09 | No real answer shall be collected before the Works Council has seen the fields, readers, retention and purpose. | [R1-45](prototype/priority_1/business_requirements.md#L110), [`EIR-11`](knowledge/findings.csv#L122) (group), [`EIR-13`](knowledge/findings.csv#L124), [`EIR-23`](knowledge/findings.csv#L178), [`EIR-31`](knowledge/findings.csv#L246), [`SAG-36`](knowledge/findings.csv#L169) | Release gate: a dated Council review record exists before go-live. | — | Confirmed (as a gate) |

### 4.8 FR-POS: positions before the season

| ID | Requirement | Sources | Acceptance criteria | Depends | Status |
|---|---|---|---|---|---|
| FR-POS-01 | A station shall show its positions, each free or holding one elf. | [R1-46](prototype/priority_1/business_requirements.md#L120), [`BRA-19`](knowledge/findings.csv#L146), [`MIR-16`](knowledge/findings.csv#L144) | The station page lists positions, not a worker list. | FR-ORG-01 | Confirmed |
| FR-POS-02 | A filled position shall show the elf's code, years of experience and language. | [R1-47](prototype/priority_1/business_requirements.md#L121) | Those three values show; email, postal address and preferred station do not. | FR-POS-01, FR-QST-04 | Unresolved (DQ-05: [`EIR-11`](knowledge/findings.csv#L122) group) |
| FR-POS-03 | A free position shall offer a dropdown of all free elves, each with code, years, language, station of most experience and preferred station, and a Select button. | [R1-47](prototype/priority_1/business_requirements.md#L121) | The dropdown holds every free elf and nobody placed. | FR-POS-01 | Unresolved (DQ-05, DQ-14) |
| FR-POS-04 | The dropdown shall list first the elves whose most experience is at this station, then the rest grouped by station of most experience in hall and station order. | [R1-49](prototype/priority_1/business_requirements.md#L123) | Group headers read "Most experience: hall › station"; order as stated. | FR-POS-03 | Confirmed |
| FR-POS-05 | The system shall never sort, filter or place by preferred station. | [R1-43](prototype/priority_1/business_requirements.md#L108), [`EIR-09`](knowledge/findings.csv#L85) | Preferred station appears as a label only; ordering ignores it. | FR-POS-03 | Confirmed |
| FR-POS-06 | Pressing Select with no elf chosen shall be refused. | [R1-47](prototype/priority_1/business_requirements.md#L121) | A message appears; nothing changes. | FR-POS-03 | Confirmed |
| FR-POS-07 | Before saving a selection, a dialog shall name the elf and position, say the action is one-way, and save only on "Yes, select". | [R1-51](prototype/priority_1/business_requirements.md#L125) (team) | Cancel or Esc leaves the position free. | FR-POS-03 | Confirmed |
| FR-POS-08 | A selected elf shall leave the dropdown at every station and hold at most one position. | [R1-48](prototype/priority_1/business_requirements.md#L122) | After selection the elf appears in no dropdown; a second selection of the same elf is impossible. | FR-POS-07 | Confirmed |
| FR-POS-09 | The halls administrator shall be able to remove an elf from a position at any station, after a dialog naming elf, position and station. | [R1-54](prototype/priority_1/business_requirements.md#L127) (team) | "Yes, remove" frees the position and returns the elf to every dropdown; Cancel keeps them. | FR-POS-08 | Confirmed |
| FR-POS-10 | The station's responsible shall not be able to remove an elf. | [R1-51](prototype/priority_1/business_requirements.md#L125), [R1-54](prototype/priority_1/business_requirements.md#L127) | No remove control is shown to that role. | FR-POS-09 | Confirmed |
| FR-POS-11 | Positions shall be filled a few days before the season so each elf can be sent their station and position before arriving. | [R1-47](prototype/priority_1/business_requirements.md#L121), [R1-52](prototype/priority_1/business_requirements.md#L111) (team); [`SAG-31`](knowledge/findings.csv#L143), [`SAG-32`](knowledge/findings.csv#L147) | Selection is available before season start; a sending step follows (FR-POS-12). | FR-POS-07 | Unresolved (DQ-13: who has the hours; [`BRA-24`](knowledge/findings.csv#L164), [R1-20](prototype/priority_1/business_requirements.md#L94)) |
| FR-POS-12 | The system shall send each placed elf their station and position by the method they chose. | [R1-52](prototype/priority_1/business_requirements.md#L111), [R1-56](prototype/priority_1/business_requirements.md#L112) | Each placed elf has one outgoing message or letter recorded as sent. | FR-POS-11, FR-QST-03 | Unresolved (DQ-16: no sending system named; letter lead time) |
| FR-POS-13 | The system shall place elves by hand only; it shall not assign anyone automatically. | [R1-46](prototype/priority_1/business_requirements.md#L120) to [R1-49](prototype/priority_1/business_requirements.md#L123); [`EIR-23`](knowledge/findings.csv#L178), [`EIR-04`](knowledge/findings.csv#L80) | No automatic placement function exists. | FR-POS-03 | Inferred |

### 4.9 FR-LNG: station languages and translation

| ID | Requirement | Sources | Acceptance criteria | Depends | Status |
|---|---|---|---|---|---|
| FR-LNG-01 | A station's card and guide languages shall be English plus the language of each elf in its positions. | [R1-50](prototype/priority_1/business_requirements.md#L124), [SG-13](prototype/repeat_interruptions/business_requirements.md#L60) | Placing a Polish reader adds Polish; a station with no holders is English only. | FR-POS-08 | Unresolved (DQ-17: [`SAG-36`](knowledge/findings.csv#L169) would not record who reads which language; SG [§8](prototype/repeat_interruptions/business_requirements.md#L86) puts languages with Elf People) |
| FR-LNG-02 | When a placed elf reads a language new to the station, every current card shall move to paper to replace without a new revision, and say which language arrived. | [R1-53](prototype/priority_1/business_requirements.md#L126) (team), [`SAG-36`](knowledge/findings.csv#L169) | Current cards → paper to replace, revision unchanged; others keep status; the card names the new language. | FR-LNG-01 | Confirmed |
| FR-LNG-03 | The selection dialog shall warn of FR-LNG-02 before "Yes, select". | [R1-53](prototype/priority_1/business_requirements.md#L126) | When the elf's language is new, the dialog shows the warning. | FR-POS-07 | Confirmed |
| FR-LNG-04 | For a language-arrival replacement, the confirmation tick shall read "The card in every language of the station hangs at every position". | [R1-53](prototype/priority_1/business_requirements.md#L126) | That wording appears instead of the normal tick. | FR-UPD-04 | Confirmed |
| FR-LNG-05 | Removing an elf shall not change any card's status, even if they were the only reader of a language. | [R1-54](prototype/priority_1/business_requirements.md#L127) | After removal, statuses are unchanged. | FR-POS-09 | Confirmed |
| FR-LNG-06 | Every language of a card shall have the same number of steps as the original. | [R1-23](prototype/priority_1/business_requirements.md#L137) | Saving a translation with a different step count is refused. | ENT-06 | Confirmed |
| FR-LNG-07 | A translation shall go up only after a reader of that language who knows the station has checked it, with the dated original beside it. | [R1-24](prototype/priority_1/business_requirements.md#L138), [`SAG-36`](knowledge/findings.csv#L169), [`HAL-58`](knowledge/findings.csv#L328), [`HAL-59`](knowledge/findings.csv#L329) | An unchecked translation cannot be printed as checked; the sheet names the language and carries the dated original. | FR-LNG-06 | Unresolved (DQ-18: who checks, [`OQ-33`](knowledge/open-questions.md#oq-33-who-could-check-a-translated-safety-instruction)) |
| FR-LNG-08 | Hazard text shall not be translated until a checker for that language exists. | [R1-24](prototype/priority_1/business_requirements.md#L138) | Hazard steps print in the original only until a checker is recorded. | FR-LNG-07 | Confirmed |
| FR-LNG-09 | Machine translations shall be marked as such on every printed sheet. | [SG-07](prototype/repeat_interruptions/business_requirements.md#L54), [SG-12](prototype/repeat_interruptions/business_requirements.md#L59) | A machine-translated block carries a visible marker. | FR-SG-07 | Unresolved (DQ-19: no model in the data centre, outside providers need Helga, [`PIP-17`](knowledge/findings.csv#L174), [`PIP-18`](knowledge/findings.csv#L175), [`PIP-31`](knowledge/findings.csv#L275)) |
| FR-LNG-10 | A language with no stored or translated text shall print a stated fallback, never a blank. | [R1-53](prototype/priority_1/business_requirements.md#L126) note, [SG-12](prototype/repeat_interruptions/business_requirements.md#L59) | Prototype prints English or "Translation to come."; one rule is chosen. | FR-LNG-01 | Unresolved (DQ-19) |

### 4.10 FR-SG: station guide

| ID | Requirement | Sources | Acceptance criteria | Depends | Status |
|---|---|---|---|---|---|
| FR-SG-01 | Each station shall have exactly one guide. | [SG-01](prototype/repeat_interruptions/business_requirements.md#L48) | Creating a station creates its guide; a second guide cannot exist. | FR-ORG-01 | Confirmed |
| FR-SG-02 | A guide question shall hold only station, topic, question, answer in one language, the checking veteran's role and the check date. | [SG-01](prototype/repeat_interruptions/business_requirements.md#L48), [`EIR-26`](knowledge/findings.csv#L214), [`EIR-07`](knowledge/findings.csv#L83) | No asker, time, shift or bench field exists. | FR-SG-01 | Confirmed |
| FR-SG-03 | The hall responsible shall search a station's guide by words from question or answer, every typed word having to match. | [SG-03](prototype/repeat_interruptions/business_requirements.md#L50) | "spare cable" finds only sheets containing both words. | FR-SG-02 | Confirmed |
| FR-SG-04 | A search with no match shall say so and copy the search text into the new-question form. | [SG-03](prototype/repeat_interruptions/business_requirements.md#L50) | The form opens pre-filled with the search text. | FR-SG-03 | Confirmed |
| FR-SG-05 | Pressing "already in the binder" on a printed question shall show which sheet to point to and add one to the hall's "already in the guide" count for the month. | [SG-04](prototype/repeat_interruptions/business_requirements.md#L51) | The sheet reference shows; the hall/month counter rises by one. | FR-SG-03, ENT-15 | Confirmed |
| FR-SG-06 | Recording a new question shall create it as open and add one to the hall's "new" count for the month. | [SG-05](prototype/repeat_interruptions/business_requirements.md#L52) | Question state open; counter rises by one. | FR-SG-02 | Confirmed |
| FR-SG-07 | The hall responsible shall enter the veteran's answer in one language, pick the veteran's role, and tick that it was read back and confirmed; without the tick nothing is saved. | [SG-06](prototype/repeat_interruptions/business_requirements.md#L53), [`HAL-42`](knowledge/findings.csv#L206), [`HAL-61`](knowledge/findings.csv#L339) | Save without tick refused, typed text kept; with tick the question becomes closed. | FR-SG-06 | Confirmed |
| FR-SG-08 | One button shall fill the fixed answer "A veteran shows this at the station. Call them." | [SG-06](prototype/repeat_interruptions/business_requirements.md#L53), SG [§4](prototype/repeat_interruptions/business_requirements.md#L32), [`HAL-37`](knowledge/findings.csv#L160), [`HAL-52`](knowledge/findings.csv#L262), [`MIR-20`](knowledge/findings.csv#L166) | Pressing it fills that exact text. | FR-SG-07 | Confirmed |
| FR-SG-09 | Printing a closed question shall print its sheet and a new contents page, and make the question printed. | [SG-07](prototype/repeat_interruptions/business_requirements.md#L54) | After print, state printed; output has the sheet and the contents page. | FR-SG-07 | Confirmed |
| FR-SG-10 | A printed sheet shall show question and answer in every language of the station, plus the checking role and date, on one page. | [SG-07](prototype/repeat_interruptions/business_requirements.md#L54), [`BRA-37`](knowledge/findings.csv#L271), [`HAL-23`](knowledge/findings.csv#L95) | Sheet fits one page; holds every station language and role/date. | FR-SG-09, FR-LNG-01 | Confirmed |
| FR-SG-11 | Changing the answer of a printed question shall return it to closed. | SG [§4](prototype/repeat_interruptions/business_requirements.md#L32) | Edit → state closed → shows for reprint. | FR-SG-09 | Confirmed |
| FR-SG-12 | The whole guide shall be printable at once: contents page plus every closed and printed sheet. | [SG-08](prototype/repeat_interruptions/business_requirements.md#L55) | One action prints all of them. | FR-SG-09 | Confirmed |
| FR-SG-13 | The January review shall list every closed and printed sheet with confirmed, corrected and removed. | [SG-09](prototype/repeat_interruptions/business_requirements.md#L56), [`PIP-05`](knowledge/findings.csv#L71), [`BRA-24`](knowledge/findings.csv#L164) | Confirmed → new check date; corrected → opens answer, state closed; removed → deleted after a second press. | FR-SG-09 | Confirmed |
| FR-SG-14 | The hall responsible shall record one January talk per station and season: what changed, what was missing, what is no longer true. | [SG-10](prototype/repeat_interruptions/business_requirements.md#L57) | A second talk for the same station and season is refused. | FR-SG-01 | Confirmed |
| FR-SG-15 | If an answer depends on a board or workplace, the sheet shall say "see the card at your workplace" and not repeat the card. | SG [§3](prototype/repeat_interruptions/business_requirements.md#L26), [`HAL-56`](knowledge/findings.csv#L266) | Guidance shown on the answer form. | FR-SG-07 | Confirmed |
| FR-SG-16 | A guide question shall be carried to the veteran once per shift, or at once if the newcomer cannot work. | SG [section 1](prototype/repeat_interruptions/business_requirements.md#L7), [`HAL-42`](knowledge/findings.csv#L206), [`HAL-48`](knowledge/findings.csv#L239) | Open questions list is printable as the shift's batch; an "at once" path exists. | FR-SG-06 | Unresolved (DQ-04, DQ-20: batching not put to Halvard) |
| FR-SG-17 | The January days shall be scheduled between January and August, never October to December. | SG [§2](prototype/repeat_interruptions/business_requirements.md#L11), [`BRA-24`](knowledge/findings.csv#L164), [`BRA-35`](knowledge/findings.csv#L257), [`SAG-22`](knowledge/findings.csv#L102) | Review cannot be started outside January–August (or is flagged). | FR-SG-13 | Confirmed (Bram alone; cost unknown) |

### 4.11 FR-RPT: hall report

| ID | Requirement | Sources | Acceptance criteria | Depends | Status |
|---|---|---|---|---|---|
| FR-RPT-01 | The report shall show, by hall and month only, the days from a change request to paper replaced. | [R1-34](prototype/priority_1/business_requirements.md#L157), [`EIR-49`](knowledge/findings.csv#L332) | Figure computed per RULE-09; no station, shift or person split. | FR-CHG-08 | Unresolved (DQ-21: per card or per request) |
| FR-RPT-02 | The report shall show, by hall and month, change requests open at stations with no role. | [R1-34](prototype/priority_1/business_requirements.md#L157) | Count matches open requests whose station is "not assigned". | FR-VIS-04 | Confirmed |
| FR-RPT-03 | The report shall show, by hall, the share of stations with a role. | [R1-34](prototype/priority_1/business_requirements.md#L157) | Stations with a role ÷ stations in hall. | FR-ORG-03 | Confirmed |
| FR-RPT-04 | The report shall show, by hall and month, the near-miss note count. | [R1-34](prototype/priority_1/business_requirements.md#L157), FR-NM-04 | Count matches notes stored for the hall and month. | FR-NM-02 | Confirmed |
| FR-RPT-05 | The report shall show, by hall and month, new guide questions and questions already in the guide. | [SG-11](prototype/repeat_interruptions/business_requirements.md#L58) | Counts match ENT-15. | FR-SG-05, FR-SG-06 | Confirmed |
| FR-RPT-06 | The report shall show the number of guide sheets and of open questions per hall. | [SG-11](prototype/repeat_interruptions/business_requirements.md#L58) | Counts match guide states. | FR-SG-09 | Confirmed |
| FR-RPT-07 | The report shall print its stated limit beside each figure. | [SG-11](prototype/repeat_interruptions/business_requirements.md#L58), SG [§7](prototype/repeat_interruptions/business_requirements.md#L75), [`HAL-12`](knowledge/findings.csv#L13), [`MIR-04`](knowledge/findings.csv#L48) | Each figure has its limit text (for example fewer questions can mean elves stopped asking). | FR-RPT-05 | Confirmed |
| FR-RPT-08 | The report shall suppress any hall-month cell below the minimum group size. | [`EIR-05`](knowledge/findings.csv#L81), [`EIR-21`](knowledge/findings.csv#L170), [`EIR-50`](knowledge/findings.csv#L333), [`SAG-42`](knowledge/findings.csv#L202) | Cells under the threshold show as suppressed. | Council threshold | Unresolved (DQ-22: no size set) |
| FR-RPT-09 | The report shall offer no side-by-side ranking of halls. | [`EIR-19`](knowledge/findings.csv#L157), [`EIR-30`](knowledge/findings.csv#L245), [`EIR-51`](knowledge/findings.csv#L334), [`BRA-17`](knowledge/findings.csv#L116) (group) | No sort by hall performance, no league table. | FR-RPT-01 | Inferred |
| FR-RPT-10 | The system shall not count returners; returner measures stay outside the tool. | [R1-57](prototype/priority_1/business_requirements.md#L158) (team), [`SAN-08`](knowledge/findings.csv#L128) (group), [`EIR-35`](knowledge/findings.csv#L288), [`BRA-37`](knowledge/findings.csv#L271) | No returner field or count exists in reports. | — | Unresolved (DQ-23: who runs paper slips) |

### 4.12 FR-AUTH: login and roles

| ID | Requirement | Sources | Acceptance criteria | Depends | Status |
|---|---|---|---|---|---|
| FR-AUTH-01 | Nothing shall open before a role is picked on a login page. | [R1-37](prototype/priority_1/business_requirements.md#L95) | Any URL without a session goes to login. | — | Confirmed |
| FR-AUTH-02 | There shall be five login roles: Santa, halls administrator, hall responsible, technician, seasonal elf; the role decides what opens. | [R1-38](prototype/priority_1/business_requirements.md#L96) | Each role reaches only the pages in section 8. | FR-AUTH-01 | Confirmed |
| FR-AUTH-03 | A page outside the role's set shall send the viewer to the role's start page. | [R1-38](prototype/priority_1/business_requirements.md#L96) | Technician opening a hall page lands on Requests. | FR-AUTH-02 | Confirmed |
| FR-AUTH-04 | The system shall keep the role only, never the elf's name and never a login time. | [R1-37](prototype/priority_1/business_requirements.md#L95), [`EIR-31`](knowledge/findings.csv#L246) | Session store holds role; no name or timestamp is written. | FR-AUTH-01 | Confirmed |
| FR-AUTH-05 | A Log out button beside the role shall end the session and return to login; switching role happens only by logging out. | [R1-39](prototype/priority_1/business_requirements.md#L97) | After logout the role is forgotten; no role switcher exists. | FR-AUTH-01 | Confirmed |
| FR-AUTH-06 | Before a pilot, NPE shall name how a role is proved and who grants each role. | [R1-40](prototype/priority_1/business_requirements.md#L98), [`PIP-33`](knowledge/findings.csv#L277), [`EIR-39`](knowledge/findings.csv#L292), [`PIP-30`](knowledge/findings.csv#L256) | A written decision exists before pilot. | — | Unresolved (DQ-24: shared role login vs individual IT login) |

---

## 5. Business rules and calculations

| ID | Rule | Sources | Acceptance criteria | Status |
|---|---|---|---|---|
| RULE-01 | Saving a new revision sets revision = previous + 1. A review renewal and a language-arrival replacement do not change the revision. | [R1-10](prototype/priority_1/business_requirements.md#L73), [R1-31](prototype/priority_1/business_requirements.md#L85), [R1-53](prototype/priority_1/business_requirements.md#L126) | Rev 4 → save → rev 5; renew or language arrival → still rev 4. | Confirmed |
| RULE-02 | A change request is closed exactly when every card it flagged is current. | [R1-09](prototype/priority_1/business_requirements.md#L67) | Closed time = time of the last flagged card's confirmation. | Confirmed |
| RULE-03 | Hall bell = number of open change requests whose station is in the hall. Station bell = number of the station's cards whose status is not current. | [R1-14](prototype/priority_1/business_requirements.md#L82) | Counts recompute after every transition. | Confirmed |
| RULE-04 | Station languages = {English} ∪ {language of each elf holding a position at the station}. | [R1-50](prototype/priority_1/business_requirements.md#L124), [SG-13](prototype/repeat_interruptions/business_requirements.md#L60) | No holders → {English}; holders reading Polish and English → {English, Polish}. | Unresolved (DQ-17) |
| RULE-05 | A language "arrives" when the selected elf's language is not in the station's languages immediately before the selection. English never arrives. | [R1-53](prototype/priority_1/business_requirements.md#L126) | Second Polish reader at a station with Polish triggers nothing. | Confirmed |
| RULE-06 | On arrival, only cards in status current move to paper to replace; needs-update and paper-to-replace cards keep their status. | [R1-53](prototype/priority_1/business_requirements.md#L126) | Mixed station → only the current cards change. | Confirmed |
| RULE-07 | Dropdown order: group 1 = free elves whose station of most experience is this station; then one group per other station, in hall order then station order. Inside a group the order is not specified. | [R1-49](prototype/priority_1/business_requirements.md#L123) | Order checked against seeded hall/station order. | Confirmed (in-group order: Inferred, assumption) |
| RULE-08 | Share of stations with a role (per hall) = stations with a responsible role ÷ all stations in the hall. | [R1-34](prototype/priority_1/business_requirements.md#L157) | 4 of 5 → 80%. | Confirmed |
| RULE-09 | Days from request to paper replaced = calendar days from the request's filed time to its closed time, reported in the month it closed. | [R1-34](prototype/priority_1/business_requirements.md#L157) | One request filed 3 Feb, closed 7 Feb → 4 days, February. | Unresolved (DQ-21: unit and bucketing not defined in any source) |
| RULE-10 | Guide counters are keyed by hall and calendar month of the action: "already in the guide" +1 per press, "new" +1 per recorded question. Nothing is keyed by station, shift or person. | [SG-04](prototype/repeat_interruptions/business_requirements.md#L51), [SG-05](prototype/repeat_interruptions/business_requirements.md#L52), [SG-11](prototype/repeat_interruptions/business_requirements.md#L58), [`EIR-21`](knowledge/findings.csv#L170) | Two presses in March in Electronics → Electronics/March = 2. | Confirmed |
| RULE-11 | Guide search matches a sheet when every typed word occurs in its question or answer. | [SG-03](prototype/repeat_interruptions/business_requirements.md#L50) | "after flashing" matches only sheets with both words. Case and punctuation are ignored (assumption). | Confirmed (case rule: Inferred) |
| RULE-12 | A near-miss note's month is the calendar month in which it was left. | [R1-32](prototype/priority_1/business_requirements.md#L145) | Note left 14 March 10:02 → stored as March only. | Confirmed |
| RULE-13 | One questionnaire answer per email address; a postal address may repeat. | [R1-42](prototype/priority_1/business_requirements.md#L107) | Second answer with same email refused; same address accepted. | Confirmed |
| RULE-14 | An elf holds at most one position; a position holds at most one elf. | [R1-01](prototype/priority_1/business_requirements.md#L53), [R1-46](prototype/priority_1/business_requirements.md#L120), [R1-48](prototype/priority_1/business_requirements.md#L122) | Any attempt to break either is refused. | Confirmed |
| RULE-15 | One January talk per station per season. | [SG-10](prototype/repeat_interruptions/business_requirements.md#L57) | Second talk for same station and season refused. | Confirmed (season boundary: Inferred, labelled by the year the season starts) |
| RULE-16 | A printed card shows code, revision and print date; a printed guide sheet shows checking role and check date. | [R1-25](prototype/priority_1/business_requirements.md#L139), [SG-07](prototype/repeat_interruptions/business_requirements.md#L54) | Both present on every printout. | Confirmed |

## 6. Workflows and state transitions

### ST-01 Card status

| From | Event | Guard | To | Side effects | Sources |
|---|---|---|---|---|---|
| current | Card ticked in a filed change request | STOP-card tick set | needs update | History entry; station bell +1; request lists card | [R1-08](prototype/priority_1/business_requirements.md#L66), [R1-55](prototype/priority_1/business_requirements.md#L64) |
| needs update | New revision saved | Station has a role (FR-VIS-05, Unresolved) | paper to replace | Revision +1; print enabled | [R1-10](prototype/priority_1/business_requirements.md#L73), [R1-11](prototype/priority_1/business_requirements.md#L74), [R1-16](prototype/priority_1/business_requirements.md#L84) |
| paper to replace | Replacement confirmed | Tick "old card gone from every position" | current | History; request may close (RULE-02) | [R1-12](prototype/priority_1/business_requirements.md#L75) |
| current | New language arrives at station | — | paper to replace | No revision change; card names the arrived language | [R1-53](prototype/priority_1/business_requirements.md#L126) |
| current | Review finds nothing wrong | — | current | New review date | [R1-31](prototype/priority_1/business_requirements.md#L85) (Unresolved) |

Not allowed: needs update → current directly; any printing while needs update ([R1-07](prototype/priority_1/business_requirements.md#L65)).

### ST-02 Change request

| From | Event | To | Sources |
|---|---|---|---|
| (none) | Technician files with ≥1 ticked card and STOP-card tick | open | [R1-05](prototype/priority_1/business_requirements.md#L62), [R1-55](prototype/priority_1/business_requirements.md#L64) |
| open | Last flagged card becomes current | closed | [R1-09](prototype/priority_1/business_requirements.md#L67) |

No cancel or reopen transition exists in any source (EC-02, DQ-35).

### ST-03 Guide question

| From | Event | Guard | To | Sources |
|---|---|---|---|---|
| (none) | Hall responsible records a question not in the guide | VAL-12 passes | open | [SG-05](prototype/repeat_interruptions/business_requirements.md#L52) |
| open | Veteran's answer saved (or fixed "veteran shows this" line) | Read-back tick | closed | [SG-06](prototype/repeat_interruptions/business_requirements.md#L53) |
| closed | Sheet and contents printed | — | printed | [SG-07](prototype/repeat_interruptions/business_requirements.md#L54) |
| printed | Answer changed, or "corrected" in January review | — | closed | SG [§4](prototype/repeat_interruptions/business_requirements.md#L32), [SG-09](prototype/repeat_interruptions/business_requirements.md#L56) |
| printed / closed | "Confirmed" in January review | — | unchanged, new check date | [SG-09](prototype/repeat_interruptions/business_requirements.md#L56) |
| printed / closed | "Removed" in January review, second press | — | deleted | [SG-09](prototype/repeat_interruptions/business_requirements.md#L56) |

### ST-04 Elf placement

| From | Event | Actor | To | Sources |
|---|---|---|---|---|
| (none) | Questionnaire submitted | Seasonal elf | free | [R1-42](prototype/priority_1/business_requirements.md#L107) |
| free | "Yes, select" for a position | Station's hall responsible, halls administrator, Santa | placed | [R1-47](prototype/priority_1/business_requirements.md#L121), [R1-51](prototype/priority_1/business_requirements.md#L125) |
| placed | "Yes, remove" | Halls administrator, Santa | free | [R1-54](prototype/priority_1/business_requirements.md#L127) |
| placed | Working details sent | System | placed (notified) | [R1-52](prototype/priority_1/business_requirements.md#L111) (Unresolved, DQ-16) |

### Workflow summaries

1. **Board change (W-01).** Technician changes a board → takes down affected cards and hangs STOP cards → files request with ticked cards → cards need update → station role writes revision → prints → hangs it → confirms replacement → request closes when all cards current. Sources: [R1-05](prototype/priority_1/business_requirements.md#L62) to [R1-12](prototype/priority_1/business_requirements.md#L75), [R1-55](prototype/priority_1/business_requirements.md#L64).
2. **Language arrival (W-02).** Responsible selects an elf whose language is new → dialog warns → current cards go to paper to replace → reprint in every station language → confirm with the language tick. Sources: [R1-50](prototype/priority_1/business_requirements.md#L124), [R1-53](prototype/priority_1/business_requirements.md#L126).
3. **Pre-season placement (W-03).** Council sees questionnaire (gate) → elves answer → a few days before season, responsibles fill positions most-experienced first → working details sent by email or post. Sources: [R1-41](prototype/priority_1/business_requirements.md#L106) to [R1-52](prototype/priority_1/business_requirements.md#L111), [R1-56](prototype/priority_1/business_requirements.md#L112).
4. **Newcomer question (W-04).** Newcomer checks the binder → asks hall responsible → responsible searches: found → point to sheet (+1 already); not found → record (+1 new) → batch to veteran once per shift (or at once) → answer read back and confirmed → print sheet and contents → into binder within days. Sources: SG [section 1](prototype/repeat_interruptions/business_requirements.md#L7), [SG-03](prototype/repeat_interruptions/business_requirements.md#L50) to [SG-09](prototype/repeat_interruptions/business_requirements.md#L56).
5. **January review (W-05).** Veteran and responsible spend two days per station between January and August → talk recorded → each sheet confirmed, corrected or removed → binder reprinted. Sources: [SG-09](prototype/repeat_interruptions/business_requirements.md#L56), [SG-10](prototype/repeat_interruptions/business_requirements.md#L57), [`BRA-24`](knowledge/findings.csv#L164).
6. **Near miss (W-06).** Elf leaves an unnamed note against a card in the hall office → station role reads it to fix the card → counts leave by hall and month. Sources: [R1-32](prototype/priority_1/business_requirements.md#L145).

## 7. Data inputs and expected outputs

### Inputs

| ID | Input | From | Fields | Sources | Status |
|---|---|---|---|---|---|
| IN-01 | Factory structure and cards | Entered by each hall (not ElfHR, which holds no stations) | Halls, stations, positions, boards, cards, station roles | [R1-01](prototype/priority_1/business_requirements.md#L53), [`SAG-01`](knowledge/findings.csv#L24), [`BRA-33`](knowledge/findings.csv#L229) | Confirmed |
| IN-02 | Change request | Technician | Hall, station, board, what changed, ticked cards, STOP tick | [R1-05](prototype/priority_1/business_requirements.md#L62), [R1-55](prototype/priority_1/business_requirements.md#L64) | Confirmed |
| IN-03 | New revision | Station role | Steps per language | [R1-10](prototype/priority_1/business_requirements.md#L73), [R1-23](prototype/priority_1/business_requirements.md#L137) | Confirmed |
| IN-04 | Replacement confirmation | Station role | One tick | [R1-12](prototype/priority_1/business_requirements.md#L75) | Confirmed |
| IN-05 | Near-miss note | Anyone in the hall office | Card, free text | [R1-32](prototype/priority_1/business_requirements.md#L145) | Confirmed |
| IN-06 | Questionnaire answer | Seasonal elf | Hall, station, years, language, contact method, email or address, preferred station | [R1-41](prototype/priority_1/business_requirements.md#L106), [R1-56](prototype/priority_1/business_requirements.md#L112) | Unresolved (DQ-05, DQ-25) |
| IN-07 | Selection / removal | Hall responsible, administrator, Santa | Elf, position | [R1-47](prototype/priority_1/business_requirements.md#L121), [R1-54](prototype/priority_1/business_requirements.md#L127) | Confirmed |
| IN-08 | Guide question and answer | Hall responsible (answer spoken by veteran) | Topic, question, answer, veteran role, read-back tick | [SG-05](prototype/repeat_interruptions/business_requirements.md#L52), [SG-06](prototype/repeat_interruptions/business_requirements.md#L53) | Confirmed |
| IN-09 | January review and talk | Hall responsible with veteran | Per-sheet action; three talk answers | [SG-09](prototype/repeat_interruptions/business_requirements.md#L56), [SG-10](prototype/repeat_interruptions/business_requirements.md#L57) | Confirmed |

**What the sample data says about inputs.** The organisers' synthetic datasets are not inputs to the system: [R1-19](prototype/priority_1/business_requirements.md#L93) forbids ElfHR data. They constrain how inputs are shaped:

| ID | Constraint from the sample | Sources | Status |
|---|---|---|---|
| IN-10 | Hall names shall come from one fixed list of the six halls, never free text: the extract spells halls 45 ways (for example "Hall 3 - Electronics", "ELEC", "Electronics Hall"). | [`DAT-05`](knowledge/findings.csv#L302), [`JUN-02`](knowledge/findings.csv#L197) (group), [`SAG-50`](knowledge/findings.csv#L283) | Inferred |
| IN-11 | The questionnaire language shall be picked from a list of language names, never free text: the extract mixes "EN"/"English" and "DE"/"German", which moves the non-English/German share from 31.8% to 50.9%. | [`DAT-02`](knowledge/findings.csv#L299), [`SAG-07`](knowledge/findings.csv#L30) | Inferred |
| IN-12 | Cards shall not be seeded from The Hollow: of 203 sample page texts, 165 are placeholders or pointers, the "Station setup" pages read "Ask your team lead", "Information correct as of 2021" or "Old page - do not use", and 15.8% of pages have no live owner. Of the 510 "Station setup" pages in the index, 81 have no live owner and 359 were last edited before 2024; all 14 of their full texts are placeholders (section 17). | [`DAT-16`](knowledge/findings.csv#L313), [`DAT-18`](knowledge/findings.csv#L315), [`PIP-01`](knowledge/findings.csv#L67), [`HAL-63`](knowledge/findings.csv#L341) | Inferred |
| IN-13 | Station of most experience shall come from the elf: the extract holds hall and role but no station, and 35.5% of returners have no previous hall. | [`DAT-04`](knowledge/findings.csv#L301), [`SAG-01`](knowledge/findings.csv#L24), [`BRA-33`](knowledge/findings.csv#L229) | Confirmed |
| IN-14 | The incident log cannot measure the card flow: no sample incident mentions a card, revision or whiteboard, and the log has no cause field. | [`DAT-12`](knowledge/findings.csv#L309) | Confirmed |
| IN-15 | Exit-survey rows cannot be joined to elves (no key, no hall), so they cannot feed any per-hall measure. | [`DAT-10`](knowledge/findings.csv#L307) | Confirmed |

### Outputs

| ID | Output | To | Content | Sources | Status |
|---|---|---|---|---|---|
| OUT-01 | Printed card | Station, every position | Steps in every station language; code, revision, print date | [R1-25](prototype/priority_1/business_requirements.md#L139), [R1-26](prototype/priority_1/business_requirements.md#L151), [R1-50](prototype/priority_1/business_requirements.md#L124) | Confirmed |
| OUT-02 | STOP card | Affected hook | "Do not guess, ask"; no role | [R1-08](prototype/priority_1/business_requirements.md#L66) | Unresolved (DQ-07) |
| OUT-03 | Guide sheet and contents page | Station binder | One question per sheet, all station languages, checking role and date | [SG-07](prototype/repeat_interruptions/business_requirements.md#L54) | Confirmed |
| OUT-04 | Whole guide | Station binder | Contents plus every closed and printed sheet | [SG-08](prototype/repeat_interruptions/business_requirements.md#L55) | Confirmed |
| OUT-05 | Day-change list | Night shift | Cards changed during the day | [R1-13](prototype/priority_1/business_requirements.md#L76) | Unresolved (DQ-11) |
| OUT-06 | Hall report | Hall office, measures | RULE-08, RULE-09, RULE-10 figures by hall and month with limits | [R1-34](prototype/priority_1/business_requirements.md#L157), [SG-11](prototype/repeat_interruptions/business_requirements.md#L58) | Confirmed |
| OUT-07 | Working details | Placed elf | Station and position, by email or letter | [R1-52](prototype/priority_1/business_requirements.md#L111), [R1-56](prototype/priority_1/business_requirements.md#L112) | Unresolved (DQ-16) |
| OUT-08 | Shift batch of open questions | Veteran, via hall responsible | Open questions of the station | SG [section 1](prototype/repeat_interruptions/business_requirements.md#L7) | Inferred |
| OUT-09 | Answer count | Santa | Number of questionnaire answers | [R1-44](prototype/priority_1/business_requirements.md#L109) | Confirmed |

## 8. Permissions

`Y` allowed, `own` own hall only, `—` not allowed, `role` the station's responsible role (stored, not a login; see DQ-02). Sources: [R1-38](prototype/priority_1/business_requirements.md#L96), [R1-47](prototype/priority_1/business_requirements.md#L121), [R1-54](prototype/priority_1/business_requirements.md#L127), [R1-32](prototype/priority_1/business_requirements.md#L145), SG [section 1](prototype/repeat_interruptions/business_requirements.md#L7).

| ID | Action | Santa | Halls admin | Hall responsible | Technician | Seasonal elf | Status |
|---|---|---|---|---|---|---|---|
| PERM-01 | See halls, stations, cards | Y | Y | own | — | — | Confirmed |
| PERM-02 | File a change request | — | — | — | Y | — | Unresolved (DQ-03) |
| PERM-03 | Write a new revision | role | role | role | — | — | Unresolved (DQ-02) |
| PERM-04 | Print a card | Y | Y | own | — | — | Inferred |
| PERM-05 | Confirm replacement | role | role | role | — | — | Unresolved (DQ-02, DQ-10) |
| PERM-06 | Leave a near-miss note | anyone in the hall office | | | | | Confirmed |
| PERM-07 | Read near-miss text | role only | | | | | Unresolved (DQ-02) |
| PERM-08 | Fill in the questionnaire | — | — | — | — | Y | Confirmed |
| PERM-09 | Select an elf into a position | Y | Y | own | — | — | Confirmed |
| PERM-10 | Remove an elf from a position | Y | Y | — | — | — | Confirmed |
| PERM-11 | Keep station guides (search, record, answer, print, review) | — | — | own | — | — | Confirmed (Santa/admin access: Inferred no) |
| PERM-12 | See the hall report | Y | Y | own | — | — | Inferred |
| PERM-13 | See the questionnaire answer count | Y | — | — | — | — | Confirmed |
| PERM-14 | See an elf's email, postal address | — | — | — | — | — | Confirmed (shown nowhere, [R1-45](prototype/priority_1/business_requirements.md#L110)) |

## 9. Validations and constraints

| ID | Validation | Sources | Acceptance criteria | Status |
|---|---|---|---|---|
| VAL-01 | A change request needs hall, station, board, what changed, ≥1 ticked card and the STOP-card tick. | [R1-05](prototype/priority_1/business_requirements.md#L62), [R1-08](prototype/priority_1/business_requirements.md#L66), [R1-55](prototype/priority_1/business_requirements.md#L64) | Each missing item refuses submission with a message. | Confirmed |
| VAL-02 | A card under a STOP card cannot be ticked again. | [R1-55](prototype/priority_1/business_requirements.md#L64) | Tick control disabled. | Confirmed |
| VAL-03 | Each language's steps equal the original's step count. | [R1-23](prototype/priority_1/business_requirements.md#L137) | Mismatch refused. | Confirmed |
| VAL-04 | Replacement needs a saved new revision and the tick. | [R1-12](prototype/priority_1/business_requirements.md#L75) | Otherwise refused. | Confirmed |
| VAL-05 | A near-miss note is refused if it holds a time or a shift. | [R1-32](prototype/priority_1/business_requirements.md#L145) | "14:00" or "night shift" in text → refused, text kept. | Confirmed |
| VAL-06 | Every questionnaire field except preferred station is required; station depends on hall. | [R1-41](prototype/priority_1/business_requirements.md#L106) | Missing field refused. | Unresolved (DQ-25) |
| VAL-07 | Email is checked for form and refused if it has answered already. | [R1-42](prototype/priority_1/business_requirements.md#L107), [R1-56](prototype/priority_1/business_requirements.md#L112) | Bad form or repeat refused. | Confirmed |
| VAL-08 | A postal address must hold a number and at least two parts. | [R1-56](prototype/priority_1/business_requirements.md#L112) | "Main street" refused; "4 Main Street, Elfstadt" accepted. Not checked against any register. | Confirmed |
| VAL-09 | Select with no elf chosen is refused. | [R1-47](prototype/priority_1/business_requirements.md#L121) | Message, no change. | Confirmed |
| VAL-10 | Selection and removal save only after the confirming dialog. | [R1-51](prototype/priority_1/business_requirements.md#L125), [R1-54](prototype/priority_1/business_requirements.md#L127) | Cancel/Esc leave state unchanged. | Confirmed |
| VAL-11 | A guide answer saves only with the read-back tick. | [SG-06](prototype/repeat_interruptions/business_requirements.md#L53) | Refused without tick, text kept. | Confirmed |
| VAL-12 | A guide question is refused if too short, if it holds a time, shift or person's name, or if the same text is already in the guide; typed text stays. | [SG-05](prototype/repeat_interruptions/business_requirements.md#L52), [`EIR-07`](knowledge/findings.csv#L83), [`EIR-26`](knowledge/findings.csv#L214) | Each case refused with its reason. | Unresolved (DQ-30: length threshold and name detection undefined) |
| VAL-13 | January talk text naming a time, shift or person is refused; one talk per station and season. | [SG-10](prototype/repeat_interruptions/business_requirements.md#L57) | Refused with reason. | Unresolved (DQ-30) |
| VAL-14 | Station languages and hall names come from fixed lists. | IN-10, IN-11 | No free-text entry. | Inferred |

## 10. Exceptions and edge cases

| ID | Case | Expected behaviour | Sources | Status |
|---|---|---|---|---|
| EC-01 | Board used at several stations; request filed at one | Per current prototype, other stations are not warned | [R1-06](prototype/priority_1/business_requirements.md#L63), [R1-55](prototype/priority_1/business_requirements.md#L64), [`HAL-17`](knowledge/findings.csv#L18) | Unresolved (DQ-06) |
| EC-02 | Second request on a board while the first is open | Cards under STOP cannot be ticked; whether the second request may flag the rest, and when each closes, is not defined | [R1-55](prototype/priority_1/business_requirements.md#L64) | Unresolved (DQ-35) |
| EC-03 | Request at a station with no role | Cards stay needs update and show "not assigned"; counted in RULE-08 / FR-RPT-02 | [R1-16](prototype/priority_1/business_requirements.md#L84), [R1-34](prototype/priority_1/business_requirements.md#L157) | Unresolved (prototype does not block) |
| EC-04 | Language arrives while a card needs update | Card keeps its status; the next print includes the new language | [R1-53](prototype/priority_1/business_requirements.md#L126), RULE-04 | Confirmed / Inferred (print part) |
| EC-05 | Only reader of a language is removed | Statuses unchanged; the language drops from the station's list for later prints | [R1-54](prototype/priority_1/business_requirements.md#L127), RULE-04 | Confirmed / Inferred (print part) |
| EC-06 | Placed elf leaves early | Administrator removes them; record becomes free again | [R1-54](prototype/priority_1/business_requirements.md#L127), [`DAT-03`](knowledge/findings.csv#L300) (13.3% of first-season sample elves leave within 21 days) | Unresolved (DQ-34: a departed elf reappearing as free) |
| EC-07 | Elf signs after positions are filled | No path defined | [`SAG-15`](knowledge/findings.csv#L38), [`DAT-06`](knowledge/findings.csv#L303) (14.6% started late in the sample) | Unresolved (DQ-26) |
| EC-08 | First-season elf has no station of experience | Required fields cannot be answered truthfully | [R1-41](prototype/priority_1/business_requirements.md#L106), [`DAT-01`](knowledge/findings.csv#L298) (41.2% first-season in the sample) | Unresolved (DQ-25) |
| EC-09 | Elf mistypes or must change their email | Re-answering is refused as a repeat; no correction path | [R1-42](prototype/priority_1/business_requirements.md#L107) | Unresolved (DQ-29) |
| EC-10 | Elves who share a home give one postal address | Accepted | [R1-42](prototype/priority_1/business_requirements.md#L107) | Confirmed |
| EC-11 | No free elf left | Dropdown empty; position stays free | [R1-47](prototype/priority_1/business_requirements.md#L121) | Inferred |
| EC-12 | More elves than positions | Unplaced elves get no working details; what they are told is open | R1 [§12](prototype/priority_1/business_requirements.md#L168) item 10 | Unresolved (DQ-13) |
| EC-13 | Responsible selects the wrong elf | Only administrator or Santa can remove | [R1-51](prototype/priority_1/business_requirements.md#L125), [R1-54](prototype/priority_1/business_requirements.md#L127) | Confirmed |
| EC-14 | STOP card up and no one is free to ask | Station idles; output lost | [`BRA-46`](knowledge/findings.csv#L337), [`HAL-60`](knowledge/findings.csv#L338) | Unresolved (DQ-08) |
| EC-15 | Spare old cards in drawers and aprons | Confirmation does not wait for them | [`HAL-57`](knowledge/findings.csv#L267) | Inferred |
| EC-16 | Card changed in the day; night crew arrives | Needs the day-change list | [R1-13](prototype/priority_1/business_requirements.md#L76), [`HAL-57`](knowledge/findings.csv#L267), [`HAL-67`](knowledge/findings.csv#L348) | Unresolved (DQ-11) |
| EC-17 | Near-miss note on a one-bench or single-technician station | May point to one elf; Council judges | [R1-30](prototype/priority_1/business_requirements.md#L155), [`EIR-50`](knowledge/findings.csv#L333) | Unresolved (DQ-22) |
| EC-18 | Hall-month with one newcomer or one note | Cell suppressed | [`EIR-21`](knowledge/findings.csv#L170), FR-RPT-08 | Unresolved (DQ-22) |
| EC-19 | Veteran says a question must be shown by hand | Fixed answer line | [SG-06](prototype/repeat_interruptions/business_requirements.md#L53), SG [§4](prototype/repeat_interruptions/business_requirements.md#L32) | Confirmed |
| EC-20 | Translation missing for a station language | Prints a stated fallback | [SG-12](prototype/repeat_interruptions/business_requirements.md#L59), [R1-53](prototype/priority_1/business_requirements.md#L126) | Unresolved (DQ-19) |
| EC-21 | Review date passes in October to December | Listed overdue; nobody's hours are rostered then | [R1-31](prototype/priority_1/business_requirements.md#L85), [`BRA-24`](knowledge/findings.csv#L164) | Unresolved (DQ-09) |

## 11. Non-functional requirements

| ID | Requirement | Sources | Acceptance criteria | Status |
|---|---|---|---|---|
| NFR-01 | The system shall run in the hall office; the bench gets paper only, with no screens or phones at stations. | [R1-26](prototype/priority_1/business_requirements.md#L151), [`HAL-10`](knowledge/findings.csv#L11), [`MIR-16`](knowledge/findings.csv#L144), [`MIR-18`](knowledge/findings.csv#L153), [`PIP-04`](knowledge/findings.csv#L70), [`EIR-18`](knowledge/findings.csv#L152) | No station-side screen or phone flow exists. | Confirmed |
| NFR-02 | The system shall touch no core system (FORGE, ElfHR, LISTA, StockKeeper, Compass) and need no change during the freeze. | [R1-27](prototype/priority_1/business_requirements.md#L152), company §6, [`PIP-17`](knowledge/findings.csv#L174) (conditions) | No integration or data exchange with them. | Confirmed |
| NFR-03 | The system shall run in the North Pole data centre or on a hall office PC inside NPE's network and send nothing to an outside service. | [R1-35](prototype/priority_1/business_requirements.md#L159), company §6, [`PIP-14`](knowledge/findings.csv#L121) (group), [`PIP-20`](knowledge/findings.csv#L191) (group), [`PIP-31`](knowledge/findings.csv#L275), [`HEL-02`](knowledge/findings.csv#L176) | No outbound network calls. | Confirmed |
| NFR-04 | The system shall record nothing about which elf read, printed, confirmed or followed a card, and no count per bench, shift or elf. | [R1-18](prototype/priority_1/business_requirements.md#L92), company §6, brief §8, [`EIR-21`](knowledge/findings.csv#L170) | Data model review finds no such field. | Confirmed |
| NFR-05 | Any technical log shall hold nothing pointing to an elf, be kept briefly, be used for security only, and be written down for the Council. | [R1-29](prototype/priority_1/business_requirements.md#L154), [`EIR-18`](knowledge/findings.csv#L152), [`PIP-16`](knowledge/findings.csv#L150), [`PIP-28`](knowledge/findings.csv#L251) | Written log specification exists; contents reviewed. | Unresolved (retention not set; Pip cannot say what IT logs) |
| NFR-06 | Build and first season shall cost under €50,000, with total yearly cost, whose time it takes and who pays next year written down. | [R1-36](prototype/priority_1/business_requirements.md#L160), company §6, [`EDW-01`](knowledge/findings.csv#L132) (group), [`SAN-15`](knowledge/findings.csv#L252), [`SAN-18`](knowledge/findings.csv#L281) | Costed sheet exists before pilot. | Unresolved (DQ-32) |
| NFR-07 | Before a pilot, NPE shall name hosting, who builds and patches it, who supports it in January, who owns it afterwards, and what happens if that person leaves. | [R1-28](prototype/priority_1/business_requirements.md#L153), [`PIP-16`](knowledge/findings.csv#L150), [`PIP-17`](knowledge/findings.csv#L174), [`PIP-29`](knowledge/findings.csv#L255), [`SAN-18`](knowledge/findings.csv#L281), [`SAN-19`](knowledge/findings.csv#L296) | Written arrangement exists. | Unresolved (DQ-32) |
| NFR-08 | Every floor action (confirm, select, record) shall take one step plus at most one confirmation. | [R1-12](prototype/priority_1/business_requirements.md#L75), [`HAL-57`](knowledge/findings.csv#L267) | Click count per action ≤ 2. | Confirmed |
| NFR-09 | Every printed sheet shall fit one page and be readable with gloves at arm's length. | [R1-25](prototype/priority_1/business_requirements.md#L139), SG [§2](prototype/repeat_interruptions/business_requirements.md#L11), [`BRA-37`](knowledge/findings.csv#L271), [`HAL-23`](knowledge/findings.csv#L95) | Paper test on the hall printer. | Confirmed (untested) |
| NFR-10 | The Works Council shall see the stored fields, readers, retention and design in writing before launch and before any real questionnaire answer. | [R1-30](prototype/priority_1/business_requirements.md#L155), [R1-45](prototype/priority_1/business_requirements.md#L110), [`EIR-04`](knowledge/findings.csv#L80), [`EIR-14`](knowledge/findings.csv#L125), [`EIR-19`](knowledge/findings.csv#L157) | Dated review record before go-live. | Confirmed (as a gate) |
| NFR-11 | Nothing shall run on the live floor before the Night; the first pilot covers Electronics stations with Glowbot boards. | [R1-33](prototype/priority_1/business_requirements.md#L156), brief §7, [`BRA-06`](knowledge/findings.csv#L59), [`HAL-27`](knowledge/findings.csv#L99) (group), [`BRA-16`](knowledge/findings.csv#L115) (group), [`DAT-11`](knowledge/findings.csv#L308) | Pilot plan names those stations and starts after the Night. | Unresolved (DQ-33: months) |
| NFR-12 | Retention, readers and purpose of email, postal address and preferred station shall be written down. | [R1-45](prototype/priority_1/business_requirements.md#L110), [`EIR-13`](knowledge/findings.csv#L124), [`SAG-26`](knowledge/findings.csv#L106) | Retention rule exists and is enforced by deletion. | Unresolved (DQ-28) |
| NFR-13 | A station's responsible role shall persist when the person behind it changes. | [R1-17](prototype/priority_1/business_requirements.md#L91), [`HAL-42`](knowledge/findings.csv#L206), [`PIP-30`](knowledge/findings.csv#L256) | Changing the holder leaves cards and history intact. | Unresolved (DQ-24: Pip wants a named person behind each role) |
| NFR-14 | The tool shall work in the hall office browser and printer NPE names. | SG [§9](prototype/repeat_interruptions/business_requirements.md#L92) item 7 | Tested on the named browser and printer. | Unresolved (not named) |
| NFR-15 | IT's running the tool and a hall role owning content accuracy shall be written down. | [`PIP-29`](knowledge/findings.csv#L255) | Written split exists. | Confirmed (Pip's condition) |

## 12. Open questions and contradictions, by priority

**P1** blocks a correct build or demo. **P2** blocks a pilot on the floor. **P3** can wait. Within a priority, the order is the suggested grilling order. A `Source conflict` row names both sides; this file picks no winner.

| ID | Pri | Question | Positions and evidence | Blocks |
|---|---|---|---|---|
| <a id="dq-05"></a>DQ-05 | P1 | Source conflict: may the tool store an elf's station of most experience, language and preferred station, and use them to fill positions? | For: [R1-41](prototype/priority_1/business_requirements.md#L106) to [R1-49](prototype/priority_1/business_requirements.md#L123) (team). Against, as stated conditions on described designs: individual record "pseudonym or not" must not feed rostering ([`EIR-23`](knowledge/findings.csv#L178)); placement changes need prior consultation ([`EIR-04`](knowledge/findings.csv#L80)); past seasons in front of a lead not approved by default ([`EIR-11`](knowledge/findings.csv#L122), group); email points to one elf ([`EIR-31`](knowledge/findings.csv#L246)); Saga would not record who reads which language ([`SAG-36`](knowledge/findings.csv#L169)). | FR-QST-*, FR-POS-*, FR-LNG-01 |
| <a id="dq-25"></a>DQ-25 | P1 | What does a first-season elf answer for "station of most experience" and "years"? | Both fields are required ([R1-41](prototype/priority_1/business_requirements.md#L106)), but 41.2% of sample elves are in their first season ([`DAT-01`](knowledge/findings.csv#L298)) and have none. | FR-QST-01, VAL-06 |
| <a id="dq-06"></a>DQ-06 | P1 | Source conflict: does a board change flag the board's cards at every station, or only the ticked cards at one chosen station? | Every station: [R1-06](prototype/priority_1/business_requirements.md#L63), nobody can count stations a revision touches ([`HAL-17`](knowledge/findings.csv#L18), group). One station, ticked cards: [R1-55](prototype/priority_1/business_requirements.md#L64) (team, 15–16 Dec). | FR-CHG-04, FR-CHG-05, EC-01 |
| <a id="dq-07"></a>DQ-07 | P1 | Source conflict: STOP card at every affected station, or only at safety-relevant ones, and who decides which? | Every station: [R1-08](prototype/priority_1/business_requirements.md#L66) (team, 15 Dec). Safety-relevant first, slower on packing cards: [`SAN-17`](knowledge/findings.csv#L280). Decide with setup technicians and Quality: [`BRA-44`](knowledge/findings.csv#L335). Empty hook is worse: [`HAL-51`](knowledge/findings.csv#L259) (reaction). | FR-CHG-06, FR-CHG-07, OUT-02 |
| <a id="dq-02"></a>DQ-02 | P1 | Who performs the station role's actions (write revision, confirm, read near-miss notes) when nobody logs in as that role? | [R1-38](prototype/priority_1/business_requirements.md#L96) cut eight station roles to five logins; [R1-10](prototype/priority_1/business_requirements.md#L73), [R1-12](prototype/priority_1/business_requirements.md#L75), [R1-32](prototype/priority_1/business_requirements.md#L145) still name the station role. Prototype gives notes to hall responsible, administrator and Santa. | FR-UPD-01, FR-UPD-04, FR-NM-03, PERM-03/05/07 |
| <a id="dq-17"></a>DQ-17 | P1 | Source conflict: where do a station's languages come from? | From placed elves' questionnaire answers: [R1-50](prototype/priority_1/business_requirements.md#L124), [SG-13](prototype/repeat_interruptions/business_requirements.md#L60) (team). From Elf People at hiring, "a different problem": SG [§8](prototype/repeat_interruptions/business_requirements.md#L86). Saga would not want Elf People recording which elf reads which language ([`SAG-36`](knowledge/findings.csv#L169)). | FR-LNG-01, RULE-04 |
| <a id="dq-19"></a>DQ-19 | P1 | Is machine translation allowed, where would it run, and what prints when no text exists? | [SG-12](prototype/repeat_interruptions/business_requirements.md#L59) simulates it. Nothing in the data centre runs a model ([`PIP-18`](knowledge/findings.csv#L175)); outside providers need Helga's written approval by Pip's account ([`PIP-17`](knowledge/findings.csv#L174), [`PIP-31`](knowledge/findings.csv#L275)), and Helga would want to see what leaves ([`HEL-02`](knowledge/findings.csv#L176)). Fallback differs: English ([R1-53](prototype/priority_1/business_requirements.md#L126)) vs "Translation to come" ([SG-12](prototype/repeat_interruptions/business_requirements.md#L59)). | FR-LNG-09, FR-LNG-10, EC-20 |
| <a id="dq-21"></a>DQ-21 | P1 | How is "days from request to paper replaced" counted: per card or per request, and in which month? | [R1-34](prototype/priority_1/business_requirements.md#L157) names the measure but not its unit. RULE-09 is a proposal. | FR-RPT-01, RULE-09 |
| <a id="dq-01"></a>DQ-01 | P2 | Who owns the cards (which role per station, in which department)? | Bram declined ([`BRA-20`](knowledge/findings.csv#L156)); Santa points to Bram ([`SAN-13`](knowledge/findings.csv#L235)); Quality not told it is theirs ([`TOV-02`](knowledge/findings.csv#L130), group); Mrs. Claus will decide only after the Night and wants who writes, who reads, what went wrong, what the owner gives up ([`MRS-01`](knowledge/findings.csv#L131), [`MRS-02`](knowledge/findings.csv#L194)). | ACT-05, FR-VIS-05 |
| <a id="dq-36"></a>DQ-36 | P2 | Who gives the station role rostered hours outside October and the say to pull a wrong card the same day? | Bram's conditions ([`BRA-23`](knowledge/findings.csv#L163)); Halvard only if it is his job ([`HAL-42`](knowledge/findings.csv#L206), [`HAL-48`](knowledge/findings.csv#L239)); [R1-20](prototype/priority_1/business_requirements.md#L94). | ACT-05, pilot |
| <a id="dq-03"></a>DQ-03 | P2 | Who may file a change request, and who decides board revisions? | Nobody could name who decides or announces revisions ([`TOV-02`](knowledge/findings.csv#L130), [`TOV-03`](knowledge/findings.csv#L193), group; [`BRA-36`](knowledge/findings.csv#L258); [`HAL-35`](knowledge/findings.csv#L155)). | FR-CHG-01, PERM-02 |
| <a id="dq-04"></a>DQ-04 | P2 | Who is the hall responsible on every shift, in every hall, and at what cost? | Role must cover the season ([`BRA-35`](knowledge/findings.csv#L257)); nobody at NPE asked (SG [§9](prototype/repeat_interruptions/business_requirements.md#L92) item 1). | ACT-03, FR-SG-* |
| <a id="dq-08"></a>DQ-08 | P2 | Whom does an elf ask when a STOP card is up and no veteran is free? | [`BRA-46`](knowledge/findings.csv#L337) (sticking point); new elves will not pull a card they were told is right ([`HAL-60`](knowledge/findings.csv#L338)). | FR-CHG-07, EC-14 |
| <a id="dq-10"></a>DQ-10 | P2 | What does the replacement tick prove, and must the checker have stood at the station? | Spares roam drawers ([`HAL-57`](knowledge/findings.csv#L267)); a card "fixed" by someone who never stood there ([`HAL-61`](knowledge/findings.csv#L339)); Halvard runs the station before trusting a card ([`HAL-62`](knowledge/findings.csv#L340)); checking is nobody's job ([`BRA-41`](knowledge/findings.csv#L316)). | FR-UPD-04 |
| <a id="dq-11"></a>DQ-11 | P2 | What paper path tells the night shift which cards changed? | [R1-13](prototype/priority_1/business_requirements.md#L76) not built; slips sit in office trays ([`HAL-57`](knowledge/findings.csv#L267)); word travels person to person ([`BRA-40`](knowledge/findings.csv#L274), [`HAL-67`](knowledge/findings.csv#L348)). | FR-UPD-06, OUT-05 |
| <a id="dq-09"></a>DQ-09 | P2 | Keep review dates? At what interval, and in whose hours? | Removed from prototype 15 Dec ([R1-31](prototype/priority_1/business_requirements.md#L85)); Pip wants a last-verified date ([`PIP-05`](knowledge/findings.csv#L71), [`PIP-16`](knowledge/findings.csv#L150)); no hours October–December ([`BRA-24`](knowledge/findings.csv#L164)). | FR-CARD-09/10, EC-21 |
| <a id="dq-13"></a>DQ-13 | P2 | Who has the hours to fill positions in the days before the season, and what is an unplaced elf told? | Rostering follows the classroom week with only days before the first shift ([`SAG-31`](knowledge/findings.csv#L143), [`SAG-32`](knowledge/findings.csv#L147)); no veteran hours October–December ([`BRA-24`](knowledge/findings.csv#L164)); R1 [§12](prototype/priority_1/business_requirements.md#L168) item 10. | FR-POS-11, EC-12 |
| <a id="dq-14"></a>DQ-14 | P2 | What is the preferred station for, and who reads it? | Wish only ([R1-43](prototype/priority_1/business_requirements.md#L108)); voluntary asking needs wording and protection ([`EIR-09`](knowledge/findings.csv#L85)); using it to change rosters needs consultation ([`EIR-04`](knowledge/findings.csv#L80)). | FR-QST-02, FR-POS-03 |
| <a id="dq-15"></a>DQ-15 | P2 | How can "every elf answers before the season" be known without an ElfHR list? | [R1-44](prototype/priority_1/business_requirements.md#L109) vs [R1-19](prototype/priority_1/business_requirements.md#L93). | FR-QST-08 |
| <a id="dq-16"></a>DQ-16 | P2 | Which system sends the email or letter, and how early must a letter leave? | Nothing sends today ([R1-52](prototype/priority_1/business_requirements.md#L111)); Saga cannot say what contact details ElfHR holds ([`SAG-34`](knowledge/findings.csv#L148)); Pip cannot say who gets a mailbox ([`PIP-08`](knowledge/findings.csv#L74)). | FR-POS-12, OUT-07 |
| <a id="dq-18"></a>DQ-18 | P2 | Who checks a translation for each language? | [`SAG-36`](knowledge/findings.csv#L169), [`HAL-58`](knowledge/findings.csv#L328), [`OQ-33`](knowledge/open-questions.md#oq-33-who-could-check-a-translated-safety-instruction). | FR-LNG-07 |
| <a id="dq-22"></a>DQ-22 | P2 | What is the minimum group size for any hall-month figure? | Set by the Council as a body ([`EIR-05`](knowledge/findings.csv#L81)); single-technician units are "as good as a name" ([`EIR-50`](knowledge/findings.csv#L333)). | FR-RPT-08, EC-17, EC-18 |
| <a id="dq-24"></a>DQ-24 | P2 | How is a role proved at login: shared hall-office login, or individual IT logins hidden from the tool? | [R1-40](prototype/priority_1/business_requirements.md#L98); Pip pushes back on shared role logins and wants a named person behind each role ([`PIP-30`](knowledge/findings.csv#L256), [`PIP-33`](knowledge/findings.csv#L277)); Eira's five written requirements for the split ([`EIR-39`](knowledge/findings.csv#L292)); a role held by one person on a shift still identifies ([`EIR-33`](knowledge/findings.csv#L260)). | FR-AUTH-06, NFR-13 |
| <a id="dq-26"></a>DQ-26 | P2 | How are late signers placed and informed? | About 900 signed after 1 October ([`SAG-15`](knowledge/findings.csv#L38)); 14.6% started late in the sample ([`DAT-06`](knowledge/findings.csv#L303)). | EC-07 |
| <a id="dq-28"></a>DQ-28 | P2 | How long are email, postal address and preferred station kept, and who can read them? | [R1-45](prototype/priority_1/business_requirements.md#L110); [`EIR-13`](knowledge/findings.csv#L124); Saga checks how long ElfHR keeps contract data ([`SAG-26`](knowledge/findings.csv#L106)). | NFR-12 |
| <a id="dq-31"></a>DQ-31 | P2 | Does every card hang at every position of its station? | Schema assumes yes (R1 [§12](prototype/priority_1/business_requirements.md#L168) item 4). | FR-UPD-04, FR-LNG-04 |
| <a id="dq-32"></a>DQ-32 | P2 | Who hosts, supports in January, owns afterwards, and whose budget pays below €50,000? | [R1-28](prototype/priority_1/business_requirements.md#L153), [R1-36](prototype/priority_1/business_requirements.md#L160); [`PIP-17`](knowledge/findings.csv#L174), [`PIP-29`](knowledge/findings.csv#L255); nobody named below €50,000 ([`EDW-01`](knowledge/findings.csv#L132), group; [`SAN-12`](knowledge/findings.csv#L234); [`BRA-31`](knowledge/findings.csv#L227)); [`SAN-18`](knowledge/findings.csv#L281), [`SAN-19`](knowledge/findings.csv#L296). | NFR-06, NFR-07 |
| <a id="dq-12"></a>DQ-12 | P3 | May a card say which revision is which by the board's markings? | Never ([`HAL-37`](knowledge/findings.csv#L160), reaction) vs yes by markings ([`HAL-47`](knowledge/findings.csv#L238), [`HAL-64`](knowledge/findings.csv#L342)); [R1-21](prototype/priority_1/business_requirements.md#L135). | FR-CARD-07, FR-CARD-08 |
| <a id="dq-20"></a>DQ-20 | P3 | Would the veteran answer a batch once per shift? | Not put to Halvard (SG [§9](prototype/repeat_interruptions/business_requirements.md#L92) item 3; [`HAL-42`](knowledge/findings.csv#L206)). | FR-SG-16 |
| <a id="dq-23"></a>DQ-23 | P3 | Who runs the returner measure outside the tool? | [R1-57](prototype/priority_1/business_requirements.md#L158) (team); slips sit unread ([`BRA-37`](knowledge/findings.csv#L271)); unsigned self-rating is still a self-assessment ([`EIR-35`](knowledge/findings.csv#L288)); Saga leaves neutrality to Eira ([`SAG-52`](knowledge/findings.csv#L285)). | FR-RPT-10 |
| <a id="dq-27"></a>DQ-27 | P3 | Is the questionnaire for hall elves only or every department? | The demo covers halls; about 3,600 seasonal elves work outside them (brief §3). | FR-QST-01 |
| <a id="dq-29"></a>DQ-29 | P3 | How does an elf correct a mistyped or changed email? | [R1-42](prototype/priority_1/business_requirements.md#L107) refuses repeats. | EC-09 |
| <a id="dq-30"></a>DQ-30 | P3 | What is "too short", and how is a person's name detected when no names are stored? | [SG-05](prototype/repeat_interruptions/business_requirements.md#L52), [SG-10](prototype/repeat_interruptions/business_requirements.md#L57) give no threshold or method. | VAL-12, VAL-13 |
| <a id="dq-33"></a>DQ-33 | P3 | Pilot months: February to August or January to August? | Feb–Aug from a group question ([`BRA-17`](knowledge/findings.csv#L116), [`HAL-27`](knowledge/findings.csv#L99)); Jan–Aug alone, unprompted ([`BRA-24`](knowledge/findings.csv#L164)). | NFR-11 |
| <a id="dq-34"></a>DQ-34 | P3 | Does an elf who leaves early become free again, or is the record deleted? | [R1-54](prototype/priority_1/business_requirements.md#L127) frees them; [`DAT-03`](knowledge/findings.csv#L300). | EC-06 |
| <a id="dq-35"></a>DQ-35 | P3 | How do two open change requests on the same board interact? | No source. | EC-02 |

## 13. Assumptions

- Assumption: in-group dropdown order is left to the build (RULE-07).
- Assumption: guide search ignores case and punctuation (RULE-11).
- Assumption: a season is labelled by the year it starts (RULE-15).
- Assumption: Santa and the halls administrator do not keep guides (PERM-11) and may print cards and see the report (PERM-04, PERM-12), by extension of their "sees everything / halls and cards" rights in [R1-38](prototype/priority_1/business_requirements.md#L96).

## 14. Proposed solutions

**Agreed: none.** `docs/decisions.md` records no team decision. The `R1` file describes "whoever answers for a card is a role" as a team decision of 14 December 2026, but it is not recorded there, so it does not count yet (AGENTS rule 7).

**Suggested.** Only options that a source already puts forward, with that source's reason. A row marked *this file* is a suggestion made here, with no source behind it. None is approved by NPE.

| For | Option | Suggested by | Rationale given | Stated against it |
|---|---|---|---|---|
| DQ-05 | A. Questionnaire stores experience, language and preferred station; positions filled from it | [R1-41](prototype/priority_1/business_requirements.md#L106) to [R1-49](prototype/priority_1/business_requirements.md#L123) (team) | Puts the elf at a workplace before arriving; the roster does not ([`BRA-19`](knowledge/findings.csv#L146), [`MIR-16`](knowledge/findings.csv#L144)) | [`EIR-23`](knowledge/findings.csv#L178), [`EIR-04`](knowledge/findings.csv#L80), [`EIR-11`](knowledge/findings.csv#L122) (group), [`SAG-36`](knowledge/findings.csv#L169) |
| DQ-05 | B. Give every elf the same first-hour walk and season-change list, recording nothing about who returned | [`EIR-40`](knowledge/findings.csv#L293) (reaction: "no concern", subject to a written no-tracking statement) | No individual record exists | Does not tell a station who knows it; returners still unplaced ([`BRA-29`](knowledge/findings.csv#L205)) |
| DQ-05 | C. Ask arriving elves aloud, voluntarily, about past seasons; write nothing | [`EIR-32`](knowledge/findings.csv#L247) (a conversation is not regulated) | No record | If the answer changes placement, the Council wants to see it ([`EIR-32`](knowledge/findings.csv#L247)) |
| DQ-25 | Make "station of most experience" and "years" optional for first-season elves | *this file* | Keeps the questionnaire answerable for 41% of elves ([`DAT-01`](knowledge/findings.csv#L298)) | Not discussed with anyone |
| DQ-06 | A. Flag the board's cards at every station using it | [R1-06](prototype/priority_1/business_requirements.md#L63) | Nobody can count stations a revision touches ([`HAL-17`](knowledge/findings.csv#L18), group) | A STOP card on an unchanged card stops work for nothing ([R1-55](prototype/priority_1/business_requirements.md#L64)) |
| DQ-06 | B. Technician ticks changed cards at one station | [R1-55](prototype/priority_1/business_requirements.md#L64) (team) | Not every card changes with a revision | Other stations with the board are not warned |
| DQ-07 | A. STOP card at every affected station | [R1-08](prototype/priority_1/business_requirements.md#L66) (team) | An empty hook sends the elf to the veteran ([`HAL-51`](knowledge/findings.csv#L259), reaction); safety first ([`SAN-11`](knowledge/findings.csv#L199)) | Stations idle when no one is free ([`BRA-46`](knowledge/findings.csv#L337)) |
| DQ-07 | B. Pull at once at safety-relevant stations, slower for plain packing cards; setup technicians and Quality decide which | [`SAN-17`](knowledge/findings.csv#L280), [`BRA-44`](knowledge/findings.csv#L335) | Proportion the stop to the risk | Nobody can list the safe stations ([`BRA-45`](knowledge/findings.csv#L336)) |
| DQ-17 | A. Languages from placed elves' answers | [R1-50](prototype/priority_1/business_requirements.md#L124), [SG-13](prototype/repeat_interruptions/business_requirements.md#L60) (team) | A card is read by the elves at the station | [`SAG-36`](knowledge/findings.csv#L169) |
| DQ-17 | B. Languages from Elf People at hiring, as an aggregate | SG [§8](prototype/repeat_interruptions/business_requirements.md#L86); [`SAG-28`](knowledge/findings.csv#L108) (group) | Aggregate language count fits the approval in Saga's view | Not yet shown to the Council ([`SAG-28`](knowledge/findings.csv#L108)) |
| DQ-19 | Print only checked translations; hazard text stays untranslated until a checker exists | [R1-24](prototype/priority_1/business_requirements.md#L138), [`SAG-36`](knowledge/findings.csv#L169) | Nobody checks translated safety wording today ([`HAL-58`](knowledge/findings.csv#L328)) | Who checks is open ([`OQ-33`](knowledge/open-questions.md#oq-33-who-could-check-a-translated-safety-instruction)) |
| DQ-21 | Count per request, from filed to closed, in the month it closed (RULE-09) | *this file* | Both times are already stored (RULE-02) | Not discussed with anyone |
| DQ-24 | A. Shared hall-office account per role | [R1-40](prototype/priority_1/business_requirements.md#L98) | No name reaches the tool ([`EIR-31`](knowledge/findings.csv#L246)) | Pip pushes back ([`PIP-33`](knowledge/findings.csv#L277)) |
| DQ-24 | B. Individual IT logins, hidden from the tool | [`PIP-33`](knowledge/findings.csv#L277) | A named person behind each role ([`PIP-30`](knowledge/findings.csv#L256)) | Needs IT, Council and Helga to agree ([`PIP-33`](knowledge/findings.csv#L277)); Eira's five written requirements ([`EIR-39`](knowledge/findings.csv#L292)) |
| DQ-01 | Bring Mrs. Claus who writes cards, who reads them, what went wrong, what the owner gives up, from halls and Quality | [`MRS-02`](knowledge/findings.csv#L194) | She will not decide "across a table with the details missing" ([`MRS-01`](knowledge/findings.csv#L131)) | Only after the Night ([`MRS-02`](knowledge/findings.csv#L194)) |

## 15. Delivery status

From the `R1`/`SG` *Prototype* columns, 16 December 2026; not re-tested here (section 0). Completed means built in the demo, not accepted by NPE.

| Status | Requirements | What is missing or blocking |
|---|---|---|
| Completed | FR-ORG-01 to 05; FR-CARD-01 to 04; FR-CHG-01 to 04, 06, 07, 08; FR-UPD-01 to 05; FR-VIS-01 to 04; FR-NM-01, 02, 04; FR-QST-01 to 07; FR-POS-01 to 11, 13; FR-LNG-01 to 06; FR-SG-01 to 14; FR-RPT-02 to 07, 10; FR-AUTH-01 to 05; NFR-01 to 04, 08 | Built. FR-CHG-06/07, FR-UPD-01/04, FR-QST-01/02, FR-POS-02/03/11 and FR-LNG-01 are built while their open questions (DQ-02, DQ-05, DQ-07, DQ-10, DQ-13, DQ-17, DQ-25) stand; a decision may undo them. |
| In Progress | FR-CARD-05, FR-CARD-06, NFR-09 | Print layout exists; no real print tested ([R1-25](prototype/priority_1/business_requirements.md#L139)). |
| In Progress | FR-VIS-05 | "Not assigned" shown, flow not blocked ([R1-16](prototype/priority_1/business_requirements.md#L84)). |
| In Progress | FR-LNG-09 | Marking works; translation simulated from a fixed table ([SG-12](prototype/repeat_interruptions/business_requirements.md#L59)); DQ-19. |
| In Progress | FR-RPT-01 | Report tab shows the figure; its unit is undefined (DQ-21). |
| In Progress | NFR-05 | Prototype keeps no log; the pilot log specification is unwritten. |
| Pending | FR-CARD-08 | Not enforced ([R1-22](prototype/priority_1/business_requirements.md#L136)). |
| Pending | FR-QST-09, NFR-10 | Council review of a written design; nothing sent yet. |
| Pending | FR-SG-15, FR-SG-16, FR-SG-17, FR-RPT-09 | Not described as built in any source; verify in the prototype. |
| Pending | NFR-11, NFR-14, NFR-15 | Pilot plan, browser/printer, written IT/hall split. |
| Blocked | FR-CARD-07 | DQ-12 |
| Blocked | FR-CARD-09, FR-CARD-10 | DQ-09 (removed 15 Dec) |
| Blocked | FR-CHG-05 | DQ-06 |
| Blocked | FR-UPD-06 | DQ-11 |
| Blocked | FR-NM-03 | DQ-02 (notes shown to the wrong roles) |
| Blocked | FR-QST-08 | DQ-15 |
| Blocked | FR-POS-12 | DQ-16 |
| Blocked | FR-LNG-07, FR-LNG-08 | DQ-18 |
| Blocked | FR-LNG-10 | DQ-19 |
| Blocked | FR-RPT-08 | DQ-22 |
| Blocked | FR-AUTH-06, NFR-13 | DQ-24 |
| Blocked | NFR-06, NFR-07 | DQ-32 |
| Blocked | NFR-12 | DQ-28 |

## 16. Next steps

| # | Step | Settles | Depends on | Status |
|---|---|---|---|---|
| 1 | Grill the eight P1 questions with the team, in section 12 order | DQ-05, DQ-25, DQ-06, DQ-07, DQ-02, DQ-17, DQ-19, DQ-21 | — | Pending |
| 2 | Record each answer with its date in `docs/decisions.md`, then update the affected rows here | Rule 7 | Step 1 | Pending |
| 3 | Re-test the prototype in the browser for the rows in section 15, starting with the Pending "verify" rows | Section 15 accuracy | — | Pending |
| 4 | Register the section 17 sample counts as `DAT` rows in `findings.csv` | Rule 1 | — | Pending |
| 5 | Write the Council design: stored fields, readers, retention, purpose, minimum group size | FR-QST-09, NFR-10, DQ-22, DQ-28 | Step 2 for DQ-05 | Pending |
| 6 | Prepare Mrs. Claus's four inputs on card ownership | DQ-01 | Accounts from halls and Quality ([`MRS-02`](knowledge/findings.csv#L194)) | Blocked (after the Night) |
| 7 | Slice into epics and stories | — | Steps 1–3 | Pending |

## 17. Evidence log

New in this update. Team counts from the organisers' synthetic sample, not NPE's records, and not yet registered as `DAT` rows (next step 4).

| Observation | Count | Used in |
|---|---|---|
| "Station setup" pages in the Hollow index | 510 pages under 7 titles (for example "Solder bench 1-12", "Glowbot test jig A/B"); 71 blank owner, 10 "(deactivated user)"; 359 last edited before 1 January 2024 | IN-12 |
| Full texts of those pages | 14 of the 203 texts; all 14 are placeholders ("Step 1: log in…" 4, "Information correct as of 2021–2023" 4, "Ask your team lead." 2, others 1 each) | IN-12 |
| Electronics roles in the ElfHR extract | Rows whose hall name contains "Electronics" or "ELEC" hold roles Solderer, Tester, Setup assistant, Station operator, and no station | IN-13 |

Checks run on this file, 16 December 2026: every cited finding ID exists in `findings.csv` and none is absorbed; every link opens the row of the ID it shows; every `R1-nn`, `SG-nn` and `DQ-nn` cited is defined.


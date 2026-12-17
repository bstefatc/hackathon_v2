# E7 — Positions before the season

> **Status:** draft by Claude Code (requirements-to-stories skill), 16 December 2026. **Reviewed by the team.** Built only from [the baseline](../../requirements.md), a team-reviewed baseline adopted on 17 December 2026 ([`decisions.md` D-04](../decisions.md#d-04)). A proposal file: nothing in it is evidence, and no stakeholder has approved anything in it (AGENTS.md rules 2 and 5). How to read it, gaps G-01 to G-08 and cross-epic dependencies: [README](README.md).

**Epic status:** Draft · **Owner (PO):** TBC · **Capability:** CAP-08 · **Objectives:** OBJ-03, OBJ-04

**Epic statement.** In order to put returners at stations where someone knows them (OBJ-03) and to tell every elf their station and position before the first shift (OBJ-04), as North Pole Enterprises we want hall responsibles to fill each station's positions by hand from the questionnaire answers a few days before the season and the system to send each placed elf their working details, so that an elf arrives knowing where to go.

**Background.** CAP-08 serves OBJ-03 and OBJ-04. The roster puts an elf at a workplace only on the first shift; a position filled beforehand puts them there earlier ([`BRA-19`](../../knowledge/findings.csv#L146), [`MIR-16`](../../knowledge/findings.csv#L144)). Using a stored answer to place an elf is a source conflict ([DQ-05](../../requirements.md#dq-05); for example [`EIR-23`](../../knowledge/findings.csv#L178), one speaker, on individual records feeding rostering). Rostering follows the classroom week, leaving only days before the first shift ([`SAG-31`](../../knowledge/findings.csv#L143), [`SAG-32`](../../knowledge/findings.csv#L147)); who has those hours is open ([DQ-13](../../requirements.md#dq-13)). No system sends the email or letter today ([DQ-16](../../requirements.md#dq-16)).

**Business value (measurable).**

| Measure | Baseline | Target | How measured |
|---|---|---|---|
| Positions filled, per station and hall ("Positions: n of m filled", FR-ORG-04) | TBC — no baseline or target exists (no OKR; see README) | TBC — no baseline or target exists (no OKR; see README) | Count of positions with a holder (ENT-03), by station and hall only (NFR-04) |
| Placed elves whose working details are recorded as sent (FR-POS-12) | TBC — no baseline or target exists (no OKR; see README) | TBC — no baseline or target exists (no OKR; see README) | Count of ST-04 "placed (notified)" against "placed" |
| Elves still free when the season starts (EC-12) | TBC — no baseline or target exists (no OKR; see README) | TBC — no baseline or target exists (no OKR; see README) | Count of ST-04 "free" at season start (the date itself: TBC) |

**Scope.** In: a station's positions; what a filled and a free position show; the free-elf dropdown and its order; selection and removal with confirmation; the pre-season window; sending working details; elves left without a position. Out: creating halls, stations and positions (E1, G-05); the questionnaire (E6); card movement on a language arrival (E5); the tile slot "Positions: n of m filled" (E1 draws it, this epic supplies the counts); baseline section 0 exclusions (classroom course, late-starter course content, veterans' succession, early-leaver follow-up).

**Epic-level rules.** RULE-07, RULE-14, ST-04, PERM-09, PERM-10, PERM-14, VAL-09, VAL-10, NFR-04 (nothing about an elf beyond the record), NFR-08 (one step plus at most one confirmation), FR-POS-13 (placement by hand only, no automatic assignment; held here and tested in US-7.5).

**Source of truth.** This tool owns the position, its holder and the elf's placement state (ENT-03, ENT-10, ST-04). Elf records come only from the questionnaire (E6); ElfHR is not read (NFR-02). The outgoing message or letter belongs to a sending system nobody has named ([DQ-16](../../requirements.md#dq-16)).

**Dependencies.** Upstream: E1 (stations and positions, G-05), E6 (free elves and contact), E11 (roles, FR-AUTH-02). Downstream: E5 (placement and removal events drive station languages), E1 (tile counts). External: Works Council ([DQ-05](../../requirements.md#dq-05), [DQ-14](../../requirements.md#dq-14)), IT or the mail service for sending ([DQ-16](../../requirements.md#dq-16)), whoever has hours before the season ([DQ-13](../../requirements.md#dq-13)), Elf People (ACT-09).

**NFRs considered.** NFR-04 and NFR-12 (privacy), NFR-08 (click count on select and remove), NFR-01 (hall-office tool, paper for the bench). Performance, accessibility and availability: no baseline value, not applicable here.

**Open questions.** [DQ-05](../../requirements.md#dq-05), [DQ-13](../../requirements.md#dq-13), [DQ-14](../../requirements.md#dq-14), [DQ-16](../../requirements.md#dq-16), [DQ-26](../../requirements.md#dq-26), [DQ-34](../../requirements.md#dq-34); gaps G-03, G-06, G-85, G-86.

**Child stories.**

| ID | Title | Readiness |
|---|---|---|
| US-7.1 | A station shows its positions, free or held | READY |
| US-7.2 | A filled position shows the elf's code, years and language | NOT READY ([DQ-05](../../requirements.md#dq-05)) |
| US-7.3 | A free position offers the free elves | NOT READY ([DQ-05](../../requirements.md#dq-05) / [DQ-14](../../requirements.md#dq-14) / G-85) |
| US-7.4 | The dropdown lists the station's most experienced first | READY, caveat ([DQ-05](../../requirements.md#dq-05)) |
| US-7.5 | Select an elf into a position after a one-way confirmation | READY, caveat ([DQ-05](../../requirements.md#dq-05)) |
| US-7.6 | Remove an elf from a position | READY, caveat ([DQ-34](../../requirements.md#dq-34)) |
| US-7.7 | Fill positions a few days before the season | NOT READY ([DQ-13](../../requirements.md#dq-13) / G-06) |
| US-7.8 | Send each placed elf their station and position | NOT READY ([DQ-16](../../requirements.md#dq-16) / G-03) |
| US-7.9 | Elves left without a position | NOT READY ([DQ-13](../../requirements.md#dq-13) / [DQ-26](../../requirements.md#dq-26)) |

## US-7.1 — A station shows its positions, free or held · READY

**Background.** The station page lists positions, not a worker list; each is free or holds one elf. Source: FR-POS-01, ENT-03.

**Story.** As a hall responsible, I want my station to show its positions as free or held, so that I can see at a glance which positions still need an elf.

**Design / screens.** TBC — no design reviewed.

**Business rules.** FR-POS-01; ENT-03 (station, number, holder: none or one elf); PERM-01 (hall responsible sees own hall only); RULE-14.

**Acceptance criteria.**
```gherkin
Scenario: positions listed
  Given a station with 3 positions, two held and one free
  When the hall responsible of that hall opens the station page
  Then three positions are listed, each marked free or held
  And no worker list is shown

Scenario: tile count
  Given the same station
  Then the tile count it supplies reads "Positions: 2 of 3 filled" (the tile is drawn in E1)

Scenario: other hall
  Given a hall responsible of another hall
  When they open this station page
  Then it is not shown to them (PERM-01)

Scenario: station with no positions
  TBC — G-05: no requirement creates positions, so a station with none is not defined
```

**Out of scope.** What a held position shows (US-7.2); selecting (US-7.5); creating positions (E1).

**References.** FR-POS-01, ENT-03, FR-ORG-04, PERM-01, G-05; Depends on: E1 stations and positions.

## US-7.2 — A filled position shows the elf's code, years and language · NOT READY (DQ-05)

**Background.** A held position shows three values of the elf. Whether those values may be shown, and to whom, is a source conflict ([DQ-05](../../requirements.md#dq-05); past seasons in front of a lead are not approved by default, [`EIR-11`](../../knowledge/findings.csv#L122), group round). Source: FR-POS-02.

**Story.** As a hall responsible, I want a held position to show the elf's code, years of experience and language, so that I know who holds it and what they read.

**Design / screens.** TBC — no design reviewed.

**Business rules.** FR-POS-02; PERM-14 (contact shown nowhere); NFR-04.

**Acceptance criteria.**
```gherkin
Scenario: held position
  Given a position held by an elf
  When the station page is shown
  Then the elf's code, years of experience and language are shown

Scenario: values that stay hidden
  Given the same position
  Then no email, no postal address and no preferred station is shown

Scenario: free position
  Given a free position
  Then it shows the selection control (US-7.5) and no elf values

Scenario: whether and to whom the three values may be shown
  TBC — DQ-05
```

**Out of scope.** Where the values are held (E6); the dropdown (US-7.3).

**References.** FR-POS-02, PERM-14, [DQ-05](../../requirements.md#dq-05); Depends on: US-7.1, E6 US-6.5.

## US-7.3 — A free position offers the free elves · NOT READY (DQ-05 / DQ-14 / G-85)

**Background.** A free position offers a dropdown of every free elf with code, years, language, station of most experience and preferred station. Whether the tool may hold these and use them is [DQ-05](../../requirements.md#dq-05); what the preferred station is for and who reads it is [DQ-14](../../requirements.md#dq-14); an elf with no station of experience has no place in the ordering (G-85). Source: FR-POS-03, EC-11, PERM-09.

**Story.** As a hall responsible, I want a free position to offer every free elf with the values I need, so that I can choose who to place.

**Design / screens.** TBC — no design reviewed.

**Business rules.** FR-POS-03; FR-POS-05 (preferred station is a label only; see US-7.4); PERM-09 (Santa, halls administrator, own hall responsible); PERM-14.

**Acceptance criteria.**
```gherkin
Scenario: dropdown content
  Given 4 free elves and 2 placed elves
  When the hall responsible opens the dropdown of a free position
  Then it holds the 4 free elves and neither placed elf
  And each shows code, years, language, station of most experience and preferred station
  And no email or postal address is shown

Scenario: no free elf left
  Given no free elf exists
  Then the dropdown is empty and the position stays free (EC-11)

Scenario: roles
  Given a technician or a seasonal elf
  Then no selection control is shown to them (PERM-09)

Scenario: own hall only
  Given a hall responsible
  Then the control is shown only on stations of their own hall

Scenario: elf with no station of most experience
  TBC — G-85 (DQ-25 on the questionnaire side)

Scenario: preferred station shown or hidden
  TBC — DQ-14
```

**Out of scope.** The order (US-7.4); the act of selecting (US-7.5).

**References.** FR-POS-03, EC-11, PERM-09, PERM-14, [DQ-05](../../requirements.md#dq-05), [DQ-14](../../requirements.md#dq-14), [DQ-25](../../requirements.md#dq-25), G-85; Depends on: US-7.1, E6 US-6.5.

## US-7.4 — The dropdown lists the station's most experienced first · READY, caveat (DQ-05)

**Background.** The dropdown puts first the elves whose most experience is at this station, then the rest grouped by station of most experience in hall and station order. Preferred station never changes the order. Source: FR-POS-04, FR-POS-05, RULE-07.

**Story.** As a hall responsible, I want the elves with most experience at my station listed first, so that I place returners where someone knows them, without anyone being sorted by their wishes.

**Design / screens.** TBC — no design reviewed.

**Business rules.** RULE-07 (group 1 = free elves whose station of most experience is this station; then one group per other station, in hall order then station order; inside a group the order is not specified); FR-POS-05 (never sort, filter or place by preferred station).

**Acceptance criteria.**
```gherkin
Scenario: first group
  Given free elves whose station of most experience is this station
  Then they come first in the dropdown

Scenario: other groups
  Given free elves whose station of most experience is another station
  Then they follow in one group per station, in hall order then station order
  And each group header reads "Most experience: hall › station"

Scenario: preferred station ignored
  Given two free elves with the same station of most experience and different preferred stations
  Then the preferred station does not change the order and appears only as a label

Scenario: order inside a group
  Given several elves in one group
  Then their order is not specified (Assumption: left to the build)

Scenario: order checked
  Given seeded halls and stations
  Then the order is checked against the seeded hall and station order
```

**Out of scope.** Elves with no station of experience (G-85); who sees the dropdown (US-7.3).

**References.** FR-POS-04, FR-POS-05, RULE-07, [DQ-05](../../requirements.md#dq-05), G-85; Depends on: US-7.3.

## US-7.5 — Select an elf into a position after a one-way confirmation · READY, caveat (DQ-05)

**Background.** Selecting an elf saves only after a dialog that names elf and position and says the action is one-way. A selected elf leaves every dropdown and holds one position. Only Santa or the halls administrator can undo a wrong selection. Source: FR-POS-06 to FR-POS-08, FR-POS-13, RULE-14, VAL-09, VAL-10, PERM-09, IN-07, ST-04, EC-13.

**Story.** As a hall responsible, I want to select an elf into a free position and confirm, so that the elf holds the position and is ready to be told.

**Design / screens.** TBC — no design reviewed. Dialog wording beyond "Yes, select" is TBC.

**Business rules.** VAL-09; VAL-10; RULE-14 (an elf holds at most one position; a position at most one elf); PERM-09; ST-04 row 2 (free → placed); FR-POS-13 (hand only); NFR-08 (one step plus at most one confirmation). When the elf's language is new to the station the dialog also warns (E5 US-5.3).

**Acceptance criteria.**
```gherkin
Scenario: select and confirm
  Given a free position and a free elf in its dropdown
  When the hall responsible chooses the elf and presses Select
  Then a dialog names the elf and the position and says the action is one-way
  And pressing "Yes, select" saves the placement
  And the elf's state becomes placed (ST-04)

Scenario: nobody chosen
  Given no elf is chosen in the dropdown
  When Select is pressed
  Then a message appears and nothing changes (VAL-09)

Scenario: cancel
  Given the dialog is open
  When the user presses Cancel or Esc
  Then the position stays free and the elf stays free (VAL-10)

Scenario: elf leaves every dropdown
  Given an elf has been selected into a position
  Then that elf appears in no dropdown at any station

Scenario: same elf twice
  Given an elf already holds a position
  Then selecting them again is impossible (RULE-14)

Scenario: two users, one elf
  Given two users select the same elf at the same moment
  Then only the first confirmation is saved and the second is refused

Scenario: wrong elf selected
  Given a hall responsible selected the wrong elf
  Then they cannot remove the elf; only the halls administrator or Santa can (EC-13)

Scenario: another hall's station
  Given a hall responsible of another hall
  Then they cannot select into this station (PERM-09)

Scenario: no automatic assignment
  Given any state
  Then the system never places an elf unprompted (FR-POS-13)
```

**Out of scope.** The language warning (E5 US-5.3); removal (US-7.6); sending (US-7.8).

**References.** FR-POS-06, FR-POS-07, FR-POS-08, FR-POS-13, RULE-14, VAL-09, VAL-10, PERM-09, IN-07, ST-04, EC-13, NFR-08, [DQ-05](../../requirements.md#dq-05); Depends on: US-7.3, US-7.4.

## US-7.6 — Remove an elf from a position · READY, caveat (DQ-34)

**Background.** Only the halls administrator or Santa removes an elf, after a dialog naming elf, position and station. Whether a departed elf reappears as free or is deleted is open ([DQ-34](../../requirements.md#dq-34)). Source: FR-POS-09, FR-POS-10, PERM-10, EC-06.

**Story.** As a halls administrator, I want to remove an elf from a position after a confirming dialog, so that a position freed by a leaver or a wrong selection can be filled again.

**Design / screens.** TBC — no design reviewed. Dialog wording beyond "Yes, remove" is TBC.

**Business rules.** PERM-10 (Santa and halls administrator only); VAL-10; ST-04 row 3 (placed → free); IN-07; NFR-08; FR-LNG-05 (card statuses unchanged: E5 US-5.6).

**Acceptance criteria.**
```gherkin
Scenario: remove and confirm
  Given a position held by an elf
  When the halls administrator presses remove
  Then a dialog names the elf, the position and the station
  And pressing "Yes, remove" frees the position and returns the elf to every dropdown

Scenario: cancel
  Given the dialog is open
  When the user cancels
  Then the elf keeps the position

Scenario: hall responsible
  Given a hall responsible
  Then no remove control is shown to them (FR-POS-10)

Scenario: Santa
  Given Santa
  Then the remove control works the same

Scenario: placed elf leaves early
  Given an elf who leaves within the first weeks
  When the administrator removes them
  Then the position is free again
  And whether the elf record becomes free or is deleted is TBC — DQ-34

Scenario: removal at season end
  TBC — G-06: nothing frees positions or elf records when the season ends
```

**Out of scope.** Card status effects (E5 US-5.6); telling the removed elf (G-86).

**References.** FR-POS-09, FR-POS-10, PERM-10, VAL-10, ST-04, EC-06, EC-13, IN-07, [DQ-34](../../requirements.md#dq-34), G-06, G-86; Depends on: US-7.5.

## US-7.7 — Fill positions a few days before the season · NOT READY (DQ-13 / G-06)

**Background.** Positions are to be filled a few days before the season so each elf can be sent their station and position before arriving. Who has the hours is open ([DQ-13](../../requirements.md#dq-13)). Source: FR-POS-11.

**Story.** As a hall responsible, I want to be able to select elves into positions before the season starts, so that each elf can be told where to go before arriving.

**Design / screens.** TBC — no design reviewed.

**Business rules.** FR-POS-11; PERM-09.

**Acceptance criteria.**
```gherkin
Scenario: selection before the season
  Given the season has not started
  Then selection and removal are available (US-7.5, US-7.6)

Scenario: how early
  TBC — DQ-13: "a few days" is not defined, and the season-start date's source is not stated

Scenario: who does the work
  TBC — DQ-13: no one has been named with the hours (ACT-03, DQ-04)

Scenario: after the season
  TBC — G-06: nothing frees positions or elf records at season end (also NFR-12, DQ-28)
```

**Out of scope.** Sending (US-7.8); the questionnaire window (E6).

**References.** FR-POS-11, [DQ-13](../../requirements.md#dq-13), [DQ-04](../../requirements.md#dq-04), G-06; Depends on: US-7.5.

## US-7.8 — Send each placed elf their station and position · NOT READY (DQ-16 / G-03)

**Background.** Each placed elf gets one outgoing message or letter, by the method they chose, with their station and position. Nothing sends today and no system is named ([DQ-16](../../requirements.md#dq-16)). A letter means someone prints and addresses it, yet PERM-14 shows the postal address nowhere (G-03). Source: FR-POS-12, OUT-07, ST-04.

**Story.** As a placed seasonal elf, I want to receive my station and position by the contact method I chose, so that I know where to go before my first shift.

**Design / screens.** TBC — no design reviewed.

**Business rules.** FR-POS-12; ST-04 row 4 (placed → placed (notified)); PERM-14; NFR-03 (nothing sent to an outside service); FR-QST-03 (method chosen).

**Acceptance criteria.**
```gherkin
Scenario: elf who chose email
  Given a placed elf who chose "By email"
  When the working details are sent
  Then one outgoing message with the station and position is recorded as sent
  And the elf's state is placed (notified)

Scenario: elf who chose post
  Given a placed elf who chose "By post"
  When the working details are sent
  Then one letter with the station and position is recorded as sent

Scenario: unplaced elf
  Given an elf who is free
  Then no working details are sent (EC-12)

Scenario: sending system and path
  TBC — DQ-16: which system sends, and how early a letter must leave

Scenario: who prints and posts a letter
  TBC — G-03: PERM-14 shows the address to nobody

Scenario: sending fails
  TBC — no source says how a failed or bounced send is shown or retried

Scenario: elf removed after sending
  TBC — G-86
```

**Out of scope.** The wording of the message (not in the baseline); selecting (US-7.5).

**References.** FR-POS-12, OUT-07, ST-04, PERM-14, NFR-03, [DQ-16](../../requirements.md#dq-16), G-03, G-86; Depends on: US-7.5, E6 US-6.3, US-6.6.

## US-7.9 — Elves left without a position · NOT READY (DQ-13 / DQ-26)

**Background.** There may be more elves than positions, or an elf may sign after positions are filled. No path is defined for either. Source: EC-12, EC-07; sample figure `DAT-06` (synthetic data, not NPE records) puts late starters at 14.6% of the sample ([link](../../knowledge/findings.csv#L303)).

**Story.** As a hall responsible, I want to know what happens to an elf who has no position, so that nobody is left without a station or without word.

**Design / screens.** TBC — no design reviewed.

**Business rules.** EC-12; EC-07; FR-POS-12 (working details go only to placed elves).

**Acceptance criteria.**
```gherkin
Scenario: more elves than positions
  Given more free elves than free positions
  Then the elves left free receive no working details
  And what they are told is TBC — DQ-13

Scenario: elf answers after positions are filled
  Given the positions of every station are filled
  When another elf submits the questionnaire
  Then the elf record is created as free (E6)
  And how they are placed and informed is TBC — DQ-26
```

**Out of scope.** Course content for late starters (baseline section 0 exclusion).

**References.** EC-12, EC-07, [DQ-13](../../requirements.md#dq-13), [DQ-26](../../requirements.md#dq-26); Depends on: US-7.8.

## Dependencies from this epic's stories

| From | Relationship | To | Why |
|---|---|---|---|
| US-7.1 | is blocked by | E1 (stations, positions) | Positions belong to stations; creation is G-05 |
| US-7.3 | is blocked by | E6 US-6.5 | Free elves come from answers |
| US-7.4 | is blocked by | US-7.3 | Orders the dropdown |
| US-7.5 | is blocked by | US-7.3, US-7.4; E11 (role gating) | Selection from the dropdown, by role |
| US-7.6 | is blocked by | US-7.5 | Frees a placement |
| US-7.7 | is blocked by | US-7.5 | Window for selection |
| US-7.8 | is blocked by | US-7.5; E6 US-6.3 | Needs placed elf and chosen method |
| US-7.9 | relates to | E6 (late answers) | Late signers |
| E5 US-5.2, US-5.3, US-5.6 | is blocked by | US-7.5, US-7.6 | Language arrival and warning react to placement events |
| E1 tile | is blocked by | US-7.1 | "Positions: n of m filled" |

## Quality gate

| Story | Structure | INVEST | Value/telemetry | NFRs | Edge cases | Traceability | Scope | Consistency | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| US-7.1 | pass | pass | gap — epic value TBC | pass | gap — G-05 TBC | pass | pass | pass | READY |
| US-7.2 | pass | gap — source conflict | gap — epic value TBC | pass — NFR-04 | pass | pass | pass | pass | NOT READY |
| US-7.3 | pass | gap — fields unsettled | gap — epic value TBC | pass — NFR-04 | gap — G-85 TBC | pass | pass | pass | NOT READY |
| US-7.4 | pass | pass | gap — epic value TBC | pass | pass | pass | pass | pass | READY, caveat |
| US-7.5 | pass | pass | gap — epic value TBC | pass — NFR-08 | pass | pass | pass | gap — dialog wording TBC | READY, caveat |
| US-7.6 | pass | pass | gap — epic value TBC | pass — NFR-08 | gap — G-06 TBC | pass | pass | pass | READY, caveat |
| US-7.7 | pass | gap — hours unknown | gap — epic value TBC | pass | gap — all TBC | pass | pass | pass | NOT READY |
| US-7.8 | pass | gap — sender unknown | gap — epic value TBC | pass — NFR-03 | gap — failure TBC | pass | pass | gap — G-03 | NOT READY |
| US-7.9 | pass | gap — not estimable | gap — epic value TBC | pass | gap — all TBC | pass | pass | pass | NOT READY |

## Gaps found in this epic

- **G-85** — RULE-07 orders the dropdown by station of most experience, but a first-season elf has none ([DQ-25](../../requirements.md#dq-25) on the questionnaire side). No source says where such an elf appears in the dropdown or whether they appear at all.
- **G-86** — No requirement covers an elf who is removed (FR-POS-09) after working details were sent (FR-POS-12): the elf has been told a station and position they no longer hold, and no message corrects it.
- **G-03, G-06** (given in the brief) — cited in US-7.8 and in US-7.6 and US-7.7.

## Coverage

| Requirement | Story |
|---|---|
| FR-POS-01 | US-7.1 |
| FR-POS-02 | US-7.2 |
| FR-POS-03 | US-7.3 |
| FR-POS-04 | US-7.4 |
| FR-POS-05 | US-7.4 |
| FR-POS-06 | US-7.5 |
| FR-POS-07 | US-7.5 |
| FR-POS-08 | US-7.5 |
| FR-POS-09 | US-7.6 |
| FR-POS-10 | US-7.6 |
| FR-POS-11 | US-7.7 |
| FR-POS-12 | US-7.8 |
| FR-POS-13 | US-7.5 (also held at epic level) |
| RULE-07 | US-7.4 |
| RULE-14 | US-7.5 |
| ST-04 | US-7.5, US-7.6, US-7.8 |
| ENT-03 (holder) | US-7.1 |
| IN-07 | US-7.5, US-7.6 |
| OUT-07 | US-7.8 |
| VAL-09 | US-7.5 |
| VAL-10 | US-7.5, US-7.6 |
| PERM-09 | US-7.3, US-7.5 |
| PERM-10 | US-7.6 |
| EC-06 | US-7.6 |
| EC-07 | US-7.9 |
| EC-11 | US-7.3 |
| EC-12 | US-7.9 |
| EC-13 | US-7.5, US-7.6 |
| G-03 | US-7.8 |
| G-06 | US-7.6, US-7.7 |

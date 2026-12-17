# E6 — Pre-season questionnaire

> **Status:** draft by Claude Code (requirements-to-stories skill), 16 December 2026. **Reviewed by the team.** Built only from [the baseline](../../requirements.md), a team-reviewed baseline adopted on 17 December 2026 ([`decisions.md` D-04](../decisions.md#d-04)). A proposal file: nothing in it is evidence, and no stakeholder has approved anything in it (AGENTS.md rules 2 and 5). How to read it, gaps G-01 to G-08 and cross-epic dependencies: [README](README.md).

**Epic status:** Draft · **Owner (PO):** TBC · **Capability:** CAP-07 · **Objectives:** OBJ-03, OBJ-04

**Epic statement.** In order to put a returner at a station where someone already knows they have been before (OBJ-03) and to tell every elf their station and position before the first shift (OBJ-04), as North Pole Enterprises we want every seasonal elf to answer one short questionnaire before the season, so that positions can be filled from real answers and each elf can be sent their working details.

**Background.** CAP-07 serves OBJ-03 and OBJ-04. The questionnaire (`R1-41`, a team requirement) asks hall, station of most experience, years, language read best and a contact method. Whether the tool may store and use these answers is a source conflict ([DQ-05](../../requirements.md#dq-05)): Eira Lund, speaking for the Works Council, stated conditions on described designs, for example that an individual record must not feed rostering ([`EIR-23`](../../knowledge/findings.csv#L178), alone) and that past seasons shown to a lead are not approved by default ([`EIR-11`](../../knowledge/findings.csv#L122), group round). 41.2% of the sample elves are in their first season ([`DAT-01`](../../knowledge/findings.csv#L298), synthetic data, not NPE records) and have no station of experience ([DQ-25](../../requirements.md#dq-25)).

**Business value (measurable).**

| Measure | Baseline | Target | How measured |
|---|---|---|---|
| Questionnaire answers submitted (OUT-09) | TBC — no baseline or target exists (no OKR; see README) | TBC — no baseline or target exists (no OKR; see README) | The count Santa sees (FR-QST-07, PERM-13) |
| Share of expected elves who have answered | TBC — no baseline or target exists (no OKR; see README) | TBC — no baseline or target exists (no OKR; see README) | TBC — [DQ-15](../../requirements.md#dq-15): needs a full elf list, which `R1-19` forbids |

**Scope.** In: the form and its fields; the contact method choice; guidance and thank-you text; creating a free elf from each answer; the count for Santa; contact details shown to nobody; the Council gate; the "every elf answers" mechanism (NOT READY). Out: placing elves and sending their working details (E7); logging in as a seasonal elf (E11, FR-AUTH-01); the language list and station languages (E5); the hall and station register the form reads (E1); scope exclusions of baseline section 0 (classroom course, late-starter course content, veterans' succession, early-leaver follow-up, incident review, LISTA).

**Epic-level rules.** RULE-13, VAL-06, VAL-07, VAL-08, VAL-14, PERM-08, PERM-13, PERM-14, NFR-04 (nothing per elf beyond the answer), NFR-10 and NFR-12 (Council sees fields, readers, retention, purpose).

**Source of truth.** This tool owns the answer and the elf record (ENT-10, no name). ElfHR holds no stations and is not touched (NFR-02, IN-13, `R1-19`). Halls, stations and languages come from the register (E1) and fixed lists (IN-10, IN-11).

**Dependencies.** Upstream: E1 (hall and station lists), E11 (seasonal elf login, FR-AUTH-01, FR-AUTH-02), E5 (language list, G-82). Downstream: E7 (free elves feed the dropdown, FR-POS-03; contact feeds FR-POS-12), E5 (a placed elf's language sets the station's languages). External: Works Council (the gate, [DQ-05](../../requirements.md#dq-05), [DQ-28](../../requirements.md#dq-28)), IT (outside reachability, ACT-10; G-01), Elf People (consulted on questionnaire data, ACT-09).

**NFRs considered.** Privacy NFR-04, NFR-05, NFR-10, NFR-12; hosting NFR-01 and NFR-03 (G-01); usability NFR-08 does not apply to the elf's form (it is for floor actions). Performance, accessibility and availability: no baseline value, not applicable here.

**Open questions.** [DQ-05](../../requirements.md#dq-05), [DQ-25](../../requirements.md#dq-25), [DQ-14](../../requirements.md#dq-14), [DQ-15](../../requirements.md#dq-15), [DQ-27](../../requirements.md#dq-27), [DQ-28](../../requirements.md#dq-28), [DQ-29](../../requirements.md#dq-29); gaps G-01, G-02, G-03 (as it touches stored contact), G-82, G-84.

**Child stories.**

| ID | Title | Readiness |
|---|---|---|
| US-6.1 | Answer the questionnaire fields | NOT READY ([DQ-05](../../requirements.md#dq-05) / [DQ-25](../../requirements.md#dq-25) / G-01) |
| US-6.2 | Name an optional preferred station | NOT READY ([DQ-05](../../requirements.md#dq-05) / [DQ-14](../../requirements.md#dq-14)) |
| US-6.3 | Choose email or post and give a valid contact | READY, caveat ([DQ-29](../../requirements.md#dq-29)) |
| US-6.4 | Explain the contact field and thank the elf | READY |
| US-6.5 | Each answer creates one free elf with a code and no name | READY, caveat ([DQ-05](../../requirements.md#dq-05)) |
| US-6.6 | Show an elf's email and postal address to nobody | READY, caveat ([DQ-28](../../requirements.md#dq-28)) |
| US-6.7 | Show Santa how many elves have answered | READY |
| US-6.8 | Make every elf answer before the season | NOT READY ([DQ-15](../../requirements.md#dq-15) / G-01 / G-02) |
| US-6.9 | Hold collection until the Works Council has seen the design | READY, caveat ([DQ-05](../../requirements.md#dq-05)) |

## US-6.1 — Answer the questionnaire fields · NOT READY (DQ-05 / DQ-25 / G-01)

**Background.** One questionnaire before the season: hall, station of most experience in that hall, years at it, language read best, contact method and the contact. Whether these fields may be stored is [DQ-05](../../requirements.md#dq-05); what a first-season elf answers is [DQ-25](../../requirements.md#dq-25); whether the tool covers elves outside halls is [DQ-27](../../requirements.md#dq-27); where the elf reaches the form from is G-01. Source: FR-QST-01, VAL-06, IN-06, IN-10, IN-11, IN-13, EC-08.

**Story.** As a seasonal elf, I want to fill in one questionnaire about my hall, station, years, language and contact, so that the hall can place me at a station where I have experience and tell me where to go.

**Design / screens.** TBC — no design reviewed.

**Business rules.** VAL-06 (all fields except preferred station required; station depends on hall); VAL-14, IN-10 (hall from the fixed list of six halls); IN-11 (language from a list of names); IN-13 (station of most experience comes from the elf, not from ElfHR); PERM-08 (only the seasonal elf fills it).

**Acceptance criteria.**
```gherkin
Scenario: complete answer
  Given a seasonal elf logged in with the seasonal-elf role
  When they choose a hall, a station of that hall, the years, the language and a contact method with its contact, and submit
  Then the answer is accepted

Scenario: station options follow the hall
  Given the elf has chosen the hall Electronics
  Then the station field offers only Electronics stations
  And choosing another hall changes the offered stations

Scenario: missing required field
  Given any of hall, station, years, language, contact method or contact is empty
  When the elf submits
  Then submission is refused with a message naming the missing field
  And the other typed values are kept

Scenario: hall and language are not free text
  Then the hall is picked from the fixed list of six halls (IN-10)
  And the language is picked from a list of names (IN-11)
  And the content and owner of the language list is TBC — G-82

Scenario: first-season elf
  Given an elf in their first season who has no station of experience and no years
  When they reach the station and years fields
  Then what they answer is TBC — DQ-25

Scenario: other roles
  Given a user logged in as Santa, halls administrator, hall responsible or technician
  Then the questionnaire is not available to them (PERM-08)

Scenario: how the elf reaches the form
  TBC — G-01: the tool runs only inside NPE's network (NFR-01, NFR-03)
```

**Out of scope.** Preferred station (US-6.2); contact method and validation (US-6.3); worker code (US-6.5); how the form is displayed in the elf's language (G-84); elves outside halls ([DQ-27](../../requirements.md#dq-27)).

**References.** FR-QST-01, VAL-06, IN-06, IN-10, IN-11, IN-13, ENT-10, VAL-14, PERM-08, EC-08, [DQ-05](../../requirements.md#dq-05), [DQ-25](../../requirements.md#dq-25), [DQ-27](../../requirements.md#dq-27), G-01, G-82, G-84; Depends on: E1 hall and station lists, E11 login for the seasonal elf.

## US-6.2 — Name an optional preferred station · NOT READY (DQ-05 / DQ-14)

**Background.** The elf may name a preferred station. It is a wish only; what it is for and who reads it is open ([DQ-14](../../requirements.md#dq-14)), and using it to change rosters would need consultation ([`EIR-04`](../../knowledge/findings.csv#L80), alone). Source: FR-QST-02, `R1-43`.

**Story.** As a seasonal elf, I want to name a preferred station if I wish, so that my wish is on record without being required to give it.

**Design / screens.** TBC — no design reviewed.

**Business rules.** VAL-06 (the one optional field); FR-POS-05 (never sorted, filtered or placed by it: E7).

**Acceptance criteria.**
```gherkin
Scenario: submit without a preferred station
  Given all required fields are filled and the preferred station is empty
  When the elf submits
  Then the answer is accepted

Scenario: submit with a preferred station
  Given all required fields are filled and a preferred station is chosen
  When the elf submits
  Then the answer is accepted with that preference stored on the elf record

Scenario: which stations can be named
  TBC — no source says whether any station of any hall, or only the chosen hall's, may be named

Scenario: wording and protection of the question
  TBC — DQ-14: wording and who may read the answer
```

**Out of scope.** Using it to place anyone (never, FR-POS-05); displaying it in the dropdown (E7, FR-POS-03).

**References.** FR-QST-02, VAL-06, [DQ-05](../../requirements.md#dq-05), [DQ-14](../../requirements.md#dq-14); Depends on: US-6.1.

## US-6.3 — Choose email or post and give a valid contact · READY, caveat (DQ-29)

**Background.** The elf picks "By email" or "By post"; only the matching field shows. Email is checked for form and refused if it has answered already; a postal address needs a number and at least two parts and may repeat. A mistyped email cannot be corrected ([DQ-29](../../requirements.md#dq-29)). Source: FR-QST-03, RULE-13, VAL-07, VAL-08, EC-09, EC-10.

**Story.** As a seasonal elf, I want to choose email or post and give a contact that is checked for form, so that my station and position can reach me by the method I prefer.

**Design / screens.** TBC — no design reviewed.

**Business rules.** FR-QST-03 (one choice required; only the matching field shows); RULE-13 (one answer per email address; a postal address may repeat); VAL-07; VAL-08 (not checked against any register).

**Acceptance criteria.**
```gherkin
Scenario: choose email
  Given the elf selects "By email"
  Then the email field shows and the postal address field is hidden

Scenario: choose post
  Given the elf selects "By post"
  Then the postal address field shows and the email field is hidden

Scenario: no method chosen
  Given neither method is selected
  When the elf submits
  Then submission is refused and one choice is required

Scenario: email of wrong form
  Given "By email" and an email of invalid form
  When the elf submits
  Then it is refused with a message

Scenario: email already used
  Given an answer exists with the same email
  When a second answer with that email is submitted
  Then it is refused (RULE-13) and no second elf record is created

Scenario: valid postal address
  Given "By post" and the address "4 Main Street, Elfstadt"
  When the elf submits
  Then it is accepted

Scenario: invalid postal address
  Given "By post" and the address "Main street"
  When the elf submits
  Then it is refused (no number, fewer than two parts)

Scenario: shared home
  Given an answer exists with the postal address "4 Main Street, Elfstadt"
  When another elf submits the same address
  Then it is accepted (EC-10)

Scenario: changing a mistyped email
  Given an elf mistyped their email and answered
  When they answer again with the correct email
  Then it is accepted as a new answer, since the email differs (RULE-13)
  And the first record stays as a second free elf (G-02)
  And a correction path that avoids this is TBC — DQ-29
```

**Out of scope.** Sending anything to the contact (E7); showing it (US-6.6); one elf answering twice with two emails (G-02).

**References.** FR-QST-03, RULE-13, VAL-07, VAL-08, EC-09, EC-10, [DQ-29](../../requirements.md#dq-29), G-02; Depends on: US-6.1.

## US-6.4 — Explain the contact field and thank the elf · READY

**Background.** The form says beside the contact field what the contact is for and asks the elf to check it; after submission a thank-you message names the method chosen and its purpose. The baseline gives no wording. Source: FR-QST-05, FR-QST-06.

**Story.** As a seasonal elf, I want the form to tell me what my contact is used for and the thank-you to name the method I chose, so that I check it is right and know how I will hear from the hall.

**Design / screens.** TBC — no design reviewed.

**Business rules.** FR-QST-05 (visible beside the contact field: used to send the season's station and position; check it); FR-QST-06 (names email or post and the purpose).

**Acceptance criteria.**
```gherkin
Scenario: explanation beside the contact field
  Given the elf has chosen a contact method
  Then beside the contact field the form says the contact is used to send the season's station and position, and asks the elf to check it
  And the exact wording is TBC — not given in the baseline

Scenario: thank-you after email
  Given an elf submitted with "By email"
  Then the thank-you message names email and what it will be used for

Scenario: thank-you after post
  Given an elf submitted with "By post"
  Then the thank-you message names post and what it will be used for

Scenario: refused submission
  Given the submission is refused
  Then no thank-you message is shown
```

**Out of scope.** Validation (US-6.3); sending (E7).

**References.** FR-QST-05, FR-QST-06; Depends on: US-6.3.

## US-6.5 — Each answer creates one free elf with a code and no name · READY, caveat (DQ-05)

**Background.** Each accepted answer creates one elf record in no position, with a unique worker code and no name. Whether these fields may be stored at all is [DQ-05](../../requirements.md#dq-05). Source: FR-QST-04, ENT-10, ST-04, PERM-08.

**Story.** As a seasonal elf, I want my answer to become a record with a code and no name, so that the hall can place me without my name being kept.

**Design / screens.** TBC — no design reviewed.

**Business rules.** FR-QST-04; ENT-10 (worker code, station of most experience, years, language, contact method, email or address, preferred station, placement state; no name); ST-04 row 1 ((none) → free on submission); NFR-04.

**Acceptance criteria.**
```gherkin
Scenario: accepted answer
  Given a valid questionnaire answer
  When it is submitted
  Then one elf record exists in no position
  And it has a unique worker code
  And its placement state is free

Scenario: no name
  Given the questionnaire and the elf record
  Then neither holds a name field

Scenario: refused answer
  Given a submission refused for any reason
  Then no elf record is created

Scenario: double submission of the same form
  Given an elf submits the same email twice in quick succession
  Then one record exists (RULE-13)

Scenario: worker code format
  TBC — no source gives its length or form
```

**Out of scope.** Placement (E7); the Council's view of ENT-10 (US-6.9); contact visibility (US-6.6).

**References.** FR-QST-04, ENT-10, ST-04, PERM-08, NFR-04, [DQ-05](../../requirements.md#dq-05); Depends on: US-6.1, US-6.3.

## US-6.6 — Show an elf's email and postal address to nobody · READY, caveat (DQ-28)

**Background.** Email and postal address are shown to no role, including Santa. How long they are kept and who may read them is open ([DQ-28](../../requirements.md#dq-28)). Sending a letter, which needs a printed address, is a gap (G-03, owned in E7). Source: PERM-14, NFR-12.

**Story.** As a seasonal elf, I want my email and postal address never to appear on any screen or report, so that nobody in the hall can see where I live or whom I write to.

**Design / screens.** TBC — no design reviewed.

**Business rules.** PERM-14 (shown nowhere); NFR-04; NFR-12 (retention, readers, purpose written down).

**Acceptance criteria.**
AC1: No screen, dropdown, list, report or export shows an email address or postal address to any of the five roles, including Santa.
AC2: The dropdown for free elves (FR-POS-03) lists code, years, language, station of most experience and preferred station only.
AC3: The stored contact is used only to send the season's station and position (FR-QST-05, FR-POS-12).
AC4: A data-model review finds no screen field bound to the contact value (NFR-04).
AC5: Retention period and readers: TBC — [DQ-28](../../requirements.md#dq-28).
AC6: How an address is shown to whoever prints and posts a letter: TBC — G-03.

**Out of scope.** Sending (E7); retention enforcement by deletion (E11 gate NFR-12).

**References.** PERM-14, NFR-04, NFR-12, [DQ-28](../../requirements.md#dq-28), G-03; Depends on: US-6.5.

## US-6.7 — Show Santa how many elves have answered · READY

**Background.** Santa sees the number of answers; no other role does. Source: FR-QST-07, OUT-09, PERM-13.

**Story.** As Santa, I want to see how many elves have answered the questionnaire, so that I know how far the pre-season collection has come.

**Design / screens.** TBC — no design reviewed.

**Business rules.** PERM-13 (Santa only); OUT-09 (a number, nothing about an individual); NFR-04.

**Acceptance criteria.**
```gherkin
Scenario: count shown
  Given 10 accepted answers
  When Santa opens the view
  Then the count reads 10

Scenario: count rises
  Given the count is 10
  When one more answer is accepted
  Then the count reads 11

Scenario: refused answer
  Given the count is 10
  When a submission is refused
  Then the count still reads 10

Scenario: no answers yet
  Given no answers exist
  Then the count reads 0

Scenario: other roles
  Given the halls administrator, hall responsible, technician or seasonal elf
  Then they see no questionnaire count
```

**Out of scope.** A list of who has not answered (US-6.8); per-hall figures.

**References.** FR-QST-07, OUT-09, PERM-13; Depends on: US-6.5, E11 login.

## US-6.8 — Make every elf answer before the season · NOT READY (DQ-15 / G-01 / G-02)

**Background.** The team wants every elf to answer before the season, with a deadline, reminder and "not yet answered" list. That needs the full elf list, which `R1-19` forbids ([DQ-15](../../requirements.md#dq-15)). The elf must also reach the tool (G-01), and nothing stops an elf answering twice (G-02). Source: FR-QST-08.

**Story.** As Santa, I want every elf to be made to answer before the season starts, so that positions can be filled from complete answers.

**Design / screens.** TBC — no design reviewed.

**Business rules.** FR-QST-08; NFR-02 (no ElfHR link); NFR-04 (nothing per elf beyond the answer).

**Acceptance criteria.**
```gherkin
Scenario: deadline
  TBC — DQ-15: no source gives a deadline or says who sets it

Scenario: reminder
  TBC — DQ-15 / G-01: how a reminder reaches an elf who has not yet been placed

Scenario: list of elves not yet answered
  TBC — DQ-15: cannot be built without a list of all elves

Scenario: elf answers twice
  TBC — G-02: no rule for an elf answering with a second email address
```

**Out of scope.** The count (US-6.7); the form (US-6.1).

**References.** FR-QST-08, [DQ-15](../../requirements.md#dq-15), G-01, G-02; Depends on: US-6.7.

## US-6.9 — Hold collection until the Works Council has seen the design · READY, caveat (DQ-05)

**Background.** No real answer is collected before the Works Council has seen the fields, readers, retention and purpose. This is a release gate for the team, not a screen. The content of that design depends on [DQ-05](../../requirements.md#dq-05) and [DQ-28](../../requirements.md#dq-28). Source: FR-QST-09; NFR-10 is held by E11.

**Story.** As the team preparing go-live, I want no real questionnaire answer collected until a dated Council review record exists, so that the tool never holds elf data the Council has not seen.

**Design / screens.** N/A — gate story.

**Business rules.** FR-QST-09; NFR-10; NFR-12; ACT-08.

**Acceptance criteria.**
AC1: A written design lists the stored fields (ENT-10), the roles that read them, the retention and the purpose.
AC2: A dated Council review record exists before go-live.
AC3: Until that record exists, the questionnaire runs with test values only and no real elf answers it.
AC4: What counts as the Council having "seen" the design (sign-off, minutes, letter) is TBC — not stated in the baseline; the Council's conditions are not approval (AGENTS rule 5).
AC5: Retention value in the design: TBC — [DQ-28](../../requirements.md#dq-28). Minimum group size: TBC — [DQ-22](../../requirements.md#dq-22) (E10).

**Out of scope.** The Council design's authorship (baseline §16 step 5); other go-live gates (E11).

**References.** FR-QST-09, NFR-10, NFR-12, [DQ-05](../../requirements.md#dq-05), [DQ-28](../../requirements.md#dq-28); Depends on: none.

## Dependencies from this epic's stories

| From | Relationship | To | Why |
|---|---|---|---|
| US-6.1 | is blocked by | E11 (seasonal elf login) | FR-QST-01 depends on FR-AUTH-01 |
| US-6.1 | is blocked by | E1 (hall and station lists) | Station options follow the hall |
| US-6.1 | relates to | E5 (G-82 language list) | IN-11 list |
| US-6.3 | is blocked by | US-6.1 | Same form |
| US-6.4 | is blocked by | US-6.3 | Needs the chosen method |
| US-6.5 | is blocked by | US-6.1, US-6.3 | Creates the record from a valid answer |
| US-6.6 | is blocked by | US-6.5 | Applies to stored contact |
| US-6.7 | is blocked by | US-6.5 | Counts records |
| US-6.8 | is blocked by | US-6.7 | Builds on the count |
| US-6.9 | gates | US-6.1 to US-6.8 | No real data before the Council has seen the design |
| E7 (US for dropdown, sending) | is blocked by | US-6.5 | Needs free elves and contact |
| E5 (US-5.1) | is blocked by | US-6.1 | Elf language drives station languages |

## Quality gate

| Story | Structure | INVEST | Value/telemetry | NFRs | Edge cases | Traceability | Scope | Consistency | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| US-6.1 | pass | gap — fields unsettled | gap — epic value TBC | pass — NFR-04 | gap — EC-08 TBC | pass | pass | pass | NOT READY |
| US-6.2 | pass | gap — purpose unknown | gap — epic value TBC | pass | gap — TBC cases | pass | pass | pass | NOT READY |
| US-6.3 | pass | pass | gap — epic value TBC | pass | pass — EC-09 TBC | pass | pass | pass | READY, caveat |
| US-6.4 | pass | pass | gap — epic value TBC | pass | pass | pass | pass | gap — wording TBC | READY |
| US-6.5 | pass | pass | gap — epic value TBC | pass — NFR-04 | pass | pass | pass | pass | READY, caveat |
| US-6.6 | pass | pass | gap — epic value TBC | pass — NFR-12 | pass | pass | pass | gap — G-03 | READY, caveat |
| US-6.7 | pass | pass | gap — epic value TBC | pass | pass | pass | pass | pass | READY |
| US-6.8 | pass | gap — nothing estimable | gap — epic value TBC | pass | gap — all TBC | pass | pass | gap — vs R1-19 | NOT READY |
| US-6.9 | pass | pass | gap — epic value TBC | pass — NFR-10 | pass | pass | pass | pass | READY, caveat |

## Gaps found in this epic

- **G-84** — The baseline never says in which language the questionnaire form itself is shown, yet it asks "language read best". An elf who reads only German answering an English form is not covered. (Defined here; touches E5.)
- **G-82** (defined in E5) — the language-name list of IN-11 has no owner or content; US-6.1 depends on it.
- **G-01, G-02, G-03** (given in the brief) — cited in US-6.1, US-6.3, US-6.6 and US-6.8.

## Coverage

| Requirement | Story |
|---|---|
| FR-QST-01 | US-6.1 |
| FR-QST-02 | US-6.2 |
| FR-QST-03 | US-6.3 |
| FR-QST-04 | US-6.5 |
| FR-QST-05 | US-6.4 |
| FR-QST-06 | US-6.4 |
| FR-QST-07 | US-6.7 |
| FR-QST-08 | US-6.8 |
| FR-QST-09 | US-6.9 |
| RULE-13 | US-6.3 |
| ENT-10 | US-6.5 |
| IN-06 | US-6.1, US-6.3 |
| IN-11 | US-6.1 |
| IN-13 | US-6.1 |
| OUT-09 | US-6.7 |
| VAL-06 | US-6.1, US-6.2 |
| VAL-07 | US-6.3 |
| VAL-08 | US-6.3 |
| PERM-08 | US-6.1, US-6.5 |
| PERM-13 | US-6.7 |
| PERM-14 | US-6.6 |
| EC-08 | US-6.1 |
| EC-09 | US-6.3 |
| EC-10 | US-6.3 |
| G-01 | US-6.1, US-6.8 |
| G-02 | US-6.3, US-6.8 |

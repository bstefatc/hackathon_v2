# User stories: station cards and station guide

> **Status:** draft by Claude Code (requirements-to-stories skill), 15 December 2026; split into one file per epic the same day. **Not reviewed by the team.** Built only from [`requirements.md`](../requirements.md), which is itself an unreviewed draft that no team decision adopts. A proposal file: nothing in it is evidence, and no stakeholder has approved anything in it (AGENTS.md rules 2 and 5). Finding IDs are cited as `requirements.md` cites them; their limits are in that file and in [`knowledge/findings.csv`](../../knowledge/findings.csv).

## 0. How to read this

**Scope.** The real product, not only the demo: the stories include the five requirements the prototype does not implement (FR-REG-05, FR-CARD-09, FR-HIST-03, FR-Q-03, PERM-07).

**IDs.** Epics `E1`–`E8`. Stories `US-nnn`, where the first digit is the epic. Story gaps found while writing are `SG-nn`; each lives in the file of the one epic it touches, or below if it spans epics. `FR-…`, `BR-…`, `INV-…`, `NFR-…`, `PERM-…`, `EX-…`, `ROQ-…` are the IDs of [`requirements.md`](../requirements.md).

**Finding links.** Each finding ID (`HAL-39`, `BRA-20`…) links to the line where its row starts in [`knowledge/findings.csv`](../../knowledge/findings.csv), as that file stood on 15 December 2026. If rows are added or edited above it, the line moves: search the file for the ID.

**Readiness of a story.**
- **READY**: behaviour fully stated in the source; testable as written.
- **READY, caveat**: behaviour stated and buildable, but an open question (named) may change a value, a role name or a label. Building it does not decide that question.
- **NOT READY**: an open question blocks the behaviour itself. The story stays in the pack with the gap named.

**Roles in story sentences** are the source's role names (ACT-01 to ACT-11). Who holds the *station responsible* role is unresolved (ROQ-01, SG-02); stories use the role name regardless.

**Acceptance criteria.** Gherkin for screen stories, rule-based (`AC1`, `AC2`…) for rules and calculations. Quoted on-screen texts and examples (K-021, R-1, EL-05, Testing, Calibration) are the source's own.

**Value.** No epic has a baseline or a target: there is no count of stale cards ([`HAL-17`](../../knowledge/findings.csv?plain=1#L18), [`HAL-39`](../../knowledge/findings.csv?plain=1#L180)), no baseline for days from board change to paper replaced ([`HAL-02`](../../knowledge/findings.csv?plain=1#L3) against [`HAL-35`](../../knowledge/findings.csv?plain=1#L155)), and no target (ROQ-25). Every epic's value table says `TBC` and names the measure only (SG-01).

---

## Epics

One file per epic: the epic, its stories, the dependency links from its stories, its quality-gate rows and its own story gaps.

| Epic | File | Stories | READY | READY, caveat | NOT READY |
|---|---|---|---|---|---|
| E1 Hall and station register | [E1-hall-and-station-register.md](E1-hall-and-station-register.md) | 5 | 2 | 1 | 2 |
| E2 Station cards and history | [E2-station-cards-and-history.md](E2-station-cards-and-history.md) | 12 | 8 | 2 | 2 |
| E3 Change request and replacing the card on the floor | [E3-change-request-and-replacing-the-card-on-the-floor.md](E3-change-request-and-replacing-the-card-on-the-floor.md) | 9 | 3 | 4 | 2 |
| E4 Work queues and notifications | [E4-work-queues-and-notifications.md](E4-work-queues-and-notifications.md) | 3 | 2 | 0 | 1 |
| E5 Anonymous near-miss notes | [E5-anonymous-near-miss-notes.md](E5-anonymous-near-miss-notes.md) | 5 | 1 | 3 | 1 |
| E6 Station guide | [E6-station-guide.md](E6-station-guide.md) | 11 | 4 | 6 | 1 |
| E7 Hall-and-month report | [E7-hall-and-month-report.md](E7-hall-and-month-report.md) | 4 | 0 | 2 | 2 |
| E8 Access, privacy and go-live readiness | [E8-access-privacy-and-go-live-readiness.md](E8-access-privacy-and-go-live-readiness.md) | 7 | 3 | 3 | 1 |
| **All** | | **56** | **23** | **21** | **12** |

No story is estimated; estimates are the team's to make.

---

## Cross-cutting constraints (apply to every story)

These are not stories. Every story is tested against them; a story that breaks one fails its quality gate.

| ID | Constraint | Applies hardest to |
|---|---|---|
| INV-01 | No elf's name is stored; every responsible, checker and confirmer is a role. | E1, E3, E6 |
| INV-02 | No author, shift, time of day or reader is recorded for a near-miss note, guide question or review talk. | E5, E6 |
| INV-03 | Every count leaving a station page is grouped by hall and month only. | E7 |
| INV-04 | Nothing feeds contracts, rehiring, pay, promotion, rostering or readiness judgements. | all |
| INV-05 | No join with ElfHR rows, the incident log or IT access logs. | all |
| INV-06 | English is the source text of every card and guide sheet. | E2, E6 |
| INV-07 | No paper card is printed while it is known not to match its board. | E2 |
| NFR-01 | Paper is the only thing read at the station; no screen or phone on the floor. | E2, E5, E6 |
| NFR-02 | Hosted inside the North Pole data centre; no integration with LISTA, FORGE, StockKeeper, Compass or ElfHR. | all |
| NFR-05 | Short, plain text: one card, numbered steps (threshold unresolved). | E2, E6 |
| NFR-06 | Office screens work from 375 px wide (see SG-06: tension with ROQ-27). | all screens |
| NFR-07 | Decorative motion stops under reduced-motion settings. | all screens |
| NFR-08 | A card change reaches the floor the same day (target unresolved, ROQ-25). | E3, E7 |
| NFR-09 | No change to live stations, lines or veterans' October–December hours. | rollout |

---

## NFRs considered across the backlog

Privacy carries this backlog (INV-01 to INV-05, NFR-03) and is in the AC of every story that stores text. Localisation: E2, E6. Accessibility: only NFR-07 and the screen-reader check (US-807); the source sets no other target. Performance, availability and scalability: no requirement in the source and not asked here; if the team wants targets, they are new open questions.

---

## Story gaps that span epics

Gaps the source does not already raise, or raises without tying to a story. Each needs a person, not a model. Gaps that touch one epic only are in that epic's file.

| ID | Gap | Stories | Linked ROQ | Who answers |
|---|---|---|---|---|
| SG-01 | No epic has a baseline or target. There is no count of stale cards ([`HAL-17`](../../knowledge/findings.csv?plain=1#L18), [`HAL-39`](../../knowledge/findings.csv?plain=1#L180)) and no baseline for days to paper replaced ([`HAL-02`](../../knowledge/findings.csv?plain=1#L3) against [`HAL-35`](../../knowledge/findings.csv?plain=1#L155)). | all epics | ROQ-25 | Team |
| SG-02 | The station responsible, actor of about 15 stories, is not a Working-as role in the prototype; the halls administrator does the edits. | US-201–212, US-308, US-504, US-602–605 | ROQ-01 | Team, then Bram |
| SG-04 | The station tile shows the open near-miss count to every role that sees the hall (FR-REG-02); notes themselves are for the station's responsible role only (FR-NM-04). Whether the count may be shown wider is not stated. | US-102, US-504 | ROQ-12 | Eira |
| SG-06 | NFR-06 asks for screens usable at 375 px wide; a page reachable from phones needs the 1 December freeze sign-off ([`PIP-16`](../../knowledge/findings.csv?plain=1#L150)). | all screens | ROQ-27 | Pip |

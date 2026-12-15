# Business-problem coverage — Bench Guide v3.2 vs the station-cards prototype

> **Status.** AI-generated (Claude) audit, **not reviewed by the team**. It synthesises the evidence recorded in the three companion reports; no additional browser checks were made for this report. Run `run-2026-12-15-d`, 2026-12-15. Prototype: http://127.0.0.1:8080/ (commit `94b2d38`). Source: [`business-statement.md`](../../business-statement.md) (`b0116e9`; proposed by Oleg Kuts, AI-drafted, not a team decision). Roles audited: Santa, Setup technician, Halls administrator, Hall responsible. Scope and limits: UI-only, localStorage state, no authentication or backend, physical printing untested. Report status: **Complete within stated scope**.
> Companions: [workflows.md](workflows.md) · [requirements-coverage.md](requirements-coverage.md) · [gap-analysis.md](gap-analysis.md).

## Business problems

| Problem ID / source locator | Problem | Business commitment / intended outcome | Root cause stated in source | Can the app address the root cause? | Success criterion / baseline |
| --- | --- | --- | --- | --- | --- |
| PRB-001 / "The problem" §1 | Wrong or stale bench cards | "we aim to **SOLVE** this" | Cards fall between halls, Workshops and Quality, nobody was given the job; no route tells the bench a board revision changed | **Partly.** The app can make revisions visible and verified; *who owns cards* is an organisational decision (card ownership "evidence, not a pick") | S2 verified-edition coverage (primary), days revision seen → verified card up (median). No baseline for days; S2 baseline to be taken |
| PRB-002 / §2 | Repeat interruptions every October | "we aim to **REDUCE and MEASURE this only**" | Nobody plans October teaching hours | **No.** Planning of teaching time is organisational; the app can only help answer routine questions and measure | S1 questions per newcomer (neutral observer, after Council review). Baseline: Halvard's tally (~1,100, ~25 questions ≈ 70%) — not yet sorted |
| PRB-003 / §3 | Moved returners start over | "we aim to **REDUCE** this" | ElfHR places by start date/availability; previous-hall field often empty; nobody owns the placement rule | **No** for placement (ElfHR/HR, Council). The app can only give orientation paper and a spoken welcome | S3 first weeks felt better (tea-break slips, after Council review). No baseline |
| PRB-004 / §4 | Retiring know-how | "we aim to **PRESERVE** it" | No handover programme or successor list; much knowledge cannot be written down | **Partly.** Cards and history can hold the writable part; the unwritable part needs standing next to a veteran (offline) | Verified history share; bench card-session hours (hall total). No baseline |

Secondary objectives (not separate problems): hall-level reporting that is never used to judge people; pilot stop conditions; Year-2 options (excluded). Inferred opportunity (not source-stated): none added.

## 1. Coverage at a glance

### 1.1 Requirement status per problem

| Problem | Fully | Partial | Not covered | Contradictory | Not verifiable | Total | Eligible | Delivery coverage |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| PRB-001 Wrong or stale cards | 5 | 8 | 10 | 4 | 1 | 28 | 26 | 34.6% |
| PRB-002 Repeat interruptions | 0 | 2 | 1 | 0 | 0 | 3 | 3 | 33.3% |
| PRB-003 Moved returners | 0 | 0 | 2 | 0 | 2 | 4 | 2 | 0.0% |
| PRB-004 Retiring know-how | 1 | 0 | 4 | 0 | 0 | 5 | 5 | 20.0% |
| Cross-cutting | 4 | 0 | 2 | 4 | 6 | 16 | 3 | 0.0% |
| Unmapped | 0 | 0 | 0 | 0 | 0 | 0 | 0 | N/A |
| **All (distinct)** | 9 | 10 | 18 | 8 | 9 | 54 | 37 | 27.0% |

Notes: REQ-009 and REQ-010 serve both PRB-001 and PRB-004 (history) and are counted in each row but once in All; REQ-034, 043 and the privacy/IT items are cross-cutting because they apply to every problem. Rows do not sum to All. Counts reconcile to [requirements-coverage.md](requirements-coverage.md) (9 / 10 / 18 / 8 / 9 = 54). Unmapped is empty: every requirement serves a problem or is cross-cutting. Rounded to one decimal.

**Delivery coverage** = (eligible Fully + 0.5 × eligible Partially) / eligible × 100. It is a planning proxy, not a measure of work done or of benefit. Unit calculations:

| Row | Eligible Full | Eligible Partial | Numerator | Denominator | Score |
| --- | ---: | ---: | ---: | ---: | ---: |
| PRB-001 | 5 | 8 | 5 + 4.0 = 9.0 | 26 | 34.6% |
| PRB-002 | 0 | 2 | 1.0 | 3 | 33.3% |
| PRB-003 | 0 | 0 | 0.0 | 2 | 0.0% |
| PRB-004 | 1 | 0 | 1.0 | 5 | 20.0% |
| Cross-cutting | 0 | 0 | 0.0 | 3 | 0.0% |
| All (distinct) | 5 | 10 | 5 + 5.0 = 10.0 | 37 | 27.0% |

All (distinct): eligible Fully = REQ-001, 009, 012, 023, 024 (5); eligible Partially = REQ-002, 011, 013, 016, 022, 028, 038, 039, 040, 051 (10) → 5 + 5.0 = 10.0 / 37.

**Eligibility ledger** (one exclusion per ID; excluded IDs stay in the five status counts):

| Excluded ID(s) | Reason | Rows affected |
| --- | --- | --- |
| REQ-006, 033, 041, 043, 046, 048, 050, 052, 053 | Not Verifiable (browser cannot show; offline/organisational or untested) | PRB-001 (006), PRB-003 (033, 041), Cross (043, 046, 048, 050, 052, 053) |
| REQ-021 | Purely restrictive (who may do something) | PRB-001 |
| REQ-030, 034, 035, 045, 047, 049, 054 | Purely restrictive (never/only/out of scope) | Cross |

9 + 1 + 7 = 17 excluded; 54 − 17 = 37 eligible. **Restrictive-requirement compliance (reported separately):** REQ-030 Fully, REQ-035 Fully, REQ-047 Fully, REQ-049 Fully; REQ-034 Contradictory, REQ-045 Contradictory, REQ-054 Contradictory; REQ-021 Contradictory. **Unverified:** the nine Not Verifiable IDs above. The 27.0% score therefore hides several serious findings: the contradictions in the restrictive group (REQ-021, 034, 045, 054) sit outside it (GAP-001, 004, 005, 006).

```mermaid
xychart-beta
    title "Delivery coverage by problem (%)"
    x-axis ["PRB-001", "PRB-002", "PRB-003", "PRB-004", "Cross-cutting"]
    y-axis "Delivery coverage (%)" 0 --> 100
    bar [34.6, 33.3, 0.0, 20.0, 0.0]
```

The "All (distinct)" 27.0% is not plotted (it is not a problem). No N/A rows exist, so nothing was replaced by zero. The table above is the accessible fallback.

### 1.2 Heat map: required capability × state

Legend: 🟩 Fully · 🟨 Partially · 🟥 Not Covered · 🟪 Contradictory · ⬜ Not Verifiable / offline (labelled). Blank = not applicable.

| Capability | PRB-001 | PRB-002 | PRB-003 | PRB-004 | Cross | Workflow IDs | Requirement / rule IDs | Gap IDs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Technician authors and verifies cards (BR-001) | 🟪 | | | | | WF-001, WF-002 | REQ-007, 008 | GAP-001 |
| Verifier role recorded in history | 🟥 | | | 🟥 | | WF-002 | REQ-010 | GAP-001 |
| Revision history retained | 🟩 | | | 🟩 | | WF-001, WF-002 | REQ-009 | — |
| Printed card: steps / revision code / date / role / blame-free line | 🟨 | | | | | WF-003 | REQ-001–005 (006 ⬜ gloves, untested) | GAP-002 |
| Board change marks cards "needs update" | 🟩 | | | | | WF-001 | REQ-011 (🟨 trigger), 012 | GAP-011 |
| Paper replacement tracked until closed | 🟩 | | | | | WF-001 | REQ-023, 024 | GAP-018 |
| Safety vs plain; Stop Card printed | 🟪 | | | | | WF-001, MW-002 | REQ-016–019 | GAP-003 |
| Lead pulls card; safety-station replacement rule; spares log | 🟥 | | | | | MW-002 | REQ-020, 021 🟪, 022 🟨 | GAP-011 |
| Change strip and lead handover | 🟥 | | 🟥 | | | MW-003, MW-004 | REQ-013 🟨, 014, 015 | GAP-007 |
| First-Hour Walk, arrivals incl. late starters | | | 🟥 | | | MW-004 | REQ-031, 032 | GAP-007 |
| Spoken returner welcome | | | ⬜ offline | | | — | REQ-033 | GAP-016 |
| Bench card sessions (Draft → LIVE), hours | 🟥 | | | 🟥 | | MW-001 | REQ-025, 026 | GAP-010 |
| Tally sorted → card steps | | 🟥 / 🟨 | | | | MW-005, WF-004 | REQ-027 🟥, 028 🟨 | GAP-010 |
| Hollow link and placeholder flags | 🟥 | | | | | MW-006 | REQ-029 | GAP-013 |
| Metrics: S2, days median, S1, history share, snapshots | 🟨 | 🟨 | | 🟥 | 🟥 | WF-007, MW-007 | REQ-037–040, 042 | GAP-009 |
| S3 slips / December check | | | ⬜ offline | | ⬜ offline | — | REQ-041, 043 | GAP-016 |
| Roles-only / no individual data | | | | | 🟪 | WF-008 | REQ-045 | GAP-004 |
| Near-miss notes (statement leaves them out) | 🟪 | | | | | WF-006 | REQ-054 | GAP-005 |
| Hall-level reports, never a name | | | | | 🟩 | WF-007 | REQ-035 | — |
| Small-cell suppression | | | | | 🟪 | WF-007 | REQ-036 | GAP-008 |
| English-only pilot | 🟪 | | | | | WF-002, WF-004 | REQ-034 | GAP-006 |
| Personal login | | | | | 🟥 | WF-008, MW-008 | REQ-044 | GAP-012 |
| No core-system write; read-only Hollow; synthetic data | | | | | 🟩 | — | REQ-030, 047, 049 | GAP-015 |
| Council/IT/launch/stop conditions | | | | | ⬜ organisational | — | REQ-046, 048, 050, 052, 053 | GAP-016 |
| Station guide binder Q&A and January review (not in statement) | | scope | | scope | | WF-004, WF-005 | — | GAP-017 |

### 1.3 Problem → workflow map

```mermaid
flowchart LR
    classDef ok fill:#cdeccd,stroke:#2e7d32,color:#000
    classDef part fill:#fff3c4,stroke:#b58900,color:#000
    classDef miss fill:#f8d0d0,stroke:#c62828,color:#000
    classDef bad fill:#e6d4f5,stroke:#6a1b9a,color:#000
    classDef out fill:#eeeeee,stroke:#777,color:#000
    classDef prob fill:#dfe9f7,stroke:#1f4e8c,color:#000,font-weight:bold

    P1["PRB-001 Wrong or stale cards<br/>34.6% - Partially"]:::prob
    P2["PRB-002 Repeat interruptions<br/>33.3% - Partially"]:::prob
    P3["PRB-003 Moved returners<br/>0.0% - Not Covered"]:::prob
    P4["PRB-004 Retiring know-how<br/>20.0% - Partially"]:::prob
    PX["Cross-cutting<br/>0.0% - Contradictory items"]:::prob

    W1["WF-001 Board change to paper replaced<br/>Partial"]:::part
    W2["WF-002 Revise a current card<br/>Contradictory (no verification)"]:::bad
    W3["WF-003 Print card<br/>Partial"]:::part
    W4["WF-004 Station-guide Q&A<br/>Partial / not in statement"]:::part
    W5["WF-005 January binder review<br/>Partial"]:::part
    W6["WF-006 Near-miss note<br/>Contradictory (left out)"]:::bad
    W7["WF-007 Hall report<br/>Partial"]:::part
    W8["WF-008 Role switch<br/>Not Covered (no login)"]:::miss

    M1["MW-001 Bench card session<br/>Not Covered"]:::miss
    M2["MW-002 Pull card and Stop Card<br/>Not Covered"]:::miss
    M3["MW-003 Handover + Change strip<br/>Not Covered"]:::miss
    M4["MW-004 First-Hour Walk + strip<br/>Not Covered"]:::miss
    M5["MW-005 Tally sorting<br/>Not Covered"]:::miss
    M6["MW-006 Hollow link<br/>Not Covered"]:::miss
    M7["MW-007 Weekly snapshots<br/>Not Covered"]:::miss
    M8["MW-008 Personal login<br/>Not Covered"]:::miss

    O1["Offline: spoken returner welcome<br/>Not Verifiable"]:::out
    O2["Offline: tally sorted with Halvard<br/>Not Verifiable"]:::out
    O3["Offline: unwritable know-how at the bench"]:::out

    P1 --> W1
    P1 --> W2
    P1 --> W3
    P1 --> W6
    P1 --> M2
    P1 --> M3
    P1 -.-> M6
    P1 --> M7
    P2 --> W4
    P2 --> M5
    M5 -.-> O2
    P3 --> M4
    P3 -.-> O1
    M3 -.-> M4
    P4 --> W5
    P4 --> M1
    P4 -.-> O3
    P4 --> W2
    PX --> W7
    PX --> W8
    PX --> M8
    W8 -.-> M8
    M4 -.-> W3
```

Solid = direct support; dashed = indirect dependency or offline step. Grey = offline; red = missing; purple = contradicts a rule or scope; yellow = partial.

## 2. Problem by problem

### PRB-001 · Wrong or stale bench cards — SOLVE

**Verdict:** **Partially Covered (34.6%).** The prototype models the *loop* well: a board change marks the cards "Needs update", blocks printing, drives an update, prints a card, tracks paper replacement per position and closes (WF-001, EV-015). But the loop is run by roles the statement does not give the job, with no technician verification, no verifier role on the card, and a mandatory STOP at every station. **Critical blocker regardless of the score:** card verification is contradicted (GAP-001) — the tool can publish an unverified "Current" card, which is the very root cause. Ownership of cards (the stated root cause) remains an organisational decision the app cannot solve.

Actors: setup technician, shift lead, Quality, technician and hall-office user (statement); intended outcome: no elf harmed or misled by a stale card ("Santa's December check", MEAS). Success criterion: S2 coverage and days to verified card.

```mermaid
flowchart LR
    classDef ok fill:#cdeccd,stroke:#2e7d32,color:#000
    classDef part fill:#fff3c4,stroke:#b58900,color:#000
    classDef miss fill:#f8d0d0,stroke:#c62828,color:#000
    classDef bad fill:#e6d4f5,stroke:#6a1b9a,color:#000
    classDef out fill:#eeeeee,stroke:#777,color:#000
    A["Technician sees revision<br/>WF-001 trigger via board replaced - Partial"]:::part --> B["Card superseded<br/>WF-001 - Fully"]:::ok
    B --> C{"Safety station?<br/>GAP-003 - Contradictory"}:::bad
    C --> D["Stop Card on hook<br/>MW-002 - app records tick only"]:::part
    C --> E["Plain stays open<br/>Contradictory: STOP mandatory"]:::bad
    D --> F["Technician runs station and verifies<br/>GAP-001 - Contradictory"]:::bad
    F --> G["New revision, printed with date and role<br/>GAP-002 - Partial"]:::part
    G --> H["Paper replaced and tracked<br/>WF-001 - Fully"]:::ok
    H --> I["Lead pulls / handover with Change strip<br/>MW-002, MW-003 - Not Covered"]:::miss
    X["Card ownership decision<br/>offline, OQ-009"]:::out -.-> F
```

| Area / capability | Existing or missing workflow (state) | What works | What is missing or wrong | Requirement / rule IDs | Evidence IDs | Gap / question IDs | Priority |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Card content | WF-003 (Partial) | Steps, ID, board, station, revision print | No large code, verified date, verifier role, blame-free line | REQ-001–005 | EV-010 | GAP-002 | P1 |
| Verification & roles | WF-001/002 (Contradictory) | Edit form, English mandatory | No run-check; technician role locked out; Admin/Hall resp. can publish; history without role | REQ-007, 008, 010, 021 | EV-012–EV-018 | GAP-001, OQ-001, OQ-002 | P1 |
| Revision trigger & status | WF-001 (Partial/Fully) | Needs-update, bells, to-do list | Only board-replacement trigger; Hall resp. cannot see list | REQ-011, 012, 013 | EV-003, EV-006, EV-016 | GAP-011 | P2 |
| Safety logic / Stop Card | WF-001, MW-002 | STOP tick recorded; print blocked meanwhile | No classification; STOP mandatory everywhere; not printed | REQ-016–019 | EV-004, EV-016 | GAP-003, OQ-003 | P1 |
| Withdrawal | MW-002 (Not Covered) | Confirm-replacement step | No pull, no spares log | REQ-020, 022 | EV-006, EV-015 | GAP-011 | P2 |
| Paper loop | WF-001 (Fully) | 3-step progress; closes | Confirm needs no print evidence | REQ-023, 024 | EV-004, EV-015 | GAP-018 | P2 |
| Handover | MW-003 (Not Covered) | — | No Change strip, no lead list | REQ-014, 015 | EV-003 | GAP-007 | P1 |
| Language | WF-002 (Contradictory) | Per-language tabs | Stale old translation under new revision; English-only pilot | REQ-034 | EV-014 | GAP-006 | P1 |
| Hollow link | MW-006 (Not Covered) | — | No link/flags | REQ-029 | EV-011 | GAP-013 | P3 |
| Metrics | WF-007 (Partial) | Average days; hall bells | No coverage/baseline/median | REQ-038, 039 | EV-005, EV-030 | GAP-009 | P2 |
| Ownership evidence | WF-007 (Partial) | Responsible role per station | No writer/reader/what-went-wrong | REQ-051 | EV-002, EV-005 | OQ-009 | P2 |
| Gloves legibility | — (Not Verifiable) | — | Physical test | REQ-006 | — | OQ-004 | — |

Planning note: software work is GAP-001, 002, 003, 006, 007; the card-ownership decision and the safety-station list are offline decisions (Mrs. Claus, Quality). Dependencies: PRB-001 relies on PRB-004's bench sessions for card content quality.

### PRB-002 · Repeat interruptions — REDUCE and MEASURE only

**Verdict:** **Partially Covered (33.3%).** The prototype's station guide (WF-004) lets the hall's responsible answer repeat questions from a printed binder and counts "New" vs "Already there" by hall and month (EV-022, EV-030) — a plausible measurement aid, but it is **not described in the statement**, which instead plans a sorted paper tally and card steps (REQ-027, 028). The root cause (nobody plans October teaching hours) is organisational and out of the app's reach. Counts are by the responsible, not a neutral observer, and not per newcomer (REQ-040).

```mermaid
flowchart LR
    classDef ok fill:#cdeccd,stroke:#2e7d32,color:#000
    classDef part fill:#fff3c4,stroke:#b58900,color:#000
    classDef miss fill:#f8d0d0,stroke:#c62828,color:#000
    classDef out fill:#eeeeee,stroke:#777,color:#000
    A["Offline: tally sorted with Halvard<br/>REQ-028 partial"]:::out -.-> B["MW-005 Tally to card steps<br/>Not Covered"]:::miss
    C["WF-004 Record question / show sheet<br/>Partial (not in statement)"]:::part --> D["Print sheet to binder<br/>observed"]:::ok
    C --> E["WF-007 New vs Already there by hall-month<br/>Partial vs S1"]:::part
    E -.-> F["S1 neutral observer<br/>offline, OQ-007"]:::out
```

| Area / capability | Workflow (state) | What works | What is missing or wrong | Requirement IDs | Evidence IDs | Gap / question IDs | Priority |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Sorted tally | MW-005 (Not Covered) / offline | "Veteran shows this" distinguishes hands-on answers | No tally import or routine/supervised sort | REQ-027, 028 | EV-019, EV-020 | GAP-010 | P1 |
| S1 measurement | WF-004, WF-007 (Partial) | New/Already counts per hall and month, with a stated limit | Not per newcomer; recorder is the responsible; no observer | REQ-040 | EV-022, EV-030 | GAP-009, OQ-007 | P2 |
| Scope | WF-004 | — | Binder Q&A not in the statement | — | EV-011 | GAP-017, OQ-010 | P2 |

Planning note: decide whether the binder is in scope (OQ-010) before investing; the statement promises to drop this claim if routine demand turns out small.

### PRB-003 · Moved returners starting over — REDUCE

**Verdict:** **Not Covered (0.0%).** None of the statement's pilot answers exists in the app: no First-Hour Walk, no Change strip (MW-004). The spoken welcome is offline by design (Not Verifiable). The root cause (ElfHR placement rule) is outside the app and the pilot; the Year-2 options are excluded. No returner-related data is stored (consistent with "nothing written down").

```mermaid
flowchart LR
    classDef miss fill:#f8d0d0,stroke:#c62828,color:#000
    classDef out fill:#eeeeee,stroke:#777,color:#000
    A["MW-004 Print Walk and Change strip<br/>Not Covered"]:::miss --> B["Lead hands to every arrival<br/>offline"]:::out
    B --> C["Spoken welcome: voluntary, nothing written<br/>Not Verifiable"]:::out
    D["ElfHR placement rule<br/>out of scope"]:::out -.-> A
    E["MW-003 Verified revisions needed first"]:::miss -.-> A
```

| Area / capability | Workflow (state) | What works | What is missing | Requirement IDs | Evidence IDs | Gap / question IDs | Priority |
| --- | --- | --- | --- | --- | --- | --- | --- |
| First-Hour Walk | MW-004 (Not Covered) | — | No screen/print | REQ-031 | EV-001–EV-011 | GAP-007 | P1 |
| Walk + strip to every arrival | MW-004 (Not Covered) | — | No output; distribution offline | REQ-032 | same | GAP-007 | P1 |
| Spoken welcome | offline (Not Verifiable) | Nothing recorded | — | REQ-033 | — | OQ-005 | — |
| S3 slips | offline (Not Verifiable) | — | Collector undecided | REQ-041 | — | OQ-007 | — |

Planning note: PRB-003 depends on verified revisions (PRB-001 work) to build both paper items.

### PRB-004 · Retiring know-how — PRESERVE

**Verdict:** **Partially Covered (20.0%).** Revision history is kept for every card revision (REQ-009, EV-007), and the January binder review (WF-005) gives a periodic confirm/correct step. But no bench card session, Draft state, hours metric, or verified-history metric exists (MW-001), and history carries no role. The stated root cause (no handover programme, unwritable know-how) is organisational and offline.

```mermaid
flowchart LR
    classDef ok fill:#cdeccd,stroke:#2e7d32,color:#000
    classDef part fill:#fff3c4,stroke:#b58900,color:#000
    classDef miss fill:#f8d0d0,stroke:#c62828,color:#000
    classDef out fill:#eeeeee,stroke:#777,color:#000
    A["MW-001 Bench card session<br/>Not Covered"]:::miss --> B["Draft card<br/>Not Covered"]:::miss
    B --> C["Technician verifies<br/>Contradictory (GAP-001)"]:::part
    C --> D["Revision history kept<br/>WF-002 Fully"]:::ok
    D --> E["WF-005 January review<br/>Partial"]:::part
    D -.-> F["Verified history share<br/>Not Covered"]:::miss
    G["Offline: standing next to the veteran"]:::out -.-> A
```

| Area / capability | Workflow (state) | What works | What is missing | Requirement IDs | Evidence IDs | Gap / question IDs | Priority |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Revision history | WF-001/002 (Fully) | All revisions and events listed | No verifier role (REQ-010) | REQ-009 (F), 010 (NC) | EV-007, EV-018 | GAP-001 | P1 |
| Bench card sessions | MW-001 (Not Covered) | — | Session, Draft, note-taker | REQ-025 | EV-006, EV-013 | GAP-010 | P1 |
| Session hours | MW-001 / WF-007 (Not Covered) | — | Hall total hours | REQ-026 | EV-005 | GAP-009, GAP-010 | P2 |
| Verified history share | WF-007 (Not Covered) | — | Metric absent | REQ-042 | EV-005 | GAP-009 | P2 |

Planning note: successors/handover programme are not an app deliverable; a "someone new at the bench working like the old hand" test (Santa) is offline.

### Cross-cutting (all problems)

| Requirement / capability | State and rationale | Requirement IDs | Evidence IDs | Gap / question IDs | Priority |
| --- | --- | --- | --- | --- | --- |
| Roles-only, no individual data | **Contradictory** — worker list with ID, years, language | REQ-045 | EV-008 | GAP-004 | P1 |
| Near-miss notes left out | **Contradictory** — present | REQ-054 | EV-009, EV-024 | GAP-005 | P2 |
| Hall-level reports | Fully — no names, hall × month | REQ-035 | EV-005 | GAP-014 | — |
| Small-cell suppression | **Contradictory** — counts 0–3 shown | REQ-036 | EV-005, EV-030 | GAP-008 | P2 |
| Weekly snapshots | Not Covered | REQ-037 | EV-005 | GAP-009 | P2 |
| English-only | **Contradictory** | REQ-034 | EV-014, EV-019 | GAP-006 | P1 |
| Personal login | Not Covered — role dropdown | REQ-044 | EV-012 | GAP-012 | P2 |
| No core write / Hollow read-only / synthetic data | Fully (browser-visible scope) | REQ-030, 047, 049 | EV-001, EV-025 | GAP-015 | P3 |
| IT logs, export approval, Council, launch, stop | Not Verifiable (organisational) | REQ-043, 046, 048, 050, 052, 053 | — | GAP-016, OQ-008 | P2 |

Not assumed implemented merely because no violation was seen: privacy, permissions and logging need backend and IT evidence.

## 3. Gap → problem index

Legend: ● direct business impact · ○ indirect impact/dependency. "Cross" = cross-cutting.

| Gap ID | Title | PRB-001 | PRB-002 | PRB-003 | PRB-004 | Cross | Priority (confidence) |
| --- | --- | :---: | :---: | :---: | :---: | :---: | --- |
| GAP-001 | Technician verification / roles | ● | | | ○ | | P1 (High) |
| GAP-002 | Printed card content | ● | | | | | P1 (High) |
| GAP-003 | Safety vs plain; Stop Card | ● | | | | | P1 (High) |
| GAP-004 | Worker-level data | | | | | ● | P1 (High) |
| GAP-005 | Near-miss notes scope | ○ | | | | ● | P2 (High) |
| GAP-006 | Languages / stale translation | ● | | ○ | | | P1 (Medium) |
| GAP-007 | Change strip, Walk, handover | ○ | | ● | | | P1 (High) |
| GAP-008 | Small-cell suppression | | | | | ● | P2 (High) |
| GAP-009 | Metrics and snapshots | ● | ● | | ● | | P2 (High) |
| GAP-010 | Bench sessions and tally | ○ | ● | | ● | | P1 (High) |
| GAP-011 | Pull, triggers, spares, lead list | ● | | | | | P2 (High) |
| GAP-012 | Personal login | | | | | ● | P2 (High) |
| GAP-013 | Hollow link and flags | ○ | | | | | P3 (High) |
| GAP-014 | Role gating vs page text | | | | | ● | P2 (High) |
| GAP-015 | 404 favicon, third-party fonts | | | | | ● | P3 (High) |
| GAP-016 | Offline conditions unverified | ○ | ○ | ○ | ○ | ● | P2 (n/a) |
| GAP-017 | Undocumented scope (six halls, binder) | | ○ | | | ● | P2 (High) |
| GAP-018 | Replacement confirmed without print | ● | | | | | P2 (Medium) |

Dependencies: GAP-001 gates GAP-002 (verified date/role need a verifier), GAP-003 and GAP-007 (strip/Walk are built from *verified* revisions). GAP-010 depends on GAP-001 (Draft → verified).

## 4. Work plan

### 4.1 Work packages

Effort is indicative (S/M/L) with **low confidence**: it assumes a small team, the existing front-end stack and no backend integration; it is not a commitment.

| WP ID | Work package / deliverable | Gaps addressed | Problems | Depends on | Open questions / decisions first | Indicative effort |
| --- | --- | --- | --- | --- | --- | --- |
| WP-001 | Scope and role decisions recorded in `decisions.md` (role mapping, run-check definition, safety-list owner, keep/cut of six halls, workers, near-miss notes, binder) | GAP-005 (decision), GAP-017, GAP-016 (tracking) | All | — | OQ-001, 002, 003, 010 | S |
| WP-002 | Trust model: technician access, verify-step with verifier role in history, role gating aligned with page text, login plan | GAP-001, GAP-012, GAP-014 | PRB-001, PRB-004, Cross | WP-001 | OQ-001, 002 | M |
| WP-003 | Printed card content and language handling (large code, verified date/role, blame-free line; re-read flag on translations) | GAP-002, GAP-006 | PRB-001 | WP-002 | OQ-004 | M |
| WP-004 | Safety loop: classification, conditional STOP, printed Stop Card, lead pull, spares log, handover list view, print evidence on replacement | GAP-003, GAP-011, GAP-018 | PRB-001 | WP-001, WP-002 | OQ-003 | M–L |
| WP-005 | Privacy hardening: remove worker-level data, apply Council cell floor, (cut or Council-take near-miss notes) | GAP-004, GAP-005, GAP-008 | Cross | WP-001 | OQ-006, OQ-010 | S–M |
| WP-006 | Paper orientation set: Change strip, First-Hour Walk, lead handover | GAP-007 | PRB-003, PRB-001 | WP-003, WP-004 | — | M |
| WP-007 | Knowledge capture: bench sessions (Draft → LIVE), tally link, Hollow link/flags | GAP-010, GAP-013 | PRB-004, PRB-002, PRB-001 | WP-002, WP-003 | OQ-010 | L |
| WP-008 | Measurement: S2, median days, weekly snapshots, history share, session hours | GAP-009 | PRB-001, 002, 004, Cross | WP-004, WP-007 | OQ-006, OQ-007 | M |
| WP-009 | Verification and polish: offline gates, favicon/fonts, re-audit | GAP-015, GAP-016 | Cross | all | OQ-005, OQ-008 | S |

Every one of the 18 gaps appears: GAP-001 (WP-002), 002 (003), 003 (004), 004 (005), 005 (001, 005), 006 (003), 007 (006), 008 (005), 009 (008), 010 (007), 011 (004), 012 (002), 013 (007), 014 (002), 015 (009), 016 (001, 009), 017 (001), 018 (004). Acceptance checks for each package are in the [gap register](gap-analysis.md#gap-register). Nothing is deferred or out of scope; Year-2 options and S4–S7 are outside the audited baseline.

### 4.2 Sequence

```mermaid
flowchart TD
    classDef crit fill:#f8d0d0,stroke:#c62828,color:#000
    classDef high fill:#fff3c4,stroke:#b58900,color:#000
    classDef dec fill:#dfe9f7,stroke:#1f4e8c,color:#000
    classDef ver fill:#eeeeee,stroke:#777,color:#000
    D1["Decisions: OQ-001, 002, 003, 010"]:::dec --> WP1["WP-001 Scope and role decisions"]:::dec
    WP1 --> WP2["WP-002 Trust model (P1)"]:::crit
    WP1 --> WP4["WP-004 Safety loop (P1/P2)"]:::crit
    WP1 --> WP5["WP-005 Privacy hardening (P1/P2)"]:::crit
    D2["Council floor OQ-006"]:::dec -.-> WP5
    WP2 --> WP3["WP-003 Printed card + languages (P1)"]:::crit
    WP2 --> WP4
    WP3 --> WP6["WP-006 Paper orientation set (P1)"]:::crit
    WP4 --> WP6
    WP2 --> WP7["WP-007 Knowledge capture (P1)"]:::crit
    WP3 --> WP7
    WP4 --> WP8["WP-008 Measurement (P2)"]:::high
    WP7 --> WP8
    WP5 --> WP9["WP-009 Verification and re-audit"]:::ver
    WP6 --> WP9
    WP8 --> WP9
```

WP-002 and WP-005 can proceed in parallel after WP-001; WP-003 and WP-004 can proceed in parallel after WP-002. No cycles.

### 4.3 Expected coverage after each step

All future values below are **conditional projections**, not observed. They use the fixed eligible set from §1.1 (same denominators: 26 / 3 / 2 / 5 / 3 and 37 distinct) and apply each transition once even when an ID serves two problems (REQ-009 and 010 count in both PRB-001 and PRB-004).

| After / work packages | PRB-001 | PRB-002 | PRB-003 | PRB-004 | Cross | Overall (distinct) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Current observed delivery coverage | 34.6% | 33.3% | 0.0% | 20.0% | 0.0% | 27.0% |
| After stage 1 — WP-001, WP-002, WP-003 (projection) | 57.7% | 33.3% | 0.0% | 40.0% | 16.7% | 44.6% |
| After stage 2 — WP-004 (projection) | 76.9% | 33.3% | 0.0% | 40.0% | 16.7% | 58.1% |
| After stage 3 — WP-006 (projection) | 82.7% | 33.3% | 75.0% | 40.0% | 16.7% | 66.2% |
| After stage 4 — WP-007 (projection) | 84.6% | 50.0% | 75.0% | 70.0% | 16.7% | 73.0% |
| After stage 5 — WP-005, WP-008 (projection) | 88.5% | 50.0% | 75.0% | 90.0% | 83.3% | 83.8% |

Overall numerators: 10.0 → 16.5 → 21.5 → 24.5 → 27.0 → 31.0 over 37. WP-009 has no transitions.

**Transition ledger** (partial fixes stay partial; offline outcomes are not projected):

| Stage | WP IDs | Atomic requirement IDs | Current → assumed status | Preconditions / acceptance check |
| --- | --- | --- | --- | --- |
| 1 | WP-002 | REQ-007 | Contradictory → Fully | Technician role can author; allowed roles defined (OQ-001) |
| 1 | WP-002 | REQ-008 | Contradictory → Partially | Run-confirmation step exists; exact check not yet agreed (OQ-002) |
| 1 | WP-002 | REQ-010 | Not Covered → Fully | History shows verifier role |
| 1 | WP-002 | REQ-044 | Not Covered → Partially | App role-from-login ready; IT login itself is offline |
| 1 | WP-003 | REQ-002 | Partially → Fully | Large `Station · Rev` code on print |
| 1 | WP-003 | REQ-003, 004, 005 | Not Covered → Fully | Print shows date, role, blame-free line (needs WP-002 data) |
| 2 | WP-004 | REQ-016, 022, 013 | Partially → Fully | Stop Card produced; spares log; handover list visible to lead role |
| 2 | WP-004 | REQ-017, 019, 020 | Not Covered/Contradictory → Fully | Stop Card prints verbatim; conditional STOP; pull action |
| 2 | WP-004 | REQ-018 | Not Covered → Partially | Classification field built; safety list content is offline (OQ-003) |
| 3 | WP-006 | REQ-014, 031 | Not Covered → Fully | Strip and Walk print from verified revisions |
| 3 | WP-006 | REQ-015, 032 | Not Covered → Partially | Lead check and distribution are partly offline |
| 4 | WP-007 | REQ-026 | Not Covered → Fully | Hall-total session hours in report |
| 4 | WP-007 | REQ-025, 027, 029 | Not Covered → Partially | Draft/session, tally link, Hollow link built; content decisions offline |
| 5 | WP-005 | REQ-036 | Contradictory → Fully | Council floor set; cells under floor hidden |
| 5 | WP-008 | REQ-037, 042 | Not Covered → Fully | Snapshots; verified-history share |
| 5 | WP-008 | REQ-038, 039 | Partially → Fully | Coverage with baseline; median |

Requirements left unchanged in every stage: REQ-011, 028, 040, 051 (Partial); REQ-001, 009, 012, 023, 024 (Fully). Previously excluded Not Verifiable and restrictive IDs stay outside the cohort. Verification or scope decisions (for example resolving REQ-006 or cutting near-miss notes) could change the denominator in a future audit; that is not projected here.

## 5. What this means

- The prototype gives **meaningful functional coverage only for the card-replacement loop** (PRB-001, 34.6%) and a partial measurement aid for questions (PRB-002, 33.3%); PRB-004 is partial at 20.0% via history alone; **PRB-003 has none (0.0%)**. Problem-level summary (functional verdict, 4 unique problems): Partially Covered 3 (75%), Not Covered 1 (25%), Fully 0, Contradictory 0, Not Verifiable 0 — separate from the 54 requirement statistics.
- **Critical contradictions:** technician verification (the core trust rule), mandatory STOP at every station, worker-level data, near-miss notes, English-only vs multi-language. These are bigger risks than the percentage suggests.
- **Beyond the app:** card ownership, October teaching hours, ElfHR placement rule, the safety-station list, Council/IT/Helga gates, and unwritable know-how remain organisational. Success measures lack baselines; functional delivery does not show real-world resolution.
- **Prioritise first:** WP-001 decisions, then WP-002 (trust model) and WP-005 (privacy), then WP-003/004.

## Appendix — Traceability, scope and outcome limitations

| Problem ID | Source locator | Intended outcome | Actors | Requirement/rule IDs | WF/MW IDs | Evidence IDs | Functional verdict | Rationale / residual problem | GAP/OQ IDs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PRB-001 | §1 | Solve stale cards | technician, lead, Quality | REQ-001–024, 029, 038, 039, 051; BR-001, 002, 006 | WF-001–003, 006, MW-002, 003, 006, 007 | EV-003–EV-018 | Partially Covered | Loop works; verification, safety logic, strip missing | GAP-001–003, 006, 007, 011, 013, 018; OQ-001–004, 009 |
| PRB-002 | §2 | Reduce/measure questions | responsible, technician | REQ-027, 028, 040 | WF-004, MW-005 | EV-011, EV-019–EV-022 | Partially Covered | Binder aids; no tally; counts not per newcomer | GAP-009, 010, 017; OQ-007, 010 |
| PRB-003 | §3 | Reduce starting over | lead | REQ-031–033, 041 | MW-004 | — | Not Covered | No walk/strip; welcome offline | GAP-007, 016; OQ-005, 007 |
| PRB-004 | §4 | Preserve know-how | technician, veteran | REQ-009, 010, 025, 026, 042 | WF-005, MW-001 | EV-007, EV-023 | Partially Covered | History only | GAP-001, 009, 010 |
| Cross-cutting | MEAS, COND | Privacy and governance | all | REQ-030, 034–037, 043–050, 052–054 | WF-006–008, MW-007, 008 | EV-005, EV-008, EV-012, EV-025 | Mixed | Contradictions on privacy/language | GAP-004, 005, 008, 012, 014–016; OQ-006, 008 |

- **Unmapped:** no problems, no requirements. **Workflows without a stated problem:** WF-004 and WF-005 (binder Q&A, January review) and WF-008 (role switch) are not in the statement; they were mapped to PRB-002/PRB-004 and Cross-cutting respectively by inference (GAP-017). WF-006 maps to PRB-001 but contradicts the "left out" list. **Inferred opportunities:** none added.
- **Scope decisions needed:** six halls vs Electronics only; worker list; near-miss notes; binder Q&A.
- **Not Covered vs Not Verifiable:** Not Covered = absent after a full route sweep (UI). Not Verifiable = offline, physical or backend items.
- **Data and browser limits:** synthetic data; state in localStorage only; no server behaviour, authentication or access control can be inferred; print observed via emulation; diagrams not render-validated.
- **Outcome measures:** S1, S3, verified history share and S2 have no baseline or target; days-to-card has none by the source's own statement. No ROI, adoption or improvement is claimed from synthetic data.

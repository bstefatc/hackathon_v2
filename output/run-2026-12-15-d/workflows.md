# Workflow documentation — Station-cards prototype vs Bench Guide v3.2 business statement

> **Status.** AI-generated audit (Claude), not reviewed by the team. Run `run-2026-12-15-d`. Companion reports: [requirements-coverage.md](requirements-coverage.md) · [gap-analysis.md](gap-analysis.md) · [problem-to-workflow-coverage.md](problem-to-workflow-coverage.md).

## Audit metadata and scope

- Audit date / run ID: 2026-12-15 / `run-2026-12-15-d`. Earlier outputs (`output/*.md`, `output/run-2026-12-15-b/`, `output/run-2026-12-15-c/`) were left untouched; this run is independent and written to `output/run-2026-12-15-d/`.
- Prototype URL: http://127.0.0.1:8080/ (hash-routed single-page app, title "Station cards · NPE"). Repo at commit `94b2d38` (branch `docs/prototype-coverage-analysis`).
- Requirements source: [`business-statement.md`](../../business-statement.md) (last committed in `b0116e9`; Bench Guide v3.2, status line: proposed by Oleg Kuts, AI-drafted, **not reviewed by the team, not a team decision**). Appendices (`appendices.md`) and `knowledge/` were not used as requirement sources.
- In-scope roles and areas: all four roles in the prototype's "Working as" switcher (Santa/superadmin, Setup technician, Halls administrator, Hall responsible); all 7 top-level routes and every station sub-route reachable from Electronics › Soldering and Electronics › Flashing, plus targeted checks on other halls.
- Exclusions and limitations: see [Exploration reconciliation](#exploration-reconciliation). No backend is visible: all state lives in browser `localStorage` (EV-025). Physical printing, real printers, other browsers/devices and accessibility were not tested. Diagrams were not render-validated (no Mermaid renderer available in this environment).
- Report status: **Complete within stated scope** (UI-only verification; destructive "Remove sheet" action and some per-station variants not exercised).

## Evidence legend and environment

- Browser: Playwright MCP (Chromium) against the URL above. Interactions were through the UI; `window.print` was stubbed in-page (not the prototype) to capture that "Print" fires without opening a dialog; print layout was inspected with print media emulation.
- Roles: the prototype has **no sign-in**; the role is a dropdown. A role switcher does not prove server-side access control (the page itself says "In a working version access goes by role. The prototype has no sign-in.").
- Test data created via the UI (all prefixed `AUDIT TEST`): board-change request R-6, a K-014 revision 3, a K-021 revision 2, one guide question + answer, one near-miss note on K-112, one "Confirmed" click in the January review. **Cleanup:** the in-app **Reset demo** button was used at the end; afterwards the nav showed Cards(6)/Requests(4) and R-6 was gone (EV-032).
- Evidence types (per skill): **Observed**, **Simulated**, **Inferred**, **Missing**, **Not tested**.

## Application inventory

| Screen ID | Role | Route/state | Screen/actions | Review status | Evidence IDs | Limitations |
| --- | --- | --- | --- | --- | --- | --- |
| UI-001 | Santa, Admin | `#/halls` | 6 hall tiles; red bell (open board-change requests) and yellow bell (open guide questions) | Reviewed | EV-001, EV-012 | Hall responsible is redirected to Electronics; Setup technician to Requests |
| UI-002 | Santa, Admin, Hall responsible | `#/hall/1` | Electronics: 9 stations with worker/card counts, "Responsible: <role>", near-miss and guide links, bells | Reviewed | EV-002, EV-017 | Other halls (3 stations each) only list-checked |
| UI-003 | Santa, Admin, Hall resp. | `#/station/3/workers` | Worker list: pseudonymous ID, years of experience, language | Reviewed | EV-008 | Only Soldering opened |
| UI-004 | Santa, Admin, Hall resp. | `#/station/3/cards[/K-nnn]` | Cards grouped by board; status (Current/Needs update), revision, language tabs, Print, Edit/Update, Change history, near-miss form | Reviewed (K-014, K-015 list, K-021, K-112, K-116) | EV-006, EV-007, EV-010, EV-013–EV-015, EV-018, EV-024 | Non-English print not tested |
| UI-005 | Santa, Admin, Hall resp. | `#/station/3/cards/K-nnn/edit` | New-revision form, EN/PL/UK textareas; Save revision n+1 | Reviewed | EV-013, EV-014, EV-018 | |
| UI-006 | Santa, Admin, Hall resp. | `#/station/3/cards/K-nnn/history` | Change history table (when, revision, event, request) | Reviewed | EV-007, EV-018 | |
| UI-007 | Santa, Admin, Hall resp. | `#/station/3/notes` | Near-miss notes list, "Dealt with" | Partially reviewed ("Dealt with" not clicked) | EV-009, EV-024 | Role gating contradicts page text (EV-012) |
| UI-008 | Santa, Admin, Hall resp. | `#/station/3/guide` | Station guide: search, open/closed/printed question groups, new-question form (topic, 3 languages), print sheet, print whole binder, January review link | Reviewed (print stubbed) | EV-011, EV-019–EV-022 | "Print the whole binder" not clicked |
| UI-009 | Santa, Admin, Hall resp. | `#/station/3/guide/27` | Answer form: veteran's answer, "veteran shows this", checking role, read-back tick | Reviewed | EV-020 | "Veteran shows this" tick not exercised |
| UI-010 | Santa, Admin, Hall resp. | `#/station/3/guide/review` | January review: talk form, per-sheet Confirmed / Correct / Remove | Partially reviewed (Confirmed only) | EV-023 | Correct and Remove not exercised (Remove is destructive) |
| UI-011 | Santa, Admin | `#/todo` | "Cards waiting for action": 1 update digital card (STOP hangs), 2 print paper | Reviewed | EV-003, EV-031 | Hall responsible redirected away |
| UI-012 | Santa, Setup technician | `#/requests` | Board-change request form (hall → station → board cascade, reason, STOP tick) and all-requests table with 3-step replacement progress | Reviewed | EV-004, EV-016 | |
| UI-013 | Santa only | `#/report` | Hall × month report: stations with role, open requests with no role, days to paper replaced, notes per month, newcomers' questions New / Already there | Reviewed | EV-005, EV-030 | Other roles redirected |
| UI-014 | All | footer | "Reset demo" button; note "All data is invented" | Reviewed | EV-032 | |

## Workflow catalog

| Workflow ID | Name | Actors | Business problem IDs | Requirement IDs | End-to-end outcome | Evidence IDs |
| --- | --- | --- | --- | --- | --- | --- |
| WF-001 | Board change → STOP card → card update → paper replaced | Setup technician (files), Santa/Admin/Hall resp. (update), anyone (confirm) | PRB-001 | REQ-011, 012, 013, 016, 019, 022, 023, 024 | Request closes when all cards updated and paper confirmed; card returns to Current | EV-004, EV-006, EV-013–EV-016, EV-031 |
| WF-002 | Voluntary revision of a current card | Santa/Admin/Hall resp. | PRB-001 | REQ-007, 008, 009, 023 | New revision saved at once; card put on "paper waiting" list | EV-018 |
| WF-003 | Print a station card | Santa/Admin/Hall resp. | PRB-001 | REQ-001–005 | Browser print of a bare card (title, ID, board, station, revision, steps, print time) | EV-010 |
| WF-004 | Station guide: record question → answer with read-back → print sheet | Hall responsible (per page text), Santa, Admin | PRB-002 (and statement's tally idea) | REQ-028, 040 | Question closes as "answered, to be printed", moves to "Printed: in the binder" | EV-011, EV-019–EV-022 |
| WF-005 | January binder review | Hall responsible, veteran (offline) | PRB-004, PRB-002 | REQ-009, 025 | Each sheet confirmed/corrected/removed; checked date updated | EV-023 |
| WF-006 | Near-miss note about a card | Any viewer; read by "setup technician" | PRB-001 | REQ-051, 054 | Note stored with card + month only | EV-009, EV-024 |
| WF-007 | Hall report review | Santa | Cross-cutting | REQ-035–040, 042 | Hall × month counts; updates live after actions | EV-005, EV-030 |
| WF-008 | Role switch and scoped navigation | All | Cross-cutting | REQ-044, 045 | Navigation and redirects change by role; no authentication | EV-012, EV-017 |

## Workflow details

### WF-001 — Board change → STOP card → card update → paper replaced

- **Business objective and linked problems:** keep cards honest when a board revision changes (PRB-001). Source: statement "Revision seen → re-verify", "Stop Card", "Withdrawal and handover".
- **Actors, trigger and preconditions:** Setup technician ("The mechanic changed a board") files a request; trigger is a board being replaced. Precondition: the STOP card tick (a physical STOP card hung at every position) — the submit button stays hidden until it is ticked (EV-016).
- **Inputs and test data (redacted):** hall Electronics, station Testing, board EL-05 Sensor board, reason "AUDIT TEST: sensor board swapped".
- **Main flow and observed outcome:** (1) Request R-6 created; its 3 cards (K-131..133) show "Updated 0/3, Paper replaced 0/3" and Cards count rose. (2) On a card, "Needs update" banner, **printing is blocked** ("Printing is not available: first update the card for the new board"). (3) Edit → new revision; (4) panel "Print revision 2 and replace the paper card"; (5) tick "STOP card taken down at every position, the new card hangs" then **Confirm replacement**; (6) card Current, request progress 1/1 and 1/1, request Closed, Cards(6)→(5), Requests(4)→(3) (EV-015).
- **Decisions and alternatives/exceptions:** empty hall/station/board → inline "Choose a hall." (EV-016). Empty English instruction → "The English instruction cannot be empty." (EV-013). Confirm without tick → blocked with message (EV-015). Hall responsible / Admin also reach the update form (EV-017).
- **Rules and validations:** STOP card is applied for **every** board change (no safety/plain distinction). English text mandatory. Replacement requires tick. Print is not required before Confirm replacement (K-021 confirmed without printing).
- **Resulting state:** card revision +1, status Current, history rows "Board changed, STOP card hangs" then "Current (paper in place)".
- **Expected vs observed:** statement expects a technician-verified card (station run), a safety/plain split, a printed Stop Card with fixed wording, lead pulling, spare tracking. Observed: attestation ticks only; no verification step; no safety classification; STOP card is physical and not printed by the app; no pull action.
- **Linked IDs:** REQ-011, 012, 013, 016, 017, 018, 019, 020, 021, 022, 023, 024; EV-004, EV-006, EV-007, EV-013–EV-016, EV-031; GAP-001, 003, 006, 011, 018.
- **Limitations and untested branches:** requests R-1 and R-5 partial states only read; another hall's request not created; real STOP-card printing N/A.

```mermaid
flowchart TD
    A[Setup technician: Board replaced + STOP tick - observed] --> B[Cards become Needs update; bell on station and hall - observed]
    B --> C{Print allowed?}
    C -->|No while STOP hangs - observed| D[Update card: new revision - observed]
    D --> E[Print revision and replace paper - print observed, paper offline]
    E --> F{Tick STOP card down + new card hangs}
    F -->|Not ticked| G[Blocked message - observed]
    G --> F
    F -->|Ticked| H[Card Current; request progress updated; request Closed when all done - observed]
    D -. no technician verification step .-> X[Expected, missing: technician runs station; role verified]
    B -. no safety/plain split .-> Y[Expected, missing: plain station stays open]
    classDef miss fill:#f8d0d0,stroke:#c62828,color:#000
    classDef ok fill:#cdeccd,stroke:#2e7d32,color:#000
    class X,Y miss
    class A,B,D,H ok
```
Legend: green = observed; red = expected by the statement but missing.

### WF-002 — Voluntary revision of a current card

- **Objective:** change a live card without a board change (PRB-001). **Actors:** Santa/Admin/Hall resp. (Edit link is available to all three, EV-017). **Trigger:** "Edit" on a Current card (K-014).
- **Flow observed:** form shows "New revision: 3"; English text changed; Save → card page shows replacement panel; history gains "New revision, paper waiting to be replaced"; Cards badge +1 (EV-018). Earlier seeded history for K-014 shows the same pattern.
- **Rules:** same English-required rule; no reason field; no author or role captured; no verification.
- **Expected vs observed:** statement requires a technician to run the station before the card counts as current. Observed: saved revision is created without any verification.
- **Untested:** whether the changed card text was printed; non-English edit.
- **Linked:** REQ-007, 008, 009, 010, 023; EV-018; GAP-001, 002.

```mermaid
flowchart TD
    A[Edit current card] --> B[Type English steps; PL/UK prefilled with old text]
    B --> C[Save revision n+1 - observed]
    C --> D[History: New revision, paper waiting - observed]
    D --> E[Appears on Cards list item 2: print paper - observed]
    C -. missing .-> X[Technician runs station and confirms; verifier role stored]
    classDef miss fill:#f8d0d0,stroke:#c62828,color:#000
    class X miss
```

### WF-003 — Print a station card

- **Objective:** paper card at the bench (PRB-001); the floor has no screens. **Trigger:** "Print card" on a Current card.
- **Observed:** click fires `window.print()` (stubbed to count: 1 call). Print-media screenshot shows a bordered card: title, "K-014 · EL-01 · Soldering · Revision 2", numbered steps, footer "Printed 2026-12-15 19:36. It hangs until a new revision arrives. Take the old card down and throw it away." (EV-010).
- **Missing vs statement:** large revision code, last-verified date, verifier role, "stop and call if it looks wrong" line, safety wording and role to call (except where the step text itself says so, e.g. K-021 step 3).
- **Rules:** print is disabled while a STOP card hangs (EV-006).
- **Linked:** REQ-001–006; EV-010; GAP-002.

```mermaid
flowchart LR
    A[Current card] --> B[Print card - observed]
    B --> C[Browser print dialog - print stubbed in audit]
    C --> D[Card: steps, ID, revision, print time - observed]
    D -.-> E[Missing: verified date, verifier role, blame-free line]
    classDef miss fill:#f8d0d0,stroke:#c62828,color:#000
    class E miss
```

### WF-004 — Station guide: newcomer question → answer → printed sheet

- **Objective:** capture the questions newcomers put to the hall's responsible so the same ones are answered from the binder (PRB-002). Not described in the statement as an app function (see GAP-017).
- **Actors/trigger:** Hall responsible (page text: "Kept by the hall's responsible"); trigger: a newcomer's question.
- **Flow observed:** Search box; "Already in the binder: show the sheet" → message `Counted as "already in the binder"` (and report "Already there" +1, EV-022). New question: Record button disabled while all three language boxes are empty; Polski-only text accepted, other languages "filled by machine translation, simulated in the prototype: for now a copy" (EV-019). Answer form needs: answer in English, checking **role** (5 options), tick "I read the answer back to the veteran, and the veteran confirmed it"; without the tick the save is blocked (EV-020). After save: "closed: print the sheet and the new contents page"; "Print the sheet and contents" → stubbed print, group becomes "Printed: in the binder (4)" (EV-021). Report "New" counts +1.
- **Rules:** no name, shift or time recorded; sheets show "checked by the <role>, <date>".
- **Untested:** "The veteran shows this" tick; "Change the answer"; print whole binder; machine translation (simulated).
- **Linked:** REQ-028, 040, 051; EV-011, 019–022, 030; GAP-009, 017.

```mermaid
flowchart TD
    A[Newcomer asks responsible] --> B{In binder? search - observed}
    B -->|Yes| C[Show sheet; Already there +1 - observed]
    B -->|No| D[Record question; any 1 language - observed]
    D --> E[Open: waiting for veteran]
    E --> F[Offline: responsible asks veteran]
    F --> G[Enter answer + role + read-back tick - observed]
    G --> H[Closed: to be printed]
    H --> I[Print sheet and contents - print stubbed]
    I --> J[Printed: in the binder]
    G -.->|no tick| K[Blocked - observed]
    classDef off fill:#eeeeee,stroke:#777,color:#000
    class F off
```

### WF-005 — January binder review

- **Objective:** yearly confirm/correct/remove of sheets with the veteran (PRB-004 know-how, PRB-002). **Observed:** page lists the sheets with Confirmed / Correct / Remove; clicking Confirmed on the first sheet changed its checked date from 2026-10-07 to 2026-12-15 (EV-023). "Save the talk" with all fields empty gave no visible message and no navigation (outcome not determinable).
- **Untested:** Correct, Remove, saving a talk with text. **Linked:** REQ-009, 025; EV-023; GAP-010.

```mermaid
flowchart LR
    A[Open January review] --> B[Responsible reads sheet aloud; veteran says what is true - offline]
    B --> C{Action}
    C -->|Confirmed| D[Checked date updated - observed]
    C -->|Correct| E[Not tested]
    C -->|Remove| F[Not tested]
    D --> G[Print whole binder - not tested]
```

### WF-006 — Near-miss note about a card

- **Objective:** let anyone flag a card problem without a name (PRB-001). **Observed:** on K-112 "Leave a note" → "Note left. Thank you."; the Notes page lists "2026-12 · K-112 …" with only card and month (EV-024). The note does **not** change the card's status or raise a review task (card stayed Current, to-do unchanged).
- **Role anomaly:** page says "Only the setup technician sees this page" but the Setup technician role is redirected to Requests and Hall responsible/Admin can open it by URL (EV-012).
- **Scope note:** the statement lists anonymous near-miss notes as **left out on purpose** (Eira: can identify a worker on a single station and shift). **Linked:** REQ-054; GAP-005, GAP-014.

```mermaid
flowchart LR
    A[Leave a note on card] --> B[Stored: card + month - observed]
    B --> C[Notes page]
    C -.-> D[Intended reader: setup technician - cannot open page in prototype]
    B -.-> E[No link to card re-verification - missing]
    classDef miss fill:#f8d0d0,stroke:#c62828,color:#000
    classDef bad fill:#e6d4f5,stroke:#6a1b9a,color:#000
    class E miss
    class D bad
```

### WF-007 — Hall report review

- **Observed:** hall × month table; text "No figure per position, shift or elf. Who confirmed a card or left a note is not stored. No minimum group size is set yet: that is for the Elf Works Council to decide." Columns: stations with a role, open requests with no role, **average** days request→paper replaced, notes per month (2026-10..12), newcomers' questions New / Already there, sheets in binders, open questions. Values update after actions (days 2.1/— → 3.2 after test, notes 2026-12: 1→2, New 9→10, Already there 17→18) (EV-005, EV-030).
- **Limits shown by the app:** only questions put to the responsible; fewer new questions is not yet success.
- **Linked:** REQ-035–040, 042; GAP-008, 009.

```mermaid
flowchart LR
    A[Santa opens Report] --> B[Hall x month counts - observed]
    B --> C[Counts of 0-3 visible; no minimum cell size - observed]
    B -.-> D[Missing: weekly snapshots, baseline, verified coverage, median]
    classDef miss fill:#f8d0d0,stroke:#c62828,color:#000
    class D miss
```

### WF-008 — Role switch and scoped navigation

- **Observed matrix (EV-012, EV-017):** Santa: Halls, Cards, Requests, Report ("Superadmin: sees everything"). Setup technician: only Requests; every other route redirects to Requests. Halls administrator: Halls, Cards; Requests and Report redirect to Halls. Hall responsible: only Electronics; Cards, Requests, Report redirect to the Electronics page; `#/hall/2` redirects to Electronics. Direct URLs to notes/guide/cards work for Admin and Hall responsible (not Setup technician).
- **Inference/limit:** enforcement is front-end only; there is no authentication. **Linked:** REQ-044, 045; GAP-012, GAP-014.

```mermaid
flowchart TD
    S[Role dropdown - observed] --> A[Santa: all]
    S --> B[Setup technician: Requests only]
    S --> C[Halls administrator: Halls + Cards]
    S --> D[Hall responsible: Electronics only]
    S -.-> X[Missing: personal login]
    classDef miss fill:#f8d0d0,stroke:#c62828,color:#000
    class X miss
```

## Required but missing workflows

| Missing workflow ID | Name | Business purpose | Actors | Problem / requirement IDs | Expected flow | Missing capability | Evidence IDs / limitation | Gap IDs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| MW-001 | Bench card session (Draft → LIVE) | Capture technician know-how on cards before retirement | Technician + note-taker | PRB-004, PRB-001 / REQ-025, 026, 007, 008 | Session at the bench → Draft card (technician crosses out/signs) → technician runs station → LIVE | Draft state, session record, hall-level hours, technician sign | Absent after exploring cards, edit, history and guide (EV-006, EV-013, EV-018) | GAP-010, GAP-001 |
| MW-002 | Lead pulls a wrong card; Stop Card on hook; spares logged | Stop a wrong card at once | Shift lead, technician | PRB-001 / REQ-016–022 | Lead pulls → Stop Card printed (safety station) → technician replaces → spares logged "unrecovered" | Pull action, printed Stop Card with fixed wording, safety classification, spares log | No pull/withdraw control on card pages (EV-006, EV-010, EV-017) | GAP-003, GAP-011 |
| MW-003 | Handover with Change strip | Next shift gets verified changes | Shift lead | PRB-001 / REQ-014, 015 | Lead checks cards against the strip and swaps stale ones | Change strip, lead handover list | Cards list exists for Admin/Santa only (EV-003, EV-012) | GAP-007, GAP-011 |
| MW-004 | First-Hour Walk and Change strip for arrivals | Orientation on paper for every arrival incl. late starters | Lead, newcomers | PRB-003 / REQ-031, 032 | Print Walk + strip; optional use; nothing logged | Both print products | No such screen or print (EV-001–EV-011) | GAP-007 |
| MW-005 | Tally sorting into routine vs supervised → card steps | Reduce repeat questions | Technician, Halvard (offline) | PRB-002 / REQ-027, 028 | Sorted tally feeds card steps | Tally import/sort; link to card steps | Absent; only guide Q&A (EV-011, EV-019) | GAP-010 |
| MW-006 | Hollow page link and placeholder flags | Read-only source of pages | Technician | PRB-001 / REQ-029 | Link page by hand; fixed rules flag pages | Link and flags | Absent (EV-006, EV-011) | GAP-013 |
| MW-007 | Weekly snapshots and baseline reporting | Measure S2 and days-to-card | Santa/Council | PRB-001 / REQ-037, 038, 039, 042 | Baseline then weeks 1-4 snapshots, medians | Snapshot/baseline/median | Report is live monthly (EV-005, EV-030) | GAP-009 |
| MW-008 | Personal login | Personal IT login, no shared account | All users | Cross / REQ-044 | Sign in → role | Authentication | Role dropdown only (EV-012) | GAP-012 |

## Evidence log

Role abbreviations: S = Santa, T = Setup technician, A = Halls administrator, H = Hall responsible.

| Evidence ID | Role | Route/state | Steps and test data (redacted) | Expected | Actual | Evidence type | Result | Screenshot/link |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| EV-001 | S | `#/halls` | Open URL | Entry point | 6 halls; bells (Electronics 4 and 4); console: favicon 404 | Observed | Pass (minor console error) | — |
| EV-002 | S | `#/hall/1` | Read tile list | Stations with owners | 9 stations, "Responsible: <role>", bells, near-miss/guide links | Observed | Pass | — |
| EV-003 | S | `#/todo` | Read | Handover-style list | 5 cards "update digital card" + 1 "print paper" | Observed | Pass | [EV-031](evidence/EV-031-todo-after-tests.png) (after tests) |
| EV-004 | S | `#/requests` | Read table | Request history | R-1..R-5, 3-step progress, one Closed | Observed | Pass | — |
| EV-005 | S | `#/report` | Read | Hall-level metrics | Hall × month; no names; no minimum group size | Observed | Pass | — |
| EV-006 | S | `…/cards/K-021` | Open card under STOP | Card flagged | "Needs update", print blocked message | Observed | Pass | [EV-006](evidence/EV-006-card-K-021.png) |
| EV-007 | S | `…/K-021/history` | Open history | Revision trail | 2 rows; no verifier/role | Observed | Partial vs statement | — |
| EV-008 | S | `#/station/3/workers` | Read | (not in statement) | 3 workers: ID, years, language | Observed | Scope/privacy concern | — |
| EV-009 | S, A, H | `#/station/3/notes` | Direct URL | Technician-only | Page open for S, A, H | Observed | Fail vs page text | — |
| EV-010 | S | K-014 print | Print card; emulate print media | Full card | Steps/ID/rev/print time only | Observed | Partial | [EV-010](evidence/EV-010-print-media-K-014.png) |
| EV-011 | S | `…/guide` | Read | — | Binder Q&A UI | Observed | Pass | — |
| EV-012 | S,T,A,H | all routes | Switch role; visit 8 routes each | Role-scoped | Matrix in WF-008 | Observed (front-end only) | Partial | — |
| EV-013 | S | `…/K-021/edit` | Clear all text; Save | Validation | "English instruction cannot be empty." | Observed | Pass | — |
| EV-014 | S | `…/K-021/edit` | Change English only; Save rev 2 | New rev prompts re-translation | Saved; **Polski text still the old rev-1 wording** under "Revision 2" | Observed (form re-rendered after first failed save, so cause of carry-over ambiguous) | Fail (stale translation) | — |
| EV-015 | S | K-021 | Confirm w/o tick; tick; Confirm | Guard then close | Blocked then Current; R-2 Closed; counts 6→5, 4→3 | Observed | Pass | — |
| EV-016 | T | `#/requests` | Submit empty; choose Electronics/Testing/EL-05; reason; tick; submit | Validated creation | "Choose a hall."; R-6 created with 3 cards (0/3, 0/3) | Observed | Pass | — |
| EV-017 | S,A,H | cards/hall | Check Edit/Update links; `#/hall/2`, `#/station/10/guide` | Role-appropriate | Edit/Update for all three; H redirected to Electronics | Observed | Partial | — |
| EV-018 | S | `…/K-014/edit` | Change English; Save rev 3 | Verified revision | Rev 3 saved; history "New revision, paper waiting"; Cards +1 | Observed | Partial (no verification) | — |
| EV-019 | S | guide | Empty submit (disabled); Polski-only question | Validation | Disabled button; saved; others "filled by machine translation, simulated" | Observed + Simulated | Pass | — |
| EV-020 | S | guide/27 | Save w/o read-back tick; tick and save | Guard | Blocked; then saved | Observed | Pass | — |
| EV-021 | S | guide | Print sheet and contents (print stubbed) | Print | print called once; group Printed (4) | Observed | Pass | — |
| EV-022 | S | guide | "Already in the binder: show the sheet" | Counted | Message and report Already there +1 | Observed | Pass | — |
| EV-023 | S | guide/review | Save empty talk; Confirmed on sheet 1 | Review | No message for empty save; date → 2026-12-15 | Observed | Partial | — |
| EV-024 | S | K-112 note | Leave note; open Notes | Anonymous note | Stored with card+month; no card status change | Observed | Pass/limit | — |
| EV-025 | S | reload | Reload; inspect storage and network | Persistence | State retained; keys `npe-cardflow-*` in localStorage; only static/font requests | Observed | UI-level persistence only | — |
| EV-030 | S | `#/report` | After tests | Live metrics | Days 3.2; notes 2; New 10; Already 18 | Observed | Pass | [EV-030](evidence/EV-030-report-after-tests.png) |
| EV-031 | S | `#/todo` | After tests | Updated list | Cards(9) with R-6 and K-014 | Observed | Pass | [EV-031](evidence/EV-031-todo-after-tests.png) |
| EV-032 | S | Reset demo | Click | State restored | Cards(6), Requests(4), R-6 gone | Observed | Pass | — |

## Exploration reconciliation

- **Reviewed:** UI-001–UI-006, UI-008, UI-009, UI-011–UI-014 for Santa; role gating for all four roles on 8 routes.
- **Partially reviewed:** UI-007 (Dealt with not clicked), UI-010 (Correct/Remove not exercised), UI-002/UI-003/UI-004 (only Electronics; other halls list-checked), UI-008 (print whole binder not clicked).
- **Blocked / not testable:** physical printing; real authentication; backend persistence and server-side permissions; non-English print output.
- **Not reviewed:** mobile/tablet layouts, accessibility, other browsers.
- **Untested branches:** Remove sheet (destructive), "veteran shows this" path, Change the answer, non-English card print, requests across other halls.
- **Test data and cleanup:** see Evidence legend; Reset demo performed (EV-032). Two earlier-run directories were not modified.

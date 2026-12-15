# Gap analysis — Bench Guide v3.2 business statement vs station-cards prototype

> **Status.** AI-generated audit, not reviewed by the team. Companion reports: [workflows.md](workflows.md) · [requirements-coverage.md](requirements-coverage.md) · [problem-to-workflow-coverage.md](problem-to-workflow-coverage.md).

## Audit metadata and scope

- Audit date / run ID: 2026-12-15 / `run-2026-12-15-d`
- Prototype URL: http://127.0.0.1:8080/ (commit `94b2d38`)
- Requirements sources and revisions: [`business-statement.md`](../../business-statement.md) (`b0116e9`; proposed by Oleg Kuts, AI-drafted, not team-reviewed, not a decision)
- In-scope roles and areas: Santa, Setup technician, Halls administrator, Hall responsible; all reachable routes
- Exclusions and limitations: UI-only; localStorage state, no authentication or backend; physical print untested; Mermaid not render-validated
- Report status: **Complete within stated scope**

## Executive summary

- **Workflows:** 8 observed (WF-001…WF-008) plus 8 required-but-missing (MW-001…MW-008). The main prototype journey — a board change leading to STOP card, updated card, printed paper and a closed request (WF-001) — **can be completed end to end** and persists in the browser (EV-015, EV-025). Station-guide Q&A (WF-004) also completes. The statement's other journeys (bench card session, pull-a-card, handover with Change strip, First-Hour Walk) cannot be done.
- **Requirements coverage (54 atomic):** Fully Covered 9 (16.7%), Partially 10 (18.5%), Not Covered 18 (33.3%), Contradictory 8 (14.8%), Not Verifiable 9 (16.7%). Fully covered rate **16.7%**. Weighted application delivery coverage on the eligible subset is 27.0% (10.0 / 37; see problem report).
- **Biggest finding:** the prototype is a good model of the *card-replacement-after-board-change* loop, but it **contradicts the statement's core trust rule** (a card is current only after a technician has run the station): the technician role cannot even open cards while other roles can publish revisions (GAP-001). It also contradicts two privacy conditions (worker-level data, near-miss notes) and ships stale translations silently (GAP-006).
- **Critical/high gaps:** no P0. P1: GAP-001, 002, 003, 004, 006, 007, 010 (7 gaps). P2: 9. P3: 2 (18 gaps in total). GAP-016 is a verification limitation rather than a functional gap, and GAP-005 and GAP-017 are scope discrepancies.
- **Limitations:** no backend or authentication to test; role gating is front-end only; printing observed via print media emulation and a stubbed `window.print`; offline/organisational conditions (Council, IT, Helga, launch preconditions) cannot be verified in a browser.
- **Next steps (in order):** decide the scope questions (OQ-001, OQ-002, OQ-003, OQ-010), then fix the role/verification model and printed card content, then safety/Stop Card handling, then the paper orientation set and bench sessions, then metrics; finally re-audit the unverified items.

## Priority criteria and gap types

Priorities P0–P3 and confidence (High/Medium/Low) per the skill's [assessment method](../../.claude/skills/prototype-workflow-audit/references/assessment-method.md): P0 core process blocked / severe evidenced impact; P1 major required capability or rule missing/conflicting; P2 localized issue or incomplete alternate path; P3 minor. Gap types used: **Functional gap**, **Rule contradiction**, **Privacy/compliance**, **Scope discrepancy**, **Verification limitation**, **UX/consistency**.

## Gap register

| Gap ID | Type | Priority | Confidence | Problem / requirement IDs | Workflow IDs | Expected | Observed / evidence IDs | Business impact | Recommendation | Proposed acceptance check | Suggested owner role |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| GAP-001 | Rule contradiction | P1 | High (UI) | PRB-001 / REQ-007, 008, 010, 021 | WF-001, WF-002, WF-008 | Technician authors and verifies cards; card current only after station run; verifier role stored; only technician replaces at safety stations | Technician role cannot open cards (EV-012); Admin/Hall resp./Santa edit (EV-017); card becomes Current without a run check (EV-014, EV-015, EV-018); history has no role (EV-007) | The statement's "stale card" root cause (nobody checks before it goes up) is reproduced by the tool | Decide who may verify (OQ-001, OQ-002); add a verify step with verifier role to every new revision; give the technician role card access; restrict safety-station replacement | As technician, a saved revision stays "unverified" until a run-confirmation by an allowed role; history shows role; Admin cannot make it Current | Product owner + Quality + technicians |
| GAP-002 | Functional gap | P1 | High | PRB-001 / REQ-002–005 | WF-003 | Printed card with large `ST-07 · Rev C`, last-verified date, verifier role, blame-free line, safety wording | Print shows ID/revision small, print time only (EV-010) | The bench paper cannot show whether it is verified; pen-fix era problem persists | Add fields to the print layout; add the fixed blame-free sentence | Print preview of three cards shows all five elements | Product owner |
| GAP-003 | Rule contradiction / functional gap | P1 | High | PRB-001 / REQ-016–019 | WF-001, MW-002 | Safety vs plain classification; unclassified stations blocked; plain stations stay open; printed Stop Card with fixed wording | STOP tick mandatory for every request (EV-016, EV-004); no classification field (EV-002); STOP card is physical, not produced (EV-006) | Plain stations close unnecessarily (October capacity) while safety logic is not encoded | Add a station classification owned by technicians + Quality; make STOP conditional; print Stop Card | Plain-station request can be filed without STOP; safety-station request prints Stop Card text verbatim | Quality + product owner |
| GAP-004 | Privacy/compliance | P1 | High | Cross-cutting / REQ-045 | WF-008 | Roles only; nothing about an individual elf (Eira's conditions) | Workers page lists ELF-nnnn, years of experience, language per station (EV-008) | Council condition risk; "counts of who can run a station" is listed as left out | Remove worker-level data or replace by hall-level language need; seek Council view | No screen shows a per-person row; language need shown only as station-level set | Privacy lead (Council liaison) |
| GAP-005 | Scope discrepancy | P2 | High | Cross-cutting / REQ-054 | WF-006 | Near-miss notes left out on purpose | Notes on every card and per station, with a Notes page (EV-009, EV-024) | Council could object; single station+shift can identify a worker | Scope decision: remove from pilot or take to Council | Decision recorded in `decisions.md`; feature removed or flagged | Product owner / team |
| GAP-006 | Functional gap | P1 | Medium (carry-over cause ambiguous) | PRB-001 / REQ-034 | WF-002, WF-004 | English-only pilot; any translation read by someone who knows the language and station | Cards offered in EN/PL/UK; after editing English only, the Polski text of rev 1 stayed under "Revision 2" (EV-014); guide translation is a simulated copy (EV-019) | A stale instruction in another language is printed under a current revision — the exact stale-card harm | Either restrict to English or force re-translation/flagging when English changes | Changing English marks other languages "needs re-read" and blocks print of them | Product owner + hall leads |
| GAP-007 | Functional gap | P1 | High | PRB-003, PRB-001 / REQ-013–015, 031, 032 | MW-003, MW-004 | Change strip, First-Hour Walk, lead handover list | None exist (EV-001–EV-011); to-do list hidden from Hall responsible (EV-012) | Moved returners and late starters get nothing; PRB-003 has no delivery | Build Change strip, Walk and lead handover list from verified revisions | Print of a Walk and a strip for Electronics from verified revisions | Product owner |
| GAP-008 | Privacy/compliance | P2 | High | Cross-cutting / REQ-036 | WF-007 | Cells under 5 and single-person units hidden | Counts of 0–3 visible; app says no minimum set (EV-005, EV-030) | Small counts can identify a station/shift | Implement suppression once the Council sets the floor (OQ-006) | A cell with 3 shows "<5" | Product owner |
| GAP-009 | Functional gap | P2 | High | PRB-001, PRB-002, PRB-004 / REQ-026, 037–040, 042 | WF-007, MW-007 | S2 coverage, median days, weekly snapshots, baseline, verified-history share, session hours | Average days, notes count, question counts only (EV-005) | Success cannot be measured as promised | Add baseline/snapshot mechanism and listed metrics | Report shows S2 and median for a baseline week and weeks 1–4 | Product owner / analyst |
| GAP-010 | Functional gap | P1 | High | PRB-004, PRB-002 / REQ-025–028 | MW-001, MW-005 | Bench card sessions with Draft state; tally sorted into card steps | Absent (EV-006, EV-013, EV-018) | PRB-004 ("preserve") has 1 of 5 eligible items partially served | Add Draft → LIVE session flow and tally linkage | A session produces a Draft card that a technician signs | Product owner |
| GAP-011 | Functional gap | P2 | High | PRB-001 / REQ-011, 013, 020, 022 | WF-001, MW-002 | Lead can pull; "revision seen" trigger; spares log; lead's handover list | No pull action; trigger only via board replacement; no spares log; Hall resp. cannot see Cards (EV-006, EV-012, EV-016) | A wrong card cannot be pulled in the app | Add pull and spares log; lead role view | Lead role pulls a card; card shows Stop Card pending | Product owner |
| GAP-012 | Functional gap | P2 (P1 before real elves) | High | Cross-cutting / REQ-044 | WF-008, MW-008 | Personal IT login | Role dropdown; anyone can choose Santa (EV-012) | Violates Pip's "no shared account" condition for the pilot; acceptable for a demo | Plan IT login integration; show role per user | Two users with distinct logins have distinct roles | IT |
| GAP-013 | Functional gap | P3 | High | PRB-001 / REQ-029 | MW-006 | Hollow page link and placeholder flags | Absent (EV-006, EV-011) | Wiki mismatch stays invisible | Optional link + fixed-rule flags | A card can reference a Hollow URL; placeholder pages flagged | Product owner |
| GAP-014 | UX/consistency | P2 | High | Cross-cutting / REQ-035, 054 | WF-006, WF-008 | Page text "Only the setup technician sees this page"; report says who confirmed is not stored | Setup technician cannot open Notes; Admin/Hall resp. can (EV-009, EV-012); guide sheets store checking **role** (EV-020) while report says not stored | Misleading privacy promises | Align role gating with page text and reword | Each role sees what its banner says | Product owner |
| GAP-015 | UX/consistency | P3 | High | Cross-cutting / REQ-030, 049 | — | No external calls | `favicon.ico` 404 console error; fonts from Google Fonts (EV-001, EV-025) | Minor; third-party request from a hall PC | Self-host fonts, add favicon | No console errors; no third-party requests | Developer |
| GAP-016 | Verification limitation | P2 | — | REQ-006, 033, 041, 043, 046, 048, 050, 052, 053 | — | Organisational/offline conditions evidenced | Not testable in a browser | Pilot cannot start without them | Track as decisions/checklist; verify outside the app | Written records for each | Team lead |
| GAP-017 | Scope discrepancy | P2 | High | Cross-cutting | WF-004, WF-005, WF-008 | Pilot: one Electronics hall; features described in the statement | Six halls, station guide/binder Q&A, January review, workers list, board-change request console are not in the statement (EV-001, EV-008, EV-011) | Risk of demoing unreviewed scope | Decide keep/cut (OQ-010); update the statement accordingly | Decision recorded | Team |
| GAP-018 | Functional gap | P2 | Medium | PRB-001 / REQ-024, 016 | WF-001 | Paper replacement verified | "Confirm replacement" accepts a tick without print; no who/when evidence (EV-015) | Request closes on an attestation only | Optionally require print event; record verifier role | Cannot close request without print event | Product owner |

## Open questions

| Question ID | Question | Reason / impact | Related IDs | Suggested decision-maker |
| --- | --- | --- | --- | --- |
| OQ-001 | How do the prototype roles (Santa, Setup technician, Halls administrator, Hall responsible) map to technician, shift lead, Quality? | Drives GAP-001, 011 | REQ-007, 021 | Team |
| OQ-002 | What exactly is the "station-run check" and who confirms it? | BR-001 cannot be tested without it | REQ-008 | Technicians + Quality |
| OQ-003 | Who produces the safety-station list and when? | Needed for GAP-003 and launch | REQ-018, 052 | Quality, Santa |
| OQ-004 | Print trial: is the card legible with gloves, large code? | REQ-006 | GAP-002 | Technicians |
| OQ-005 | How are spoken practices (returner welcome, December check) confirmed? | Offline verification | REQ-033, 043 | Team |
| OQ-006 | What minimum cell size will the Council set? | GAP-008 | REQ-036 | Elf Works Council |
| OQ-007 | Who collects S1/S3 observations? | Neutral observer undecided | REQ-040, 041 | Team + Council |
| OQ-008 | Status of Council review, IT logging default, Helga's view, launch preconditions | GAP-016 | REQ-046–053 | Team, IT |
| OQ-009 | Who owns the cards, and what do the station records need to show to decide? | Card ownership evidence | REQ-051 | Mrs. Claus (decision), team |
| OQ-010 | Keep or cut: six halls, workers list, near-miss notes, binder Q&A | GAP-004, 005, 017 | REQ-045, 054 | Team |

## Recommended resolution and verification sequence

1. **Decisions first (no build):** OQ-001, 002, 003, 010 and the privacy scope (GAP-004, 005); record in `decisions.md`.
2. **Trust model (P1):** GAP-001, 002, 006 — role-correct verification, printed card content, language handling.
3. **Safety loop (P1/P2):** GAP-003, 011, 018.
4. **Paper set and knowledge capture (P1):** GAP-007, 010, then GAP-013.
5. **Measurement and privacy hardening (P2):** GAP-008, 009, 012, 014, 015.
6. **Verify:** re-run this audit; close GAP-016 with written evidence.

Effort estimates are deliberately not given here; see the indicative sizing and assumptions in the problem report's work plan.

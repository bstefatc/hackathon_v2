---
artifact: opportunity-tree
version: "1.0"
created: 2026-12-12
status: draft
---

# Opportunity Solution Tree: Elf onboarding and knowledge (Challenge F)

> Skill: `define-opportunity-tree` (template `references/TEMPLATE.md`). AI draft, not approved. Approver: PENDING (Gate A).
> **Stable IDs:** `OUT-`, `OPP-`, `SOL-`, `EXP-`. Every MVP item in `deliverables/02-technical-solution-overview.md` must cite a `SOL-01x` node here, and every SOL node traces to an OPP and to a Business Statement hypothesis/metric. Do not renumber; add new IDs at the end.
> Labels and citations as in `deliverables/01-business-statement.md`. Customer counts = distinct people, from `discovery/synthesis.md` §2. "D" = derived only (no transcript in repo). All respondents are chat-simulated personas with no memory across chats [A-054].
> **Chosen path:** OUT-01 → OPP-01 + OPP-02 (+ OPP-03 hall-level only, OPP-06 measurement) → **SOL-01 Bench Answers** → EXP-01..EXP-10. Marked ★.
> **v0.2 update (2026-12-12):** metric and experiment definitions re-pointed to Business Statement v0.2 (M1 redefined; M2c, M4, EXP-10, dated K1–K5 added). Node IDs unchanged. See `discovery/revision-log-business-statement.md`.

## Desired Outcome

**Sponsor outcome (OUT-00, FACT, brief §9):** "By next October, a new seasonal elf should be able to work without a veteran at their elbow in half the time it takes today, and a returning elf from their first day, without taking more of our veterans' December. And when our long-serving elves retire, what they know shouldn't retire with them." [S-001: brief.md §9]

**Team's measurable outcome (★ OUT-01, our reading, A-042):**
- **Outcome Statement:** halve the Electronics hall's *paper-safe questions per newcomer in weeks 1–4* (M1: one number per intake; denominator fixed at the week-1 hall newcomer headcount; categories frozen pre-season), with hands-on asking not falling (M2a), no withdrawn card up beyond one shift (M2b), legacy cards agreeing on spot-check (M2c) and hall output/overtime not worse than Season 2026 (M4).
- **Current State:** UNKNOWN. Needs a week-dated Season 2026 tally by 31 Jan 2027 [EXP-02]; otherwise M1 is a directional within-season station-group contrast [A-059].
- **Target State:** ≤50% of baseline.
- **Timeframe:** Oct–Dec 2027 intake.
- **Owner:** Bram (Workshops), with the pilot hall. Measurement design: Works Council.

### Why This Outcome Matters
- It is the part of §9 that paper can safely address.
- It protects the safety-first criterion [E-198].
- It can be measured without tracking any elf [E-260].
- It does **not** claim total time-to-independence (Business Statement, decision D3).

## Visual Tree

```mermaid
flowchart TD
  OUT00["OUT-00 Brief §9 target (sponsor)"] --> OUT01["★ OUT-01 Halve paper-safe questions per newcomer, weeks 1-4 (Electronics, Oct 2027 intake)"]
  OUT01 --> OPP01["★ OPP-01 No trusted answer at the spot → newcomers interrupt the veteran (5 people)"]
  OUT01 --> OPP02["★ OPP-02 Guidance unowned, undated, not withdrawn on change (2 observed + 3 do not know)"]
  OUT01 --> OPP03["◐ OPP-03 Moved returners start over on 'where everything is' (3 people)"]
  OUT01 --> OPP04["OPP-04 Veterans' teaching time unplanned and uncounted (4 people)"]
  OUT01 --> OPP05["OPP-05 Retirement-exposed know-how, no successor route (hall-level figure)"]
  OUT01 --> OPP06["★ OPP-06 Nobody can show progress without tracking elves (6 people)"]
  OPP01 --> SOL01["★ SOL-01 Bench Answers"]
  OPP02 --> SOL01
  OPP03 --> SOL01d["★ SOL-01d 'Different in this hall' side"]
  OPP06 --> SOL01g["★ SOL-01g Hall-level M1 view (one number per intake)"]
  OPP02 --> SOL02["✗ SOL-02 SKCC change-first back office (centre)"]
  OPP01 --> SOL06["✗ SOL-06 Ask-the-station chatbot / kiosk / phone"]
  OPP03 --> SOL04["✗ SOL-04 Placement / returner flag"]
  OPP03 --> SOL09["○ SOL-09 Voluntary spoken question (no software)"]
  OPP04 --> SOL07["✗ SOL-07 Teaching-capacity visibility"]
  OPP05 --> SOL05["◌ SOL-05 Veteran capture studio (AI interviewer)"]
  SOL01 --> EXP01["EXP-01 Veteran sort of top questions (kill <50%)"]
  SOL01 --> EXP03["EXP-03 Synthetic-fixture eval + model-off"]
  SOL01 --> EXP05["EXP-05 Mock-bench read test"]
  SOL01 --> EXP06["EXP-06 Owner with October pull authority"]
  SOL01 --> EXP09["EXP-09 Withdrawal drill"]
  SOL01g --> EXP02["EXP-02 Week-dated tally baseline"]
  SOL01g --> EXP04["EXP-04 Council written design"]
  SOL01 --> EXP07["EXP-07 Electronics pilot M1-M4"]
  SOL01 --> EXP10["EXP-10 Legacy-card audit (pilot precondition)"]
  SOL01d --> EXP08["EXP-08 Returner sheet content (Mira)"]
```
Legend: ★ chosen · ◐ partly (hall-level only) · ○ recommended practice, not built · ◌ parked · ✗ rejected.

## Opportunity Branches

### ★ OPP-01: "I can't find a trusted answer at my station, so I ask (or wait for) the veteran"
**Problem refs:** P-05, P-14 [S-024]. **Customers:** 5 direct (Halvard, Mira, Santa, Pip, Bram [group]); 1 seasonal elf. **Impact:** High. **Confidence:** Medium (one tally, unseen).
**Evidence:**
- Tally: ~1,100 marks, ~25 questions ≈ 70%, every year (one technician's benches) [E-003, E-019].
- Santa heard a repeat question; nobody knew where the answer lived [E-087].
- No screens at benches; phones in lockers; Hollow unused on the floor [E-010, E-046, E-069].
- "Mostly they pick me, because I'm quicker than reading." [S-006: HAL-1 T02]

### ★ OPP-02: "The paper that exists may be wrong and nobody will take it down"
**Problem ref:** P-06. **Customers:** 2 on observed practice (Halvard, Bram) + 3 who could not name an owner (Santa, Tove [group], Mrs. Claus [group]); Pip speaks to Hollow pages only and is not counted here (v0.2); 0 seasonal elves. **Impact:** High (safety). **Confidence:** Medium on "no owner"; Low on harm (one unlogged near miss, told once [E-011]).
**Evidence:**
- "Nobody keeps a list of the cards" [E-247].
- "A card can look right and be wrong." [E-256]
- Out-of-date cards found only when followed [E-179].
- No known revision sign-off [E-257].
- No owner known [E-234, E-129, E-193].

### ◐ OPP-03: "I've worked here before, but in this hall I start from zero"
**Problem refs:** P-03, P-04. **Customers:** 3 direct (Saga, Bram, Mira); 1 seasonal elf. **Impact:** Medium. **Confidence:** Low (share of moved returners UNKNOWN; one returner heard).
**Evidence:**
- Mira needed help anew in Wrapping [E-052].
- "Nobody asked me where I'd worked before." [E-044]
- ElfHR assigns by start date and availability [E-023].
**Scope:** hall-level content only. Anything per elf is out (Council) [E-123, E-079].

### OPP-04: "My best people turn into teachers, and nobody counts it"
**Problem ref:** P-07. **Customers:** 4 (Bram, Halvard; Edwin [group], Saga on "no figure"). **Impact:** High. **Confidence:** Low on size.
**Evidence:**
- Six learners at once [E-008].
- Teaching not on the roster [E-238].
- No plan for teaching hours [E-227].
- Overtime link "a claim" [E-132].
**Addressed indirectly** by SOL-01 (fewer repeat look-ups). Not measured in minutes.

### OPP-05: "When long-serving elves retire, what they know goes with them"
**Problem ref:** P-12. **Customers:** hall-level figure from Elf People (Saga, ElfHR) plus Bram ("old hands" [S-006: BRA-1 T05]); no individual attribution (C-13 / E-206, v0.2). **Impact:** High, long-term. **Confidence:** Medium on exposure (9 of 14 eligible, Elf People figure [E-032]); Low on any fix.
**Addressed partly** by SOL-01a (stable answers in the veteran's own words). Tacit skill is out of scope [E-181].

### ★ OPP-06: "Nobody can show elves learn faster without watching individuals"
**Problem ref:** P-11. **Customers:** 6 direct (Bram, Halvard, Saga, Juno [group], Pip, Mira). **Impact:** High (§9 requires a measure). **Confidence:** Medium on the constraint.
**Evidence:**
- Nobody measures time to work alone [S-001 §9].
- Hall-level measures are fine under the agreement (Eira's account) [E-260].
- Per-elf records are a no [E-077, E-177].

**Parked opportunities (not in this tree's scope):**
- OPP-07 peer translation (P-08).
- OPP-08 generic classroom (P-01/02, Elf People's domain).
- OPP-09 incident and near-miss review (P-10).
- OPP-10 LISTA succession (P-15).
- OPP-11 departments outside the halls (P-13).

## Solutions

### ★ SOL-01 Bench Answers (chosen; scored 30/35 in `option-assessment.md` §1)
Components (MVP items in the Technical Solution Overview map here):

| ID | Component | Serves | BS link |
|---|---|---|---|
| SOL-01a | Recurring-question list (from the veteran's tally) plus capture of the veteran's answer in their own words, at the station | OPP-01, OPP-05 | Hypothesis; M1 |
| SOL-01b | AI draft of card text that quotes the veteran's answer; deterministic paper-vs-person rules after the model (model can only move items toward "ask a person"); **all board-revision items default to "ask a person"** (D2) | OPP-01, OPP-02 | Hypothesis; M2a; safety |
| SOL-01c | Station-experienced role confirms; dated exact-spot card PDF showing a role plus physical find-point, no personal names [E-245, E-259] | OPP-01, OPP-02 | Hypothesis |
| SOL-01d | Two-sided first-morning sheet; back side "different in this hall" | OPP-01, OPP-03 | Hypothesis; M3 |
| SOL-01e | Same-day withdrawal cascade (card → sheet line) plus take-down list with tick-off; open alert until closed | OPP-02 | M2b, M2c; kill K4; EXP-10 |
| SOL-01f | Conflict flags against Hollow pages and 2022 slides (back office only) | OPP-02 | Hypothesis (quality) |
| SOL-01g | Hall-level M1/M2a figure (one number per intake, fixed week-1 denominator) from an unnamed category tally; small-cell suppression; **no elf table in the schema** | OPP-06 | M1, M2a |
| SOL-01h | Model-off mode for every step; failure suite (missed item, ungrounded step, hands-on to paper, PII before network, prompt injection, model-off, open take-down) | all | Validation stage 0 |

- **Effort:** M (hackathon slice: synthetic data only).
- **Riskiest assumptions:** A-044 (paper-safe share, marks-weighted, post-D2), A-046 (paper read), A-045 (October owner), A-048/A-058 (tally design, frozen categories), A-057 (benefit size).

### Rejected or parked alternatives

| ID | Solution | Opp | Status | Why (evidence) |
|---|---|---|---|---|
| SOL-02 | SKCC: change-first hall-office back office (prior proposal) | OPP-02 | ✗ as centre; withdrawal backbone absorbed into SOL-01e | Its primary user (a hall card role) does not exist [E-247, E-234]; it measures tool hygiene, not learning [S-062 §5.1] |
| SOL-03 | First-Morning Pack alone | OPP-01 | Superseded by SOL-01 | Same core, no withdrawal backbone or hall metric |
| SOL-04 | Returner placement / previous-hall flag to leads | OPP-03 | ✗ | Roster change needs consultation, not mid-season [E-079]; a flag is an individual record [E-123] |
| SOL-05 | Retiring-veteran capture studio (AI interviewer, recordings) | OPP-05 | ◌ parked | Recording needs Council agreement [E-081]; "A document existing wouldn't convince me" [E-088]; transfer proof = individual assessment [E-125] |
| SOL-06 | Ask-the-station chatbot / kiosk / phone page | OPP-01 | ✗ | No screens, phones in lockers [E-010, E-046]; read logs refused [E-151 D] |
| SOL-07 | Hall teaching-capacity visibility | OPP-04 | ✗ | Per-elf time logging is "one step from a list of names" [E-085]; measures pain, does not relieve it |
| SOL-08 | Five-day classroom | OPP-01/03 | Out of scope | Elf People's domain; no floor evidence by Saga's own account [S-006: SAG-1 T10] |
| SOL-09 | Voluntary spoken "worked here before?" question, nothing written | OPP-03 | ○ practice note, no software | "then it's a conversation, and we don't regulate conversations" [E-246] |
| SOL-10 | Station-coverage count from past rosters | OPP-06 | ✗ | No station field in the roster [E-023, E-228]; stored history is an individual record [E-177] |

## Prioritization

### Current Focus
**Priority Opportunity:** OPP-01 + OPP-02 (one product: answer + withdrawal).
**Priority Solution:** SOL-01.
**Rationale:** highest distinct-customer counts (5 and 6); paper is the only bench channel; it serves the safety-first criterion; it is measurable at hall level; it can be demoed end to end on synthetic data.

### Opportunity Ranking

| Rank | Opportunity | Impact | Confidence | Effort | Note |
|---|---|---|---|---|---|
| 1 | OPP-01 | H | M | M | Core |
| 2 | OPP-02 | H | M | M | Safety backbone |
| 3 | OPP-06 | H | M | S | Measurement; Council-gated |
| 4 | OPP-03 | M | L | S | Hall-level side only |
| 5 | OPP-04 | H | L | — | Indirect |
| 6 | OPP-05 | H | L | L | Partial via SOL-01a |

### Parking Lot
- SOL-05: revisit after the pilot if Council agrees recording terms.
- Translation drafts: no reader identified [A-039].

## Experiments Backlog

| ID | Experiment | Tests | Method | Success / kill | When |
|---|---|---|---|---|---|
| EXP-01 | Veteran sort of top questions | A-044, A-052, A-057, A-058 | Halvard + a second veteran sort the frozen top ~25 independently into paper-safe / must-be-shown; share weighted by marks, reported for D2 Option A and B | Kill K1 if marks-weighted share after D2 <50% | by 31 Mar 2027 (ask the route now, `discovery/chat-questions-before-monday.md` Q1) |
| EXP-02 | Week-dated tally baseline | A-048, A-049, A-053, A-058 | Tally transcription; confirm marks are week-dated; Season 2026 week-1 hall headcount (Saga); set up two unnamed category tallies with agreement checks | Baseline exists by 31 Jan 2027, else M1 becomes a directional station-group contrast (A-059) | Ask now; decide 31 Jan 2027; set up Jan–Sep 2027 |
| EXP-03 | Synthetic-fixture eval | A-036, A-038 | Planted hands-on, revision, injection and PII items with a separate answer key; model on and off | 100% routed to person; 0 ungrounded steps; model-off passes | 15–17 Dec 2026 |
| EXP-04 | Council written design | A-031, A-020, A-050, A-059, A-062 | M1–M4, check-in and card data design to the Council | Kill K3 if no written Council position accepting a hall-level measure by 31 Mar 2027 | Jan–Mar 2027 |
| EXP-05 | Voluntary mock-bench read test | A-046, A-004, A-056 | Cards at exact spots; volunteers; hall-level observation under Council conditions | Most look-ups answered from paper without asking (named gate before Oct 2027) | Feb–Jun 2027 |
| EXP-06 | October owner | A-045, A-011 | Bram names a role with same-day pull authority **and** written October cover | Kill K2 if either is missing by 30 Jun 2027 | by 30 Jun 2027 |
| EXP-07 | Electronics pilot | A-042, A-051, A-043, A-060, A-062 | M1, M2a, M2b, M2c, M3, M4 | M1 met and M2a, M2b, M2c, M4 hold (M3 reported); K4 safety stop via weekly hall-level "wrong card seen?" to shift leads, Quality told; K5 (Jan 2028) M1 missed and M2a fell → no second hall | Oct–Dec 2027 |
| EXP-08 | Returner sheet content | A-047 | Ask Mira for three items; review with the veteran | Items are hall-level and stable | Now (chat) |
| EXP-09 | Withdrawal drill | A-013 | Timed change → take-down in the same shift | 100% same shift | Jan–Aug 2027 dry run |
| EXP-10 | Legacy-card audit | A-061 | All cards at pilot stations listed by station and role (never by person); stale ones pulled | Done, pilot precondition | by 30 Sep 2027 |

## Learning Log

| Date | Learning | Effect |
|---|---|---|
| 2026-12-12 | 24 of 87 findings behind the prior proposal are unverifiable [`evidence-audit.md`] | Derived-only rows marked; not load-bearing |
| 2026-12-12 | Halvard's near miss is told once and not recalled later; no cross-chat memory | Safety case rests on stated criteria, not on harm [A-054] |
| 2026-12-12 | Halvard's revision accounts conflict (3 verified yes vs 1 unverifiable no) | D2 default "ask a person" |
| 2026-12-12 | Independent critique: M1 (half-life vs week 1) not evaluable; Eira objects to shift-by-shift comparisons [E-082] | M1 redefined (one number per intake, fixed denominator); M2c, M4, EXP-10 and dated kill criteria added; D2 Option B offered at Gate A |

## Next Steps
1. Gate A decisions D1–D5 (Business Statement).
2. Send the chat questions in `discovery/chat-questions-before-monday.md` before Mon 14 Dec 18:00.
3. Map the Technical Solution Overview MVP items to SOL-01a..h.

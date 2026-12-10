# Plain Enterprise Problem Brief (De-Christmassified Working View)

> **Why this file exists:** The hackathon wraps a standard seasonal manufacturing & enterprise IT operations problem in holiday theming (elves, Santa, North Pole, etc.). This working brief strips all of that out so we can reason about architecture, compliance, and scope in plain engineering terms — updated through **all 3 team interview & validation sessions (233 answered turns across 13 stakeholders, 139 traced findings)**. Keep using the official names in [the glossary below](#domain-translation-glossary) when writing final Gate 1 deliverables for judges.

---

## 1. The Company & Peak Operating Model

- **Profile:** Large seasonal consumer-goods manufacturer and global fulfillment operator (~14,000 permanent staff, €2.4B annual operating budget with 70% spent Sep–Dec). Ships ~50M orders worldwide by a hard **Dec 24 shipping cutoff** (45% manufactured in-house across 6 factory halls; 55% sourced from ~340 suppliers).
- **Seasonal surge:** Every October, the company onboards **~9,500 seasonal workers** (~4,000 first-timers, ~5,500 returners) for a 10-week crunch ending **Dec 23**:
  - **~5,900** across 6 factory halls (*Woodworking, Textiles, Electronics, Print & Games, Assembly & Packaging, Repair & Refurbish*)
  - **~1,400** in Central Warehouse & 7 regional hubs
  - **~1,100** in Order Intake
  - **~800** in Customer Support
  - **~300** in other departments
- **Annual cycle:** Contracts end **Dec 23** → exit survey (last week of Dec) → retrospective (**Jan**) → next-year budget locked (**Feb**) → **off-season window Feb–Aug** (quieter evergreen production, no 3-shift peak) → recruiting (**May**) → onboarding planned (**summer**) → intake week 1 of **October**.

---

## 2. Systems Landscape (What Exists & What's Frozen)

> **Key architecture note:** There is **no shared customer, order, hall, or product ID** across core systems (`PIP-11`, `JUN-01`). Data moves via nightly batch exports and manual re-keying; weekly executive reporting consumes **4 person-days/week** manually joining 4 ops systems and excludes HR/onboarding entirely (`JUN-01`).

| Real-World System | Built / Stack | Owner | Status & Constraints |
| --- | --- | --- | --- |
| **HRIS** *(ElfHR)* | 2016 licensed product | HR | Manages hiring & shift rosters; exports bare PDFs to plant leads. Treats returners as fresh hires and ignores `previous_hall_or_team`. **Not frozen Dec 1.** |
| **Internal Wiki** *(The Hollow)* | 2013 wiki | IT (38 staff, 4 seasonal) | ~9,000 pages: **61%** unedited in 3+ yrs, **~1,400** ownerless (zero offboarding handover, no wrong-page workflow). No structured station/revision/language metadata. **Not frozen Dec 1.** |
| **MES / Production Planner** *(FORGE)* | 2006 desktop client + SQL | Plant Ops | Plans hall orders & capacity; counts new hires at 100% capacity Day 1. Terminals sit mostly at planning desks (untrained); halls keep shadow Excel sheets. **Frozen Dec 1** (prod freeze Dec 15). |
| **Legacy Order Registry** *(LISTA)* | 1998 in-house (green-screen + 2012 web UI) | IT | System of record (31M households / 52M recipients). **Bus factor = 2**; one engineer retires in **March**. **Frozen Dec 1.** |
| **WMS** *(StockKeeper)* | 2014 licensed product | Inventory | Central warehouse only; 7 regional hubs track stock in Excel. Zero Day-4+ training owner. **Frozen Dec 1.** |
| **Route Planner** *(Compass)* | 2009 in-house | Logistics | Delivery routing (~4 hrs to replan a region). **Frozen Dec 1.** |
| **Product Catalog DB** *(GIFTBOOK)* | 2008 desktop DB + Excel | Merchandising | ~18,000 active SKUs (~3,000 duplicates/retired). **Frozen Nov 15.** |
| **Finance ERP** *(Ledger)* & **Support Helpdesk** | 2017 ERP / 2020 SaaS | Finance / Support | Helpdesk KB untouched since 2021; handles 1.9M peak tickets. |

---

## 3. The Four Concrete Operational Problems

Full row-by-row evidence (**139 rows**, stripped of holiday theming, tagged by `signal_type`, mapped 1-to-1 by stable `finding_id`) is in [evidence/findings-normalized.csv](../evidence/findings-normalized.csv).

### Problem 1: Orphaned Floor SOPs, Stale Revisions & Language Barrier *(Validated #1 Priority — Lowest Compliance Risk)*
- **Zero ownership or change control:** Nobody checks a station card before posting it (`HAL-24`). Plant Ops (`BRA-16`), Setup Techs (`HAL-29`), and Quality (`TOV-01`, `TOV-02`) all decline ownership due to blame risk, and **nobody knows which engineering group originates board revisions** (`TOV-02`). Cross-department ownership sits with the **COO** after Dec 24 & the January retrospective (`MRS-01`).
- **Concrete hero failure mode — Glowbot circuit-board stations (Electronics):** Both Plant Ops and the Senior Setup Tech named **Glowbot board stations** as the sharpest risk because setup for one revision silently ruins a run on the next (`HAL-27`, `BRA-16`). Reprinting laminated cards takes 1+ week while obsolete cards stay pinned up and day→night verbal handovers are unverified (`HAL-02`, `HAL-21`) — causing an unlogged setup near-miss (`HAL-11`) and halting an entire row for a morning (`HAL-18`).
- **Device-free floor & physical specs:** Benches have no screens and personal phones stay in lockers (`HAL-10`, `MIR-03`). Cards must show pre-power checks and abnormal-smell actions, **readable with gloves on at arm's length** (`HAL-23`). Cards are EN-only while ~30% of new seasonals speak another first language (`SAG-07`, `MIR-12`).
- **70% repeat interruptions & broken safety feedback loop:** ~25 recurring questions drive ~70% of ~1,100 seasonal interruptions (`HAL-03`) — split across card-answerable lookups (locations, legible revisions), human-only craft cues (feel/sound), and untrained off-bench MES reject entry (`HAL-23`, `HAL-25`, `BRA-15`). Meanwhile HR's safety incident log has no language field, zero post-season review, never reaches Plant Ops, and **no near-miss reporting form exists** (`SAG-24`, `BRA-15`, `HAL-24`).

### Problem 2: Retirement Cliff & Undocumented Tacit Knowledge *(High Urgency, Tightest Privacy Rules)*
- **14% of permanent staff (~1,900 people)** are retirement-eligible over 3 seasons (`SAG-10`), including **9 of 14 Electronics setup technicians** with zero named successors (`HAL-13`, `BRA-12`), the **Senior Electronics Setup Tech retiring after this season** (`HAL-27`), and **1 of 2 Core Legacy Registry engineers retiring in March** (`PIP-06`).
- **Real operational fallout:** Whenever a setup tech leaves, another veteran doubles up on two stations, causing slower output and elevated rejects for weeks (`BRA-14`). Subtle diagnostic cues (hearing/feeling station drift before gauges trigger) are undocumented (`HAL-07`, `HAL-22`).
- **Crucial Session 03 validation constraint:** Both Works Council (`EIR-15`) and the Setup Tech (`HAL-28`) **flatly reject recording any veteran sign-off or individual readiness score on a worker** (even small-hall qualified headcounts!). Meanwhile the CEO stresses veterans must be **"asked, not mined"** (`SAN-07`). The **Feb–Aug off-season** is quieter and viable for capture/handover only if protected as covered work (`HAL-27`, `BRA-17`).

### Problem 3: Broken Returner Placement & Outdated Onboarding *(Broadest Headcount, Medium-High Council Friction)*
- **Returners treated like Day-1 strangers:** ~60% (~5,500) are returners, yet HRIS assigns purely by start date/availability (ignoring `previous_hall_or_team`, which is often blank with no owner, `SAG-01`, `SAG-23`), putting only **~45%** back in their previous hall (`SAG-02`). Leads receive bare PDF rosters (`BRA-01`), and ~2/3 of reported returner safety incidents happen in unfamiliar halls (`SAG-09`).
- **Wasted classroom & non-factory blind spot:** 98% repeat the same 2022 3-day classroom course (in Season 4, only the general safety video felt worthwhile, `MIR-13`), ~900 late hires after Oct 1 get a rushed 1-day version (`SAG-15`), ~14% of new hires quit in weeks 1–3 before ever getting the exit survey (`SAG-04`, `SAG-05`), and **~3,600 non-factory seasonal workers** (Warehouse/Hubs/Intake/Support) have zero named Day-4+ onboarding owner or WMS/spreadsheet training (`SAG-25`, `GRE-01`).
- **Validation nuance:** HR's anonymized 2025 extract is **already Council-approved for team-level analysis** (`SAG-27`), **but** showing even a bare `"returning worker requested this hall"` flag to leads is an individual record requiring Council review, shortening classroom days triggers scheduling consultation, and halls have nobody assigned to receive early arrivals (`EIR-11`, `EIR-13`, `SAG-26`, `BRA-18`).

### Problem 4: Zero Measurement & Uncosted Coaching Drag
- **Unbudgeted coaching:** Plant Ops estimates teaching veterans lose ~30% output in October while MES plans new hires at 100% Day-1 capacity (`BRA-03`, `BRA-10`).
- **CFO honesty guardrail (`EDW-02`):** Finance has **never costed** that 30% drag or proven a link to the **410,000 Dec 1–15 overtime hours** (*"a link between the two is a claim, not something Finance has checked"*). **Do not fabricate euro ROI claims in Gate 1.**
- **Measurement traps:** Nobody measures time-to-independence; falling question counts can signal silent disengagement before quitting (`HAL-12`, `MIR-04`); Plant Ops insists any hall-level tally must never be used to penalize halls (`BRA-17`).

---

## 4. Non-Negotiable Engineering & Governance Constraints (Validated in Session 03)

1. **Works Council (Betriebsrat) Risk Tiers (`EIR-01`–`EIR-16`):**
   - **Lowest risk — Equipment & Station Docs (`EIR-14`):** Station cards are *"equipment, not workers."* Allowed if ownership is a **role** (never one blamed person) and anonymous near-miss notes strip fine-grained shift/timestamp fields so nobody can be identified by station + time.
   - **Medium risk — Returner Preferences & Classroom Shifts (`EIR-11`, `EIR-13`):** Individual lead flags need non-reuse & opt-out rules; moving classroom days to floor work likely triggers formal scheduling consultation.
   - **Hard Veto — Individual Readiness / Tracking (`EIR-02`, `EIR-15`, `HAL-28`):** Strictly banned: named scoreboards, linkable query/skill histories, individual ramp-up timing, **or ANY recorded veteran sign-off / per-person readiness score** (including small-hall qualified headcounts). **Software may test and grade documentation quality only — never grade workers.**
   - **Unset suppression threshold (`EIR-16`):** No fixed minimum group size (`k`-anonymity threshold) exists yet; any aggregate dashboard must implement configurable small-cell suppression (`n < K`).
2. **Data Residency & Privacy (`HEL-01`, `PIP-14`):**
   - Customer Data Privacy Policy covers **customer/family data only** — internal station/onboarding apps avoid customer-data blockers as long as they touch zero customer records (`HEL-01`).
   - All new tools run **alongside** frozen core systems inside the **on-prem data center** unless DPO approves external hosting in writing (`PIP-14`). Keep external LLM calls strictly zero-PII (SOPs/equipment/anonymized aggregates only) or support local/on-prem model hosting.
3. **Device-Free Factory Floor (`HAL-10`, `HAL-23`, `MIR-03`):**
   - Bench delivery must be **printed, glove-readable paper cards** (pre-power checks + stop rules). Interactive terminals/kiosks live strictly off-floor (break room, shift-start kiosk, training room, planning desk).
4. **System Freeze & Live Production Protection (`PIP-10`, `BRA-06`):**
   - `LISTA`, `FORGE`, `StockKeeper`, and `Compass` are frozen Dec 1; zero live-line disruption or pulling veterans off benches before Dec 24. Pilot and capture target the **Feb–Aug off-season**.
5. **Budget Thresholds (`EDW-01`, `SAN-04`):**
   - **Under €50,000** bypasses CFO (local budget owner unnamed); over €50k requires CFO (total lifecycle cost + Year-2 funding owner); over €500k requires CEO.
6. **Available Data Schemas (`/brief` §6, `SAG-27`, `HST-02`):**
   - All 5 synthetic dataset schemas are defined in `/brief` §6 (plus the Electronics paper tally). Build against realistic schema-matched synthetic fixtures so the app runs standalone and swaps in real organizer CSVs cleanly if provided.

---

## 5. Target Outcome & Four Plain-English Product Options

**Executive target (by next October):** Halve new-hire time-to-independent-work, make returning workers productive from Day 1, avoid extra veteran coaching time in December, and prevent specialist knowledge from walking out on retirement — verified by hearing directly from workers and veterans (`SAN-07`, `SAN-08`).

1. **Option 1 — Controlled Station SOPs, Revision Handover & Verified-RAG Kiosk (Glowbot Electronics Pilot):** Lowest Council risk ("equipment, not workers"). Audits stale/conflicting wiki pages, lets role-based owners publish glove-readable multilingual revision-locked bench cards (explicit *Routine* vs. *Stop & Call Lead* tags), enforces day→night physical swap-out checklists, collects timestamp-scrubbed anonymous near-miss notes, and powers an anonymous off-floor Q&A kiosk that *only* retrieves active verified cards and deterministically refuses unsafe/ambiguous queries.
2. **Option 2 — Off-Season Expert Knowledge Capture & Document-Only Blind Dry-Run Studio:** Respectful off-season AI interviewer ("asked, not mined") capturing tacit cues from retiring specialists (Glowbot setup techs, Legacy Order Registry engineers) into structured runbooks, validated by blind dry-runs that strictly file **documentation bug reports** back to the veteran (zero individual trainee scoring or stored readiness flags, keeping worker readiness verbal per `EIR-15` and `HAL-28`).
3. **Option 3 — Seasonal Placement & Delta-Onboarding Optimizer (alongside HRIS):** Cleans dirty HRIS history + voluntary summer preferences to preserve returner placements, builds tailored refresher/late-hire tracks, and outputs privacy-safe aggregate Day-1 shift prep packs. *(Higher Works Council & hall-readiness friction per Session 03; strong Phase 2 candidate.)*
4. **Option 4 (Recommended for 4 Devs + AI) — Combined Workshop Knowledge & Handover Platform (Option 1 + Option 2):** Unifies off-season veteran capture + wiki conflict audit + document-only blind dry-run verification → role-owned revision-locked multilingual Glowbot bench cards & night-shift swap checklists + timestamp-scrubbed near-miss feed → anonymous Verified-Card RAG kiosk with deterministic safety refusal & automated red-team eval suite.

*(See [solution-options.md](solution-options.md) for full architecture, rubric fit, and 4-developer parallel split.)*

---

## Domain Translation Glossary

Use this table whenever translating back to official hackathon names for Gate 1 docs or final presentation:

| Plain Enterprise Term (Working) | Official Hackathon Term (Gate 1 / Judging) |
| --- | --- |
| The Company | North Pole Enterprises (NPE) |
| CEO / Executive Sponsor | Santa |
| COO | Mrs. Claus |
| CFO | Edwin Ledgerwood |
| DPO (Data Protection Officer) | Helga Vinter |
| Head of Quality | Tove Ambersmith |
| Head of Reporting | Juno Brightwater |
| Head of Inventory & Procurement | Greta Nordberg (Central Depot & 7 hubs) |
| HR Director / HR Dept | Saga Mistel / Elf People |
| VP of Manufacturing / Plant Ops | Bram Tinselwood / Workshops |
| Senior Electronics Setup Tech (34 yrs, retiring this season) | Halvard Pine (Electronics hall) |
| 4th-Season Assembly Operator | Mira Tallow (Woodcraft → Assembly & Wrapping) |
| Head of IT | Pip Kettleby |
| Works Council Chair / Works Council | Eira Lund / Elf Works Council |
| Retiring Legacy-Registry Engineer (March) | Henrik Dahl |
| Flagship Electronics Pilot Line | Glowbot board stations (Electronics hall) |
| Workers / seasonal / permanent staff | Elves / seasonal elves / permanent elves |
| Peak Shipping Cutoff (Dec 24) | The Night |
| Six Factory Halls | Production Halls (Woodcraft, Textiles, Electronics, Books & Games, Assembly & Wrapping, Repair & Refurbish) |
| Internal Wiki | The Hollow |
| HRIS | ElfHR |
| MES / Production Planner | FORGE |
| Legacy Order Registry (1998) | LISTA |
| WMS (Warehouse System) | StockKeeper |
| Route Planner | Compass |
| Product Catalog DB | GIFTBOOK |
| Finance ERP | Ledger |
| Customer Support / Helpdesk | Family Relations / Family Help Desk |
| Order Intake Office | Letters Office |
| Customer Data Privacy Policy | Children's Data Charter |
| Restricted Customer Eligibility Flag | Behaviour Standing / Nice List status |
| Our Team | Candy Cane Crew (Challenge F) |

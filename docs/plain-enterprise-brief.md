# Plain Enterprise Problem Brief (De-Christmassified Working View)

> **Why this file exists:** The hackathon wraps a standard industrial manufacturing & IT operations problem in holiday theming (elves, Santa, North Pole, etc.). This working brief strips all of that out so we can reason about architecture, compliance, and scope in plain engineering terms. Keep using the original names in [the glossary below](#domain-translation-glossary) when writing final Gate 1 deliverables for judges.

---

## 1. The Company & Peak Operating Model

- **Profile:** Large seasonal consumer-goods manufacturer and global fulfillment operator (~14,000 permanent staff, €2.4B annual operating budget with 70% spent Sep–Dec). Ships ~50M orders worldwide by a hard **Dec 24 shipping cutoff** (45% manufactured in-house across 6 factory halls; 55% sourced from ~340 suppliers).
- **Seasonal surge:** Every October, the company onboards **~9,500 seasonal workers** (~4,000 first-timers, ~5,500 returners) for a 10-week crunch ending **Dec 23**:
  - **~5,900** across 6 factory halls (*Woodworking, Textiles, Electronics, Print & Games, Assembly & Packaging, Repair & Refurbish*)
  - **~1,400** in Central Warehouse & 7 regional hubs
  - **~1,100** in Order Intake
  - **~800** in Customer Support
  - **~300** in other departments
- **Annual cycle:** Contracts end **Dec 23** → end-of-season survey (last week of Dec) → retrospective (**Jan**) → next-year budget locked (**Feb**) → seasonal recruiting starts (**May**) → onboarding planned (**summer**) → intake week 1 of **October**.

---

## 2. Systems Landscape (What Exists & What's Frozen)

> **Key architecture note:** There is **no shared customer, order, or product ID** across core systems. Data moves via nightly batch exports and manual re-keying.

| Real-World System | Built / Stack | Owner | Status & Constraints |
| --- | --- | --- | --- |
| **HRIS** *(ElfHR)* | 2016 licensed product | HR | Manages hiring & shift rosters; exports bare PDFs to plant leads. Treats returners as fresh hires and ignores `previous_hall_or_team`. **Not frozen Dec 1.** |
| **Internal Wiki** *(The Hollow)* | 2013 wiki | IT (38 staff) | ~9,000 pages: **61%** unedited in 3+ yrs, **~1,400** ownerless. No structured fields for station, revision, authority, or language. **Not frozen Dec 1.** |
| **MES / Production Planner** *(FORGE)* | 2006 desktop client + SQL | Plant Ops | Plans hall orders & capacity; counts new hires at 100% capacity on Day 1 (zero shadowing allowance). Halls keep shadow Excel sheets. **Frozen Dec 1** (prod freeze Dec 15). |
| **Legacy Order Registry** *(LISTA)* | 1998 in-house (green-screen + 2012 web UI) | IT | System of record (31M households / 52M recipients). **Bus factor = 2**; one engineer retires in **March**. **Frozen Dec 1.** |
| **WMS** *(StockKeeper)* | 2014 licensed product | Inventory | Central warehouse only; 7 regional hubs track stock in Excel. **Frozen Dec 1.** |
| **Route Planner** *(Compass)* | 2009 in-house | Logistics | Delivery routing (~4 hrs to replan a region). **Frozen Dec 1.** |
| **Product Catalog DB** *(GIFTBOOK)* | 2008 desktop DB + Excel | Merchandising | ~18,000 active SKUs (~3,000 duplicates/retired). **Frozen Nov 15.** |
| **Finance ERP** *(Ledger)* & **Support Helpdesk** | 2017 ERP / 2020 SaaS | Finance / Support | Helpdesk KB untouched since 2021; handles 1.9M peak tickets. |

---

## 3. The Four Concrete Operational Problems

Full row-by-row evidence (stripped of holiday theming, mapped by stable Finding ID) is in [evidence/findings-normalized.csv](../evidence/findings-normalized.csv).

### Problem 1: Broken Floor SOPs, Stale Revisions & Language Barrier
- **No phones or terminals on the factory floor** — workers lock phones away and rely on laminated paper station cards or asking a senior tech (`HAL-10`, `MIR-03`).
- **70% repetitive interruptions:** On one Electronics tech's shifts, ~25 recurring questions accounted for ~70% of ~1,100 logged interruptions (`HAL-03`) — a mix of simple lookups (spare parts location, reading a board revision stamp) and work requiring qualified supervision (`HAL-05`, `HAL-15`).
- **Version drift causing real safety incidents:** Updating a laminated station card takes a week+; meanwhile the tech writes on a whiteboard and verbally tells the next lead. Nobody owns pulling down the obsolete card, and night shift receipt is unverified (`HAL-02`, `HAL-21`). Result: an **unlogged near-miss from a stale card** (`HAL-11`) and an **entire row stopped for a morning** over an unfamiliar board revision (`HAL-18`).
- **30% language gap:** Classroom training is EN/DE only and station cards are EN-only, while ~30% of new seasonals have another first language (`SAG-07`, `HAL-10`). Bilingual returners translate informally (`MIR-08`).

### Problem 2: Retirement Cliff & Undocumented Tacit Knowledge
- **14% of permanent workforce (~1,900 people)** are retirement-eligible within 3 seasons (`SAG-10`).
- **Acute hotspots:** **9 of 14 Electronics setup technicians** are retirement-eligible with **zero named successors** (`HAL-13`, `BRA-12`), and **1 of 2 engineers who understand the 1998 Core Order Registry** retires in **March** (`PIP-06`).
- **Undocumented craft cues:** Critical diagnostic skills (e.g., detecting soldering-station drift early by sound and feel) exist only through live shadowing (`HAL-07`, `HAL-22`).
- **Executive acceptance test:** The CEO wants proof that a worker who **never shadowed the retiring expert** can execute the job safely without calling them, with the expert confirming the output (`SAN-03`).

### Problem 3: Broken Returner Placement & Outdated Classroom Onboarding
- **Returners treated like strangers:** ~60% of seasonals are returners, yet the HRIS assigns purely by start date/availability, ignoring `previous_hall_or_team` (`SAG-01`, `SAG-14`). Only **~45%** return to their previous hall (`SAG-02`). Leads receive bare PDF rosters (name, hall, shift only) and discover prior experience verbally at the bench (`BRA-01`).
- **Safety & retention impact:**
  - **~58%** of ~190 reported plant safety incidents involve workers in their first 3 weeks in that hall (`SAG-08`).
  - **~2/3** of reported returner incidents happen in a hall **new to that worker** (`SAG-09`).
  - **~14%** of new seasonal workers quit in weeks 1–3 (informal callbacks cite feeling lost or "in the way"), and they **never receive the exit survey** — biasing the 38% "felt well prepared" stat (`SAG-04`, `SAG-05`).
- **One-size-fits-all training:** 98% finish the same 3-day 2022 general classroom course (no hall-specific hands-on work; 4th-season vets repeat it verbatim, `SAG-03`, `SAG-06`, `MIR-05`). Meanwhile **~900 late hires** after Oct 1 get a rushed 1-day version (`SAG-15`).

### Problem 4: Zero Measurement & Unplanned Coaching Load
- **Unbudgeted veteran drag:** Plant Ops estimates a veteran coaching newcomers in October produces **~30% less**, yet the MES schedules new hires at 100% capacity from Day 1 (`BRA-03`, `BRA-10`). Peak hall overtime hits **410,000 hours** in Dec 1–15 (all causes combined).
- **No readiness baseline:** Nobody currently measures time-to-independent-work. Falling question counts can mean silent disengagement before quitting, not mastery (`HAL-12`, `MIR-04`). Designing a **Works-Council-compliant metric** is explicitly part of our task.

---

## 4. Non-Negotiable Engineering & Governance Constraints

1. **Works Council (Betriebsrat) hard red lines (`EIR-01`–`EIR-10`):**
   - Strictly forbidden: individual productivity tracking, named quiz scoreboards, linkable per-user query/skill histories, individual time-to-independence logs, or reusing learning data for contracts/rehire/pay.
   - **Subtle trap:** Even *anonymous shift-over-shift cohort counts* can de-anonymize an individual if one worker quits or receives coaching between shifts (`EIR-07`). Any aggregate must suppress small groups and avoid narrow delta leaks.
   - Roster/shift rule changes and paid teaching schedules require **prior Council consultation** (cannot happen mid-season). Recording veterans requires upfront consent/retention rules.
2. **Data residency & employee PII (`/company` §6, `/brief` §8):**
   - HRIS, exit survey, and incident logs are employee personal data. Customer/family data must remain on-prem unless the DPO approves otherwise.
   - **Architecture implication:** Never feed employee PII to external LLMs; keep AI features operating on SOPs, equipment revisions, and strictly anonymized hall-level aggregates.
3. **Device-free factory floor (`HAL-10`, `MIR-03`):**
   - Bench-side consumption cannot require a personal smartphone. Interactive terminals live off-floor (break room, shift-start kiosk, training room, lead desk) or for non-factory desks.
4. **System freeze & zero live-line disruption (`PIP-10`, `BRA-06`):**
   - Core systems (`LISTA`, `FORGE`, `StockKeeper`, `Compass`) are frozen Dec 1. New software runs **alongside** them; never slow live lines or pull veterans off production before Dec 23.
5. **Budget thresholds (`SAN-04`):** Under **€50k** needs no CFO approval; > €50k needs CFO; > €500k needs CEO.
6. **Available data schemas (`/brief` §6):** Five synthetic sample schemas are defined (3,000 HRIS rows, 120 course slides, 9,000 wiki index rows + 200 page texts, 2,500 exit surveys, 190 incident rows) plus the Electronics question tally — not yet distributed by organizers, so build against synthetic fixtures matching these exact schemas and keep ingestion swappable.

---

## 5. Target Outcome & Four Plain-English Product Options

**Executive target (by next October):** Cut new-hire time-to-independent-work in half, make returning workers productive from Day 1, avoid extra veteran coaching time in December, and prevent specialist knowledge from walking out the door upon retirement.

1. **Option 1 — Controlled SOP, Revision Handover & Verified-RAG Kiosk:** Internal web app that audits stale/conflicting wiki pages, lets setup leads publish revision-locked multilingual bench cards (with explicit *Routine* vs. *Stop & Call Lead* tags), tracks day→night physical removal of expired cards, and powers an anonymous off-floor Q&A kiosk that *only* retrieves active verified cards and deterministically refuses unsafe/ambiguous queries.
2. **Option 2 — Retiring-Expert Knowledge Capture & Blind-Handover Studio:** AI structured interviewer that extracts unwritten diagnostic/operational steps from retiring specialists (Electronics setup techs, Legacy Registry engineers), compiles structured runbooks/decision trees, and validates them via blind scenario walkthroughs with trainees who never shadowed the expert (logging gaps as doc bugs, not worker grades).
3. **Option 3 — Seasonal Placement & Delta-Onboarding Optimizer (alongside HRIS):** Cleans dirty HRIS history + voluntary department preferences to preserve returner placements, routes workers into tailored onboarding tracks (newcomer / same-hall refresher / hall-switch bridge / late-hire catch-up), and outputs privacy-safe aggregate Day-1 shift prep packs for plant leads.
4. **Option 4 (Combined Platform: Option 1 + Option 2 — fits 4 backend/full-stack devs + AI):** Unifies expert knowledge capture + wiki conflict audit → human-verified revision-locked multilingual bench cards & shift handovers → anonymous curated-RAG kiosk with hard safety refusal & automated eval suite.

*(See [solution-options.md](solution-options.md) for the full 4-developer split and rubric mapping.)*

---

## Domain Translation Glossary

Use this table whenever translating back to official hackathon names for Gate 1 docs or stakeholder validation chats:

| Plain Enterprise Term (Working) | Official Hackathon Term (Gate 1 / Judging) |
| --- | --- |
| The Company | North Pole Enterprises (NPE) |
| CEO / Executive Sponsor | Santa |
| COO | Mrs. Claus |
| CFO | Edwin Ledgerwood |
| DPO (Data Protection Officer) | Helga Vinter |
| HR Director / HR Dept | Saga Mistel / Elf People |
| VP of Manufacturing / Plant Ops | Bram Tinselwood / Workshops |
| Senior Electronics Setup Tech (34 yrs) | Halvard Pine (Electronics hall) |
| 4th-Season Assembly Operator | Mira Tallow (Woodcraft → Assembly & Wrapping) |
| Head of IT | Pip Kettleby |
| Works Council Chair / Works Council | Eira Lund / Elf Works Council |
| Retiring Legacy-Registry Engineer | Henrik Dahl (retires in March) |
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

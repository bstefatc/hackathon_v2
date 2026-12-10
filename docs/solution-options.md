# Challenge F — Solution Options for the Team Call

**Context:** Discovery and stakeholder constraint validation are complete — **13 NPE stakeholders** (all 7 Challenge F roles plus Mrs. Claus, Edwin Ledgerwood, Tove Ambersmith, Helga Vinter, Juno Brightwater, and Greta Nordberg) have been interviewed across **14 sessions / 233 answered turns** ([139 traced findings](../evidence/findings.csv), [normalized enterprise CSV](../evidence/findings-normalized.csv), [12 cross-role review questions](../evidence/review-questions.csv), and verbatim transcripts in [findings/session-01.md](../findings/session-01.md)–[session-03.md](../findings/session-03.md)).

**Key convergence:** Both discovery tracks independently ranked **Station Instructions in Electronics — specifically Glowbot circuit-board stations** — as **Priority #1** because station records are *"equipment, not elves"* (**lowest Works Council risk**, `EIR-14`) while targeting the sharpest safety/scrap risk (`HAL-27`, `BRA-16`). This note upgrades our **four full-software options** with every Session 02–03 validation guardrail so our 4-developer AI-assisted team can finalize **Gate 1 (due Monday 14 December 2026, 18:00 Kyiv on company GitLab over VPN)**.

*(Prefer zero holiday theming while planning architecture? Read [plain-enterprise-brief.md](plain-enterprise-brief.md) first.)*

---

## 1. One-Minute Validated Recap (Updated Through Session 03)

### What Session 02 & Session 03 confirmed or changed
1. **Orphaned station cards & Glowbot pilot (`HAL-24`, `HAL-27`, `BRA-16`, `TOV-02`, `MRS-01`):** Nobody checks a station card before posting it, nobody knows where board revisions originate, and Workshops, Setup Techs, and Quality all decline ownership due to blame risk. **Mrs. Claus** decides cross-department ownership after Dec 24 & the January retrospective. Both Bram and Halvard named **Glowbot board stations** as the top failure risk (*"a station set for one revision will quietly ruin a run on the next"*) — and **this is Halvard's last season**.
2. **Station records = lowest Works Council risk (`EIR-14`, `HAL-23`):** Eira confirmed station cards are *"equipment, not elves"*, provided ownership stays a **role** (never one blamed person) and anonymous near-miss notes strip fine-grained shift/timestamp fields that could identify the reporter. Cards on the floor must be **printed, glove-readable at arm's length**, showing pre-switch-on checks and what to do when something smells/sounds wrong.
3. **HARD VETO on recorded individual readiness (`EIR-15`, `HAL-28`, `SAN-07`):** Eira and Halvard flatly rejected storing **any** veteran sign-off, pass/fail, or per-person readiness flag (*"an individual assessment, whatever name you give it"* — even storing *"2+ people can run this station"* encodes it and exposes people in small halls!). Santa added: *"the old hands deserve to be asked, not mined."* **Design rule:** Any dry-run/verification tool may test and log bugs against **the station card/runbook only**, never score or store readiness on a worker.
4. **CFO honesty rule (`EDW-01`, `EDW-02`):** Keep v1 under **€50,000** (bypasses CFO). Finance has **never** costed Bram's 30% October drag or linked it to the 410,000 Dec overtime hours (*"a link between the two is a claim"*). **Do not invent euro overtime savings in Gate 1.**
5. **Hosting & Privacy boundaries (`HEL-01`, `PIP-14`, `PIP-10`):** Helga confirmed the Children's Data Charter covers **family data only** (does not block internal onboarding/station tools). New apps run **alongside** frozen core systems (`LISTA`, `FORGE`, `StockKeeper`, `Compass`) inside the **North Pole data centre** (zero PII sent to external LLMs; support on-prem/local deployment).
6. **Returner track nuance (`SAG-26`, `SAG-27`, `BRA-18`, `EIR-13`):** Saga's anonymized 2025 extract is pre-approved for team-level analysis, **but** showing even a bare `"returning elf, asked for this hall"` flag to leads is an individual record needing Council review, shortening classroom days triggers scheduling consultation, and halls have nobody assigned to receive early arrivals.
7. **Data reality (`HST-02`, `/brief` §6):** The 5 synthetic datasets + Halvard's tally aren't distributed yet, but `/brief` publishes all 5 exact schemas. Build against schema-matched synthetic fixtures and keep ingestion swappable.

---

## 2. Why Verified-Card RAG ("MerryChristmasGPT") Beats Naive RAG

**Rule: Yes to RAG — ONLY on top of verified, revision-locked station cards, never directly over the raw messy wiki.**

- **Why raw RAG over The Hollow fails:** 61% of its ~9,000 pages are 3+ years stale, ~1,400 have no owner (`PIP-01`), there are zero structured `station` or `board_revision` fields (`PIP-07`), and old pages rank first. Raw RAG will confidently serve a stale `Rev A` procedure for a `Rev C` Glowbot board or improvise soldering calibration steps — causing the exact near-miss Halvard caught (`HAL-11`) and triggering the judging rubric's responsible-AI disqualification rule.
- **Why Verified-Card RAG wins:**
  1. **Deterministic pre-filter before the LLM runs:** Retrieve *only* `status = ACTIVE` cards matching `hall + station + board_revision`. Revoked or raw wiki pages are physically unreachable to workers.
  2. **Hard safety stop in code:** If a step is tagged **Supervised Only** (calibration, soldering feel/sound, reject decision), the stamp is unreadable, or sources conflict, code blocks free-form generation and immediately returns **"STOP — call the duty Setup Lead."**
  3. **Works within no-phone & Works Council rules:** Printed glove-readable multilingual cards sit on the bench; the **anonymous off-floor Q&A kiosk** (break room / shift start / planning desk — no login = zero individual tracking, hosted in the North Pole data centre) answers routine questions in the worker's language with exact card citations and increments an anonymous hall-level question counter (never used to penalize halls, `BRA-17`).
  4. **Killer live demo contrast:** Show raw-wiki RAG failing dangerously on a Glowbot revision/calibration query, then show Verified-Card RAG answering routine multilingual lookups and deterministically refusing unsafe ones.

*(A separate AI pass still reads the raw wiki & 2022 slides — exclusively for **leads/IT** to detect stale/conflicting pages and draft clean cards for role-based sign-off, never directly to workers.)*

---

## 3. Four Concrete Options for the Team Call (Updated With Session 03 Guardrails)

| Option | One-sentence pitch | Core problem solved | Works Council risk | Main catch |
| --- | --- | --- | --- | --- |
| **1. Trusted Station Cards, Shift Handover & Verified-RAG Kiosk** *(Glowbot pilot)* | An internal web app that turns messy wiki/notes into role-owned, glove-readable, translated, revision-locked bench cards — plus night-shift swap checks, timestamp-scrubbed near-miss notes, and a safety-gated lookup kiosk. | Orphaned Glowbot cards (`C13`), stale wiki (`C4`), unlogged near-misses (`C14`), 70% repeat questions (`C5`), 30% language barrier (`C9`). | **Lowest** (*"equipment, not elves"*, `EIR-14`). | Focused on factory halls first (Glowbot Electronics pilot); doesn't fix HRIS rostering. |
| **2. Off-Season Veteran Capture & Document-Only Blind Dry-Run Studio** | A respectful AI interviewer (*"asked, not mined"*) that turns retiring experts' unwritten cues into structured station/LISTA guides, then tests the **guide itself** with a blind trainee to log doc bugs (zero worker grades). | 9/14 Electronics techs + Halvard retiring this season (`C8`), Henrik Dahl retiring from `LISTA` in March, Santa's transfer test (`SAN-03`). | **Low-Medium** (strictly tests *documents*, stores zero worker readiness scores, `EIR-15`, `HAL-28`). | High succession value, narrower daily relief for October's 9,500 seasonal elves alone. |
| **3. Smart Returner Placement & Day-1 Prep Planner** *(alongside ElfHR)* | A pre-season planning app that cleans messy ElfHR history + optional summer preferences to keep returners in familiar halls, builds tailored refresher tracks, and outputs privacy-safe aggregate Day-1 shift prep packs. | 55% of returners put in unfamiliar halls (`C1`), repeated 3-day course (`C11`), bare roster PDFs (`C10`), 900 late starters (`C2`), 14% early exit (`C6`). | **Medium-High** (individual lead flags + scheduling consultation + hall Day-1 readiness gap, `EIR-13`, `BRA-18`). | Heavy Council gating and weaker AI live-demo punch if real HR CSV never arrives. |
| **4. Combined Workshop Knowledge & Handover Platform (Option 1 + Option 2)** *(Recommended for 4 devs + AI)* | One on-prem-ready platform where retiring veterans capture how critical Glowbot stations really work, AI compiles and blind-tests the documentation into revision-locked glove-readable multilingual cards & shift-swap checklists, and workers query an anonymous safety-gated RAG kiosk. | Hits **both** halves of Santa's brief: faster safe seasonal onboarding **and** preserving retiring veteran know-how — while scoping Option 3 cleanly to Phase 2. | **Low** (strictly equipment/document-centric; zero individual tracking or readiness records). | Larger surface area; requires disciplined contract-first build across 4 devs so the live demo stays rock-solid. |

---

### Option 1 — Trusted Station Cards, Shift Handover & Verified-RAG Kiosk
**What we actually build (Hero Pilot: Glowbot Board Stations in Electronics):**
1. **Wiki & Slide Conflict Scanner (Lead/IT view):** Ingests messy `The Hollow` pages + 2022 slides + local notes; flags ownerless, >3-year-stale, and conflicting instructions per station/revision.
2. **Role-Owned Station Card Editor & Translator:** A station role owner (never a single blamed individual, `EIR-14`) logs a new Glowbot revision or top-25 recurring question (including off-bench FORGE reject job aids, `HAL-25`). AI formats a **glove-readable, arm's-length** multilingual card (pre-switch-on checks, smell/sound stop rules, `HAL-23`) classifying every step as **Self-Service Routine** vs. **Mandatory Stop & Call Setup Lead**.
3. **Version-Locked Rollout, Shift-Swap & Anonymous Near-Miss Loop:** Publishing `Rev C` auto-revokes `Rev B`, prints a revision-badged PDF bench card, puts a physical swap-out confirmation on the day→night handover screen, and accepts **timestamp- and shift-scrubbed anonymous near-miss notes** (`EIR-14`) routed only to the station owner role to patch the card.
4. **Anonymous Verified-RAG Kiosk ("MerryChristmasGPT"):** Shared break-room / shift-start terminal (no login, hosted on-prem, zero PII). Strict pre-filter to `ACTIVE` cards + deterministic safety refusal + anonymous hall-level question tally (never held against halls, `BRA-17`).

**Works-Council-safe metrics:** Days from revision change to verified physical swap across shifts; share of stations with active role owner & review date; near-miss notes converted into card updates; anonymous hall-level routine vs. escalation mix; configurable small-cell suppression (`n < K`, `EIR-16`).

---

### Option 2 — Off-Season Veteran Capture & Document-Only Blind Dry-Run Studio
**What we actually build (Feb–Aug off-season workflow for Halvard's Glowbot stations & Henrik Dahl's `LISTA`):**
1. **Respectful AI Capture Interviewer (*"asked, not mined"*, `SAN-07`):** Guides retiring experts through voice/text walkthroughs of failure cues (e.g., drifting soldering station sound/smell, `LISTA` recovery) in protected off-season time (`HAL-27`), asking targeted follow-ups until ambiguities are resolved.
2. **Runbook & Decision-Tree Compiler:** Generates a structured station guide, diagnostic tree, and explicit *"when to stop & call"* boundaries owned by the station role.
3. **Document-Only Blind Dry-Run Verifier (Compliant with `EIR-15` & `HAL-28`):** A trainee who never shadowed the veteran walks through simulated fault scenarios using *only* the generated guide. Where the trainee hesitates or hits ambiguity, the app logs a **documentation bug against the guide** and routes it back to the veteran to patch. **Zero worker scores, zero pass/fail logs, and zero stored readiness records** — actual worker readiness stays a verbal conversation between veteran and successor.

**Works-Council-safe metrics:** Share of critical Glowbot/`LISTA` guides passing blind dry-run with zero critical documentation ambiguities; number of tacit stop-conditions captured and verified before veteran retirement; qualitative veteran/trainee feedback in December (`SAN-07`).

---

### Option 3 — Smart Returner Placement & Day-1 Prep Planner *(Recommended as Phase 2)*
**What we actually build:** HRIS data cleaner (building off Saga's pre-approved 2025 extract, `SAG-27`) + optional summer preference portal (`MIR-15`) + modular returner/late-starter course tracks + privacy-safe aggregate Hall Lead Prep Packs.
**Why park for Phase 2 in Gate 1:** Session 03 confirmed higher governance friction — individual lead flags require Council review (`EIR-13`), releasing returners from classroom triggers scheduling consultation (`SAG-26`), halls lack Day-1 reception plans (`BRA-18`), and ElfHR post-Dec-23 contact retention / `previous_hall` rollover are unknown (`SAG-26`, `PIP-13`). Calling this out as **explicitly scoped to Phase 2** makes our Gate 1 prioritization ironclad (`SAN-05`).

---

### Option 4 (Recommended) — Combined Workshop Knowledge & Handover Platform (Option 1 + Option 2)
Connects both halves of Santa's brief into one cohesive, strictly equipment/document-centric platform (under €50k, zero frozen-system changes, zero family data, zero individual tracking or readiness records):

```
Raw Wiki / 2022 Slides ──► [Conflict Scanner] ──┐
                                                 ├──► [Role-Owned Rev Lock] ──► Glove-Readable Bench Card PDF (Rev C)
Off-Season Veteran ──────► [AI Capture Studio] ──┘              │            ──► Day→Night Card-Swap Checklist
("asked, not mined")             ▲                              │            ──► Timestamp-Scrubbed Near-Miss Queue
                                 │ Doc bugs only                ▼
                                 └── [Document-Only      ──► Anonymous On-Prem "MerryChristmasGPT" Kiosk
                                      Blind Dry-Run]         (Verified-Card RAG + Hard Safety Stop
                                      (NO worker scores)      + Anonymous Hall Question Counter)
```

**Clean 4-developer parallel split (contract-first agentic build):**
- **Dev 1 — Ingestion & Wiki Conflict Radar:** Schema-matched synthetic loader (`/brief` §6 schemas, swappable with real organizer CSVs), stale/ownerless/conflict detector across `The Hollow` + 2022 slides + explicit cross-system hall-name normalizer (`PIP-11`).
- **Dev 2 — Off-Season Veteran Capture & Document-Only Blind Dry-Run:** Guided AI interview studio for Glowbot/`LISTA` tacit cues, structured guide compiler, and blind dry-run simulator that files doc bugs back to the guide (zero worker identity or readiness stored).
- **Dev 3 — Revision-Locked Card Publisher, Shift Handover & Near-Miss Feed:** Versioning state machine (`DRAFT -> VERIFIED -> REVOKED`) with role ownership, glove-readable multilingual print PDF generator, day→night physical swap-out confirmation, and shift/timestamp-scrubbed near-miss inbox.
- **Dev 4 — Anonymous Verified-RAG Kiosk & Red-Team Safety Eval Suite:** Curated RAG strictly pre-filtered to `ACTIVE` cards (on-prem / zero-PII design), deterministic safety/conflict refusal engine, anonymous hall counter with configurable `n < K` suppression, and 20+ automated red-team tests proving raw-vs-verified contrast and zero unsafe AI responses.

---

## 4. Next Steps Toward Monday's Gate 1 Submission

1. **Team Call — lock Option 4 (or pick 1/2/3), tech stack, and owners:** Confirm v1 scope (Glowbot Electronics pilot + optional `LISTA` capture example), explicitly place Option 3 in Phase 2, and agree on the honest uncosted-overtime stance (`EDW-02`).
2. **Stop general interviewing:** We have 233 answered turns across 13 stakeholders. Only run a tiny **5-turn sanity check** if we want Eira/Halvard/Mrs. Claus quotes on our exact 1-page final Gate 1 spec.
3. **Draft both required Gate 1 deliverables** (in official Challenge F terminology, citing exact finding IDs):
   - **Business Statement** (who has the problem, why Glowbot/Electronics first, hypothesis, honest non-fabricated impact, Works-Council-safe metrics + why Option 3 is Phase 2).
   - **Technical Solution Overview** (architecture diagram, data model, on-prem / zero-PII hosting, Verified-Card RAG + deterministic safety stop, failure-mode test plan, and how our 4-dev team uses AI agents + human contract/QA review).
4. **Push to company GitLab over VPN well before Monday 14 Dec, 18:00 Kyiv** (and verify both files render in GitLab).

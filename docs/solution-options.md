# Challenge F — Solution Options for the Team Call

**Context:** Discovery is complete enough to pick a direction — all 7 Challenge F stakeholders have been interviewed across 143 turns ([95 traced findings](../evidence/findings.csv), [10 cross-role review questions](../evidence/review-questions.csv)). This note puts **four real, buildable software options** on the table for our 4-person call before the **Gate 1 deadline on Monday 14 December 2026, 18:00 Kyiv** (push Business Statement + Technical Solution Overview to company GitLab over VPN).

Earlier notes in [gate-1.md](gate-1.md) suggested very small tabletop demos (drafting a single paper card or tying a ribbon on a box). With **four experienced backend/full-stack developers and heavy AI coding support**, we can build something far stronger against the 4 × 25% judging rubric (*Business outcome, Working solution, Engineering quality, AI-first execution*) while still respecting every real-world constraint from the interviews.

---

## 1. One-Minute Discovery Recap (What Any Solution Must Respect)

### The four real problems we found
1. **Stale/conflicting bench guidance & language gap:** 61% of The Hollow's ~9,000 wiki pages haven't been edited in 3+ years and ~1,400 have no owner (`PIP-01`). In Electronics, ~25 recurring questions drive ~70% of ~1,100 tally marks (`HAL-03`), cards are English-only while ~30% of new seasonals have another first language (`SAG-07`, `HAL-10`), cards take 1+ week to reprint, old cards stay pinned up (causing a real setup near-miss and a stopped row, `HAL-02`, `HAL-11`, `HAL-18`), and day-to-night verbal handovers are never verified (`HAL-21`).
2. **Retirement cliff & tacit knowledge loss:** ~1,900 permanent elves (14%) are retirement-eligible over 3 seasons, including **9 of 14 Electronics setup technicians** with zero named successors (`SAG-10`, `HAL-13`, `BRA-12`), plus **Henrik Dahl** (1 of 2 people who fully understand `LISTA`) retiring in **March** (`PIP-06`, `/brief` §2). Subtle skills like hearing/feeling early station drift are undocumented (`HAL-07`).
3. **Broken returner placement & repeated 2022 classroom:** ~60% of the ~9,500 seasonal elves are returners, yet ElfHR ignores `previous_hall_or_team` and sends only ~45% back to their previous hall (`SAG-01`, `SAG-02`). Leads receive bare PDF rosters (`BRA-01`), ~2/3 of reported returner incidents happen in unfamiliar halls (`SAG-09`), ~900 late signers get a condensed 1-day class (`SAG-15`), and ~14% of new seasonals quit within 3 weeks — never even seeing the exit survey (`SAG-04`, `SAG-05`).
4. **Blind measurement & unbudgeted coaching:** Nobody measures time-to-independence (`/brief` §9). `FORGE` counts new hires at 100% capacity from day one while teaching veterans lose ~30% output in October (`BRA-03`, `BRA-10`).

### Hard constraints (where naive ideas break)
- **No phones or terminals on factory benches (`HAL-10`, `MIR-03`):** Workers leave phones in lockers. Whatever reaches the bench itself must work without a personal phone (e.g., printed revision-stamped card); interactive terminals live off-floor (break room, shift-start kiosk, training room, lead workstation) or in non-hall offices.
- **Works Council privacy red lines (`EIR-01`–`EIR-10`):** No individual productivity tracking, no named scoreboards, no linkable query/skill histories, and no small-group shift-over-shift counts that can expose who left or needed coaching. Roster/shift changes require prior Council consultation.
- **System freeze & budget (`/company` §5–6, `PIP-10`, `SAN-04`, `BRA-06`):** `LISTA`, `FORGE`, `StockKeeper`, and `Compass` are frozen from 1 Dec — anything new runs **alongside** them, not replacing them. `ElfHR` and `The Hollow` are outside the freeze. New spending under €50k avoids CFO approval. No disrupting live production before 23 Dec.
- **Data reality (`HST-02`, `/brief` §6):** The 5 synthetic datasets + Halvard's tally transcription aren't in the repo yet, but `/brief` publishes all 5 exact schemas. Whichever option we pick should run cleanly on realistic synthetic fixtures matching those schemas and ingest the real files if organizers provide them later.

---

## 2. What About Adding RAG ("MerryChristmasGPT") on Top?

**Short answer: Yes — but ONLY on top of verified, revision-locked instructions, never directly over the raw messy wiki.**

- **Why raw RAG over The Hollow fails:** Dumping 9,000 mostly stale, ownerless wiki pages (with no `station` or `board_revision` fields, `PIP-07`) into a vector DB will let the bot confidently serve a 2021 `Rev A` procedure for a `Rev C` board or improvise soldering calibration steps — recreating the exact near-miss Halvard caught (`HAL-11`). Judges will treat that as a responsible-AI failure.
- **Why Verified-Card RAG ("MerryChristmasGPT") wins:**
  1. **Deterministic pre-filter before the LLM runs:** Query *only* `status = ACTIVE` cards matching the station and board revision. Revoked or unverified wiki pages are physically unreachable to workers.
  2. **Hard safety gate in code:** If a step is marked **Supervised Only** (calibration, soldering setup, reject judgment), the stamp is unreadable, or sources conflict, code blocks free-form generation and immediately shows **"STOP — call the duty Setup Lead."**
  3. **Multilingual, anonymous off-floor access:** At a shared break-room / shift-start terminal (no login = zero personal tracking = Works-Council-safe) or non-hall desk, elves ask questions in their native language and get answers strictly cited to the active verified card — while incrementing an anonymous hall-level question counter (automating Halvard's paper tally).
  4. **Great live demo contrast:** We can show raw-wiki RAG failing on a stale revision or calibration question, then show Verified-Card RAG cleanly answering routine multilingual lookups and deterministically refusing unsafe queries.

*(A separate AI pipeline still reads the raw wiki — strictly for **leads/IT** to detect stale/conflicting pages and draft clean cards for human sign-off, never directly to workers.)*

---

## 3. Four Concrete Options for the Team Call

| Option | One-sentence pitch | Core problem solved | Live demo strength | Main catch |
| --- | --- | --- | --- | --- |
| **1. Trusted Station Cards, Shift Handover & Verified-RAG Kiosk** | An internal web app that turns North Pole's messy wiki and veteran notes into one verified, translated, version-locked card per station — plus a safety-gated "MerryChristmasGPT" lookup kiosk that refuses to guess on unsafe work. | 70% repeat bench questions, stale cards causing near-misses, 30% language barrier, broken day→night handovers, no floor phones. | Very high — clean E2E app + live raw-vs-verified RAG safety refusal tests. | Focused on factory halls first (Electronics pilot); doesn't touch HR rostering. |
| **2. Retiring Veteran "Brain-Dump" & Blind-Handover Studio** | An AI interviewer that extracts unwritten tricks from retiring experts into structured runbooks, then tests whether a fresh worker can follow them *without* calling the expert. | 9/14 Electronics techs retiring soon, `LISTA` expert Henrik Dahl retiring in March, Santa's exact knowledge-survival test (`SAN-03`). | High — compelling AI interview + interactive blind dry-run verification loop. | Huge succession value, narrower daily relief for October's 9,500 seasonal elves on its own. |
| **3. Smart Returner Placement & Day-1 Prep Planner** *(alongside ElfHR)* | A pre-season planning app that cleans messy HR history to put returners back in halls they know, skips repeating the 3-day basic class for veterans, and gives hall leads privacy-safe Day-1 shift prep packs. | 55% of returners placed in unfamiliar halls, 2/3 of returner accidents in new halls, 900 late starters, 14% 3-week dropout rate. | Medium — strong business numbers, lighter AI "wow" factor if real HR CSV never arrives. | Heavier Works Council review (rostering rules need prior consultation, `EIR-09`). |
| **4. Combined Workshop Knowledge Platform (Option 1 + Option 2)** *(Recommended for 4 devs + AI)* | One end-to-end platform where retiring veterans capture how a station really works, AI turns it into verified translated bench cards and shift-swap checklists, and workers query an anonymous safety-gated "MerryChristmasGPT" kiosk. | Hits **both** halves of Santa's brief: faster seasonal onboarding **and** keeping veteran knowledge after retirement. | Strongest overall — hits all four 25% rubric pillars with a clear 2+2 dev split. | Larger surface area; requires disciplined v1 scope so the live demo stays rock-solid. |

---

### Option 1 — Trusted Station Cards, Shift Handover & Verified-RAG Kiosk
**What we actually build:**
1. **Wiki & Slide Conflict Scanner (Lead/IT view):** Ingests messy `The Hollow` pages + 2022 training slides + local hall notes; flags ownerless, >3-year-stale, and conflicting instructions for the same station/revision.
2. **Station Card Editor & Translator:** A setup lead types or dictates a new revision or recurring FAQ. AI structures it into a revision-stamped, multilingual card (e.g., EN/DE/PL/UK) and tags every item as **Self-Service Routine** vs. **Mandatory Stop & Call Setup Lead**.
3. **Human Sign-Off & Shift-Swap Rollout:** Clicking **Publish Rev C** requires named hall-expert approval, automatically revokes **Rev B**, generates a print-ready bench card PDF (large version badge + stamp-matching guide), and creates a **day→night shift handover item** confirming the old physical card was removed.
4. **Anonymous "MerryChristmasGPT" Kiosk:** Shared break-room/shift-start web UI with **no login** (zero individual tracking). Verified-Card RAG answers routine questions in the worker's language with exact card citations, deterministically blocks/escalates unknown revisions or supervised tasks, and increments an anonymous hall-level question counter.

**Works-Council-safe metric:** Hall-level anonymous question mix (routine resolved vs. safety escalations), physical handover swap completion rate across shifts, and cohort-level voluntary check-ins with minimum group-size suppression (never individual scores or small-cell shift deltas).

---

### Option 2 — Retiring Veteran "Brain-Dump" & Blind-Handover Studio
**What we actually build:**
1. **AI Structured Expert Interviewer:** Guides a retiring specialist (e.g., Halvard on soldering-station drift or Henrik Dahl on `LISTA` failure recovery) through a structured Q&A that probes edge cases, sensory cues, and "when to stop" rules until gaps are resolved.
2. **Runbook & Decision-Tree Compiler:** Generates a structured procedure, diagnostic flow, and safety boundary checklist linked to the expert's sign-off.
3. **Blind Dry-Run Verifier (Santa's `SAN-03` test):** A trainee who has never shadowed the expert walks through simulated fault/setup scenarios using *only* the generated guide. Any step where the trainee hesitates or picks an unsafe action is flagged directly back to the veteran as a **documentation bug** (never a personal grade on the worker).

**Works-Council-safe metric:** Percentage of critical stations/systems with a verified blind-handover runbook passed by an independent trainee and endorsed by the departing expert (measures *documentation quality*, never individual worker performance).

---

### Option 3 — Smart Returner Placement & Day-1 Prep Planner
**What we actually build:**
1. **HR Data Normalizer & Preference Matcher:** Cleans inconsistent hall names / missing `previous_hall_or_team` values from ElfHR extracts, ingests voluntary hall preferences (`EIR-09`), and proposes returner-preserving placements respecting hall headcount demand.
2. **Smart Onboarding Track Router:** Replaces one-size-fits-all 3-day classroom delivery with targeted tracks: full course for true newcomers, short Charter + "what changed since last season" delta for same-hall returners, bridge brief for hall-switchers, and structured catch-up for the ~900 late starters.
3. **Aggregate Hall Lead Prep Pack:** Replaces bare roster PDFs with privacy-safe shift summaries (experience mix, language mix for voluntary buddy pairing) plus printable multilingual Day-1 bench cheat sheets.

**Works-Council-safe metric:** Share of returning elves placed in a familiar hall (hall aggregate), voluntary early-week readiness pulse in large cohorts (capturing early leavers before week 3), and incident-rate trends normalized by exposure hours.

---

### Option 4 (Recommended) — Combined Workshop Knowledge Platform (Option 1 + Option 2)
Connects both halves of Santa's target outcome into one clean data lifecycle:

```
Raw Wiki / 2022 Slides ──► [Conflict Scanner] ──┐
                                                 ├──► [Lead Sign-Off & Rev Lock] ──► Printable Bench Card (Rev C)
Retiring Veteran ────────► [AI Capture Studio] ──┘              │                ──► Shift Handover Checklist (Pull Rev B)
                                 ▲                              ▼
                                 └── Gap feedback ── [Blind Dry-Run Verifier]    ──► Anonymous "MerryChristmasGPT" Kiosk
                                                                                     (Verified-Card RAG + Hard Safety Stop
                                                                                      + Anonymous Hall Tally)
```

**Clean 4-developer parallel split (fits our team):**
- **Dev 1 — Ingestion & Wiki Conflict Radar:** Synthetic dataset loader matching `/brief` schemas (swappable with real organizer files), stale/ownerless/conflict detector across The Hollow + 2022 slides.
- **Dev 2 — Retiring Veteran Capture & Blind Dry-Run Verifier:** Guided AI interview workflow for tacit cues (e.g., station drift / `LISTA`), structured runbook compiler, and blind scenario tester that sends missing details back to the veteran.
- **Dev 3 — Revision-Locked Card Publisher & Shift Handover:** Versioning state machine (`DRAFT -> VERIFIED -> REVOKED`), multilingual card generation + print-ready bench card PDF, and day→night physical card-swap confirmation.
- **Dev 4 — Anonymous "MerryChristmasGPT" Kiosk & Safety Eval Suite:** Curated RAG strictly filtered to `ACTIVE` verified cards, deterministic safety/conflict refusal engine, anonymous hall-level tally & privacy-safe dashboard, plus automated test/eval suite proving AI failure scenarios never output unsafe guidance.

---

## 4. Agenda for Our Team Call

1. **Pick the option** (1, 2, 3, or 4) and agree on the exact v1 boundary for the live final demo.
2. **Choose the tech stack** (e.g., Java/Spring Boot or TypeScript/Python backend + clean web frontend + LLM API) and assign owners across the 4 teammates.
3. **Run one targeted post-decision validation pass (6–10 turns)** in the stakeholder chat — pitching our chosen system and privacy-safe metric to Halvard, Bram, Pip (hosting/deployment), Eira (Works Council check), and Santa so we can cite their direct reactions in Gate 1.
4. **Draft & verify Gate 1 deliverables** (Business Statement + Technical Solution Overview) and push to **company GitLab over VPN before Monday 14 Dec, 18:00 Kyiv**.

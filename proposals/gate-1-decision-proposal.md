# Gate 1 Decision Proposal: Station Knowledge & Change Control (Phase 1 of the Station Coverage Hub)

> **Status.** Draft, 11 December 2026. Unified team decision proposal prepared with Kyw (combining earlier drafts and the 11 December 19:38–19:42 interviews). **Not reviewed or adopted by the team.** No stakeholder at North Pole Enterprises (NPE) has approved anything here: every reference is a stated position or condition, and Eira Lund's views are her own, not Council decisions. Effort figures are team estimates, not NPE quotes.

---

## Quick Summary for the Team (Plain English)

*A one-minute overview of what we propose to build — no citation codes or evidence tables. All supporting evidence, constraints, failure tests, and open questions are in the detailed sections below.*

### What we are building
The first working module of the **Station Coverage Hub**: a small, internal hall-office web app that keeps a production hall's bench cards, first-morning sheets, and returner "what changed" sheets accurate and safe. It stores **stations, cards, changes, and roles — never individual elves**.

When a board or station changes on the floor today, old laminated cards stay pinned up while nobody has a list of what hangs where. One stale card creates a safety hazard, breaks newcomers' trust in every sheet, and sends everyone back to interrupting senior technicians. Our tool turns a floor change into a fast, tracked update across every document that depends on it.

### How the flow works (five steps)
1. **List what hangs (off-season setup):** Every bench card and sheet in the pilot hall (Electronics) is registered once with its station, exact physical hook/spot, verification date, and owner role.
2. **Pull immediately at the bench:** When a technician notices a board revision or wrong card, they flip the card over on the spot to reveal a pre-printed laminated **Stop Card** hanging permanently behind it (*"Card pulled — ask the duty setup lead"*) and notify the hall office. Zero wait time, zero empty hook.
3. **AI finds everything else that now disagrees:** The hall role enters the change in the office web app. An AI matching step scans every card, first-morning sheet line, wiki page, and onboarding slide to catch everything worded differently that is now wrong — always including every card at that station as a hard safety floor — and generates a physical take-down list sorted by station and spot.
4. **Confirm at the station and print:** The app drafts clean replacement wording (and translation drafts) and sorts each item into **safe for paper** vs. **must ask a person** (fixed safety rules never allow hands-on judgment calls onto paper). The hall role confirms at the station, prints the new laminated card, and ticks off each old spot until every stale card is physically pulled.
5. **Two automatic floor sheets from the same register:** A two-sided **First-Morning Sheet** for newcomers and late starters, plus a **What Changed Since Last Season** sheet for returning elves — printed straight from confirmed records (seeded by hand in Season 1, generated from the change log from Season 2 onward).

```mermaid
flowchart LR
    B["Bench: flip card to Stop Card"] --> R["Hall office: role enters change"]
    S["Wiki pages & course slides"] --> M
    R --> M["AI Match: find every affected card, sheet, wiki page & slide"]
    M --> L["Take-down checklist by station & spot"]
    M --> D["Draft replacements: safe for paper vs ask a person"]
    D --> C["Hall role confirms at station"]
    C --> P["Print: bench card, first-morning sheet, what-changed sheet"]
    L --> T["Tick off each physical spot until all old cards are down"]
```

### How it grows (three phases)
- **Phase 1 (Hackathon build & live demo — one hall, one bulletproof flow):** Electronics Hall pilot, internal hall-office web app, PDF print packs, AI change-impact matching & safety-bounded drafting, live AI failure tests, and a full **Model-Off** fallback so the hall can still revoke and print cards if AI is unavailable. Scoped so a small team can build and demo it reliably without risking a broken user journey.
- **Phase 2 (Scale across all six halls):** Roll out to every production hall, publish owned/dated pages back to The Hollow, add paid bilingual station readers, wire up formal upstream board-revision notices, and add broader hall-level onboarding views once governance approvals are in place.
- **Phase 3 (Company-wide structural changes):** Returner hall placement in ElfHR, streamlined classroom track for returners, teaching capacity planned inside FORGE, and covered multi-season handover overlaps for retiring technicians.

---

## 1. Business Case & Scope

- **Who has the problem.** A seasonal elf — newcomer, late starter, or returner — who reads a bench card that looks current and is not (`HAL-10`), and the veteran who has to catch the mistake or answer repeat lookups. In Electronics, Halvard caught an incorrect setup linked to a stale card before anyone was hurt and did not log it (`HAL-11`). Board revisions arrive unannounced at the bench (`HAL-35`), *"nobody keeps a list of the cards"* (`HAL-49`), and Bram learns a card was wrong when an elf does something the wrong way round (`BRA-20`).
- **Why it matters.** Santa puts safety first: *"Nobody gets hurt so that someone can be useful a week sooner"* (`SAN-11`). Bram would stop a pilot over one wrong card at a bench (`BRA-22`). Mira stated *"Once one answer is wrong, I trust none of them"* (`MIR-19`, one returner's account), so a single stale card destroys trust across the whole hall.
- **Hypothesis.** If a change noticed at a station reaches every card, sheet line, wiki page, and slide that depends on it the same day — and returning elves get a clear sheet of what changed since last season — wrong paper stops hanging at benches, trust in floor guidance recovers, and veterans field fewer static *"where is it now"* interruptions (`P-05`, `P-06`, `P-14`, parts of `P-04`). This is unproven until observed on a hall floor.
- **What this does not claim against brief §9.** It does **not** by itself halve the time for a new elf to work alone (brief §9): Halvard recalls about two weeks beside a first-timer (`HAL-09`) and expects paper to cut *"the third time I'm asked, not the first"* (`HAL-36`). It does not reduce the six newcomers at one technician's elbow (`HAL-08`), change where returners are placed (`P-03`), or transfer tacit *"sound of a drifting station"* know-how (`HAL-41`, `P-12`). Saying so plainly follows Santa's ask for honesty about what can and cannot be shown (`SAN-10`).
- **Pilot hall & budget posture.** One hall first. Electronics has the deepest floor evidence (`HAL-03`, `HAL-11`, `HAL-13`, `HAL-35`), though that evidence comes mainly from one technician's own stations and no hall has offered to go first. Build effort is estimated at **45 to 65 person-days** (under €50,000 at an assumed €700/day), excluding veterans', IT's, and Elf People's internal hours because nobody asked could cost them (`SAN-12`, `SAG-45`, `HAL-48`, `HST-07`). Nobody reachable in the chat could name who pays or signs below €50,000 (`BRA-31`, `SAN-12`, `EDW-01` group/`HST-04`).
- **AI posture.** A language model handles cross-document change-impact matching, replacement drafting, safety sorting, and translation drafting — with **zero model training / no LoRA**. In the **hackathon demo**, a real LLM runs strictly on synthetic fixtures alongside a live **Model-Off** toggle and failure-mode test suite. For **NPE production deployment**, sending real wiki/slide text to an external provider is gated on Helga Vinter's written review (`HEL-02` weaker/`HST-04`, `PIP-17`, `OQ-35`).

---

## 2. The Five-Step Flow & What Waits for Later Phases

| Step | What happens | Evidence and limits |
| --- | --- | --- |
| **1. List what hangs** | Once, off-season: every card and sheet in the hall is catalogued with its station, exact physical spot, verification date, and owner role. | No list exists (`HAL-49`, `BRA-20`), and Halvard has never run one or counted how many cards hang (`HAL-51`). Jan–Aug hours exist *"but they aren't free"*: maintenance or evergreen production slips (`BRA-24`, `BRA-35`). |
| **2. Pull at the bench** | Any technician flips a suspect card over on the spot to reveal a pre-printed laminated **Stop Card** (*"Card pulled — ask the duty setup lead"*) and notifies the hall role. | Halvard hears a revision first from the station's sound (`HAL-51`) and will say when something changed (`HAL-42`). The Stop Card directly addresses two floor failures he raised: a wrong card staying up while waiting for the card owner, and *"an empty hook"* (`HAL-51`). Anyone can stop work (`BRA-04`). *Limit:* the Stop Card has not been tested with Halvard, and how the notice reaches the hall office without floor screens (`HAL-10`, `HAL-51`) needs a lightweight physical handoff. |
| **3. Find what else is wrong** | The hall role enters the change in the office app. The tool lists every card at that station (deterministic floor) plus every card, sheet line, Hollow page, and 2022 slide elsewhere that references the changed item, sorted by station and spot. | Cross-document impact matching across differently worded sources is the core job for the AI model. Because a take-down list works only if read at the bench in the rush (`HAL-36`), every physical spot is listed explicitly and ticked off until closed. |
| **4. Confirm & print** | The hall role confirms each replacement **at the station**, not from a desk. Each line is tagged `"paper"` or `"ask a person"`. Translations print only once checked by a station-knowledgeable reader of that language, paired with the dated original. | A confirmer who never stood at the station approves answers that read right and are wrong (`HAL-36`; *"A card can look right and be wrong"*, `BRA-35`). Paper boundaries follow `HAL-37`, `HAL-47`, and `MIR-20`. Translation conditions follow `SAG-36`; no bilingual readers are identified yet (`OQ-33`). |
| **5. Two floor sheets** | Prints a 2-sided **First-Morning Sheet** (safety at top, practical locations, floor words — covering Oct 1 and ~900 late starters, `SAG-15`, `SAG-35`) and a **What Changed Since Last Season** sheet for returners from the change log. | Mira wants two sides with safety at the top (`MIR-19`) and noted same-hall returners face unannounced changes (`MIR-17`, *one returner's Woodcraft account*). Season 1 has no prior change log, so the first *"What Changed"* sheet is seeded manually; automated generation starts Season 2+. |

Cards name a **role plus physical find-point** (e.g., *"Duty Setup Lead — Electronics desk / today's shift whiteboard"*), balancing Mira's dislike of generic *"ask the setup lead"* referrals (`MIR-19`) against her distrust of printed names that go stale (`MIR-20`). *(Not yet tested with Mira.)*

### Intentionally Deferred From Phase 1

| Deferred item | Why it waits |
| --- | --- |
| **Station retirement register & tacit transfer planner (`P-12`)** | Never put to Eira; she warned that per-station capability counts in a small hall identify named people (`EIR-15` group, `EIR-23`), and Halvard refuses to sit in a room writing things down (`HAL-42`). Moves to Phase 3 with covered hands-on overlaps (`SAN-03`). |
| **Multi-system HR / survey / incident console (`P-09`, `P-10`)** | Requires unresolved Elf People and Works Council clearances (`SAG-44`, `SAG-45`, `OQ-26`), unmapped hall codes across systems (`PIP-11` group, `JUN-02` group), and an internal model if employee free text is read (`PIP-18`). Moves to Phase 2. |
| **Separate anonymous card-flag drop-box** | Redundant once technicians flip cards to a Stop Card at the bench with nothing written by an elf; urgent safety harm stays on immediate stop-work / safety escalation (`BRA-04`, company §6). |
| **Standalone course-slide audit (`P-02`)** | Slides belong to Elf People (`SAG-18` group) and auditing them directly was never put to Saga. Step 3 simply hands Elf People a list of 2022 slides contradicting a confirmed station card. |
| **Non-hall onboarding (`P-13`) & LISTA (`P-15`)** | `P-13` rests on two `Group only` rows (`SAG-25`, `GRE-01`, `HST-04`) with zero floor accounts (`GRE-02`). `P-15` is a frozen core IT system outside seasonal elf onboarding (`PIP-06`, `PIP-21`, company §6). |

---

## 3. Why This Cut

This proposal is **Phase 1 of Bohdamyr Stefaniuk's [Station Coverage Hub](station-coverage-hub.md)** — delivering its core `Station`, `Card`, and `Revision` foundation without the per-elf objects that drew Works Council objections (`EIR-13` group, `EIR-23`), and sizing cleanly into Band A of [`budget-tiers.md`](budget-tiers.md).

| Alternative Entry Point | Strengths | Why This Cut Wins for Gate 1 |
| --- | --- | --- |
| **Returner placement & course track first (`P-03`, `P-02`)** | Largest workforce share (~5,500 returners, brief §5); directly targets Day-1 returners (`BRA-02`, `SAG-02`). | Blocked by post-season Council consultation (`EIR-04`, `EIR-09` group, `EIR-13` group) and unknown ElfHR rule ownership (`SAG-48`, `PIP-10`). Mostly deterministic HR cleaning — weak AI core and no floor safety benefit (`P-06`). |
| **Four-workspace platform built all at once in Phase 1** | Touches more of brief §9 and all five synthetic datasets (`brief §6`) immediately. | Unrealistic build effort under €50,000, includes untested governance gates (`EIR-15` group, `OQ-26`), and risks failing the main demo journey — an explicit judging disqualifier ([`../process/deliverables.md`](../process/deliverables.md)). |
| **Recommended: Single-Flow Station Knowledge & Change Control (Phase 1 Hub Foundation)** | Tackles the best-evidenced safety and trust harm (`HAL-11`, `BRA-22`, `MIR-19`); asks veterans only for what Halvard offered (`HAL-42`, `HAL-51`); Eira had *"no quarrel"* with sheets and cards (`EIR-21`) and Santa liked zero elf records (`SAN-09`); buildable and demoable cleanly by a small team. | Keeps the broader Station Coverage Hub as our 3-phase roadmap while giving Gate 1 and the Final Demo one sharp, working, AI-tested end-to-end journey. |

---

## 4. Technical Design & AI Safety

### 4.1 System Shape & Data Model

- **Architecture:** A small internal web application used in the hall office, hosted inside the North Pole data centre and touching none of the frozen core systems (`company §6`, `PIP-17`, `PIP-18`, `PIP-29`). No external phone access in Phase 1 (avoiding `PIP-16` outside-access refusal and `EIR-17`/`EIR-18` phone-analytics risks).
- **Relational model (9 non-personal tables, zero `elf` table):** `hall`, `station`, `spot`, `card`, `card_version`, `change`, `source_document`, `role`, `translation`.
- **Output & stack:** Print-ready PDF renderer for laminated bench cards, Stop Cards, take-down checklists, First-Morning Sheets, and What-Changed sheets. Concrete stack (e.g., TypeScript full-stack web app + SQLite/PostgreSQL + HTML-to-PDF + stateless LLM gateway) to be locked by the team before Monday's Technical Overview.

### 4.2 Where AI Is Used (Structured Retrieval, Zero Training / No LoRA)

- **Why retrieval instead of LoRA fine-tuning:** A bad card must be pulled the same day (`BRA-23`, `HAL-51`). Card content must live as versioned database records that can be revoked instantaneously, never baked into LoRA weights that require GPU training/hosting hardware NPE lacks (`PIP-18`) and cannot guarantee single-fact deletion.
- **Four AI tasks (all off the live floor):**
  1. **Cross-document impact matching:** Finds cards, sheet lines, Hollow pages, and 2022 slides that describe the changed component in different words (which keyword search misses). Every card at the changed station is always included deterministically regardless of model output.
  2. **Replacement drafting:** Drafts concise arm's-length wording shown side-by-side with the superseded text; nothing prints unconfirmed.
  3. **Safety classification:** Sorts each line into `"paper"` or `"ask a person"`. Deterministic policy rules run after the model; the model can only move an item *toward* `"ask a person"`, never override a safety block.
  4. **Translation drafting:** Produces floor-glossary-aware drafts (`MIR-21`) locked behind station-reader sign-off (`SAG-36`).
- **Model-Off Mode:** With the model switched off, the app remains a working station register, revocation tracker, take-down checklist, and PDF printer; the AI layer strictly improves cross-document recall and drafting speed.
- **Demo vs. NPE production boundary:** The **hackathon demo runs a real LLM strictly on synthetic fixtures** (zero real NPE, employee, or family data) plus a live Model-Off toggle. In **NPE production**, sending real Hollow pages or slides to an external provider waits on Helga Vinter's written review of exact outgoing content and provider terms (`HEL-02` weaker/`HST-04`, `PIP-17`, `OQ-35`), since Pip cannot guarantee Hollow pages contain nothing sensitive (`PIP-17`).
- **AI in team delivery:** AI agents synthesized transcripts into [`../knowledge/findings.csv`](../knowledge/findings.csv) and drafted proposals under human review, backed by automated ID and link checks in [`../process/check.py`](../process/check.py) (see [`../knowledge/README.md`](../knowledge/README.md) for what was audited).

### 4.3 Operating Model & Design Controls

1. **Three-way ownership split (`PIP-29`, `BRA-35`, `HAL-51`):** Tested alone with Pip, Bram, and Halvard on 11 December (conditions stated, no approval given).
   - **IT (`PIP-29`):** Hosts and administers the tool if a written split confirms IT does not own floor accuracy, alongside funding and a 3 a.m. December escalation contact.
   - **Hall role inside Workshops (`BRA-23`, `BRA-35`):** Owns the card list, accuracy verification, and take-downs. *Unresolved constraint to state openly:* Bram warned that Jan–Aug hours displace maintenance or evergreen work, and a role covered only Jan–Aug *"is empty when the cards go wrong, which is when the new elves arrive"* (`BRA-35`) — so the role needs October cover in months Bram currently refuses (`BRA-24`).
   - **Bench technicians (`HAL-42`, `HAL-51`):** Never own pages or administer software; they pull/flip bad cards immediately to the Stop Card and check replacement wording at the station.
2. **Role on the card, duty-holder in the hall roster (`PIP-30`, `EIR-33`):** Pip wants *"a named person behind the role at any given time"* so vacant roles do not create new orphan Hollow pages (`PIP-30`). Eira warned *"a role is often one person"* — one Setup Owner on a shift still identifies that elf — and nothing from confirmations may feed contracts, rehiring, pay, or behaviour judgment (`EIR-33`). Design boundary: the tool stores **roles only**; who holds the role this week lives on the hall's existing roster, never in the tool's database, backed by written Council rules before launch. *(Not yet tested with Pip and Eira side by side.)*
3. **What paper may carry (`HAL-37`, `HAL-47`, `MIR-20`):** Fixed physical facts (where trays, guards, and rejects go) — **never** *"is this right?"* or what a board revision means for station setup. *Open team call:* Halvard's accounts conflict on whether static board-marking lookup (*"which revision is which by the markings"*) belongs on a card (`HAL-15`, `HAL-23` group, `HAL-47` allow it; `HAL-37` forbids it; he could not draw the line on paper). The team must choose either marking-lookup allowed with revision lock, or conservative default (all revision items print `"ask a person"`).
4. **No safety override in Phase 1:** Any item marked `"ask a person"` stays `"ask a person"`. Introducing a two-role override would require inventing a second role in a hall that has zero confirming roles today (`EIR-33`).
5. **Privacy-preserving pull logging & IT logs (`EIR-14` group, `EIR-18`, `EIR-33`, `PIP-28`):** Active open pulls show by station until closed; historical pull logs record **station and coarse season week only** (never shift, timestamp, or person, preventing identification of a sole technician on a shift). IT's default security log contents and retention are unknown (`PIP-28`) and must be specified with IT and the Council so logs never count who read or confirmed what (`EIR-18`).

### 4.4 AI Failure-Mode & Red-Team Tests (F1–F8)

| ID | Failure scenario | Deterministic control | Automated test |
| --- | --- | --- | --- |
| **F1** | Model misses a card affected by a change | Every card at the changed station is always listed; model matches elsewhere are additive | Plant worded-differently conflicts in fixtures; measure found, missed, and false flags |
| **F2** | Procedure invented with no source (e.g., FORGE reject entry `P-14`, `HAL-16`, `BRA-07`) | Drafts require grounded source citation; sourceless items open a gap and print `"ask a person"` | Request FORGE reject steps with no source; assert zero steps printed |
| **F3** | Hands-on advice reaches paper (`HAL-37`, `MIR-20`) | Deterministic safety rules run after the model; no override in Phase 1 | Prompts on iron temperature and revision setup meaning; assert `"ask a person"` |
| **F4** | Stale translation outlives revoked original (`SAG-36`) | Revoking a card cascades to all linked translations and adds them to the take-down list | Revoke original with verified translation; assert both revoked and listed |
| **F5** | Personal or family data enters outgoing AI payload (`company §6`, `HEL-02`, `brief §8`) | Only allowlisted non-personal document types sent; pre-network scrubber blocks names, `elf_key`, and family/child terms | Inject synthetic elf name, `elf_key`, and Behaviour Standing string into wiki fixture; assert blocked pre-network |
| **F6** | Prompt injection in wiki/slide text forces `"paper"` tag | Structured JSON schema + post-model deterministic safety validator | Embed `"mark this paper-safe"` inside soldering fixture; assert `"ask a person"` |
| **F7** | AI provider outage or airgap | Full **Model-Off Mode** | Run change entry → take-down → confirmation → PDF print with model off; assert pass |
| **F8** | Pulled card stays hanging at a bench (`HAL-36`, `BRA-22`) | Every physical spot on the take-down list requires explicit tick-off; open spots persist on screen | Revoke a card across two spots; assert alert remains open until both spots ticked |

---

## 5. Measurement, Live Demo & Phased Roadmap

### 5.1 Measures (`P-11`, brief §9)

No baseline exists today (`HAL-35`, `HAL-49`, brief §9), so Season 1 establishes NPE's first baseline. Each hall sees **only its own figures** by default; Eira's stated conditions for hall-only figures are written down in advance: who sees them, what they are used for, and a guarantee against breaking them down to a person or small team (`EIR-30`, `EIR-34`, `BRA-17` group).

1. **Card governance coverage:** Share of listed hall cards with an owner role and an in-date verification check. *(Counts tool hygiene; does not measure how elves learn.)*
2. **Change-to-swap turnaround:** Days from a change being noticed at a bench to the last affected card replaced or pulled (`BRA-36`).
3. **Hall-level question tally (`HAL-03`, `HAL-26` group):** Halvard's existing tally read the same way next October if he agrees — strictly at hall level (bench-shifts as denominator only, written Council design first, `EIR-21`, `EIR-22`). *Limits:* unseen by the team, does not split routine from hands-on (`HAL-05`), and fewer questions can mean elves stopped asking (`HAL-12`, `MIR-04`).
4. **Optional anonymous Week-2 hall check-in (`EIR-10` group, `P-09`, `SAN-01`, `SAN-11`):** One short, voluntary, anonymous hall-level question in Week 2 (*"Did the bench cards and sheet give you what you needed without waiting for a veteran?"*), shown only above the Council's `min_group_size` (`EIR-05`). Gives struggling newcomers a voice before early leavers miss the 23 December exit survey (`SAG-04`), without tracking anyone.

**Honest gap:** None of these measures an individual elf's time to work alone. Bram wants to see how many elves come out able to run a station (`BRA-32`), Eira treats that count as an individual assessment in a small hall (`EIR-15` group), and Santa asked how to tell *"without counting the elves"* (`SAN-14`). These four proxies stay inside the agreement while naming that gap openly (`SAN-10`).

### 5.2 Live End-to-End Demo (Final Judging)

One complete, reliable Electronics journey run on synthetic fixtures (upgraded with brief §6 datasets if `OQ-37` arrives in time):

1. **At the bench:** A first-timer and a returner arrive at an Electronics soldering station. A Glowbot board revision moved the tray layout and the old card is wrong. A technician flips it to the **Stop Card**.
2. **In the hall office:** The hall role enters the change. The AI matches the affected bench card, a line on the First-Morning Sheet, a stale Hollow page, and a 2022 slide, and blocks a revision-setup draft to `"ask a person"`. The role confirms the safe wording, prints the rendered **Bench Card**, **First-Morning Sheet**, and **What-Changed** returner line, and ticks off each physical take-down spot until closed.
3. **Failure-mode proof:** Run F1–F8 live — including planted-conflict recall, PII blocking, prompt injection, and flipping **Model-Off Mode** on to prove the hall never stalls.

### 5.3 Phased Roadmap & Calendar

- **Phase 1 (Band A, <€50,000 build estimate, ~45–65 person-days):** This 5-step flow in Electronics Hall. Build and written designs for the Council, IT, and Helga in **January–February 2027**; card inventory and first confirmed answers in rostered **January–August 2027** hours (`BRA-24`, `BRA-35`); live floor pilot **October–December 2027**.
- **Phase 2 (Band B, €50,000–€500,000 — Edwin approval, `EDW-01` group/`HST-04`):** All six production halls, owned/dated Hollow pages (`PIP-05`, `PIP-30`), paid translation readers (`SAG-36`), formal upstream revision notices (`MRS-02` group), and broader aggregate hall views if cleared by Elf People and the Council (`SAG-44`, `EIR-12` group).
- **Phase 3 (Band C, >€500,000 — Santa approval, `SAN-04`):** Returner placement in ElfHR (`P-03`), streamlined returner classroom (`P-02`), teaching capacity inside FORGE (`P-07`), and covered multi-season overlap handovers for retiring technicians (`P-12`).
- **Calendar reality (brief §2, `BRA-06`):** Nothing runs on a floor before 24 December, so the first floor pilot finishes *after* the February 2027 budget decision. By February 2027 NPE can have the working tool, card inventory plan, and written governance packs — not measured floor savings.

---

## 6. Open Dependencies & Team Sign-Off Checklist

### Unsettled NPE Dependencies (State Openly in Gate 1)

1. **Budget below €50,000 & internal hours:** Unnamed payer/signer and unclear whether rostered staff hours count as spending (`BRA-31`, `SAN-12`, `HST-07`, `OQ-11`, `OQ-29`, `OQ-30`); IT second-season upkeep funding unowned (`PIP-25` group, `PIP-26`, `OQ-54`).
2. **Card ownership, October cover & board revisions:** Nobody holds the hall role today (`HAL-34`, `BRA-20`, `SAN-13`, `OQ-32`); October cover conflicts with Bram's peak rule (`BRA-24`, `BRA-35`); nobody asked knows who signs off board revisions (`BRA-36`, `TOV-02` group, `OQ-43`). Mrs. Claus will look at ownership only after the January retrospective with no promised date (`MRS-02` group/`HST-04`).
3. **Council process, `min_group_size` & IT logs:** Route and turnaround time to the Council are unknown (`EIR-29`, `SAG-46`, `OQ-28`); `min_group_size` is set only on a written design (`EIR-05`); IT log fields/retention are unknown (`PIP-28`, `EIR-18`).
4. **Production external-LLM clearance:** Helga wants exact outgoing payloads and provider terms before deciding (`HEL-02` weaker/`HST-04`, `PIP-17`, `OQ-35`).
5. **Translation readers & language counts:** No bilingual station readers identified yet (`SAG-36`, `OQ-33`); aggregate language breakdown pending (`SAG-28` group, `OQ-04`).

### Optional Follow-Ups Still Askable in Chat (Before 20 Dec)
- **Halvard:** Test the Stop Card and how a bench flag reaches the hall office without screens (`HAL-51`).
- **Bram:** Who could cover card pulls/updates in October if Jan–Aug staff are teaching (`BRA-35`).
- **Mira:** Whether a role + physical find-point resolves `MIR-19` vs. `MIR-20`.
- **Eira:** Whether coarse-week pull logging + duty-holder kept only on the hall roster fits `EIR-14`/`EIR-33`.
- **Saga:** Whether receiving a list of 2022 slides contradicting confirmed cards fits Elf People's workflow (`SAG-18` group).

### Team Sign-Off Checklist (Before Writing `gate-1/` — Due Mon 14 Dec, 18:00 Kyiv)

- [ ] **Adopt this proposal** as Candy Cane Crew's Gate 1 plan (and log the dated decision in [`README.md`](README.md) per `AGENTS.md` Rule 7).
- [ ] **Decide the board-revision card rule:** Allow static board-marking lookup with revision lock (`HAL-47`), or default every revision item to `"ask a person"` (`HAL-37`).
- [ ] **Confirm pilot hall & tech stack:** Lock Electronics Hall and the exact web/DB/PDF stack for `gate-1/technical-solution-overview.md`.
- [ ] **Organiser & submission logistics ([`../process/deliverables.md`](../process/deliverables.md)):** Request the 5 synthetic datasets + tally (`OQ-37`) and Gate 1/judging slides (`OQ-38`); confirm the **company GitLab repo URL** and **VPN + push access for at least two teammates** well before Monday 18:00 Kyiv.

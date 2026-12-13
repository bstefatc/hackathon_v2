> **Status.** Revised v2 draft by Antigravity (Gemini 4 Neon) after blind GPT-6.3 Astra Ultra grilling ([`../review/bench-guide-blind-grilling.md`](../review/bench-guide-blind-grilling.md)), executable `AF-E1`–`AF-E6` blind test authoring, and 11 new stakeholder sessions from 12–13 December (`HAL-8`–`HAL-9`, `MIR-6`, `BRA-7`–`BRA-8`, `PIP-7`, `SAN-5`, `SAG-7`–`SAG-8`, `EIR-9`–`EIR-10`) · 13 December 2026 · **Unreviewed and unadopted by the team.** No existing team proposal file was edited. No stakeholder or Works Council approval exists at North Pole Enterprises (NPE). All effort, cost, and hackathon-schedule figures are team estimates or slide-derived planning assumptions pending `OQ-38`.

# Bench Guide — Zero-Runtime-AI Gate 1 Proposal (AI-First Engineering Delivery)

## 1. Executive Summary

- **Core thesis:** Put **zero runtime AI inside NPE's hall application**, and win the 25% "AI-first execution" rubric through **already-running, verifiable AI-first engineering delivery** (single-source wayfinding, blind multi-model grilling, independent-context test authoring, deterministic CI guardrails, and an executable `AF-E1`–`AF-E6` + mutation suite running today via `python -m process.ci`).
- **Why zero runtime AI:** Every prior runtime AI task (`T1`–`T6`) fails a strict necessity-and-accountability test. Removing runtime inference immediately eliminates Pip Kettleby's external-transfer charter gate — which he confirmed alone applies even with no names or family data (`PIP-17`, `PIP-31`; Helga Vinter's narrower family-data reading is weaker under `HST-04`) — eliminates the missing internal model host (`PIP-18`, where Pip knows of no ready host and would refuse core-server deployment), removes runtime hallucination/injection/outage surfaces, and saves ~15–20 hackathon build hours (team estimate).
- **What we build (**Bench Guide**):** A small, deterministic, offline CPU hall-office web app (zero LLM calls, zero external network egress, zero `elf` table) powering one controlled station edition for Electronics paper references: a **First-Hour Walk** (station order and stable locations only — never printed board revisions, `HAL-53`), **Exact-Spot Reference Cards** (stable physical locations only), a **Permanent Stop Card** (for safety-relevant stations, `SAN-17`), a **First-Morning Orientation Sheet**, and a **Returner Change Strip** open to everyone with zero returner tracking (`EIR-40`).
- **Software earned, never assumed:** A locked Word master + numbered binder can produce good cards. Before recommending any production software build, Stage A2 pits Bench Guide against a disciplined manual binder on identical injected changes — **a tie on safety and total effort goes to the manual process.**

---

## 2. Why Zero Runtime AI & Problem Selection

### 2.1 Accountability and necessity verdict
Nobody interviewed could name a formally accountable owner of station cards (`HAL-34`, `HAL-49`, `BRA-20`, `SAN-13`, `MRS-02` group; informal hall maintenance exists, `BRA-11` group). That is an organisational vacancy, not an AI gap: an answer can read well and still be wrong at the machine (`HAL-36`, `BRA-35`), bench technicians hear unannounced board revisions first (`HAL-35`, `HAL-51`, `BRA-36`), and safety relies on a person stopping work (`BRA-04`, `SAN-11`). **AI cannot hold October authority or accountability.**

All six prior runtime AI tasks are replaced deterministically + by explicit human roles:
- **Question triage (`T1`) & drafting (`T3`):** Closed topic catalogue (`LOCATE`, `SHOW`, `ASK`; unknown defaults to `ASK`) + verified factual tuples rendered through complete fixed templates — eliminating extractive clause-deletion bugs completely.
- **PII screening (`T2`):** Input minimisation (closed fields, zero free-text transcripts or personal records, zero external transfer; `company §6`, `brief §8`).
- **Conflict & change impact (`T4`, `T5`):** SQL self-join over `source_fact` + explicit `dependency_link` foreign keys and curated `alias` mappings. Untagged legacy Hollow pages (~9,000 index rows, ~200 sample bodies lacking structured fields, `brief §6`, `PIP-03`, `PIP-07`) and ~120 slides last revised in 2022 (some outdated, `brief §6`) are quarantined for human mapping off-season (or an optional decoupled offline audit experiment only if justified in §6).
- **Translation (`T6`):** Saga requires a reader who knows both the language and the station, the language named on the sheet, and the hall's dated original kept beside each translation (`SAG-36`); no reader is identified yet (`OQ-33`). Machine translation does not remove that gate.

### 2.2 Why Bench Guide (`P-05`, `P-06`, `P-04`) beats `P-03` and `P-07`
- **Returner placement & classroom track (`P-03`, `P-02`):** Blocked organisationally regardless of AI — ElfHR rule ownership is unknown (`SAG-48`, `PIP-10` group), `previous_hall_or_team` is often blank (`brief §6`, `SAG-23` group), placement changes require prior Council consultation (`EIR-04`, `EIR-09` group), and classroom release expects Council review (`EIR-13` group, `SAG-26` group; formal scheduling classification unresolved; repeat classroom is process default on Saga's account rather than a cited written rule, `SAG-51`).
- **Teaching-capacity planning (`P-07`, `P-11`):** Live FORGE changes face dual sign-off from 1 December (`company §6`, though parallel planning remains feasible), no shadowing baseline exists (`BRA-24`, `BRA-34`), and Finance has not checked any link to the 410,000 overtime hours across all six halls for 1–15 December across every cause (`BRA-27`, `EDW-02` group).
- **Bench Guide (`P-05` + `P-06` + `P-04`):** Targets the strongest floor evidence — repeated routine questions (`HAL-03`–`HAL-05`, `HAL-19`, one technician's unseen tally; peers cannot answer because the next station is usually another newcomer, `HAL-52`), informal/stale cards (`HAL-11`, `HAL-34`, `HAL-49`, `HAL-56`), first-shift disorientation (`MIR-04`, `MIR-29`, `SAG-29` uncounted comments from survey finishers), same-hall returner surprises (`MIR-17`, `BRA-02`), and ~900 late starters across NPE last season (Electronics share unknown; excluded from the 3-day 98% attendance headline, `SAG-15`, `SAG-47`, `SAG-53`) — with zero core-system edits.

### 2.3 Pilot hall, evidence limits & honest `brief §9` scope
- **Pilot hall:** Electronics — the only hall for which we have a reported tally (`HAL-03`; Bram cannot say whether other halls keep one, `BRA-14` group), Bram's stated urgency (`BRA-05`), and 9 of 14 setup technicians eligible to retire within three seasons (`SAG-10`; eligibility is not a departure date).
- **Evidence limits kept visible:** No first-season elf or Electronics seasonal elf was interviewed (Mira is a Woodcraft / Assembly & Wrapping returner, `MIR-01`, `MIR-09`); Halvard's unseen tally covers his own mostly daytime stations and mixes routine lookups with supervised tasks (`HAL-03`–`HAL-05`, `HST-02`); both interviewed workers report no bench screens and phones in lockers on their floors (no complete IT floor inventory, `PIP-13`). Everything built in December 2026 runs on **synthetic fixtures** with zero floor disruption before the Night (`brief §7`, `BRA-06`).
- **Honest `brief §9` contribution:** Aims to reduce continuous interruptions for stable lookups and preserve station order/locations without claiming to halve total independence time (one technician recalls ~2 weeks close to a first-timer, `HAL-09`; no baseline exists, `brief §9`), without claiming December overtime drops (`BRA-27`, `EDW-02` group), and without claiming paper transfers tacit soldering feel/sound (`HAL-07`, `HAL-41`, `HAL-54`, `P-12`). Santa clarified that proving impact requires holding across **more than one hall** before calling it done (`SAN-16`).

---

## 3. Product Design — Bench Guide (Adapted to 12–13 Dec Floor Feedback)

### 3.1 Strict paper boundaries & off-season authoring
- **Single unambiguous content policy (Phase 1):** Only verified, stable physical locations (`LOCATE`) become independent answers. Every board-revision item (identification, meaning, or setup effect), FORGE reject step (`P-14`, `HAL-16`, `BRA-07`), and hands-on soldering step (`HAL-06`, `HAL-52`, `MIR-20`) routes to an experienced person (`ASK`/`SHOW`). On soldering stations, safety copy preserves Halvard's stated conditions: pre-switch checks, abnormal-smell response, and gloved arm's-length readability (`HAL-23` group; layout/versioning are proposed).
- **Off-season authoring workflow (validated with Halvard `HAL-54`, `HAL-55`):** 20–30 minute off-season conversation at the veteran's own bench with a peer note-taker using pencil notes (never October desk writing, `HAL-42`, `HAL-48`, `HAL-54`; rough notes remain private to note-taker and veteran until signed off, published as `"Confirmed by a setup technician"`, `HAL-55`). Rostered off-season time requires prior Council scheduling consultation (`EIR-37`) and explicit cover for displaced evergreen/maintenance work (`BRA-35`, `BRA-39`).

### 3.2 Controlled paper outputs (all derived from one station edition)
1. **First-Hour Trainer Walk (A4, 1 page):** Station order and where things are kept **only** — **never prints a board revision number** (Halvard warned a printed revision goes stale the day boards change and makes elves trust paper over their eyes, `HAL-53`) and leaves out soldering feel/sound (`HAL-53`).
2. **Exact-Spot Reference Card (A6 landscape):** Versioned safety block at top, one verified `LOCATE` fact, stop-and-ask rule, role + physical find-point, edition number, copy serial, and ISO week.
3. **Permanent Stop Card (laminated backing behind hook — safety-relevant stations):** Exposed immediately when a suspect card is pulled, carrying station/help route and shift-note space so incoming night crews do not face an unexplained empty hook (`HAL-51`, `HAL-57` — proposed mitigation requiring a receiving-shift drill). Following Santa's proportionality nuance (`SAN-17`), safety-relevant stations pull immediately; plain packing thresholds are set by Workshops and Quality.
4. **First-Morning Orientation Sheet (A4, max 2 sides) + Universal Returner Change Strip:** Both are freely available to **every** elf with nothing recorded about who is a returner or who took which sheet — Eira saw no concern with universal voluntary availability provided non-requirement and zero usage logging are written down (`EIR-40`, her position, not a Council decision). For new halls, the orientation sheet carries Mira's plain practical essentials (toilets, break room, lockers, lead/helper, what the hall makes, shift pattern, what carries over vs. differs from other halls — short, translated, never telling elves what they "should already know", `MIR-19`, `MIR-32`). The Change Strip prints verified prior-season changes and **never** prints "nothing changed" when history is missing or discontinuous (`BRA-02`, `MIR-17`).
5. **Language access (`P-08`, `SAG-36`):** Reviewed language variants live under the **same** live station edition (Phase 2 `lang` extension), carrying the language label and the hall's dated original beside each translation, and withdrawing together (`SAG-36`). Wherever independent reading remains uncertain, a staffed demonstration and comprehension fallback is mandatory (`HAL-40`, `MIR-31`).

### 3.3 Floor withdrawal workflow (redesigned after Halvard's `HAL-57` stress test)
Halvard's 13 December floor review (`HAL-57`) exposed four failure modes in an earlier rigid design: existing cards are unnumbered and spares migrate into drawers/aprons; busy technicians with six learners will not stop to fill out slips; night shifts cannot wait on unread office trays; and **hard-blocking a corrected card until every missing drawer spare returns backfires** (*"I'd have a corrected card on the wall in ten minutes and a drawer of old ones for a week"*).

Bench Guide therefore splits withdrawal into **two distinct safety controls**:
1. **Immediate active-bench safety (zero peak slip writing):** On spotting a wrong card, the bench technician pulls it immediately (exposing the Stop Card), alerts the duty hall role verbally/at handover, and does **not** fill out forms during peak (`HAL-57`, `BRA-38`). Immediate stop-work rules remain floor practice (`BRA-04`).
2. **Active-hook clearance vs. unrecovered-copy exception:** In the hall office, an atomic `BEGIN IMMEDIATE` withdrawal immediately blocks reprints of the withdrawn edition and enumerates all registered copies (hooks + controlled spares). **Active bench hooks must be cleared before a replacement edition hangs**; however, if an auxiliary spare/drawer copy is missing, an authorised hall role can log an explicit `UNRECOVERED_COPY` exception (stamping a high-contrast `SUPERSEDES ED. N` badge on the replacement card and keeping the missing-copy alert open for shift-end sweep/audit) rather than leaving an urgent bench without safe guidance for a week (`HAL-57`). Any missed physical removal or shift-handover deadline writes an immutable `k4_failure` row; missing deadline evidence blocks closure. Night-shift handoff relies on a mandatory receiving-shift drill (`HAL-21`, `BRA-40`).

---

## 4. Architecture, Enforced Schema & Privacy Governance

```mermaid
flowchart LR
    N["Newcomer / Returner"] --> W["First-Hour Walk (Order & Locations Only)"]
    W --> P["Controlled Paper (Active Hooks + Universal Sheets)"]
    B["Bench Technician"] -->|"Immediate pull -> Stop Card"| H["Authorised Hall Role (Office)"]
    H -->|"Individual IT Login (Isolated Security Log)"| A["Bench Guide Local CPU Web App"]
    A --> D[("SQLite STRICT Register (Zero Elf Table)")]
    A --> R["Local HTML/CSS -> PDF"]
    R --> P
```

- **Zero external dependencies:** One internal CPU container in NPE's data centre (`PIP-18`, `PIP-20` group); zero outbound network egress, zero LLM SDKs, zero core-system connections (`company §6`, `PIP-17`, `PIP-29`).
- **Enforced relational schema ([`bench-guide-schema.sql`](bench-guide-schema.sql)):** 23 SQLite `STRICT` tables with foreign keys, the `issuable` view, and 14 immutability/safety triggers — already validated in SQLite 3.45.1 against adversarial tests (`tests/ai_failures/test_ai_failures.py`). Enforces version-pinned `station_safety_block`, `LOCATE`-only places, `BENCH`-only publication, terminal `WITHDRAWN` editions, immutable `card_version`/`edition_item` on live editions, and immutable `k4_failure` persistence. *(Note: `print_issue` enforces controlled copies; cached PDFs or false ticks remain operational limits tested in Stage A2 against a single-issuer numbered binder.)*
- **Resolving the Pip vs. Eira login & privacy boundary (`PIP-32`, `PIP-33`, `EIR-33`, `EIR-39`):**
  - Pip rejected shared role sign-ins because IT security must know who signed in (`PIP-33`) and asked for Helga Vinter's written view even on internal card text and role names (`PIP-32`).
  - Eira warned that individual IT door logins and small-hall role/week trails can still reconstruct who acted (`EIR-33`, `EIR-39`) and listed **five written safeguards** required before starting (`EIR-39`): (1) who accesses IT security logs, purpose, and retention; (2) logs never joined with app data and never used for rostering, performance, contracts, or rehiring; (3) any secondary-use request goes to the Council first; (4) Council-set minimum group size for reporting so a role is not one person; (5) Council reviews the design before start — reviewed jointly with **Elf People** (`brief §8`), **IT** (`PIP-28`, `PIP-33`), and **Helga Vinter** (`PIP-32`).

---

## 5. Verifiable AI-First Engineering Delivery (Already Running Today)

Instead of promising future "AI-first" process theatre, every mechanism below is **already implemented and passing on this branch** (`python -m process.ci`):

| Mechanism | Live Implementation in Repo | Real Catch Already Logged ([`../process/ai-usage-log.md`](../process/ai-usage-log.md)) |
| --- | --- | --- |
| **Wayfinding & single-source context** | [`../AGENTS.md`](../AGENTS.md) + `knowledge/` (66 sessions, 293 findings) + [`../process/check.py`](../process/check.py) | Retired 3 parallel evidence bases (`1c5ad16`→`7c6e256`); sidebar sync caught 7 unrecorded 12 Dec sessions before posting. |
| **Blind multi-model grilling (`/grill-me`)** | [`../process/grill-protocol.md`](../process/grill-protocol.md) + [`../review/bench-guide-blind-grilling.md`](../review/bench-guide-blind-grilling.md) | Blind GPT-6.3 Astra Ultra audit caught **33 semantic citation defects**, A1/K3 ordering error, 21 h over-scoping, and 35% bloat in our own v1 draft. |
| **Deterministic CI guardrail hooks** | [`../process/guard.py`](../process/guard.py), [`../process/ci.py`](../process/ci.py), [`../process/guard-spec.md`](../process/guard-spec.md) | Zero-plaintext `AF-E2` guard caught **22 live `HAL-43` leaks across 10 unpatched PR #11 discovery files** with zero echoed text while passing Bench Guide cleanly. |
| **Independent-context adversarial tests + `AF-E5` mutations** | [`../tests/ai_failures/test_ai_failures.py`](../tests/ai_failures/test_ai_failures.py) (38 tests, 0.4 s) authored blind by Astra *before* `guard.py` existed | Cold first run caught 2 real bugs in Gemini's `guard.py` (Python 3.11 `AbstractSet` import + `## P-nn` vs. `### P-nn` spec drift). `AF-E5` mutation harness kills all 6 disabled Python controls + dropped SQLite K4 trigger. |

### Executable AI Failure Suite (`AF-E1`–`AF-E6` & `AF-R2`)
- **Layer A (Engineering-pipeline AI failures — live in CI today):** `AF-E1` hallucinated/absorbed/retired IDs & unresolved raw-input paths; `AF-E2` zero-echo confidentiality & synthetic marker leaks; `AF-E3` positive SQLite schema allowlist rejecting `elf` tables, `readiness_score`, and innocuous extra columns (`aux_flag`); `AF-E4` AST/template/dependency zero-egress & zero-AI guard; `AF-E5` real mutation harness disabling each control and dropping SQLite's K4 trigger to prove zero tautological tests; `AF-E6` unsupported stakeholder-approval & categorical `PIP-16` overstatement linter.
- **Layer B (Excluded runtime-AI failures — structural proof):** `AF-R1` closed `topic.mode` prevents hallucinated hot-tool steps; `AF-R2` exact normalized wording check (`python -m process.guard demo condition-loss` blocks dropping `"except damaged carriers"` with `PRINT_TEXT_MISMATCH`); `AF-R3` zero-egress lock; `AF-R4` untrusted text has zero instruction privileges; `AF-R5` offline cold start with zero weights/keys.

---

## 6. Organiser Clarification & Bounded Contingency

Recorded judging weights come from unverified slides (`OQ-38`; [`../process/deliverables.md`](../process/deliverables.md)). Send this **1-minute clarification** to real organisers Sunday alongside GitLab/VPN logistics (`OQ-37`, `OQ-38`):

> "Our main hall-floor workflow is safety-sensitive and runs more reliably without runtime model calls. For the 25% AI-first execution criterion and the requirement to explain and test important AI failure scenarios: (1) can a zero-runtime-AI product earn full marks and stay eligible to win through demonstrable AI-first engineering delivery plus executable engineering-pipeline AI failure tests? (2) If AI operating on NPE inputs is expected, would a separately runnable, human-reviewed offline document-audit CLI (benchmarked against keyword search on legacy slides/Hollow pages) count fully, or must inference run live inside the app?"

- **Default / no-reply decision:** Stay on **pure zero runtime AI** (Posture 1) with our live `python -m process.ci` suite and `condition-loss` demo.
- **Bounded contingency (Posture 2):** Activate an isolated `tools/offline_audit` CLI (separate lockfile, zero imports into `app/`, zero DB writes, synthetic-only inputs) **only** if organisers require product-data AI and it is separately budgeted and beats a frozen keyword+alias baseline with zero fabricated citations.

---

## 7. Measurement Design, Manual Comparator & Kill Criteria

- **Retire the historical single-technician M1 baseline:** Comparing future hall counts against Halvard's unseen last-season tally (`HAL-03`–`HAL-05`) is invalid because coverage, asker identity, and safe-vs-supervised mix are unrecorded.
- **Stage A (Pre-pilot feasibility — governance-sequenced):**
  - **A2 (Software vs. manual binder comparator, synthetic — before any employee test):** Run identical multi-copy changes, stale reprints, missing history, and shift handovers through a single-issuer numbered binder and Bench Guide. Reject either process on a consequential safety escape; compare total preparation, correction, reconciliation, and IT-upkeep effort — **ties go to the manual process.**
  - **K3 (Governance clearance — mandatory BEFORE any employee participation, `EIR-21`, `EIR-22`, `EIR-39`, `PIP-32`, `brief §8`):** Written Works Council, Elf People, IT, and DPO review of login/log rules, small-hall thresholds, mock-bench protocol, and check-in wording.
  - **A1 (Tabletop mock bench — employee volunteers only AFTER K3):** Counterbalanced comparison of spoken orientation vs. Bench Guide walk + exact-spot card; private unnoticed refusal, complaints route, results never leave exercise (`EIR-21`, `EIR-22`); any missed mandatory escalation halts for redesign.
  - **A3 / K1 (Addressable volume, conditional on `OQ-37` + Halvard's walkthrough `HAL-26` group):** Independent sort of frozen top-25 tally questions after Halvard's walkthrough (zero added October typing).
- **Stage B (Electronics pilot measure — redesigned after `EIR-35`, `MIR-33`, `BRA-37`, `SAG-52`):**
  - **Retires competence self-assessment wording** (*"did you need someone beside you for routine work"*, rejected as self-assessment by `EIR-35` and ambiguous by `MIR-33`).
  - **Proposed check-in (subject to prior Council & Elf People review):** Short, translated, **checkbox-only** (zero handwriting) hall-condition cards filled during **tea break away from the hall door** (`MIR-33`), asking about station-reference clarity and help availability without blaming veterans or singling out newcomers (`EIR-35`), collected by a **Council-agreed neutral collector** (never hall leads, ruled out by `BRA-37`; Elf People neutrality requires Eira's ruling, `SAG-52`). Skip small halls rather than risk re-identification (`EIR-35`).
  - **Honest decision bar (`K5`):** Without a predefined comparable intake window, minimum response coverage, and credible evidence of reduced interruptions/shadowing burden (`BRA-22`) alongside unchanged safety, output, and overtime (`BRA-34`, `SAG-45` separate overtime feasibility gate), **report descriptive baseline results only and prohibit expansion.** Broad sign-off requires holding across **more than one hall** (`SAN-16`) plus named continuity if the owner leaves (`SAN-18`).
- **Peak-season ownership hard stop (`K2`):** Bram ruled out additional veteran hours Oct–Dec (`BRA-24`); operational deployment requires a separately funded, station-qualified duty role, documented relief, and an agreed trade-off for displaced Jan–Aug evergreen/maintenance work (`BRA-35`, `BRA-39`). Without `K2`, no operational cards go up.
- **February 2027 ask:** Request only a **small capped feasibility allocation** (~5–6 internal person-days + mock print materials, team illustration; IT declined to quote staff days/euros even on a written design, `PIP-32`; payer below €50,000 remains unnamed, `BRA-31`, `SAN-12`, `EDW-01` group) to run A2, K3, A1, K1, and whole-year costing (`SAN-18`).

---

## 8. Realistic Two-Day Prototype Scope (Planning Assumption Pending `OQ-38`)

*(Build schedule, Wednesday 12:00 Curveball freeze, Thursday demo, and 5-minute format are slide-derived planning assumptions pending `OQ-38`.)*

- **2-person realistic core (~18–20 h + protected Curveball reserve):**
  1. **One station, two controlled physical copies, one change event, two office views** (*Prepare/Publish* & *Withdraw/Reconcile*), **one controlled print template**, and **one offline browser journey** (plus active-hook vs. unrecovered-copy exception toggle).
  2. **Already built & passing today:** [`bench-guide-schema.sql`](bench-guide-schema.sql), [`../process/guard.py`](../process/guard.py), [`../process/ci.py`](../process/ci.py), and 38 blind `AF-E1`–`AF-E6`/`AF-R2` + `AF-E5` mutation tests.
  3. **Explicitly deferred past Wed 12:00 freeze:** Automated supplementary sheet variants, multi-hall administration, translation automation, and any Posture-2 offline audit CLI.
- **Curveball readiness:** Unknown/untagged files quarantine for human mapping; a second-language Curveball adds a `lang` column under the same single `LIVE` station edition (`SAG-36`).
- **Sunday actions before writing `gate-1/`:** (1) Send organiser clarification (§6) + GitLab/VPN/`OQ-37`/`OQ-38` request; (2) record team proposal choice in [`README.md`](README.md) (`AGENTS.md` Rule 7); (3) run 1-hour stack spike (Python/FastAPI vs. Node 24 + SQLite + Chromium PDF); (4) extract concise `gate-1/business-statement.md` and `gate-1/technical-solution-overview.md` aligned with `brief §10`.

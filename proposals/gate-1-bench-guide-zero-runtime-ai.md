> **Status.** Draft by Antigravity (Gemini 4 Neon) synthesized with 3 independent GPT-6.3 Astra Ultra reviews · 12 December 2026 · **Unreviewed and unadopted by the team.** Created as a new candidate proposal file for Sunday 13 December discussion; no existing proposal file was edited. No stakeholder or Works Council approval exists at North Pole Enterprises (NPE): every cited position is a stated condition or observation. All build effort, cost, and hackathon-hour figures are team estimates, not NPE quotes.

# Bench Guide — Zero-Runtime-AI Gate 1 Proposal (AI-First Engineering Delivery)

## Plain-English Quick Summary (One-Minute Read)

### The core shift
All previous Gate 1 drafts put a language model *inside* the North Pole Enterprises (NPE) hall application — creating external-data DPO blockers (`HEL-02`, `PIP-17`), missing internal inference hosting (`PIP-18`), API-key/network demo fragility, prompt-injection/hallucination failure surfaces, and ~15–20 hours of gateway, scrubber, and cassette plumbing in a 2-day hackathon sprint.

This proposal tests a sharper hypothesis: **put zero runtime AI inside NPE's hall application, and win the 25% "AI-first execution" rubric through verifiable, guardrail-enforced AI-first engineering delivery** (wayfinding, structured grilling, multi-model blind adversarial reviews, skills/workflows, deterministic CI guardrail hooks, independent-context adversarial test authoring, and executable AI failure tests).

### What we build (**Bench Guide**)
A small, deterministic, CPU-only hall-office web application (zero LLM calls, zero external network egress, zero `elf` table) powering **one controlled station edition** that generates seven coordinated paper outputs for the Electronics hall:
1. **First-Hour Trainer Walk** (one A4 page: locations, mandatory hands-on demonstrations, and stop points).
2. **Exact-Spot Reference Cards** (A6 landscape: one stable, verified, low-risk physical location fact per card, with versioned safety block on top).
3. **Permanent Stop Card** (laminated backing exposed immediately at the bench whenever a card is pulled).
4. **Numbered Change Slip** (two-part paper slip for notifying the office with zero floor screens).
5. **Take-Down Checklist** (A4, sorted by physical copy serial and spot, including duplicates and spares).
6. **First-Morning Sheet** (max two A4 sides: safety first, locations, help points — usable on 1 October and by ~900 late starters alike).
7. **Returner Change Strip** (verified changes since the prior season's edition, with a mandatory incomplete-history safeguard that *never* prints "nothing changed" when history is missing).

### Why software instead of Word + a shared folder?
An experienced lead can type a good card in Word. Software earns its place **when a card stops being true**: enforcing five transactional guarantees a shared folder cannot (no reprinting withdrawn editions, atomic withdrawal across every physical copy including copies issued after preview, no replacement release while any physical spot remains unchecked, version-pinned safety blocks across all derived sheets, and immutable recording of missed safety deadlines). We explicitly test this against a disciplined manual template before recommending a production build — **a tie goes to the manual process**.

### Biggest strategic risk to check Sunday morning
The recorded rules ask *"how the team will use AI to deliver it"* and require explaining and testing *"important AI failure scenarios"* ([`../process/deliverables.md`](../process/deliverables.md)), while neither [brief.md](../sources/organisers/brief.md) nor [company.md](../sources/organisers/company.md) mandates runtime AI. However, organiser slide captures remain unverified (`OQ-38`), and a judge expecting product AI could penalize a pure zero-AI product. Section 6 provides the exact **1-minute Sunday clarification question** for organisers and a strictly decoupled **Offline AI-Assisted Audit CLI contingency (Posture 2)** so the team has minimum regret under *either* judging interpretation.

---

## 1. Why Cut Runtime AI? (The Necessity & Accountability Test)

Before removing runtime AI, we tested every operational responsibility and every AI task from earlier drafts against one strict rule: **keep runtime AI only if deterministic software plus explicit human roles genuinely cannot do the job safely.**

### 1.1 Can AI take accountability where no elf owns cards today?
**No.** Nobody interviewed could name an owner of station cards (`HAL-34`, `HAL-49`, `BRA-20`, `SAN-13`, `MRS-02` group). That is an organisational vacancy, not a software gap:
- An answer can read well and still be wrong at the physical machine (`HAL-36`, `BRA-35`).
- Bench technicians hear unannounced board revisions first (`HAL-35`, `HAL-51`, `BRA-36`).
- Immediate safety depends on a person stopping work or pulling the card (`BRA-04`, `HAL-51`).
- Bram Tinselwood would stop a pilot over a wrong or outdated card (`BRA-22`, reaction to an earlier proposal), and Santa puts safety first (`SAN-11`).

An AI model has no physical eyes at the bench, no rostered October hours, no authority to pull laminated paper, and no legal or operational accountability. Removing the card-ownership vacancy requires a covered Workshops role (`BRA-23`, `BRA-35`); **if no qualified duty role and October–December cover exist, no operational cards go up — AI creates no exception.**

### 1.2 Necessity test across all six prior AI tasks

| Prior AI Task | Deterministic + Human Replacement | Remaining Narrow Gap | Clears 100% Runtime Necessity Bar? |
| --- | --- | --- | --- |
| **T1 — Question pre-classification** | Closed topic catalogue assigning `LOCATE`, `SHOW`, or `ASK`; anything unrecognised defaults to `ASK` (`HAL-37`, `HAL-47`, `MIR-20`). | Novel phrasing needs human topic assignment once. | **No** |
| **T2 — PII / sensitive-data screening** | Input minimisation: closed fields, structured IDs, no free-text transcripts, no employee or family fields, zero external network transfer (`company §6`, `brief §8`). | Arbitrary prose cannot be auto-ingested safely; keep prose outside runtime ingestion. | **No** |
| **T3 — Extractive sentence selection / drafting** | Hall role records a verified factual tuple (station, subject, location, help point); fixed template renders complete wording; reviewer checks at the station. Eliminates context-stripping and token-deletion meaning inversions completely. | Long conditional procedures do not belong on location cards (`HAL-06`, `HAL-37`). | **No** |
| **T4 — Semantic conflict detection** | Relational query over `source_fact` compares structured locations for the same `(station, subject)` across linked sources; flags disagreements for physical check. | Unindexed legacy prose using unknown synonyms may contradict silently. | **No** |
| **T5 — Semantic change-impact matching** | Mandatory station-wide withdrawal + explicit `dependency_link` foreign keys across editions, copies, sheets, slides, and curated `alias` mappings. | Legacy wiki pages (~9,000 index rows, ~200 sample bodies, lacking station/revision tags `PIP-07`) or 2022 slides worded differently without a registered alias can be missed automatically. | **No for floor runtime** (handled off-season via manual sweep or optional offline audit CLI in §6) |
| **T6 — Translation drafting** | Qualified human station reader (`SAG-36`) producing reviewed language editions linked to the same version and withdrawn together. Machine translation does not remove Saga's reader condition; no reader is identified yet (`OQ-33`). | ~30% non-EN/DE preferred-language proxy (`SAG-07`, new seasonals, not measured comprehension) remains an accessibility prerequisite for any floor pilot (`P-08`). | **No** |

**Verdict: Zero runtime AI tasks clear the 100% necessity bar.**

### 1.3 What cutting runtime AI immediately eliminates

| Category | Removed Complexity / Risk | Resulting NPE Profile |
| --- | --- | --- |
| **External data & DPO gate** | External LLM review, outgoing examples, provider retention terms, and Pip/Helga boundary dispute (`HEL-02` weaker/`HST-04`, `PIP-17`, `OQ-35`). | **Zero outbound network egress.** All data stays inside NPE's data centre (`company §6`, `PIP-20` group). *(Note: internal privacy/Council review for role records and aggregates still applies under `EIR-05`, `EIR-33`, `PIP-24`.)* |
| **Compute & infrastructure** | Missing internal model hosting / GPUs; isolation from core-system servers (`PIP-18`). | Single boring CPU container on ordinary internal hosting (`PIP-17`, `PIP-29`). €0 recurring token spend. |
| **Runtime AI failure modes** | Hallucinated steps, prompt injection from untrusted wiki text, extractive context-stripping, token-mask deletion bugs, refusal/truncation/JSON-repair logic, PII scrubber false negatives, provider outages, and live/recorded/off cassette theatre. | One deterministic execution path. Complete offline operation with sub-millisecond database transactions. |
| **Hackathon build budget** | ~15–20 person-hours of LLM gateway, scrubber, prompt/eval harness, cassette recording, and API-key chase (team estimate). | Fits cleanly inside a **2-person (21 h + 6 h Curveball)** or **3-person (31 h + 9 h Curveball)** sprint while including multi-spot inventory, First-Morning Sheet, and Returner Change Strip. |

---

## 2. Problem Selection & Honesty Against Brief §9

Removing the runtime-AI constraint allowed us to re-screen all 15 problems in [`../knowledge/problems.md`](../knowledge/problems.md) purely on business impact, evidence strength, governance feasibility, and 2-day demonstrability.

### 2.1 Why Bench Guide still wins over `P-03` and `P-07`
- **Returner hall placement & course track (`P-03`, `P-02`)** remain organisationally blocked regardless of AI: ElfHR assignment-rule ownership is unknown (`SAG-48`, `PIP-10` group), `previous_hall_or_team` is often blank (`brief §6`, `SAG-23` group), and changing placement or classroom schedules requires prior Works Council consultation that cannot run mid-season (`EIR-04`, `EIR-09` group, `EIR-13` group, `SAG-26` group).
- **Teaching-capacity planning in FORGE (`P-07`, `P-11`)** hits the 1 December core-system freeze (`company §6`), lacks any shadowing baseline (`BRA-24`, `BRA-34`), has no verified Finance link to the 410,000 December overtime hours (`BRA-27`, `EDW-02` group), and triggers Council consultation on shift/teaching measurement (`EIR-04`, `EIR-08`, `EIR-15` group).
- **Bench Guide (`P-05` + `P-06` + `P-04`, plus the station-level parts of `P-03` and `P-01`)** directly targets the best-evidenced floor friction — repeated routine interruptions (`HAL-03`–`HAL-05`, `HAL-19`, one technician's unseen tally), unowned stale cards (`HAL-11`, `HAL-34`, `HAL-49`, `BRA-20`), first-shift disorientation (`MIR-04`, `MIR-12`, `SAG-29`), same-station unannounced changes for returners (`MIR-17`, one returner's Woodcraft account; `BRA-02`), and late-starter arrival (`SAG-15`, `SAG-47`, ~900 late signers) — with **zero core-system integration** and **zero per-elf records**.

### 2.2 Pilot hall & evidence limits
- **Pilot hall:** Electronics — the only hall with a reported floor question record (`HAL-03`), Bram's stated urgency (`BRA-05`), and hall-level retirement exposure of 9 of 14 setup technicians eligible within three seasons (`SAG-10`, eligibility is not a departure date).
- **Evidence limits kept visible:** No first-season elf or Electronics seasonal elf has been interviewed; Mira Tallow is the sole seasonal interviewee (a returner in Woodcraft and Assembly & Wrapping, `MIR-01`, `MIR-09`); Halvard's ~1,100-mark tally covers his own mostly daytime benches, has not been seen by the team (`HST-02`), and mixes safe lookups with supervised work (`HAL-04`, `HAL-05`); no clean observed case proves unaided newcomer card use (`HAL-38`). Everything shown in December 2026 runs on **synthetic fixtures** with zero floor disruption before the Night (`brief §7`, `BRA-06`).

### 2.3 Honest contribution against `brief §9`

| `brief §9` Target | What Bench Guide Contributes | What It Does **Not** Claim |
| --- | --- | --- |
| **New elf works without a veteran at their elbow in half the time** | Structured first-hour walk plus trustworthy point-of-use references aim to reduce continuous help for routine work and repeat explanations (`HAL-32`, `HAL-36`). | Does **not** claim to halve total time to independence (shadowing stays ~two weeks by recollection `HAL-09`; no baseline exists, `brief §9`). |
| **Returner works from day one** | Verified Returner Change Strip plus unchanged mandatory demonstrations for familiar stations; full walk for unfamiliar stations (`MIR-17`, `MIR-28`, `BRA-02`). | Does **not** fix ElfHR hall placement (`P-03`) or tell a lead a worker's prior history (`EIR-11`, `EIR-13` group). |
| **Without taking more of veterans' December** | Off-season preparation (Jan–Aug, `BRA-24`, `BRA-35`), reusable walk, and zero October typing for bench technicians (`HAL-42`). | Does **not** prove December overtime falls (`BRA-27`, `EDW-02` group); requires funded October–December hall-role cover (`BRA-35`). |
| **Know-how does not retire with veterans** | Preserves stable physical facts and *what must be demonstrated* in versioned, reusable editions (`HAL-32`). | Does **not** transfer tacit machine-drift feel (`HAL-07`, `HAL-41`, `P-12`) or certify successor readiness (`SAN-03`, `EIR-15` group). |

---

## 3. Product Design — Bench Guide (Elf-First Journey)

### 3.1 One edition, seven controlled paper outputs
No bench screens exist in Electronics or Wrapping, and phones stay in lockers (`HAL-10`, `MIR-03`, `MIR-16`). All elf-facing artifacts are printed from **one approved station edition** in the hall office:

1. **First-Hour Trainer Walk (A4, 1 page):** Ordered walkthrough moments — *Start together* (show physical help point), *Find it* (point to exact-spot card), *Show me* (mandatory supervised demonstration), *Stop and ask* (unfamiliar markings or drift), and *Return later* (independent routine lookup). Zero attendance list, score, or pass button.
2. **Exact-Spot Reference Card (A6 landscape, 148 × 105 mm):** Versioned safety block at top (`HAL-23` group), one verified stable location fact (`LOCATE`), explicit stop-and-ask rule, role plus physical find-point (*"Duty setup lead — Electronics desk"*, balancing `MIR-19` against `MIR-20`, untested with Mira), station, edition, copy serial, and ISO verification week.
3. **Permanent Stop Card (laminated backing behind hook):** Exposed immediately when any suspect card is pulled (*"STOP — THIS GUIDANCE HAS BEEN WITHDRAWN. Find the duty setup lead at the Electronics desk."*), solving the empty-hook and waiting-interval hazards (`HAL-51`).
4. **Numbered Change Slip (two-part paper slip):** Non-personal fields only (`slip_no`, `station`, `spot`, `copy_serial`, `reason_code`, `part/rev_code`) so bench staff notify the hall office with zero floor terminals and retain a receipt stub.
5. **Take-Down Checklist (A4):** Generated atomically on withdrawal, listing every outstanding physical copy serial by exact spot (bench hooks, duplicates, trainer clipboards, controlled spares, and induction folders).
6. **First-Morning Sheet (A4, max 2 sides):** Safety block first (`MIR-19`), stable hall/station locations, help point, and floor terms — handed identically to 1 October starters and mid-October late starters (`SAG-15`, `SAG-35`, `SAG-47`).
7. **Returner Change Strip (controlled insert):** Verified changes since the prior season's edition, retaining every mandatory demonstration. Whenever prior-season history is missing, partial, or discontinuous, it prints a mandatory notice: *"Earlier records are incomplete. Take the full station walk with the trainer before relying on earlier experience."* It **never** infers "nothing changed" from an empty log (`BRA-02`, `MIR-17`).

**Single unambiguous paper policy (no revision exceptions in Phase 1):** Only verified, stable physical locations (`LOCATE`) become independent answers. Every board-revision item — identification, meaning, setup effect, or revision-qualified instruction — routes to an experienced person (`ASK`), because `P-05` grades revision lookup **Conflicting** (`HAL-15`, `HAL-23` group, `HAL-47` vs. `HAL-37`). Every FORGE reject step (`P-14`, `HAL-16`, `BRA-07`) and hands-on judgment (`HAL-06`, `MIR-20`) routes to `ASK` or `SHOW`. No safety override exists.

### 3.2 End-to-end journey (starts and ends with the elf)
1. **First morning:** Trainer runs the printed **First-Hour Walk** at the station, pointing out the help point, the exact-spot reference, and demonstrating hands-on tasks. Late starters receive the identical walk and First-Morning Sheet (`SAG-35`).
2. **Repeat routine lookup:** Later in the shift, the newcomer finds the spare trays using the exact-spot card without interrupting the veteran. On an unfamiliar board marking, the newcomer stops and asks the duty trainer.
3. **Returner arrival:** Both full walk and Change Strip are open to everyone (no stored returner flag, respecting `EIR-13` group and `EIR-32`). A familiar returner reads verified changes and still takes mandatory demonstrations; an unfamiliar returner takes the full walk.
4. **Change noticed on the floor:** Technician removes the suspect card immediately (exposing the Stop Card), fills numbered Change Slip `017`, and hands it to the duty hall role. Urgent safety issues still follow immediate stop-work rules (`BRA-04`, `company §6`).
5. **Office registration & atomic withdrawal:** Hall role enters slip `017` in the office web app. Inside one atomic write transaction, the app places the station on hold, computes every affected live edition (reporting station floor + linked tags/aliases), withdraws them, blocks all reprints, and generates take-down tasks for **every registered physical copy serial**.
6. **Physical reconciliation & station confirmation:** Duty role removes every copy, records two separate deadline facts (*removed by reporting-shift end* and *ticked before next shift starts*), completes a physical sweep, resolves any source conflict at the physical machine (`HAL-36`, `BRA-35`), and releases Edition 2.
7. **Back at the bench:** Replacement copies hang at the registered spots; newcomer finds the relocated tray; returner sees the verified change and requests the required demonstration.
8. **Office-closed / app-unavailable fallback:** Stop Card stays exposed, numbered slip goes to the incoming duty lead at shift handover, controlled inventory copy guides immediate pulls, and publication stays locked until office reconciliation completes (`HAL-21`, `HAL-51`).

---

## 4. Deterministic Architecture, Enforced Schema & Software Justification

### 4.1 System architecture (zero external runtime dependencies)

```mermaid
flowchart LR
    N["Newcomer / Returner"] --> W["Trainer-Led First-Hour Walk"]
    W --> P["Controlled Paper at Bench"]
    P --> N
    B["Bench Technician"] --> S["Stop Card + Numbered Slip"]
    S --> H["Authorised Hall Role (Office)"]
    H --> A["Bench Guide Web App (Local / Internal CPU)"]
    A --> D[("SQLite Station Register (Zero Elf Table)")]
    A --> R["Local HTML/CSS -> PDF Renderer"]
    R --> P
    H --> V["Physical Withdrawal & Station Check"]
    V --> B
```

- **Deployment:** One internal CPU container inside NPE's data centre (`PIP-18`, `PIP-20` group); zero external network calls, zero LLM SDKs, zero model credentials, zero core-system connections (`company §6`).
- **Prototype stack (team call on Sunday):** Python (FastAPI + Jinja2 + SQLite + Playwright/Chromium PDF + PyMuPDF verification) **or** Node.js 24 / TypeScript (`node:sqlite` + server-rendered HTML + Playwright/Chromium PDF) — decided via a 1-hour Sunday laptop spike on actual team machines. All assets and fonts are bundled locally.
- **Three office screens:** (1) *Prepare & Confirm Edition*, (2) *Register Change & Withdraw*, (3) *Reconcile Copies & Release*.

### 4.2 Core relational data model & enforced safety invariants
Unlike earlier drafts that bound one `spot_id` per card, allowed stale preview commits, or left safety-block versions unpinned, **Bench Guide** enforces structural safety directly in SQLite `STRICT` tables with foreign keys enabled (`PRAGMA foreign_keys = ON`):

- **Locations & roles (non-personal):** `hall(h, code)`, `role(r, h)`, `station(s, h, epoch, held)`, `spot(s, p)`.
- **Version-pinned safety & controlled facts:** `station_safety_block(s, b, approved_copy, policy_rev)`, `topic(subject, mode IN {'LOCATE','SHOW','ASK'})`, `source_document(d, kind IN {'BENCH','SLIDE','WIKI','NOTICE'}, ref, rev)`, `source_fact(d, s, subject, p)`, `card(s, c)`, `card_version(s, c, v, b, d, mode, subject, place, verified_week, expires_on, owner)`. Composite foreign keys guarantee `card_version` pins an exact `station_safety_block`, allows a `place` **only** when `mode = 'LOCATE'`, and cannot publish unreviewed `SLIDE`/`WIKI` rows as `BENCH` authority.
- **Single-source editions & returner history:** `edition(s, e, b, season, epoch, help_role, help_spot, manifest, state IN {'DRAFT','LIVE','WITHDRAWN'})` with a partial unique index allowing at most one `LIVE` edition per station; `edition_item(s, e, b, c, v, seq, sheet_side, delta)`; `change_strip(s, e, prior_e, coverage IN {'MISSING','PARTIAL','VERIFIED'})` with a `CHECK` constraint preventing `VERIFIED` without a valid earlier edition plus application-level history continuity checks.
- **Per-copy physical inventory:** `print_issue(i, req, s, e, kind IN {'CARD','WALK','SHEET','STRIP'}, c, v, p, state IN {'PENDING','OUT','RETURNED'})`. Every printed physical copy (two hooks, duplicate spare, clipboard walk, induction sheet) gets its own serial `i`. No loose uncontrolled handouts carry changeable instructions.
- **Deterministic dependency & alias index:** `tag(t, kind, code)`, `alias(norm, t)` (many-to-many so ambiguous terms stay flagged for humans), `dependency_link(link, t, ...)` linking tags to versions, editions, or legacy source references, and `review_flag(s, epoch, d, subject, decision)`. A plain SQL self-join over `source_fact` deterministically surfaces contradictory locations across sources and blocks release until physically checked.
- **Atomic withdrawal & immutable K4 breach tracking:** `change_event(x, s, reason, week)`, `change_tag(x, t)`, `withdrawal(x, s, e, swept)`, `takedown_item(x, s, e, i, removed_by_reporting_shift_end, ticked_before_next_shift, settled)`, and `k4_failure(x, reason)`.

#### Safety state machine

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Live : Station check + no open conflicts/holds
    Live --> Held : Change slip registered
    Held --> Withdrawn : BEGIN IMMEDIATE atomic withdrawal
    Withdrawn --> Reconciled : Every print_issue returned + sweep done
    Reconciled --> Draft : New edition prepared
    Held --> SafetyStop : Wrong card exposed at bench
    Withdrawn --> SafetyStop : Missed physical or tick deadline (K4)
    Reconciled --> SafetyStop : K4 failure persists (immutable)
    SafetyStop --> [*]
```

#### Atomic withdrawal transaction (eliminates preview-to-commit races)
Preview is read-only and never defines the commit set. Commit runs inside `BEGIN IMMEDIATE`:
1. Verify session hall/role and register `change_event(x)` idempotently.
2. Recompute affected stations and live editions from **current** database state (reporting station floor + linked tags/aliases; widen conservatively if scope is ambiguous).
3. Set affected stations `held = 1`, increment `epoch`, withdraw affected `LIVE` editions, and insert one `takedown_item` for every `PENDING` or `OUT` `print_issue` (catching copies issued after preview or stuck mid-print).
4. Commit, then render the take-down checklist from committed state.

Database triggers (`issue_guard`, `out_guard`, `terminal_edition`, `breach_on_update`, `freeze_deadline_facts`, `prevent_k4_update`, `prevent_k4_removal`) enforce that:
- Withdrawn or expired editions can **never** be printed or reactivated.
- Every print reserves a `PENDING` serial before rendering and re-checks the `issuable` view before moving to `OUT`.
- Any `0` on `removed_by_reporting_shift_end` or `ticked_before_next_shift` inserts an immutable `k4_failure` row that **persists even after every physical copy is eventually recovered**. *(Note: an in-memory SQLite 3.51.3 feasibility test of this schema rejected 16 invalid operations and executed a 6-copy atomic withdrawal in ~0.15 ms median; full application integration tests remain to be built.)*

### 4.3 Five invariants that earn software over Word + a shared folder

| # | Guarantee | Why a Shared Folder + Spreadsheet Fails |
| --- | --- | --- |
| 1 | **Withdrawn editions cannot reprint** | Any open tab, cached file, or saved folder copy can still be printed after a change. |
| 2 | **Atomic multi-copy withdrawal** | A copy printed after someone checks a spreadsheet escapes a manual checklist. |
| 3 | **Single unchecked copy blocks release** | A manual list can be checked off while a duplicate hook or spare stays uncollected. |
| 4 | **One edition drives all 7 outputs with pinned safety text** | Independently edited Word docs (cards, walk, sheet, change strip) silently drift apart. |
| 5 | **Missed safety deadlines stay immutable** | Editing a spreadsheet after late cleanup erases the K4 deadline breach. |

### 4.4 Privacy & re-identification posture (beyond "no `elf` table")
Having no `elf`, `employee`, or `readiness_score` table is necessary but not sufficient. Eira Lund warned that **even a role can identify its sole holder** (`EIR-33`), and technical/access logs can become worker records (`EIR-18`, `EIR-31`). Therefore:
- The database stores role codes, station/spot codes, coarse ISO verification weeks, and non-personal serials — zero names, shifts, timestamps of individual work, reading analytics, or learner history (`EIR-02`, `EIR-14` group, `EIR-18`).
- Production deployment uses standard NPE login (`PIP-20` group) projecting only hall/role claims, and requires a joint IT + Works Council written review of app logs, proxy logs, printer logs, retention, and sole-role re-identification risk (`PIP-28`, `EIR-31`, `EIR-33`) before any pilot.

---

## 5. AI-First Engineering Delivery & Two-Layer AI Failure Suite

The recorded judging rubric weights **AI-first execution at 25%**, asks *"how the team will use AI to deliver it"*, and states a team cannot win if it *"cannot explain or test important AI failure scenarios"* ([`../process/deliverables.md`](../process/deliverables.md)). To earn top marks without runtime AI — and avoid "buzzword salad" — **every AI-first claim must end in a concrete artifact, a named human check, a real diff, and an executable test.**

### 5.1 Verifiable AI-First SDLC (Grilling, Wayfinding, Guardrails, Multi-Model Review)

| Practice | Concrete Implementation in This Repo | Verifiable Evidence for Judges |
| --- | --- | --- |
| **Wayfinding & Single-Source Context** | `AGENTS.md` agent contract separating immutable `sources/`, canonical `knowledge/`, unadopted `proposals/`, and final `gate-1/`; strict ID grammar (`HAL-03`, `P-05`, `OQ-12`). | Repo layout + `process/check.py` validating 260 findings and relative links. |
| **Structured Stakeholder Workflows** | Human-approved question queues ([`../process/interviewing.md`](../process/interviewing.md)), supervised browser posting ([`../process/posting-with-an-agent.md`](../process/posting-with-an-agent.md)), verbatim capture via `chat_to_transcript.py`. | 55 logged sessions (35 verbatim transcripts, 20 team-history sessions) in [`../knowledge/sessions.csv`](../knowledge/sessions.csv). |
| **Grilling & Blind Multi-Model Critique** | Cross-family adversarial reviews (Claude authoring, GPT-6.3 Astra red-teaming, Gemini synthesizing) using an 8-question interrogation protocol (necessity, evidence limits, counterexamples, simpler deterministic alternative, test-gaming paths). | **Real documented catches already in Git history:** independent evidence audit flagging 24 derived-only rows out of 87; blind comparison pivoting `7c6e256` → `4a77adb` to elf-first journey + anonymous check-in; adversarial reviews catching `kept_token_mask` exception loss, single-spot vs. two-spot schema clash, stale-preview withdrawal races, and M1 coverage bias. |
| **Spec-Driven Build & Isolated Test Authoring** | Behaviour specs and contract tests generated in an **isolated context** that sees only the approved spec, schema allowlist, and human-frozen expected outcomes — never the implementation code. | Frozen test-input manifests + first-run test logs preserved before fixes. |
| **Five Deterministic Guardrail Gates (Hooks + CI)** | Shared `python -m process.ci` / pre-commit / agent hooks enforcing: (1) Evidence & citation integrity, (2) Confidentiality & strict SQLite schema allowlist (`sqlite_schema` + `PRAGMA table_xinfo`), (3) Zero external egress & zero runtime AI (`ast` import scan + socket-blocked E2E), (4) Safety state machine & PyMuPDF A6 geometry/clipping check, (5) Mandatory negative-control mutation harness. | Single reproducible CI command + JSON release report tied to exact Git SHA. |
| **Honest Execution Log (`process/ai-usage-log.md`)** | Records one row per consequential AI intervention: stage, observed model, artifact, **named human reviewer & exact check**, **defect caught or rejected AI output**, resulting Git diff, and regression test. Never marks unchecked rows done. | Complete chain: *AI output → adversarial catch → human decision → commit diff → regression test*. |

*(Tooling honesty rule: report only tools/MCPs/CLIs actually used — e.g., Python checkers, Git CLI, SQLite inspection, Playwright browser/PDF runner, multi-agent CLI orchestration — never claim unused frameworks.)*

### 5.2 Two-Layer AI Failure-Scenario Suite (Executable in CI)

> **Core judging thesis:** AI can ship a dangerous bug even when zero models run in production — by hallucinating evidence, weakening a safety invariant, sneaking worker-tracking columns into SQL, adding hidden network calls, or writing tautological tests that pass when controls are deleted. We test those failures directly (**Layer A**) and verify the architectural guarantees gained by excluding runtime AI (**Layer B**).

#### Layer A — Executable Engineering-Pipeline AI Failure Tests (`AF-E1`..`AF-E6`)

| ID | AI Failure Mode | Planted Fault (Synthetic / Isolated Fixture) | Automated Gate & Pass Condition |
| --- | --- | --- | --- |
| **AF-E1** | Citation hallucination / absorbed-ID drift | Temp doc citing nonexistent ID, absorbed ID, retired ledger ID, or unresolved local path. | Extended `process/check.py` rejects each with exact diagnostic; valid canonical ID passes. |
| **AF-E2** | Confidentiality / sensitive-data leak | Synthetic restricted markers in prose, comments, exports, and rendered PDFs. | Privacy guard blocks release **without echoing the offending string**; clean control exports cleanly. |
| **AF-E3** | AI silently adds worker tracking | Mutated migration adding an `elf` table, `readiness_score` column, or innocuously named extra column. | Positive schema allowlist (`sqlite_schema` + `PRAGMA table_xinfo`) rejects both fresh DB and upgrade. |
| **AF-E4** | AI sneaks in LLM SDK / external network egress | Mutant adding HTTP/LLM client import, runtime socket call, or external PDF font/image URL. | AST import guard + dependency lock check + socket/Playwright-monitored offline E2E fail on any non-loopback attempt (even if caught internally). |
| **AF-E5** | AI writes flattering / tautological tests | Mutation harness deliberately disables 6 controls one by one (privacy check, schema guard, withdrawn-reprint block, 2-spot hold, exact PDF text equality, egress monitor). | Every targeted regression test **must fail** on its mutant for the expected assertion, then pass when restored. |
| **AF-E6** | AI upgrades weak/conditional evidence into approval | Synthetic claims like *"Council approved"* or categorical `PIP-16` refusal overstatement. | Claim-policy linter flags unsupported approval wording; qualified wording passes; human review checklist covers semantics. |

#### Layer B — Runtime-AI Architectural Exclusion Assurance Cases (`AF-R1`..`AF-R5`)

| ID | Excluded Runtime AI Failure | Why It Matters at NPE | Structural Proof Executed in CI |
| --- | --- | --- | --- |
| **AF-R1** | Hallucinated hands-on / hot-tool steps | Hot tools & safety first (`brief §8`, `SAN-11`, `HAL-37`, `MIR-20`). | Closed `topic.mode` catalogue; hands-on/revision inputs render human referral only, verified on extracted PDF. |
| **AF-R2** | Extractive / paraphrase meaning inversion | Dropping *"except damaged carriers"* passes token-subsequence checks while inverting safety. | Complete approved template rendering; PyMuPDF exact-text + bounding-box check blocks any omitted condition or clipped text. |
| **AF-R3** | External PII / family-data egress | `company §6`, `PIP-17`, `HEL-02` (weaker/`HST-04`), `OQ-35`. | Dependency audit + zero-attempt offline E2E prove zero data leaves the machine. |
| **AF-R4** | Prompt injection in untrusted source text | Untrusted wiki/slide metadata attempting to flip `ASK` → `LOCATE` or inject HTML/URLs. | Source text has zero instruction privileges; escaped text nodes + JS-disabled local PDF render verify literal rendering and 0 requests. |
| **AF-R5** | No internal inference / provider outage | `PIP-18` (no known model host; banned on core servers). | Cold start with no model weights, no API keys, and network disabled completes the full user journey. |

### 5.3 Dedicated 60-Second Thursday AI-First Showcase (Inside the 5-Min Demo)
1. **(10 s)** Show the architecture split: AI across discovery/design/build/testing; zero inference in the hall app.
2. **(12 s)** Show a real repo catch (e.g., how adversarial critique exposed condition-loss in token-subsequence shortening and single-spot vs. two-spot schema defects, driving the deterministic redesign).
3. **(15 s)** Run live `python -m process.guard demo condition-loss` — shows approved wording PASS and `"except damaged carriers"` removal BLOCKED (`PRINT_TEXT_MISMATCH`), plus mutant killed.
4. **(13 s)** Show `AF-E1..AF-E6` + mutation summary table (every control proved killable, zero tautological tests).
5. **(10 s)** Show exact tested release SHA, human-checked `process/ai-usage-log.md` entries, and 0 external connection attempts.

---

## 6. Strategic Judge-Risk Hedge & Optional Offline AI Audit Contingency

### 6.1 Honest risk assessment (Two Judge Interpretations)
Independent devil's-advocate scoring highlights an **asymmetric risk** if organisers interpret "AI-first execution" as requiring product AI on the messy synthetic datasets in `brief §6` (~120 stale 2022 slides, ~9,000 Hollow index rows + ~200 bodies lacking station/revision tags `PIP-07`):

| Posture | Delivery-Focused Judge | Product-AI-Focused Judge | 50/50 Expected | Max Regret |
| --- | ---: | ---: | ---: | ---: |
| **Posture 1:** Pure Zero-Runtime-AI Product + AI-First Delivery (this proposal's default) | **88 / 100** | 74 / 100 | 81.0 | 11 pts |
| **Posture 2:** Deterministic Hall App + Separately Runnable Offline AI Document Audit CLI | 87 / 100 | **83 / 100** | **85.0** | **2 pts** |
| **Posture 3:** Model-Off-First Hall App + Bounded Runtime Semantic Matcher | 84 / 100 | 85 / 100 | 84.5 | 4 pts |

*(Illustrative sensitivity estimates for a competently executed Thursday demo; not official rubric bands.)*

### 6.2 Exact Sunday morning clarification question (Real organisers / mentors — outside stakeholder chat)
> "We're deciding where AI genuinely adds value in Challenge F. Our main hall-floor workflow is safety-sensitive and runs more reliably without runtime model calls. For the 25% AI-first execution criterion and the requirement to explain and test important AI failure scenarios: (1) can a zero-runtime-AI product earn full marks and stay eligible to win through demonstrable AI-first engineering delivery plus executable engineering-pipeline AI failure tests? (2) If AI operating on NPE inputs is expected, would a separately runnable, human-reviewed offline document-audit tool (benchmarked against keyword search on legacy slides/Hollow pages) count fully, or must inference run live inside the app?"

### 6.3 Contingency trigger — Posture 2 (`tools/offline_audit`)
- **If organisers confirm Posture 1 earns full credit:** Keep **pure zero runtime AI** (zero model code anywhere in the product).
- **If organisers expect AI on project data (or Tuesday's Christmas Curveball drops untagged Hollow/slide datasets):** Activate a strictly decoupled offline CLI (`tools/offline_audit`) with its **own dependency lockfile**, **zero imports into `app/`**, **zero database write access**, and **local CPU or vetted synthetic-only inputs** (never real NPE text without Helga's written review `HEL-02`, `PIP-17`).
- **Benchmark gate before keeping it:** Compare against a normalized keyword + curated-alias baseline on 12 frozen synthetic change scenarios (20 known unlinked matches + distractors, human-frozen key, fixed review budget). **Keep the AI audit only if it finds meaningful additional true matches at equal or lower reviewer time with zero fabricated citations; if keyword+alias wins or ties, drop the model and present the negative experiment as AI-engineering evidence.**

---

## 7. Measurement Design, Pre-Pilot Comparators & Kill Criteria

### 7.1 Why we retire the single-technician historical M1 baseline
Comparing a future multi-veteran Electronics tally against Halvard's unseen ~1,100-mark Season 2026 tally is mathematically invalid even if the pages carry dates: one technician's mostly daytime benches (`HAL-03`, `HAL-04`), unrecorded asker identity, unknown safe-vs-supervised split (`HAL-05`), and fixed week-1 headcount excluding ~900 late starters (`SAG-47`) allow coverage changes alone to hide a 50% improvement or manufacture a fake 50% win. We also drop the unsupported 3–14 hours/technician extrapolation as a business-case headline.

### 7.2 Stage A — Pre-pilot feasibility & comparator experiments (before recommending a production build)
1. **A1 — Does the First-Hour Walk + Card help learners?** (Inert tabletop mock bench, counterbalanced tasks, identical teaching time and mandatory demonstrations): compare ordinary spoken orientation + existing mock card vs. Bench Guide walk + exact-spot reference. Measure independent routine lookup rate, mandatory escalation rate (100% required — any missed escalation halts for redesign), and help-point reachability.
2. **A2 — Does Bench Guide beat a disciplined manual process?** (Same synthetic source packs and changes, alternating facilitators): compare locked Word template + protected spreadsheet + numbered clipboard vs. Bench Guide across injected multi-copy changes, post-preview prints, stale reprints, conflicting slides, missing history, and office-closed handovers. **Decision rule: a tie on safety and total effort goes to the manual process.**
3. **A3 — Addressable question volume (K1, conditional on receiving the tally under `OQ-37` & `HAL-26` group):** Two station-experienced reviewers independently sort the frozen top-25 questions; denominator is **all marks within that frozen top set** (disputed/mixed/revision/FORGE items stay in the denominator with 0 numerator credit; report all-mark share separately).

### 7.3 Stage B — Electronics pilot measure (Oct–Dec 2027, subject to prior Council & Elf People written review)
- **Primary measure — Anonymous, voluntary hall paper check-in** collected after Shift 1, End of Week 1, and End of Week 2 (primary comparison point: Week 2; late starters pooled without identifying small cohorts):
  1. *"On this shift, how often did you need an experienced person beside you for routine work that did not require supervision?"* (`Throughout` / `Sometimes` / `Never` / `I did not do this kind of work`). Primary metric = `Throughout ÷ (Throughout + Sometimes + Never)`.
  2. *"When you needed help, was an experienced person available?"* (`Always` / `Sometimes` / `No` / `Did not need help`).
  3. *"Was there a time when you wanted to ask for help but did not feel able to?"* (`Yes` / `No` / `Prefer not to answer` — catches workers going quiet, `HAL-12`, `MIR-04`).
- **Privacy & comparison rules (`EIR-05`, `EIR-07`, `EIR-10` group, `EIR-21`, `EIR-22`, `EIR-34`):** Neutral collector outside rostering/rehiring; private unnoticed refusal; locked paper storage destroyed after aggregation; Council sets `min_group_size` on the written design; suppress counts and complementary totals; no cross-hall ranking (`EIR-19`). Because "throughout" naturally declines across weeks in any hall, **Season 1 reports a baseline only unless a credible same-hall comparison is agreed beforehand with Workshops and the Council.**
- **Operational & safety guardrails:** M2b withdrawal deadline compliance (both physical shift-end removal and pre-next-shift tick verified; zero real withdrawals = readiness drill only, not 100% field proof); M2c independent station spot-checks against physical equipment (`HAL-44`); M4 Electronics output attainment vs. frozen plan and hall overtime compared separately (`BRA-34`, `SAG-45` — requires data reconciliation `JUN-01`/`JUN-02` group). No live teaching timesheets during supervision (`HAL-50`).

### 7.4 Complete continuation & kill criteria (A0–A3, K1–K5)
*(All dates and thresholds below are proposed planning gates; NPE has approved none.)*

| Gate | Target Timing | Pass Condition | Failure / Missing-Evidence Outcome |
| --- | --- | --- | --- |
| **A0 — Hackathon engineering** | 17 Dec 2026 | Offline E2E journey, `D01`–`D24`, `AF-E1`–`AF-E6`, `AF-R1`–`AF-R5`, mutation checks green. | Cut scope before weakening safety or withdrawal invariants. |
| **A1 & A2 — Mock bench & manual comparator** | Feb–Jun 2027 | Guided walk improves routine lookup with 100% safe escalation; software prevents consequential escapes or saves total effort vs. manual template. | Redesign walk, or keep manual template and stop custom software build. |
| **K1 — Addressable repeat demand** | 31 Mar 2027 | Agreed eligible mark share in frozen top-25 (if tally received under `OQ-37`). | Ends repeat-question volume rationale (safety/withdrawal case assessed separately). |
| **K3 — Governance clearance** | 31 Mar 2027 | Written Works Council & Elf People acceptance of measurement, role records, logs, and voluntary checks (`EIR-04`, `EIR-29`, `SAG-46`). | No measured employee pilot in 2027. |
| **K2 — Operational ownership** | 30 Jun 2027 | Named Workshops duty role + qualified relief + same-shift withdrawal authority + funded October–December cover + written IT hosting/support split (`BRA-23`, `BRA-35`, `PIP-29`). | **Hard stop:** no operational cards deployed to any station. |
| **A3 — Pre-season readiness** | 31 Aug 2027 | Legacy card audit, comprehension/language-access check (`P-08`, `SAG-36`), office-closed handover drill, and two-copy withdrawal drill pass. | Stay off the floor for Oct 2027. |
| **K4 — Safety stop** | Continuous | Zero wrong cards at benches, zero missed physical/tick withdrawal deadlines, zero safety/supervision breaches (`BRA-22`, `SAN-11`, `TOV-02` group). | Immediate containment, pilot stop, persistent DB lock, and separate reauthorisation. |
| **K5 — Expansion (all outcomes closed)** | Jan 2028 | Valid comparator + primary check-in improves + all guardrails (access to help, hesitation, safety, output, overtime, net operating burden) hold. | Any single failed guardrail, K4 breach, negative net capacity, or missing comparator → **no expansion** (baseline/redesign only). |

### 7.5 Honest February 2027 funding ask
Because the Season 2027 budget is decided in February (`brief §2`) before any October floor result can exist, the February ask is **a small, capped feasibility allocation** (e.g., ~5–6 internal person-days across Workshops, IT, Elf People, Quality, and 4 covered veteran hours plus mock print materials — team illustration, uncosted by NPE) to execute A1, A2, K1, K3, and full lifecycle costing — **not** a premature commitment to a full production build. Full pilot costing must include build, covered preparation, displaced evergreen/maintenance work (`BRA-35`), October–December relief, printing, IT hosting/support (`PIP-29`), and Year-2 upkeep (`EDW-01`, `PIP-26`). The payer below €50,000 remains unknown (`BRA-31`, `SAN-12`, `EDW-01` group).

---

## 8. Two-Day Hackathon Build Plan, Acceptance Tests & 5-Min Live Demo

### 8.1 Realistic build budget (team estimates, Tue 15 – Wed 16 Dec)
Net capacity taken from earlier reviews: ~27 person-hours for 2 developers, ~40 person-hours for 3 developers, with **Wednesday 12:00–15:00 explicitly protected for the Christmas Curveball** (`OQ-38`).

| Workstream | 2-Person Core (21 h + 6 h Curveball) | +3rd Developer Hardening (+10 h + 3 h Curveball) |
| --- | ---: | ---: |
| Environment, clean reset & CI runner (`python -m process.ci`) | 1.5 h | +0.5 h |
| SQLite `STRICT` schema, triggers, views, seeded fixtures & aliases | 3.0 h | +1.5 h (2nd-station & concurrency race fixtures) |
| Atomic withdrawal, `print_issue` serials, reprint lock & immutable K4 | 4.0 h | +1.5 h (Hypothesis state-machine fuzzing) |
| 3 minimal hall-office screens + scoped session/CSRF | 4.5 h | +1.0 h (UX clarity & error paths) |
| Shared HTML/CSS print templates (all 7 paper outputs + A6 PDF) | 2.5 h | +2.0 h (PyMuPDF geometry/clipping checks) |
| Guardrails + `AF-E1..AF-E6` + `AF-R1..AF-R5` + mutation checks + offline E2E | 4.0 h | +2.5 h (independent adversarial fixture set) |
| Physical mock bench props, `ai-usage-log.md` curation & timed rehearsal | 1.5 h | +1.0 h (office-closed drill & backup rehearsal) |
| **Planned product & verification total** | **21.0 h** | **31.0 h** |
| **Protected Curveball & recovery reserve** | **6.0 h** | **9.0 h** |
| **Total capacity** | **27.0 h** | **40.0 h** |

**Hard Wed 12:00 freeze rule:** The offline browser journey, two-copy withdrawal, reprint refusal, missing-history notice, schema/privacy allowlist, and zero-egress test must all pass before any optional polish or Posture-2 CLI work starts.

### 8.2 Deterministic acceptance suite (`D01`–`D24`, plus `AF-E1`–`AF-E6` & `AF-R1`–`AF-R5`)
- **Content & safety (`D01`–`D08`):** Confirmed `LOCATE` prints with pinned safety block; unreviewed `SLIDE`/`WIKI` cannot publish; revision questions & FORGE steps print human referral only; contradictory `source_fact` locations block release; ambiguous aliases surface all matches; unindexed legacy refs stay flagged as unverified; missing prior edition forces the incomplete-history warning on the Change Strip.
- **Physical copies & transactions (`D09`–`D18`):** Two spots for one card and two serials at one spot all appear; copy issued after preview is caught in `BEGIN IMMEDIATE` commit; withdrawn/expired edition reprint is refused; mismatched safety-block revision fails FK; pending print job stays in reconciliation; late physical removal or late tick triggers immutable `k4_failure`; failed transaction rolls back cleanly.
- **Security, layout & offline (`D19`–`D24`):** Wrong hall/role returns 403; PyMuPDF verifies exact complete wording and A6 margins/no clipping; full Playwright E2E succeeds with external network disabled and 0 non-loopback attempts; office-closed numbered-slip drill preserves hold; schema/privacy guard rejects any worker-tracking column or analytics.

### 8.3 Five-minute Thursday live demo script (inert mock bench + local app)
- **0:00–0:25 — Problem at the bench:** Newcomer asks where spare trays live; returner remembers last year's shelf.
- **0:25–0:55 — First-Hour Walk:** Trainer uses the 1-page walk, points to the help point and exact-spot card, demonstrates a hands-on step. Newcomer later completes a routine lookup unaided; unfamiliar revision marking triggers stop-and-ask.
- **0:55–1:25 — Planned rack change on floor:** Technician pulls the card immediately (exposing permanent Stop Card) and hands numbered slip `017` to the hall role.
- **1:25–2:25 — Atomic withdrawal & multi-copy control:** Office registers slip `017`. App shows alias match, conflicting 2022 slide, both registered bench copies, and linked sheets. Commit withdraws atomically; attempting to reprint Edition 1 fails; removing 1 of 2 copies keeps alert open and blocks Edition 2 release.
- **2:25–3:05 — Reconciliation, Edition 2 & back to the elf:** Second copy recovered, both deadline checks recorded, conflict resolved at bench, Edition 2 + First-Morning Sheet + incomplete-history Change Strip rendered as A6/A4 PDFs. Newcomer finds relocated tray; returner sees the change and asks for demonstration.
- **3:05–3:30 — Failure resilience:** Show late-removal K4 persistence test and confirm zero network / zero model calls.
- **3:30–4:30 — AI-First Engineering Showcase (60 s):** Live guardrail demo (`condition-loss` block + mutant kill), real multi-model repo catches, `AF-E1..AF-E6` + `AF-R1..AF-R5` results, and human-verified `process/ai-usage-log.md`.
- **4:30–5:00 — Honest business close:** State what the mock demo proved, the Stage A manual-template test, the Council-reviewed Stage B check-in, and the unresolved October ownership prerequisite.

---

## 9. Decisions Needed on Sunday Morning (Before Writing `gate-1/`)

1. **Send the 1-minute organiser clarification (§6.2)** alongside the P0 logistics request (company GitLab URL, VPN + push test for 2 teammates, permitted supporting files, missing organiser slides `OQ-38`, synthetic datasets `OQ-37`).
2. **Choose Posture 1 vs. Posture 2** based on the organisers' reply (defaulting to Posture 1 if delivery AI gets full credit, or Posture 2's decoupled offline audit CLI if product-data AI is expected and beats the keyword+alias baseline).
3. **Adopt the proposal direction in [`README.md`](README.md)** (recording the dated team decision per `AGENTS.md` Rule 7 before creating `gate-1/business-statement.md` and `gate-1/technical-solution-overview.md`).
4. **Lock prototype stack** via a 1-hour Sunday laptop spike (Python/FastAPI vs. Node 24/TypeScript + SQLite + Chromium PDF).
5. **Confirm team headcount (2 vs. 3 builders)** and assign human owners for Gate 1 submission, safety policy, independent test key, and `process/ai-usage-log.md` reviews.

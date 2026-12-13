> **Status.** v3 draft by GPT-6.3 Astra Ultra + Gemini 4 Neon, revising Option 1 Bench Guide after independent Gemini critique and Astra cross-critique ([`../review/option-c-astra-cross-critique.md`](../review/option-c-astra-cross-critique.md)). Revised 13 Dec 2026 by AI agent (Gemini Neon) applying scored review edits; not reviewed by the team. **Unadopted by the team.** No stakeholder or Works Council approval exists. Costs and effort are team assumptions. Organiser slides ("10–17 December", "How we judge") are available locally while the repo source copy remains outstanding (`OQ-38`).

# Bench Guide — Zero-Runtime-AI Hall App + Bounded Offline AI Prep (v3)

## 1. Executive Summary

Give Electronics newcomers and returners reliable paper guidance at the exact station, while experienced technicians retain responsibility for demonstrations, safety and changes.

- **Floor operation (100% zero runtime AI).** A deterministic hall-office application controls one current station edition, printed copies, withdrawal and shift handover. Zero runtime AI, employee profiles or core-system changes.
- **Pre-season preparation (bounded offline AI).** An isolated offline preparation tool proposes evidence-backed legacy-document flags and first-pass bilingual drafts. Humans control every publication decision; each AI task is benchmarked against manual curation and removed if it does not beat the baseline.
- **L3 AI-first engineering.** Existing repo practices combine curated single-source context, blind multi-model critique, independent-context test authoring, deterministic CI (`python -B -m process.ci`), and human verification — extended with static offline-prep firewall checks (`AF-E7`) and planned runtime isolation tests.
- **Explicit exclusion.** Standing HR, exit-survey and incident analytics ("Engine 1") are excluded: their fields, permissions and recurring-use conditions cannot establish station-level impact reliably (`brief §6`, `EIR-36`, `SAG-42`, `SAG-50`).

**Hypothesis.** Reliable location references and explicit handovers reduce repeated interruptions and shadowing while preserving safe escalation. One technician's unseen tally supports investigating this opportunity without establishing recoverable hours (`HAL-03`, `HAL-05`, `HAL-12`). Electronics is the proposed first hall: Bram singled out Electronics soldering and test stations (`BRA-05`, no documented overlap or transfer), and 9 of 14 Electronics setup technicians are eligible for retirement with no named successors reported by Halvard (`HAL-13`, hall-level exposure) within Saga's ElfHR three-season planning window for ~1,900 (~14%) permanent workers company-wide — actual departure dates remain unknown (`SAG-10`).

## 2. Exact AI Boundary — Where Non-AI Fails and Where AI Stays Banned

**Exactly two offline tasks warrant experimentation:**

| Task | Why deterministic processing alone falls short | Publication authority |
| --- | --- | --- |
| Legacy prose triage | SQL cannot infer station applicability or contradictions from unstructured wiki and slide text (`PIP-07`, `SAG-18`). | Technician verifies candidate facts at the physical station. |
| Bilingual drafting and floor-word glossary | Fixed dictionaries miss contextual workplace vocabulary (`MIR-21`). | Open condition: a funded bilingual station reader checks every translated line (`SAG-36`, `OQ-33`). Today at Halvard's stations no one checks translated safety instructions and whoever is nearby translates ad hoc (`HAL-58`, `HAL-59`, one technician's stations); without a qualified reader, offline drafting yields no publishable output. |

**Five hard bans apply across both components:**

1. No runtime inference, chatbot, generated safety advice or automatic publication (`HAL-37`, `HAL-53`, `SAN-11`).
2. No external AI services or outbound NPE content transfers without Helga Vinter's written clearance (`company §6`, `PIP-17`, `PIP-31`, `PIP-35` — Pip's two accounts differ on whether clearance covers any external text or only new family-data use; see §4).
3. No language model on core-system servers and no integration with live production systems (`PIP-18`, `company §6`).
4. No HR records, survey comments, incident descriptions, family data, recordings or private bench notes in AI inputs (`EIR-36`, `SAG-50`, `PIP-17`).
5. No employee tracking, question histories, readiness scoring, returner classification or language profiles (`EIR-02`, `EIR-40`, `SAG-36`, `company §6`).

## 3. Product Design — Bench Guide Floor Runtime (Zero AI)

**Authoring.** Offer voluntary 20–30 minute off-season conversations at the veteran's bench. A peer takes pencil notes. The veteran keeps control of them, may refuse without penalty and shares rough notes only with that peer until sign-off. Credit reads `"Confirmed by a setup technician"` (`HAL-54`, `HAL-55`). Consult the Council before rostering time (`EIR-37`).

**Controlled paper outputs:**

| Output | Content and boundary |
| --- | --- |
| First-Hour Walk | One A4 page covering station order and stable locations only. Exclude board revisions, machine settings and sensory judgment (`HAL-53`). |
| Exact-Spot Card | A6 landscape, versioned human-authored safety block, one verified location, stop-and-ask route, helper role and physical location, edition, serial and verification date. Test readability with gloves at arm's length (`HAL-23`, group, `HAL-38`). |
| Permanent Stop Card | Backing exposed when a safety-relevant card comes down, directing workers to qualified help. Workshops and Quality would define proportionate withdrawal rules for ordinary packing (`SAN-17`). |
| Orientation Sheet | Short practical directions covering facilities, helpers, hall purpose, shifts and differences between halls (`MIR-32`). |
| Year-1 Change Strip | Manually record individually verified changes. Mark missing or partial history explicitly. Never infer that nothing changed (`HAL-49`, `BRA-39`). |

Offer the walk, sheet and strip to everyone, including late starters. Record neither returner status nor usage, and make optionality explicit (`EIR-40`, `SAG-35`). Only stable `LOCATE` facts provide independent answers; route board identification, setup, machine judgment and unresolved reject procedures to `SHOW` or `ASK` (unknown topics default to `ASK`; `HAL-37`, `HAL-47`, `BRA-07`).

**Languages.** Bind reviewed variants to the same edition, displaying the language label and dated English original together and withdrawing them together (`SAG-36`). Open condition: Saga could identify no qualified reader for any language (`SAG-36`, `OQ-33`), and at Halvard's stations no one checks whether translated safety instructions match the original while whoever is nearby translates ad hoc (`HAL-58`, `HAL-59`, one technician's stations). Without an appointed, qualified bilingual station reader, withhold that variant and arrange staffed demonstration and comprehension checks (`HAL-40`, `SAG-36`).

**Withdrawal and replacement (redesigned after `HAL-57`):**

1. Pull suspect safety guidance immediately, expose the Stop Card and alert the duty role verbally — zero peak-shift paperwork for technicians (`HAL-51`, `HAL-57`).
2. The office atomically withdraws the edition, blocks reprints, enumerates affected copies and distinguishes active bench hooks from loose spares.
3. Once the active bench hook is physically cleared, place the independently verified replacement card (marked `SUPERSEDES ED. N`) on the cleared active hook while any missing spare remains held for recovery under `UNRECOVERED_COPY` with its own recovery deadline (`HAL-57`, `BRA-38`). Open October condition: checking a corrected card is currently nobody's assigned job (`BRA-41`); setup technicians have station authority but stay beside newcomers with no spare October time in Bram's view (`BRA-42`), and hall leads sign off on stations while running the shift plan away from the bench (`BRA-43`, Bram alone). Funded cover and assigned verification authority must be settled before October use.
4. Rehearse an unverified active hook and a receiving-shift handover drill with a physical sweep — cross-station and incoming-shift notification is currently unverified (`BRA-40`, `OQ-41`). Unverified active hooks block release; missed safety deadlines record immutable K4 and scope the issuance lock to the affected station with documented escalation (`HAL-57`, `BRA-40`).

## 4. Bounded Offline Prep Tool (`tools/offline_prep/`)

**Separate executable, environment and dependency lockfile.** `AF-E7` in `process/guard.py` statically scans Python AST and literal paths so `app/` does not import `offline_prep` and `tools/offline_prep/` contains no cloud/network SDK imports, `sqlite3` imports, or personal-dataset path references ([`../tools/offline_prep/prep_contract.py`](../tools/offline_prep/prep_contract.py); planned code cleanup will rename its legacy "Option C" docstring label to "Bench Guide v3"). Static scanning alone does not establish process isolation: before claiming OS/process isolation, require a planned launch-time permission test verifying blocked network egress, denied database write access and denied printer access.

- **Inputs.** Human-screened, explicitly authorised non-personal Hollow bodies and 2022 slides for triage. Translation receives only a separately supplied, bench-verified English card snapshot. Exclude author metadata and uncertain documents (`PIP-17`).
- **Output & planned authenticity check.** Private `PRIVATE_DRAFT_UNVERIFIED` JSON containing source identifier, content digest, exact quotation and offsets, proposed flag or candidate wording, and review status. The current `SourceExcerpt` contract enforces only permitted `kind` and a non-empty quote; as planned build-sprint work, add a deterministic pre-review verifier that checks `doc_id`, content digest, character offsets and verbatim quote against the screened input corpus before human review, rejecting fabricated-but-well-formed citations (exercised in `AF-P1` against `DAT-18` synthetic conflict fixtures).
- **Translation.** Carries target language, glossary suggestions, dated original reference, and SHA-256 of the canonical English `card_version` (including safety block). Any English change invalidates the draft; unreviewed drafts cannot print (`SAG-36`). Open condition: bilingual drafting has value only once an appointed, qualified station reader reviews every line (`HAL-58`, `HAL-59`, `SAG-36`, `OQ-33`).
- **Human transfer.** A technician independently checks the station and enters verified facts. A qualified bilingual reader separately checks translated meaning. No AI-generated JSON writes directly to SQLite.
- **Sample coverage.** The five synthetic datasets arrived in six files (`OQ-37`; Halvard's tally transcription remains outstanding): 112 course slides (19 revised 2021, 93 in 2022; 74 title-only; none naming a production hall or machine; `DAT-14`), 9,000 Hollow index rows (1,421 with no live owner; `DAT-16`), and 203 full Hollow page texts with unknown selection (`PIP-03`, 81.3% placeholders/pointers plus seeded contradictions and three pages missing from the index; `DAT-18`). Synthetic counts describe the sample only, not NPE records; report screened, processed, rejected and unexamined counts separately.

**Hackathon vs. NPE production.** In the hackathon, run a pinned, locally available open-weight model on an isolated team machine using synthetic fixtures only (recording model, licence, hardware, latency and failures). NPE production requires IT sizing and funding for a dedicated non-core data-centre host, named support, screening procedures, retention limits and Helga Vinter's written view — Pip knows of no ready model host and has supplied no cost estimate (`PIP-18`, `PIP-24`, `PIP-32`). Keep the written NPE data boundary prohibiting external AI services or outbound transfers without Helga's written clearance for an exact payload: Pip gave two differing accounts alone — requiring Helga's approval for any external text even without names or family data (`PIP-31`) versus tying approval to new use of family data without pointing to a written page (`PIP-35`, matching `company §6` and weaker `HEL-02`, while Helga cannot be asked reliably alone under `HST-04`).

**Keep-or-remove gate.** Compare blinded reviewer-labelled fixtures against keyword/alias search plus human review on precision, recall, unsupported claims, translation edits and total reviewer minutes. Retain each AI task only if it improves the manual baseline without safety escapes or accepted fabricated evidence; otherwise drop it.

## 5. Architecture, Enforced SQLite Schema & Login/Privacy Firewall

```mermaid
flowchart LR
    F["Screened sources"] --> T["Isolated offline prep"]
    T --> D["Private unverified JSON"]
    D -. "Human review only" .-> B["Physical bench verification"]
    B -->|"Manual entry"| A["Deterministic hall office app"]
    G["Individual IT login"] -->|"Role only"| A
    G --> L["Separate IT security log"]
    A --> S[("SQLite STRICT")]
    A --> R["Local controlled print"]
    R --> H["Paper hook and handover"]
```

**Existing schema.** [`bench-guide-schema.sql`](bench-guide-schema.sql) defines 25 `STRICT` tables, 16 triggers and the `issuable` view. In SQL today (`bench-guide-schema.sql` §F), `issuable` together with `issue_guard` and `out_guard` enforces `BENCH`-only, non-expired, review-cleared **print eligibility** (copy issuance and `OUT` release), alongside one live station edition, versioned safety blocks, immutable `card_translation` (with `english_sha256` & `dated_original_ref`), `unrecovered_copy_exception` and permanent K4 records. An edition row may currently transition from `DRAFT` to `LIVE` before meeting `issuable` criteria.

**Planned pre-deployment schema and operational hardening (identified by live SQLite cross-critique and review):**
- **Activation check for `LIVE` semantics:** Add a planned `DRAFT -> LIVE` trigger matching the chosen semantics of `LIVE` (blocking activation unless items are `BENCH`-verified, unexpired, safety-block aligned and review-cleared).
- **Hook vs. spare separation & station-scoped K4:** Add immutable `HOOK` vs. `SPARE` copy classification, authorising role, separate spare-recovery deadlines and spare-only exception enforcement so active hooks cannot be misclassified as missing spares and a cleared active hook can receive an independently verified replacement while a missing spare remains held for recovery (`HAL-57`, `BRA-38`). Scope the `k4_failure` issuance lock in `issuable` to the affected station with documented escalation rather than locking unrelated stations globally.
- **Language print guards & physical drills:** Validate language variants (`card_translation` hash, reader sign-off and edition currency; `SAG-36`) at both `PENDING` (`issue_guard`) and `OUT` (`out_guard`), paired with receiving-shift physical sweep and cached-PDF operational drills (database integrity alone cannot prove what hangs on a wall; `BRA-40`).
- **Multi-hall migration & duty-holder continuity:** The single-hall `hall (h = 1)` constraint serves the hackathon slice; broader proof in more than one hall (`SAN-16`, Santa alone: one hall is not enough) requires migrating to hall-scoped keys or running isolated per-hall instances/fixtures. Because a role label outlives departures only if someone actively holds it (`PIP-30`, alone), maintain a named live duty-holder and named deputy outside the app, with a proposed vacancy rule that halts routine issuance during a vacancy and routes immediate safety withdrawals to the hall lead / Quality escalation path (`PIP-30`, `SAN-17`, `SAN-18`).

**Login & privacy firewall.** Propose individual IT authentication with role-only application permissions — no shared accounts (`PIP-33`), no `elf` table, no identifiable application audit trail. Pip left acceptance of this split open (`PIP-33`), and role + station + week can still identify someone (`EIR-33`). Eira's five written safeguards must be resolved before starting (`EIR-39`): (1) IT-log readers, security purpose and retention; (2) logs never joined to app records or used for rostering, performance, contracts or rehiring; (3) every secondary-use request goes to the Council first; (4) Council-set reporting minimum preventing small-group or single-role identification; (5) Council reviews the complete design before start. Require joint review with Elf People, IT and Helga (`brief §8`, `PIP-32`, `OQ-53`).

## 6. L3 AI-First Engineering Delivery & Executable Failure Suite

**Live evidence running in Git today (`python -B -m process.ci`):** 330 canonical findings across 79 sessions (0 errors), 0 guardrail violations across this proposal, schema and `tools/offline_prep/`, and **44 passing tests in ~0.4 s** (`AF-E1`–`AF-E7`, `AF-R2`, plus `AF-E5` killing 7 disabled Python controls and a dropped SQLite K4 trigger). Real multi-model catches already logged in [`../process/ai-usage-log.md`](../process/ai-usage-log.md): blind Astra grilling (33 semantic catches), blind Astra test authoring (Python 3.11 import + `## P-nn` spec drift), zero-echo `AF-E2` protected-content redaction tests catching 22 live leaks in PR #11 discovery files, independent Gemini data critique (killing Engine 1), and Astra's live SQLite schema reproduction. Equal 25% judging weights come from the locally available organiser slide "How we judge" while the repo source copy remains outstanding (`OQ-38`). Existing CI checks below are live; `AF-P1`–`AF-P4`, runtime permission tests and `LIVE` activation-trigger tests are planned for the build sprint.

| Test | Required failure behaviour (status) |
| --- | --- |
| `AF-E1` | Reject invented, absorbed or retired citations and unresolved source paths. *(Live in CI)* |
| `AF-E2` | Run protected-content redaction tests (rejecting protected synthetic markers and redacted fingerprints) with zero-echo diagnostics. *(Live in CI)* |
| `AF-E3` | Enforce the positive 25-table SQLite allowlist, rejecting extra tables/columns. *(Live in CI)* |
| `AF-E4` | Reject runtime AI dependencies, outbound network calls and external template URLs. *(Live in CI)* |
| `AF-E5` | Mutation harness disables 7 Python controls and drops SQLite's K4 trigger; every mutant must fail. *(Live in CI)* |
| `AF-E6` | Reject unsupported stakeholder endorsement claims and categorical `PIP-16` overstatements. *(Live in CI)* |
| `AF-E7` | Statically scan `app/` and `tools/offline_prep/` for offline-prep imports in `app/`, cloud/network SDKs, `sqlite3` imports, or personal-dataset refs; `prep_contract.py` contract checks also enforce source kind and `SAG-36` reader gates. *(Live in CI; planned launch-time permission test required before claiming process isolation)* |
| `AF-R1`–`AF-R5` | Closed `topic.mode` (`R1`, *planned*), exact normalized copy check via `python -m process.guard demo condition-loss` (`R2`, *live*), offline E2E (`R3`, *planned*), inert text render (`R4`, *planned*), zero-weight cold start (`R5`, *planned*). |
| `AF-P1`–`AF-P4` | Planned build-sprint offline-prep tests: fabricated-but-well-formed quotes/offsets verified against screened input including `DAT-18` conflict fixtures (`P1`), negated/stale translations (`P2`), prompt injection (`P3`), synthetic personal/family markers blocked before inference with zero-echo diagnostics (`P4`). |

## 7. Measurement, Manual-Binder Comparator & Kill Criteria

**Retire M1.** One technician's unseen historical tally mixes supervised and routine questions, covers mostly daytime work and records no coaching minutes (`HAL-03`, `HAL-04`, `HAL-05`); fewer questions alone can mean elves going quiet (`HAL-12`).

**Headline baseline (pre-rollout physical census).** Before rollout, run a physical census of all in-scope bench spots checked against the physical station rather than undated cards, whiteboards or hall spreadsheets (`HAL-44`, `HAL-56`). Station records cover equipment rather than elves, subject to Council review of concrete fields and readers (`EIR-14`). Report confirmed current editions, exposed Stop Cards and unchecked spots separately. Per Santa's request for honesty about what can and cannot be shown (`SAN-10`), verified-edition coverage measures paper safety and currency at the bench only — it does not measure time to work alone, leaving the independence gap open until comparable Stage B evidence exists (`P-11`).

| Stage | Decision rule |
| --- | --- |
| **A2 — Synthetic comparator** | Run identical changes, stale reprints, missing spares, incomplete histories and handovers through Bench Guide vs. a locked Word master + single-issuer numbered binder. Reject consequential safety escapes; compare full effort — **a tie goes to manual.** |
| **K3 — Governance first** | Before any employee exercise, resolve Council, Elf People, IT and DPO requirements (consent, unnoticed refusal, complaints, access, retention, destruction, small-group rules, measurement purpose; `EIR-21`, `EIR-22`, `EIR-39`). |
| **A1 — Voluntary mock bench** | After K3, counterbalance spoken orientation vs. walk + card on correct lookup and mandatory escalation; results stay inside exercise; any missed safety escalation stops the trial. |
| **A3 / K1 — Addressable demand** | Obtain tally transcription + Halvard's walkthrough (`HAL-26` group, `OQ-15`, `OQ-37`); independently classify common questions before estimating addressable volume. |
| **K2 — Peak ownership** | Require funded station-qualified duty holder (named outside the app), named deputy, proposed vacancy rule with immediate safety escalation, same-day withdrawal authority and named December support; zero extra Oct–Dec veteran workload; account for displaced off-season work (`BRA-23`, `BRA-24`, `BRA-35`, `PIP-29`, `PIP-30`, `SAN-17`, `SAN-18`). Open October condition: checking a corrected card is nobody's assigned job today (`BRA-41`), setup technicians lack spare October time beside newcomers (`BRA-42`) and hall leads run the shift plan away from the bench (`BRA-43`). |
| **K4 — Physical safety** | Adopt Bram's stop trigger: stop pilot on **any wrong or out-of-date card at a bench** (`BRA-22`, one answer reacting to the 11 Dec description), missed active-hook clearance, or failed receiving-shift handover; preserve failure evidence. |
| **K5 — Expansion** | Require fewer interruptions and lower hall-level shadowing hours with safety, output and overtime no worse; without comparable evidence, report descriptive results only (`BRA-22`, `BRA-34`, `SAG-45`). |

**Stage B — Electronics pilot.** Predefine comparable intake windows and response coverage; bench-shifts serve as denominators only; zero individual timing or hazardous-work paperwork (`EIR-22`, `HAL-50`). Offer everyone a voluntary, translated, **checkbox-only** check-in during tea break away from the hall door asking two hall-condition questions (*"Were the station references clear today?"* and *"Was experienced help available when needed?"* — `Yes / Sometimes / No / Unable to tell`), with zero handwriting or self-rating, small halls skipped, and a neutral collector agreed with the Council (hall leads excluded; Elf People neutrality unresolved; `EIR-35`, `MIR-33`, `BRA-37`, `SAG-52`). Open identification and governance conditions stated by Eira alone on a description (not a Council decision; `EIR-42`–`EIR-48`): apply the minimum group size to every reported slice and within every answer category including `Unable to tell` so day/shift comparisons cannot expose an answer by subtraction (`EIR-42`, `EIR-45`); prevent box-watching and any handwriting, tick-style or hall/shift narrowing (`EIR-43`, `EIR-44`); give the Council a written account of key-holder, counter, witness and exact paper-destruction timing (`EIR-46`); include a written rule against leads calling attention to dissenting answers even when figures hide identities (`EIR-47`); guarantee free refusal and address Eira's further non-identification conditions (`EIR-48`). Demonstrate knowledge transfer through task performance checked by the expert (`SAN-03`), replicate in more than one hall (`SAN-16`), and address cross-hall visibility separately (`OQ-58`).

**February 2027 feasibility ask.** Cap exploration at 6 internal person-days using existing print stock (zero hardware purchase). Stop at the cap; produce whole-year costs including prep hosting, screening, readers, relief, IT support and Year-2 succession, naming a payer, duty-holder and deputy before deployment (`PIP-32`, `SAN-18`, `OQ-11`, `OQ-54`). Both Year-2 costs and the Year-2 owner/decider remain open: Santa named Mrs. Claus, Bram and Pip as people to ask, not an owner (`SAN-18`, `SAN-19`). Spending over €50,000 requires Edwin Ledgerwood and over €500,000 requires Santa (`company §6`).

## 8. Two-Day Hackathon Build Scope & Team Sync Decisions

**Two-person core (~18–20 combined person-hours including reserve, team estimate).** Synthetic fixtures exclusively; zero live disruption (`brief §7`, `BRA-06`). Keep the live demo focused on one station while documenting the multi-hall migration path (or running a separate second-hall fixture) to address `SAN-16`.

| Owner | Deliverable |
| --- | --- |
| Builder A | One station, two controlled copies (`HOOK` vs. `SPARE`), one change, two office views (*Prepare/Publish* & *Withdraw/Reconcile*), one A6 print template, active-hook replacement with a missing-spare exception, plus rehearsed unverified-hook block and receiving-shift sweep. |
| Builder B | Isolated offline prep CLI on synthetic wiki and slide fixtures, pre-review `SourceExcerpt` verifier (`doc_id`, digest, offsets, verbatim quote), one bilingual draft, `AF-P1`–`AF-P4` tests, planned launch-time permission test, and pre-run prep comparator metrics. |
| Together | Offline browser end-to-end journey, physical swap and receiving-shift handover rehearsal, failed-publication demo, and live `python -B -m process.ci`. |

**Demo journey.** A newcomer locates a verified item, encounters a change, sees the Stop Card, experiences an unverified-hook block and receiving-shift sweep, and receives independently verified replacement guidance on the cleared active hook despite a missing spare; separately demonstrate a rejected fabricated-but-well-formed quotation and a blocked unreviewed translation. Defer production model hosting, automated supplementary sheets, multi-hall administration and real employee measurement. Run the offline prep comparator beforehand on synthetic fixtures and show its recorded result and limitations if local inference fails on demo day, preserving the full live deterministic journey — distinct from NPE's production-host gap (`PIP-18`).

**Schedule and judging (from locally available organiser slides "10–17 December" and "How we judge"; repo source copy outstanding under `OQ-38`).** Monday 14 December 18:00 Kyiv Gate 1 submission (two finalised documents pushed to the company GitLab repository over VPN), equal 25% judging weights across four criteria, Tuesday–Wednesday build and Curveball, and Thursday's 5-minute live demo plus 3-minute Q&A. Retain the company GitLab repository URL and dual-teammate VPN access check.

**Team sync decisions:**
1. Adopt or reject **Bench Guide v3** as the Gate 1 direction and record any dated team decision in [`README.md`](README.md).
2. Agree the two-person build boundary, manual comparator and keep-or-remove bar for each offline AI task.
3. Obtain Halvard's still-outstanding tally transcription (`OQ-37`), add a repo copy of the locally available organiser slides (`OQ-38`), and confirm the company GitLab URL and VPN access for two teammates.
4. After selection, extract concise `gate-1/business-statement.md` and `gate-1/technical-solution-overview.md` against `brief §10`.

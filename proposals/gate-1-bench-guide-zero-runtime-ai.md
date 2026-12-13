> **Status.** v3 draft by GPT-6.3 Astra Ultra + Gemini 4 Neon, revising Option 1 Bench Guide after independent Gemini critique and Astra cross-critique ([`../review/option-c-astra-cross-critique.md`](../review/option-c-astra-cross-critique.md)) · 13 December 2026 · **Unreviewed and unadopted by the team.** No stakeholder or Works Council approval exists. Costs and effort are team assumptions. Slide-derived rules and scheduling remain pending `OQ-38`.

# Bench Guide — Zero-Runtime-AI Hall App + Bounded Offline AI Prep (v3)

## 1. Executive Summary

Give Electronics newcomers and returners reliable paper guidance at the exact station, while experienced technicians retain responsibility for demonstrations, safety and changes.

- **Floor operation (100% zero runtime AI).** A deterministic hall-office application controls one current station edition, printed copies, withdrawal and shift handover. Zero runtime AI, employee profiles or core-system changes.
- **Pre-season preparation (bounded offline AI).** An isolated offline preparation tool proposes evidence-backed legacy-document flags and first-pass bilingual drafts. Humans control every publication decision; each AI task is benchmarked against manual curation and removed if it does not beat the baseline.
- **L3 AI-first engineering.** Existing repo practices combine curated single-source context, blind multi-model critique, independent-context test authoring, deterministic CI (`python -B -m process.ci`), and human verification — extended directly to the preparation firewall (`AF-E7`).
- **Explicit exclusion.** Standing HR, exit-survey and incident analytics ("Engine 1") are excluded: their fields, permissions and recurring-use conditions cannot establish station-level impact reliably (`brief §6`, `EIR-36`, `SAG-42`, `SAG-50`).

**Hypothesis.** Reliable location references and explicit handovers reduce repeated interruptions and shadowing while preserving safe escalation. One technician's unseen tally supports investigating this opportunity without establishing recoverable hours (`HAL-03`, `HAL-05`, `HAL-12`). Electronics is the proposed first hall given reported urgency and retirement exposure — 9 of 14 setup technicians are eligible for retirement within three seasons, with actual departures unknown (`BRA-05`, `SAG-10`).

## 2. Exact AI Boundary — Where Non-AI Fails and Where AI Stays Banned

**Exactly two offline tasks warrant experimentation:**

| Task | Why deterministic processing alone falls short | Publication authority |
| --- | --- | --- |
| Legacy prose triage | SQL cannot infer station applicability or contradictions from unstructured wiki and slide text (`PIP-07`, `SAG-18`). | Technician verifies candidate facts at the physical station. |
| Bilingual drafting and floor-word glossary | Fixed dictionaries miss contextual workplace vocabulary (`MIR-21`). | Funded bilingual station reader checks every translated line (`SAG-36`, `OQ-33`). |

**Five hard bans apply across both components:**

1. No runtime inference, chatbot, generated safety advice or automatic publication (`HAL-37`, `HAL-53`, `SAN-11`).
2. No external AI services or outbound NPE content transfers (`PIP-17`, `PIP-31`, `company §6`).
3. No language model on core-system servers and no integration with live production systems (`PIP-18`, `company §6`).
4. No HR records, survey comments, incident descriptions, family data, recordings or private bench notes in AI inputs (`EIR-36`, `SAG-50`, `PIP-17`).
5. No employee tracking, question histories, readiness scoring, returner classification or language profiles (`EIR-02`, `EIR-40`, `SAG-36`, `company §6`).

## 3. Product Design — Bench Guide Floor Runtime (Zero AI)

**Authoring.** Offer voluntary 20–30 minute off-season conversations at the veteran's bench. A peer takes pencil notes. The veteran owns them, may refuse without penalty and shares rough notes only with that peer until sign-off. Credit reads `"Confirmed by a setup technician"` (`HAL-54`, `HAL-55`). Consult the Council before rostering time (`EIR-37`).

**Controlled paper outputs:**

| Output | Content and boundary |
| --- | --- |
| First-Hour Walk | One A4 page covering station order and stable locations only. Exclude board revisions, machine settings and sensory judgment (`HAL-53`). |
| Exact-Spot Card | A6 landscape, versioned human-authored safety block, one verified location, stop-and-ask route, helper role and physical location, edition, serial and verification date. Test readability with gloves at arm's length (`HAL-23`, group, `HAL-38`). |
| Permanent Stop Card | Backing exposed when a safety-relevant card comes down, directing workers to qualified help. Workshops and Quality define proportionate withdrawal rules for ordinary packing (`SAN-17`). |
| Orientation Sheet | Short practical directions covering facilities, helpers, hall purpose, shifts and differences between halls (`MIR-32`). |
| Year-1 Change Strip | Manually record individually verified changes. Mark missing or partial history explicitly. Never infer that nothing changed (`HAL-49`, `BRA-39`). |

Offer the walk, sheet and strip to everyone, including late starters. Record neither returner status nor usage, and make optionality explicit (`EIR-40`, `SAG-35`). Only stable `LOCATE` facts provide independent answers; route board identification, setup, machine judgment and unresolved reject procedures to `SHOW` or `ASK` (unknown topics default to `ASK`; `HAL-37`, `HAL-47`, `BRA-07`).

**Languages.** Bind reviewed variants to the same edition, displaying the language label and dated English original together and withdrawing them together. Without a qualified bilingual station reader, withhold that variant and arrange staffed demonstration and comprehension checks (`SAG-36`, `HAL-40`, `OQ-33`).

**Withdrawal and replacement (redesigned after `HAL-57`):**

1. Pull suspect safety guidance immediately, expose the Stop Card and alert the duty role verbally — zero peak-shift paperwork for technicians (`HAL-51`, `HAL-57`).
2. The office atomically withdraws the edition, blocks reprints and enumerates affected copies. Inspect all active bench hooks before replacement.
3. An authorised duty role may record `UNRECOVERED_COPY` for a genuinely missing spare only, issuing the corrected card marked `SUPERSEDES ED. N` while keeping the recovery alert open.
4. Require a receiving-shift handover drill, physical sweep and deadline evidence. Unverified active copies block release; missed safety deadlines trigger immutable K4 (`HAL-57`, `BRA-40`, `OQ-41`).

## 4. Bounded Offline Prep Tool (`tools/offline_prep/`)

**Separate executable, environment and dependency lockfile.** Enforced by `AF-E7`: zero imports into `app/`, zero shared database writes, zero network egress, zero printing privileges, and zero automatic ingestion of drafts ([`../tools/offline_prep/prep_contract.py`](../tools/offline_prep/prep_contract.py)).

- **Inputs.** Human-screened, explicitly authorised non-personal Hollow bodies and 2022 slides for triage. Translation receives only a separately supplied, bench-verified English card snapshot. Exclude author metadata and uncertain documents (`PIP-17`).
- **Output.** Private `PRIVATE_DRAFT_UNVERIFIED` JSON containing source identifier, content digest, exact quotation and offsets, proposed flag or candidate wording, and review status.
- **Translation.** Carries target language, glossary suggestions, dated original reference, and SHA-256 of the canonical English `card_version` (including safety block). Any English change invalidates the draft; unreviewed drafts cannot print (`SAG-36`).
- **Human transfer.** A technician independently checks the station and enters verified facts. A qualified bilingual reader separately checks translated meaning. No AI-generated JSON writes directly to SQLite.
- **Sample coverage.** The promised sample holds ~200 full bodies across ~9,000 Hollow index entries and ~120 slides with unknown selection; report screened, processed, rejected and unexamined counts separately (`brief §6`, `PIP-03`, `OQ-37`).

**Hackathon vs. NPE production.** In the hackathon, run a pinned, locally available open-weight model on an isolated team machine using synthetic fixtures only (recording model, licence, hardware, latency and failures). NPE production requires IT sizing and funding for a dedicated non-core data-centre host, named support, screening procedures, retention limits and Helga's written view — Pip knows of no ready model host and has supplied no cost estimate (`PIP-18`, `PIP-24`, `PIP-32`); external fallback remains prohibited (`PIP-31`).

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

**Existing schema.** [`bench-guide-schema.sql`](bench-guide-schema.sql) defines 25 `STRICT` tables, 16 triggers and the `issuable` view — enforcing one live station edition, versioned safety blocks, `BENCH`-only publication, expiration, unresolved reviews, immutable `card_translation` (with `english_sha256` & `dated_original_ref`), `unrecovered_copy_exception`, copy issuance and permanent K4 records.

**Pre-deployment schema hardening (identified by live SQLite cross-critique):**
- Add immutable `HOOK` vs. `SPARE` copy classification, authorising role, separate spare-recovery deadline, and spare-only enforcement so active hooks can never be misclassified as missing spares and a valid spare exception cannot inadvertently trigger a global K4 lock while urgent correction proceeds.
- Add language-aware print guards at both `PENDING` and `OUT` plus physical sweep / cached-PDF operational drills (database integrity alone cannot prove what hangs on a wall).

**Login & privacy firewall.** Propose individual IT authentication with role-only application permissions — no shared accounts (`PIP-33`), no `elf` table, no identifiable application audit trail. Pip left acceptance of this split open (`PIP-33`), and role + station + week can still identify someone (`EIR-33`). Eira's five written safeguards must be resolved before starting (`EIR-39`): (1) IT-log readers, security purpose and retention; (2) logs never joined to app records or used for rostering, performance, contracts or rehiring; (3) every secondary-use request goes to the Council first; (4) Council-set reporting minimum preventing small-group or single-role identification; (5) Council reviews the complete design before start. Require joint review with Elf People, IT and Helga (`brief §8`, `PIP-32`, `OQ-53`).

## 6. L3 AI-First Engineering Delivery & Executable Failure Suite

**Live evidence running in Git today (`python -B -m process.ci`):** 293 canonical findings across 66 sessions (0 errors), 0 guardrail violations across this proposal, schema and `tools/offline_prep/`, and **44 passing tests in ~0.4 s** (`AF-E1`–`AF-E7`, `AF-R2`, plus `AF-E5` killing 7 disabled Python controls and a dropped SQLite K4 trigger). Real multi-model catches already logged in [`../process/ai-usage-log.md`](../process/ai-usage-log.md): blind Astra grilling (33 semantic catches), blind Astra test authoring (Python 3.11 import + `## P-nn` spec drift), zero-echo `AF-E2` catching 22 live `HAL-43` leaks in PR #11 discovery files, independent Gemini data critique (killing Engine 1), and Astra's live SQLite schema reproduction. Recorded 25% judging weight remains pending `OQ-38`.

| Test | Required failure behaviour (status) |
| --- | --- |
| `AF-E1` | Reject invented, absorbed or retired citations and unresolved source paths. *(Live in CI)* |
| `AF-E2` | Reject protected synthetic markers and `HAL-43` fingerprints with zero-echo diagnostics. *(Live in CI)* |
| `AF-E3` | Enforce the positive 25-table SQLite allowlist, rejecting extra tables/columns. *(Live in CI)* |
| `AF-E4` | Reject runtime AI dependencies, outbound network calls and external template URLs. *(Live in CI)* |
| `AF-E5` | Mutation harness disables 7 Python controls and drops SQLite's K4 trigger; every mutant must fail. *(Live in CI)* |
| `AF-E6` | Reject unsupported stakeholder endorsement claims and categorical `PIP-16` overstatements. *(Live in CI)* |
| `AF-E7` | Reject offline-prep imports in `app/`, cloud/network SDKs, SQLite writes, or personal-dataset refs in `tools/offline_prep/`. *(Live in CI)* |
| `AF-R1`–`AF-R5` | Closed `topic.mode` (`R1`), exact normalized copy check via `python -m process.guard demo condition-loss` (`R2`, *live*), offline E2E (`R3`), inert text render (`R4`), zero-weight cold start (`R5`). |
| `AF-P1`–`AF-P4` | Offline prep tests (for build sprint): fabricated quotes/offsets (`P1`), negated/stale translations (`P2`), prompt injection (`P3`), synthetic personal/family markers blocked before inference with zero-echo diagnostics (`P4`). |

## 7. Measurement, Manual-Binder Comparator & Kill Criteria

**Retire M1.** One technician's unseen historical tally mixes supervised and routine questions, covers mostly daytime work and records no coaching minutes (`HAL-03`, `HAL-04`, `HAL-05`); fewer questions alone can mean elves going quiet (`HAL-12`).

| Stage | Decision rule |
| --- | --- |
| **A2 — Synthetic comparator** | Run identical changes, stale reprints, missing spares, incomplete histories and handovers through Bench Guide vs. a locked Word master + single-issuer numbered binder. Reject consequential safety escapes; compare full effort — **a tie goes to manual.** |
| **K3 — Governance first** | Before any employee exercise, resolve Council, Elf People, IT and DPO requirements (consent, unnoticed refusal, complaints, access, retention, destruction, small-group rules, measurement purpose; `EIR-21`, `EIR-22`, `EIR-39`). |
| **A1 — Voluntary mock bench** | After K3, counterbalance spoken orientation vs. walk + card on correct lookup and mandatory escalation; results stay inside exercise; any missed safety escalation stops the trial. |
| **A3 / K1 — Addressable demand** | Obtain tally transcription + Halvard's walkthrough (`HAL-26` group, `OQ-15`, `OQ-37`); independently classify common questions before estimating addressable volume. |
| **K2 — Peak ownership** | Require funded station-qualified duty holder, relief, same-day withdrawal authority and named December support; zero extra Oct–Dec veteran workload; account for displaced off-season work (`BRA-23`, `BRA-24`, `BRA-35`, `PIP-29`). |
| **K4 — Physical safety** | Stop pilot on consequential stale-card escape, missed active-hook clearance or failed receiving-shift handover; preserve failure evidence. |
| **K5 — Expansion** | Require fewer interruptions and lower hall-level shadowing hours with safety, output and overtime no worse; without comparable evidence, report descriptive results only (`BRA-22`, `BRA-34`, `SAG-45`). |

**Stage B — Electronics pilot.** Predefine comparable intake windows and response coverage; bench-shifts serve as denominators only; zero individual timing or hazardous-work paperwork (`EIR-22`, `HAL-50`). Offer everyone a voluntary, translated, **checkbox-only** check-in during tea break away from the hall door asking two hall-condition questions (*"Were the station references clear today?"* and *"Was experienced help available when needed?"* — `Yes / Sometimes / No / Unable to tell`), with zero handwriting or self-rating, small halls skipped, and a Council-agreed neutral collector (hall leads excluded; Elf People neutrality unresolved; `EIR-35`, `MIR-33`, `BRA-37`, `SAG-52`). Demonstrate knowledge transfer through task performance checked by the expert (`SAN-03`), replicate in more than one hall (`SAN-16`), and address cross-hall visibility separately (`OQ-58`).

**February 2027 feasibility ask.** Cap exploration at 6 internal person-days using existing print stock (zero hardware purchase). Stop at the cap; produce whole-year costs including prep hosting, screening, readers, relief, IT support and Year-2 succession, naming a payer and deputy before deployment (`PIP-32`, `SAN-18`, `OQ-11`, `OQ-54`). Spending over €50,000 requires Edwin Ledgerwood and over €500,000 requires Santa (`company §6`).

## 8. Two-Day Hackathon Build Scope & Team Sync Decisions

**Two-person core (~18–20 combined person-hours including reserve, team estimate).** Synthetic fixtures exclusively; zero live disruption (`brief §7`, `BRA-06`).

| Owner | Deliverable |
| --- | --- |
| Builder A | One station, two controlled copies, one change, two office views (*Prepare/Publish* & *Withdraw/Reconcile*), one A6 print template, and active-hook replacement with a missing-spare exception. |
| Builder B | Isolated offline prep CLI on synthetic wiki and slide fixtures, one bilingual draft, `AF-P1`–`AF-P4` evidence/firewall tests, and adversarial fixtures. |
| Together | Offline browser end-to-end journey, physical swap rehearsal, failed-publication demo, and live `python -B -m process.ci`. |

**Demo journey.** A newcomer locates a verified item, encounters a change, sees the Stop Card and receives corrected guidance despite a missing spare; separately demonstrate a rejected fabricated quotation and a blocked unreviewed translation. Defer production model hosting, automated supplementary sheets, multi-hall administration and real employee measurement; if local inference cannot run on demo hardware, disclose the limitation and preserve the full deterministic journey.

**Schedule assumptions.** Monday 14 December 18:00 Kyiv Gate 1 deadline and judging weights are slide-derived pending `OQ-38`; Wednesday noon Curveball freeze, Thursday demo and 5-minute format remain provisional planning placeholders.

**Team sync decisions:**
1. Adopt or reject Option C as the Gate 1 direction and record any dated team decision in [`README.md`](README.md).
2. Agree the two-person build boundary, manual comparator and keep-or-remove bar for each offline AI task.
3. Obtain synthetic materials, organiser slides, company GitLab URL and VPN access (`OQ-37`, `OQ-38`).
4. After selection, extract concise `gate-1/business-statement.md` and `gate-1/technical-solution-overview.md` against `brief §10`.

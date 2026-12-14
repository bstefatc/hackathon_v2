> **Status.** Proposed by Oleg Kuts on 14 December 2026, drafted by AI agent (Gemini Neon). Builds on [A · Bench Guide v3](../../proposals/gate-1-bench-guide-zero-runtime-ai.md), scoped as "v3.1" in [gap-to-4](../../proposals/gap-to-4-13-december.md). Not reviewed by the team. Not a team decision.

# Technical Solution Overview — Bench Guide v3.1

## 1. Summary

Bench Guide v3.1 serves Electronics seasonal newcomers, moved returners and setup technicians—chosen first because Bram singled out Electronics soldering and test stations with no documented transfer (`BRA-05`) and 9 of 14 Electronics setup technicians are retirement-eligible with no named successors reported by Halvard (`HAL-13`, hall-level exposure in Saga's three-season ElfHR window; departure dates remain unknown, `SAG-10`). On synthetic data, we build two isolated parts: a **zero-runtime-AI deterministic hall-office web app** managing verified bench paper cards, withdrawals and copy clearance with no floor screens (`HAL-10`, `MIR-03`), no core-system changes (`company §6`, `PIP-10`) and no individual-elf data (`brief §7`, `brief §8`); and an **offline CLI** running one pre-season AI task—cross-document contradiction and stale-source triage over screened synthetic Hollow pages and slides (`DAT-14`, `DAT-15`, `DAT-18`)—emitting unverified JSON requiring physical bench verification before manual entry.

**Thursday's journey (5 minutes, elf-first).** A newcomer and moved returner (`P-05`, `P-06`; Mira's accounts are outside Electronics, `MIR-32`, `MIR-36`, `MIR-37`) locate trays from an A6 card and universal Orientation/Change strip, escalating Rev D meaning (`HAL-37`, `HAL-47`). We run offline triage vs. keyword search (triggering live fabricated-quote, injection and PII blocks), log a change exposing the Stop Card with a verbal alert (`HAL-51`, `HAL-57`), clear the active hook while leaving a missing spare open, mount a verified replacement (`SUPERSEDES ED. 2`), and repeat the floor journey in Model-Off mode with green CI and isolation tests.

## 2. Scope: What We Build (v3.1) and What We Defer

**In scope (synthetic data only):**
- **Floor app (`app/`):** Python + SQLite `STRICT` app with two views (*Prepare & Publish*, *Withdraw & Reconcile*) and prints (Exact-Spot A6 Card, Stop Card, universal Orientation/Change strip).
- **Spare-only exception (`HAL-57`, one reaction):** Active hooks (`HOOK`) clear before verified replacement (`SUPERSEDES ED. N`) mounts; missing spares (`SPARE`) stay open under `UNRECOVERED_COPY` with separate deadlines.
- **Conservative paper line:** Stable `LOCATE` facts only; hands-on skill, rejects and revision meaning route to `SHOW`/`ASK` (default `ASK`; `P-05` revision accounts conflict across `HAL-15`, `HAL-23`, `HAL-37`, `HAL-47`, all keeping meaning off paper).
- **One offline AI task (`tools/offline_prep/`):** Contradiction/stale-source triage over screened synthetic Hollow texts and slides (`DAT-14`, `DAT-15`, `DAT-18`), benchmarked on a frozen truth key vs. keyword search.

**Deferred and why:**
- **Bilingual drafting:** Saga requires a station-fluent bilingual reader (`SAG-36`), availability is unknown (`OQ-33`), and at Halvard's stations nobody checks translated safety copy while nearby elves translate ad hoc (`HAL-58`, `HAL-59`, one technician's stations). We drop `AF-P2`, keep `card_translation` schema gates dormant and use staffed demonstration.
- **Multi-hall rollout:** Multi-hall proof (`SAN-16`, Santa alone) needs post-hackathon key migration and pilots; v3.1 builds one Electronics slice plus a second-hall portability fixture.
- **Reporting automation & HR/survey analytics:** Excluded due to Council/Elf People governance blocks (`brief §6`, `brief §8`, `EIR-36`, `SAG-50`), missing exit-survey fields and undecided cross-hall visibility (`EIR-30`, `OQ-58`).
- **30-day vacancy timeout & production LLM hosting:** Dropped the 30-day timeout (`PIP-30`, Pip alone, needs immediate cover or halt, `SAN-17`, `SAN-18`); production hosting lacks a ready host or cost estimate (`PIP-18`, `PIP-24`, `PIP-32`).

## 3. Architecture

### Components, Outputs & Data Model

- **Floor app (`app/`, zero runtime AI):** Deterministic local web app with zero AI/network imports (`AF-E4`, `PIP-18`, `PIP-31`). *Prepare & Publish* enters bench-verified items, binds immutable `station_safety_block`, marks change history (`MISSING`/`PARTIAL`/`VERIFIED`, never inferring "no change", `HAL-49`, `BRA-39`) and prints numbered copies. *Withdraw & Reconcile* withdraws live editions atomically, blocks reprints, tracks `HOOK`/`SPARE` takedown, logs `UNRECOVERED_COPY` (`HAL-57`), unlocks replacement after hook clearance and writes permanent `k4_failure` on missed safety deadlines (`BRA-22`, `BRA-38`).
- **Paper outputs:** *Exact-Spot Card* (A6 landscape, gloved arm's-length readable, `HAL-23` group, `HAL-38`: safety block, location, stop-and-ask route, helper spot, `SUPERSEDES` edition, serial, date); *Permanent Stop Card* (backing exposed on pull, zero peak-shift paperwork, `HAL-51`, `HAL-57`; packing rules for Workshops/Quality, `SAN-17`); *Orientation Sheet & Year-1 Change Strip* plus static First-Hour Walk locations (no revisions/sensory cues, `HAL-53`), offered to everyone including late starters (`SAG-35`) with written optionality and zero logging (`EIR-40`, Eira alone; `MIR-32`, one returner).
- **Offline prep CLI (`tools/offline_prep/`):** Separate executable writing `PRIVATE_DRAFT_UNVERIFIED` JSON only; zero `app/` imports and zero SQLite writes (`AF-E7`).
- **Data model & planned Tue AM patches:** [`proposals/bench-guide-schema.sql`](../../proposals/bench-guide-schema.sql) defines **25 `STRICT` tables, 1 `issuable` view, 16 triggers and 1 unique index (`one_live_edition`)** with zero `elf` tables (`AF-E3`). Planned patches (+ `ALLOWED_SCHEMA` update): (1) immutable `HOOK`/`SPARE` class, authorising role and spare deadlines (`HAL-57`, `BRA-38`); (2) station-scoped `k4_failure` lock in `issuable` (`BRA-38`); (3) `DRAFT -> LIVE` trigger enforcing `BENCH`-verified, unexpired, review-cleared preconditions; (4) post-hackathon multi-hall keys (`hall (h = 1)` stays for the slice; `SAN-16`).

```mermaid
flowchart LR
    S["Screened synthetic Hollow + slides"] --> P["Offline prep CLI (local model)"]
    P --> V["Pre-review verifier (doc_id, digest, offsets, quote)"]
    V --> J["PRIVATE_DRAFT_UNVERIFIED JSON"]
    J -. "Bench check only" .-> O["Hall-office app (zero runtime AI)"]
    IT["Individual IT login"] -->|"Role only"| O
    IT --> LOG["Separate IT security log"]
    O --> DB[("SQLite STRICT (no elf table)")]
    O --> PR["Local print (A6, Stop Card, Strip)"]
    PR --> FL["Bench hook + shift handover"]
```

### Data Boundaries, Model-Off Path & Build Status

Synthetic `sample_data/` only; zero floor disruption (`brief §7`, `BRA-06`); zero outbound NPE transfers without Helga Vinter's written review (`company §6`, `PIP-31`, `HEL-02`). **Model-Off:** the floor app runs offline with zero AI; offline prep falls back to keyword/alias search if no model runs.

| Component | Verified in Git today (14 Dec) | Built Tue–Wed |
| --- | --- | --- |
| **Schema** | [`bench-guide-schema.sql`](../../proposals/bench-guide-schema.sql): 25 `STRICT` tables, 1 view, 16 triggers | `HOOK`/`SPARE`, station-scoped K4, `DRAFT -> LIVE` + `ALLOWED_SCHEMA` |
| **Offline prep** | [`prep_contract.py`](../../tools/offline_prep/prep_contract.py): dataclasses, `WIKI`/`SLIDE` gate, SHA-256/reader checks | CLI runner, local model, `doc_id`/digest/offset/quote verifier, baseline, eval |
| **Floor app** | None (`app/` absent) | 2-view Python/SQLite app + A6 Card, Stop Card, Strip templates |
| **CI & tests** | [`check.py`](../../process/check.py), [`guard.py`](../../process/guard.py), [`ci.py`](../../process/ci.py), [`test_ai_failures.py`](../../tests/ai_failures/test_ai_failures.py): **44 passing tests** (`AF-E1`–`AF-E7`, `AF-R2`, `AF-E5` 7-mutant + K4) | `AF-P1`, `AF-P3`, `AF-P4`, `AF-R1`, `AF-R3`–`AF-R5`, `F9`–`F11`, runtime isolation |
| **Data & log** | `sample_data/` (6 CSVs; tally open, `OQ-37`), [`ai-usage-log.md`](../../process/ai-usage-log.md) | Truth key + injection/PII/paraphrase fixtures; binder timing |

## 4. AI in the Product and Team Delivery

### (a) One Product AI Task: Offline Contradiction & Stale-Source Triage

Wiki pages and 2022 slides lack structured station, revision or authority fields (`PIP-07`, `SAG-18`). `tools/offline_prep/` runs a pinned local open-weight model over screened synthetic `hollow_page_texts.csv` (203 texts, unknown selection `PIP-03`, 81.3% placeholders/pointers, `DAT-18`) and `onboarding_course_slides.csv` (112 slides from 2021–2022, none naming a hall or machine, `DAT-14`, `DAT-15`) plus labelled paraphrases (synthetic sample only, not NPE records).

Outputs **separate explicit conflicts from unsafe-to-print/stale sources**: `HOL-90000`–`HOL-90002` (three conflicting FORGE reject routes, `DAT-18`, `P-14`) and `HOL-07675`/`HOL-02883` (possible Rev D conflict) are flagged as conflicts; `HOL-02691` (320 °C iron temperature, 2019, 0 views) is flagged unsafe-to-print rather than proven stale alongside dated slide notes (`DAT-15`). `P-05`/`P-06` stay on trays/cards and `P-14` on rejects. Candidates pass quote/offset checks (`AF-P1`) before bench verification. Wednesday AM scores the model vs. a tokenized keyword/alias baseline on a pre-written truth key (**precision, recall, unsupported claims, reviewer minutes**); we keep AI only if it beats the baseline with zero safety escapes or accepted fabrications.

### (b) How the Team Uses AI to Deliver

Multi-vendor agents (Gemini Neon, GPT-6.3 Astra Ultra, Claude, supervised browser agent) pair with deterministic gates in [`process/ai-usage-log.md`](../../process/ai-usage-log.md):
- **Discovery:** Claude + `process/check.py` reconciled three evidence bases against transcripts (41 rows fixed, 19 added; **teammate-reviewed in the 11 Dec `docs/knowledge-base` merge**). A supervised browser agent synced 7 unrecorded 12 Dec sessions before posting 4 solo checks (`HAL-57`, `EIR-39`, `EIR-40`).
- **Blind multi-model review:** A 6-worker Astra audit caught confidentiality leaks (`HAL-43` rule → `AF-E2`); blind grilling caught 33 claim slips (`AF-E6`); Gemini critique killed standing HR/survey analytics ("Engine 1"); live SQLite checks caught `english_sha256` and `HOOK`/`SPARE` gaps.
- **Independent tests & sign-off:** Astra wrote `test_ai_failures.py` without reading `guard.py`, catching a Python 3.11 `ImportError` and `## P-nn` heading drift cold. Row 1 of [`ai-usage-log.md`](../../process/ai-usage-log.md) is team-reviewed; rows 2–8 remain pending sign-off, and no proposal is adopted until dated in [`proposals/README.md`](../../proposals/README.md).

## 5. AI Failure Scenarios and Testing

Judging rules (local slides; repo copy open, `OQ-38`) require testing key AI failure scenarios; `AF-E5` mutation testing fails CI if controls are disabled.

| Scenario | Guard | Test ID | Status |
| --- | --- | --- | --- |
| Fabricated quote/citation | Verifier (`doc_id`, digest, offsets, quote) + ID linter | `AF-P1`, `AF-E1` | `AF-E1` **CI**; `AF-P1` planned |
| Missed conflict / noise | Frozen truth-key eval vs. keyword baseline + bench check | `AF-P1` / eval | Planned (Wed AM) |
| Prompt injection in page | Strict JSON contract, quote check, inert rendering | `AF-P3`, `AF-R4` | Planned (Tue–Wed) |
| PII/family/confidential input | Pre-inference scrubber, `WIKI`/`SLIDE` gate, zero-echo & dataset scans | `AF-P4`, `AF-E2`, `AF-E7` | `AF-E2`/`AF-E7` **CI**; `AF-P4` planned |
| Model unavailable (Model-Off) | Zero AI/network in `app/`, cold start, offline E2E, keyword fallback | `AF-E4`, `AF-R3`, `AF-R5` | `AF-E4` **CI**; `AF-R3`/`AF-R5` planned |
| Unreviewed AI on floor | Isolated CLI, no `sqlite3`/app import, `BENCH`-only `issuable`/`LIVE` gate | `AF-E7`, `AF-E3` + isolation | Static **CI**; runtime planned |
| Altered safety wording | Normalized exact copy check (`demo condition-loss`) | `AF-R2` | **Live in CI** |
| Sensory/revision meaning | Closed `topic.mode` (`LOCATE`/`SHOW`/`ASK`), default `ASK` | `AF-R1` (`F3`) | Planned (Tue PM) |
| Disabled guard/K4 trigger | Mutation harness disables 7 Python checks + K4 trigger | `AF-E5` | **Live in CI** |
| Unsupported approval claim | Claim-policy linter (`PIP-16` & unqualified endorsements) | `AF-E6` | **Live in CI** |
| Unconfirmed Oct card | Safety stations fail closed behind Stop Card until ticked | `F9` | Planned (Tue PM) |
| Vacant owner post | Deputy covers; dual vacancy halts issuance + escalation (`PIP-30`) | `F10` | Planned (Tue PM) |
| Small-cell re-identification | Suppress below Council minimum (`EIR-05`, `EIR-39`) | `F11` | Planned (Tue PM) |

## 6. Security, Privacy and Works Council

- **Hall-level only:** Zero `elf` table or readiness/query/language profiles (`company §6`, `brief §8`, `EIR-02`, `SAG-36`, `EIR-40`), enforced by `AF-E3`.
- **Verified-edition coverage:** Hall-level counts over **all in-scope spots**, showing **verified current**, **active Stop Card** and **unchecked** separately (Stop Cards never count as verified; census baseline `HAL-44`, `HAL-56`; equipment-only `EIR-14`, pending Council review `EIR-34`).
- **Tea-break check-in outside app:** Any voluntary checkbox-only check-in stays outside software pending written Council review under Eira's conditions (her own view, not a Council decision): minimum group size on every slice and category including *"Unable to tell"* (`EIR-42`, `EIR-45`), no box-watching or handwriting/tick/shift narrowing (`EIR-43`, `EIR-44`), written custody/counting/witness/destruction rules (`EIR-46`), written rule against leads highlighting dissent (`EIR-47`) and free refusal plus further conditions (`EIR-48`; earlier reactions `EIR-35`, `MIR-33`; neutral collector unresolved, `BRA-37`, `SAG-52`).
- **Individual IT login & logs:** No shared accounts (`PIP-33`, split open to IT/Council/Helga review); app sees role only. Eira's five written safeguards (`EIR-39`, her own view): (1) IT-log readers, purpose, retention (unknown today, `PIP-28`, `OQ-53`); (2) never joined to app data or used for rostering/performance/contracts/rehiring; (3) secondary uses to Council first; (4) Council-set minimum preventing single-role identification (`EIR-33`); (5) Council reviews design before start.
- **Helga Vinter's written review:** Pip requested Helga's written view on card text/role names (`PIP-32`). On outside services, Pip gave two differing accounts alone: approval for any external text even without names/family data (`PIP-31`) vs. new use of family data without citing a page (`PIP-35`, matching `company §6` and weaker `HEL-02`, noting `HST-04`). Until Helga reviews an exact payload (`OQ-35`), zero NPE data leaves.
- **G2 gate rule:** Static checks (`AF-E2`, `AF-E4`, `AF-E7`) pass today; we claim **G2 only after Wednesday's runtime subprocess isolation tests pass** (blocked egress, denied DB write, denied printer access, pre-inference PII rejection).

## 7. Demo Plan, Tue–Wed Schedule and Team Roles

**5-minute demo (governance ≤ 45 s):** Runs the §1 elf-first journey on synthetic data, ending with the disconnected Model-Off repeat, green `python3 -B -m process.ci` and subprocess isolation output.

**Tue–Wed schedule:**
- **Tue AM:** SQL patches + `ALLOWED_SCHEMA`, 1 h local LLM spike, 2-view app + prints, **Model-Off print-and-withdraw E2E by midday**.
- **Tue PM:** Withdrawal/spare flow, manual-binder timing, `AF-R1`/`AF-R3`–`AF-R5` & `F9`–`F11`.
- **Wed AM:** Screened matcher, `SourceExcerpt` verifier (`AF-P1`), `AF-P3`/`AF-P4`, truth-key benchmark vs. keyword baseline, **runtime isolation tests (G2)**.
- **Wed PM:** Half-day **Curveball** buffer; rehearsals: hidden stale copy on hook 2, old-URL/double-submit/restart checks, 10-min incoming-shift sweep (`BRA-40`, `HAL-57`).

**Team roles (3–4 people):** (1) *Floor App & SQL* (patches, 2 views, prints, `AF-R*`/`F9`–`F11`); (2) *Offline AI & Isolation* (CLI, local model, verifier, benchmark, `AF-P*`, isolation); (3) *QA, Comparator & Demo* (fixtures, binder timing, rehearsals, CI/demo); (4) *Governance & Product* (or shared if 3: Gate 1 alignment, Helga payload sheet, Council checklist, Curveball).

## 8. Risks and Open Conditions

- **Unassigned October verification (`BRA-41`–`BRA-43`, Bram alone):** Nobody is assigned to check a corrected card (`BRA-41`); technicians have authority but no spare October time beside newcomers (`BRA-42`); leads run the shift plan away from the bench (`BRA-43`). *Fails closed:* safety stations stay behind the Stop Card until funded cover exists.
- **Spares & handover (`HAL-57`, `BRA-40`, `OQ-41`):** Blocking replacements on loose spares backfires (`HAL-57`, one reaction) and night handover is unverified (`BRA-40`, `OQ-41`); `HOOK`/`SPARE` separation and sweep drills mitigate but do not remove floor risk.
- **Year-2 owner & funding (`SAN-16`–`SAN-19`, `OQ-11`, `OQ-54`):** Multi-hall proof (`SAN-16`), packing rules (`SAN-17`), under-€50k payer (`OQ-11`) and Year-2 owner (`SAN-18`, `SAN-19` — Santa named Mrs. Claus, Bram and Pip to ask, not an owner) stay open.
- **Unmeasured independence (`brief §9`, `P-11`, `SAN-10`):** Coverage proves bench paper currency only, not time to work alone (`SAN-10`); Halvard's unseen tally share is unproven (`HAL-05`, `OQ-15`, `OQ-37`).

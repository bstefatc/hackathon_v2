> **Status.** Proposed by Oleg Kuts on 14 December 2026, drafted by AI agent (Gemini Neon), revised 14 Dec 2026 by AI agent (Gemini Neon) after blind reviews by GPT-6.3 Astra and Gemini Neon. Not reviewed by the team. Not a team decision.

# Technical Solution Overview — Bench Guide v3.1

## 1. Summary and End-to-End Demo Journey

Bench Guide v3.1 serves **Electronics first-timers, moved returners, late starters (`P-01`, `SAG-15`), setup technicians and hall leads** (`P-03`, `P-05`, `P-06`, `P-12`, `P-14`). Electronics comes first because Bram singled out its soldering/test stations with no documented transfer he could show (`BRA-05`, deputies may exist in leads' heads) and 9 of 14 technicians are retirement-eligible with no named successors reported by Halvard (`HAL-13`, `SAG-10`, three-season window; dates unknown).

**Two-stage scope (aligned with [Business statement](business-statement.md)).** Tue–Wed builds an isolated synthetic-data slice: (1) a **zero-runtime-AI loopback app** (`127.0.0.1`) managing verified paper cards, withdrawals and copy clearance—no floor screens (`HAL-10`, `MIR-03`), no core changes (`company §6`, `PIP-10`), no elf data (`brief §7`, `brief §8`); and (2) an **offline CLI** running one local-AI task—contradiction/stale-source triage over screened synthetic texts and slides (`DAT-14`, `DAT-15`, `DAT-18`)—emitting unverified JSON for bench verification. For February 2027 (brief §2), the business statement proposes a **6-person-day feasibility cap** (draft assumption) on existing print stock before any funded pilot (`BRA-35`, `SAN-18`, `SAN-19`).

**Demo journey (5 minutes, elf-first, proving fail-closed October recovery).**
1. A newcomer and moved returner (`P-03`, `P-05`, `P-06`; Mira outside Electronics, `MIR-32`, `MIR-36`, `MIR-37`) locate trays from an A6 card and universal Orientation/Change strip with blame-free *"if it looks wrong, stop and call"* wording (`HAL-60`), escalating Rev D meaning (`HAL-37`, `HAL-47`).
2. Offline prep runs local AI vs. keyword/alias search, triggering fabricated-quote, wrong-station quote, injection and PII blocks.
3. **October fail-closed path:** A hesitant newcomer spots a mismatch and stops and calls rather than pulling the card (`HAL-60`). With no qualified technician free (`BRA-42`, `BRA-46`), the app refuses an unqualified replacement—even after hooks clear—holding the safety-relevant station behind the Stop Card (exposing the October idle-station trade-off).
4. **Qualified recovery:** Duty cover pulls the card exposing the Stop Card, alerts the shift verbally (`HAL-51`, `HAL-57`), clears active hooks while leaving a missing spare open (`UNRECOVERED_COPY`), runs the station with the replacement (`HAL-61`, `HAL-62`), signs off by role (`SUPERSEDES ED. 2`) and mounts it.
5. Repeat the floor journey in disconnected Model-Off mode with green CI and isolation output.

## 2. Scope: Built (Tue–Wed) vs. Deferred

**In scope (synthetic data):** Loopback Python + SQLite `STRICT` app (`app/`) with two views (*Prepare & Publish*, *Withdraw & Reconcile*) and prints (A6 Card, Stop Card, universal Orientation/Change strip); blocking unclassified stations until technicians and Quality set safety-relevant vs. non-safety lists (`BRA-44`, `BRA-45`, `SAN-17`; non-safety handling stays an open decision consistent with `BRA-22`); `HOOK`/`SPARE` separation with `UNRECOVERED_COPY` (`HAL-57`, one reaction); conservative paper line (`LOCATE` including reject-bin spot `HAL-38` and pre-switch-on checks `HAL-23` group on paper; hands-on skill, reject judgement/FORGE logging `P-14`, `HAL-16` and revision meaning to `SHOW`/`ASK`, default `ASK`—revision accounts conflict across `HAL-15`, `HAL-23`, `HAL-37`, `HAL-47`, all keeping meaning off paper); and one offline AI triage CLI (`tools/offline_prep/`).

**Deferred:** **Bilingual drafting** (no station-fluent reader identified, `SAG-36`, `OQ-33`, `HAL-58`, `HAL-59`; `card_translation` dormant); **Multi-hall rollout** (post-pilot bar `SAN-16`, Santa alone; Tue–Wed adds a second-hall portability fixture in a **separate single-hall DB** matching `hall (h = 1)`); **Reporting/HR/survey analytics** (`brief §7`, `brief §8`, `EIR-36`, `SAG-50`, missing hall field `DAT-10`, open cross-hall visibility `EIR-30`, `OQ-58`); **Delayed vacancy timeouts & production LLM hosting** (immediate deputy/halt replaces timeouts `PIP-30`, `SAN-17`, `SAN-18`; no approved host/cost `PIP-18`, `PIP-32`, `OQ-24`).

## 3. Architecture

- **Floor app (`app/`, zero runtime AI):** Deterministic `127.0.0.1` server with zero AI libraries or outbound network imports/connections (`AF-E4`, `PIP-18`, `PIP-31`). *Prepare & Publish* records bench-verified items (station-qualified role confirming a physical station run, `HAL-61`, `HAL-62`, Halvard alone—his practice; check protocol to be agreed with technicians and Quality), binds immutable `station_safety_block`, logs change history (`MISSING`/`PARTIAL`/`VERIFIED`, `HAL-49`, `BRA-39`) and prints numbered copies. *Withdraw & Reconcile* withdraws atomically, blocks reprints, tracks `HOOK`/`SPARE` takedown, logs `UNRECOVERED_COPY` (`HAL-57`), unlocks replacement only after hook clearance plus qualified station-run sign-off, and writes permanent `k4_failure` on missed deadlines (design controls for `BRA-22`, `HAL-57`, `SAN-17`).
- **Paper outputs:** *Exact-Spot Card* (A6 landscape, gloved arm's-length readable `HAL-23` group, `HAL-38`: safety block, location, stop-and-call route, helper spot, `SUPERSEDES` edition, serial, date, verifier role only—never a person in reports); *Stop Card* (backing exposed on pull, zero peak paperwork, `HAL-51`, `HAL-57`, `HAL-60`); *Orientation/Change Strip* plus static First-Hour Walk (no revisions/sensory cues `HAL-53`), offered universally including late starters (`SAG-35`) with written optionality, blame-free *"if it looks wrong, stop and call"* wording (`HAL-60`) and zero logging (`EIR-40`, Eira alone; `MIR-32`).
- **Offline prep CLI (`tools/offline_prep/`):** Separate executable writing `PRIVATE_DRAFT_UNVERIFIED` JSON only; zero `app/` imports or SQLite writes (`AF-E7`).
- **Schema & Tue AM patches:** [`bench-guide-schema.sql`](../../proposals/bench-guide-schema.sql) defines **25 `STRICT` tables, 1 `issuable` view, 16 triggers, 1 unique index (`one_live_edition`)**, zero `elf` tables (`AF-E3`). Tue AM patches (+ `ALLOWED_SCHEMA`): (1) `station.safety_class` defaulting to `UNCLASSIFIED` (blocked in `issuable`, `BRA-44`, `BRA-45`) + qualified station-run role check (`HAL-61`, `HAL-62`); (2) immutable `HOOK`/`SPARE` class, authorising role, spare deadlines (`HAL-57`) and station-scoped `k4_failure` lock; (3) `DRAFT -> LIVE` trigger enforcing `BENCH`-verified, unexpired, review-cleared preconditions; (4) role-only `role_duty_state(r, active, deputy_active)` halting issuance on dual vacancy (`PIP-30`); (5) post-hackathon multi-hall keys (`hall (h = 1)` stays here, `SAN-16`).

```mermaid
flowchart LR
    S["Screened synthetic Hollow + slides"] --> P["Offline prep CLI (local model)"]
    P --> V["Verifier (doc_id, digest, offsets, station)"]
    V --> J["PRIVATE_DRAFT_UNVERIFIED JSON"]
    J -. "Qualified station run" .-> O["Hall-office app (127.0.0.1, zero AI)"]
    IT["Individual IT login"] -->|"Role only"| O
    IT --> LOG["Separate IT security log"]
    O --> DB[("SQLite STRICT (no elf table)")]
    O --> PR["Local print (A6, Stop Card, Strip)"]
    PR --> FL["Bench hook + duty cover + handover"]
```

**Boundaries & Model-Off:** Synthetic `sample_data/` only; zero floor disruption (`brief §7`, `BRA-06`); zero NPE egress without Helga's written approval (§6). **Model-Off:** floor app runs offline with zero AI; prep CLI falls back to keyword/alias search.

| Component | Verified in Git (14 Dec) | Built Tue–Wed |
| --- | --- | --- |
| **Schema** | [`bench-guide-schema.sql`](../../proposals/bench-guide-schema.sql): 25 `STRICT` tables, 1 view, 16 triggers | `safety_class`, `HOOK`/`SPARE`, station K4, `DRAFT -> LIVE`, `role_duty_state` + `ALLOWED_SCHEMA` |
| **Offline prep** | [`prep_contract.py`](../../tools/offline_prep/prep_contract.py): dataclasses, `WIKI`/`SLIDE` gate, SHA-256/reader checks | CLI, pinned local model, quote/station verifier, baseline, eval |
| **Floor app** | None (`app/` absent) | Loopback Python/SQLite app (2 views) + print templates |
| **CI & tests** | [`check.py`](../../process/check.py), [`guard.py`](../../process/guard.py), [`ci.py`](../../process/ci.py), [`test_ai_failures.py`](../../tests/ai_failures/test_ai_failures.py): **44 passing tests** (`AF-E1`–`AF-E7`, `AF-R2`, 7-mutant `AF-E5` + K4). *Limits:* `AF-E4` fixture-tested (`app/` pending); `ci.py` lints `proposals/gate-1-bench-guide-zero-runtime-ai.md` until `gate-1/*.md` locks. | `AF-P1`, `AF-P3`, `AF-P4`, `AF-R1`, `AF-R3`–`AF-R8`, runtime isolation |
| **Data & log** | `sample_data/` (6 CSVs; `OQ-37`), [`ai-usage-log.md`](../../process/ai-usage-log.md) (1/8 reviewed) | Truth key + adversarial fixtures; binder timing |

## 4. AI in the Product and Team Delivery

**Product AI (offline contradiction/stale triage).** Wiki sample lacks station/revision/authority fields (`PIP-07`); slides name no hall or machine (`DAT-14`; last full review 2022, `SAG-18`). `tools/offline_prep/` pins **`Qwen2.5-7B-Instruct` quantized locally via `ollama`/MLX (`temperature=0`, Tue 11:00 fallback cutoff** to keyword/alias search) over screened synthetic `hollow_page_texts.csv` (203 texts, unknown selection `PIP-03`, 81.3% stubs `DAT-18`) and `onboarding_course_slides.csv` (112 slides, 2021–2022, `DAT-14`, `DAT-15`) plus paraphrases. Targets separate conflicts from unsafe/uncertain items: FORGE rejects (`HOL-90000`–`HOL-90002`, `DAT-18`, `P-14`), uncertain Rev D applicability (`HOL-07675` vs. `HOL-02883`, `DAT-18`—coexisting until bench-checked) and unsafe settings (`HOL-02691`, 320 °C, 2019, 0 views) plus dated slide notes (`DAT-15`). Outputs pass quote/offset and **wrong-station quote checks** (`AF-P1`). Wed AM scores local AI vs. keyword/alias search on a blinded truth key across **precision, recall, unsupported claims and reviewer minutes** (age ≠ accuracy, `DAT-17`); keep AI only if ≥1 measure improves without worsening another, with zero safety escapes or accepted fabrications.

**Team AI delivery ([`ai-usage-log.md`](../../process/ai-usage-log.md)).**
- *Discovery:* Claude + `check.py` reconciled three evidence bases against transcripts (41 fixed, 19 added; **team-reviewed 11 Dec**); supervised browser agent synced 7 unrecorded 12 Dec sessions before 4 solo checks (`HAL-57`, `EIR-39`, `EIR-40`).
- *Audits:* Independent audit added confidentiality test `AF-E2`; blind grilling caught 33 claim slips (`AF-E6`); critique cut standing HR/survey analytics; live SQLite runs caught `english_sha256` and `HOOK`/`SPARE` gaps.
- *Independent tests:* `test_ai_failures.py` was written without reading `guard.py`, catching a Python 3.11 `ImportError` and `## P-nn` heading drift cold. Row 1 is team-reviewed; rows 2–8 await sign-off; adoption requires a dated entry in [`proposals/README.md`](../../proposals/README.md).

## 5. AI Failure Scenarios and Testing

Judging rules (slides; repo copy open `OQ-38`) require testing key AI failures; `AF-E5` mutation testing fails CI if controls are disabled.

| Scenario | Guard | Test ID | Status |
| --- | --- | --- | --- |
| Fabricated / wrong-station quote | Verifier (`doc_id`, digest, offsets, quote, station) + ID linter | `AF-P1`, `AF-E1` | `AF-E1` **CI**; `AF-P1` Wed AM |
| Missed conflict / noise | Blinded truth-key eval vs. keyword/alias + bench check | `AF-P1` / eval | Wed AM |
| Prompt injection | Strict JSON contract, quote check, inert rendering | `AF-P3`, `AF-R4` | Tue–Wed |
| PII / family / confidential input | Scrubber, `WIKI`/`SLIDE` gate, zero-echo scans | `AF-P4`, `AF-E2`, `AF-E7` | `AF-E2`/`AF-E7` **CI**; `AF-P4` Wed AM |
| Model unavailable (Model-Off) | Loopback `app/`, zero AI/network imports, keyword fallback | `AF-E4`, `AF-R3`, `AF-R5` | `AF-E4` fixture **CI**; `AF-R3`/`AF-R5` Tue PM |
| Unreviewed AI on floor | Isolated CLI, no `sqlite3`/`app` import, `BENCH`-only `LIVE` | `AF-E7`, `AF-E3` + isolation | Static **CI**; runtime Wed AM |
| Altered safety wording | Normalized exact copy check | `AF-R2` | **Live in CI** |
| Sensory / revision meaning | Closed `topic.mode` (`LOCATE`/`SHOW`/`ASK`), default `ASK` | `AF-R1` | Tue PM |
| Disabled guard / K4 trigger | Mutation harness disables 7 Python checks + K4 trigger | `AF-E5` | **Live in CI** |
| Unsupported approval claim | Claim linter (point `--proposal` to `gate-1/*.md` on lock) | `AF-E6` | **Live in CI** |
| Unclassified / unqualified card | Block `UNCLASSIFIED`; reject unqualified card after hook clear | `AF-R6` | Tue PM |
| Vacant owner post | `role_duty_state` deputy; dual vacancy halts (`PIP-30`) | `AF-R7` | Tue PM |
| Indirect re-identification | Suppress `< 5` (`EIR-05`), single-tech/shift; block diffs (`EIR-50`) | `AF-R8` | Tue PM |

## 6. Security, Privacy, Measurement and Works Council

- **Hall-level only:** Zero `elf` tables (`company §6`, `brief §8`, `EIR-02`, `SAG-36`, `EIR-40`, `AF-E3`). Operational fields (`card_version.owner`, `verified_week`) stay out of reports and are tested against indirect identification (`EIR-33`, `EIR-39`).
- **S2 coverage & Council guards:** **S2** tracks a proposed pre-rollout baseline, then weeks 1–4 over all in-scope spots, reporting **verified current**, **active Stop Card** and **unchecked** separately (unresolved spares = unchecked; no comparison made, `HAL-44`, `HAL-56`). Eira alone called these hall-only counts an equipment/hall record and would not open with "no", pending Council review (`EIR-49`, `EIR-14`, `EIR-34`; her position, not approval). To block indirect identification (`EIR-50`, Eira alone; no threshold/interval given `EIR-05`), suppress `< 5` cells (proposed floor), single-tech/shift units, cap refresh rate (weekly snapshots tested against differencing, `AF-R8`) and ban hall-vs-hall verdicts on people or *"whose station?"* queries (`EIR-51`, Eira alone). Secondary measures `S1`, `S3` (off-app slips under `EIR-35`, `EIR-42`–`EIR-48`, collector open `BRA-37`, `SAG-52`), `S4`–`S5` stay outside the app; `S6`–`S7` outside pilot; time to work alone unmeasured (`P-11`).
- **IT logins & Helga:** No shared accounts (`PIP-33`, open to IT/Council/Helga); app sees role only under Eira's five safeguards (`EIR-39`, her view: IT-log readers/purpose/retention unknown `PIP-28`, `OQ-53`; never joined to app data or used for rostering/performance/contracts/rehiring; secondary uses to Council first; Council minimum size `EIR-33`; Council review first). Keep all NPE data inside the data centre: require **Helga's written approval** before any export (`company §6`, `PIP-31`, `PIP-35`, `HEL-02`, `HST-04`) and seek her **written view** on internal card text and roles before using real data (`PIP-32`, `OQ-35`).
- **G2 gate:** Static checks pass today; claim **G2 only after Wednesday's runtime subprocess isolation tests (blocked egress, denied DB/printer access, pre-inference PII rejection) and `AF-R8` pass**.

## 7. Demo Plan, Schedule and Roles

**5-min demo (governance ≤ 45 s):** Runs §1 journey on synthetic data, ending with Model-Off repeat, green `python3 -B -m process.ci` and isolation output.
- **Tue AM:** SQL patches + `ALLOWED_SCHEMA`, 1 h `Qwen2.5-7B-Instruct` spike (**11:00 fallback**), loopback 2-view app + prints, **Model-Off print/withdraw E2E**.
- **Tue PM:** Withdrawal/spare flow, binder timing, `AF-R1`, `AF-R3`–`AF-R8`.
- **Wed AM:** Matcher, quote/station verifier (`AF-P1`), `AF-P3`/`AF-P4`, truth-key eval, **runtime isolation (G2)**.
- **Wed PM:** **Curveball** buffer; rehearsals (hesitant newcomer, absent lead, hidden copy, restart/double-submit, proposed 10-min sweep drill target `BRA-40`, `HAL-57`).

**Roles (3–4):** (1) *Floor App & SQL*; (2) *Offline AI & Isolation*; (3) *QA, Comparator & Demo*; (4) *Governance & Product* (shared if 3).

## 8. Risks and Open Conditions

- **October capacity & verification (`BRA-41`–`BRA-46`, `HAL-60`–`HAL-62`):** Unassigned checks (`BRA-41`), stretched technicians (`BRA-42`), off-bench leads (`BRA-43`), hesitant newcomers (`HAL-60`) and Bram's warning that *"send them to a person"* idles stations and costs October output, amount unknown (`BRA-46`, Bram alone). Technicians/Quality must classify stations (`BRA-44`, `BRA-45`, `SAN-17`) and verify by running them (`HAL-61`, `HAL-62`). *Control:* block unclassified stations, require funded cover to launch, settle non-safety handling openly (`BRA-22`).
- **Spares & handover (`HAL-57`, `BRA-40`, `OQ-41`):** `HOOK`/`SPARE` separation and sweep drills mitigate but do not remove floor risk.
- **Year-2 owner & funding (`SAN-16`–`SAN-19`, `OQ-11`, `OQ-54`):** Multi-hall proof (`SAN-16`), under-€50k payer (`OQ-11`) and Year-2 owner (`SAN-18`, `SAN-19`—Mrs. Claus, Bram and Pip named to ask, not an owner) stay open.
- **Unmeasured independence (`brief §9`, `P-11`, `SAN-10`):** Coverage proves paper currency only (`SAN-10`); Halvard's tally share is unproven (`HAL-05`, `OQ-15`, `OQ-37`).

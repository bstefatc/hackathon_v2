> **Status.** Proposed by Oleg Kuts on 14 December 2026, drafted by AI agent (Gemini Neon), revised 14 Dec 2026 by AI agent (Gemini Neon): product AI removed at the author's request. Not reviewed by the team. Not a team decision.

# Technical Solution Overview — Bench Guide v3.1

**The solution contains no AI. AI is how the team builds it.**

## 1. Summary and End-to-End Demo Journey

Bench Guide v3.1 serves **Electronics first-timers, moved returners, late starters (`P-01`, `SAG-15`), setup technicians and hall leads** (`P-03`, `P-05`, `P-06`, `P-12`, `P-14`). Electronics comes first because Bram singled out its soldering/test stations with no documented transfer (`BRA-05`, deputies may exist in leads' heads) and 9 of 14 technicians are retirement-eligible with no named successors reported by Halvard (`HAL-13`, `SAG-10`, 3-season window; dates unknown).

**Two-stage scope (aligned with [Business statement](business-statement.md)).** Tue–Wed builds a synthetic-data proof slice: a **zero-AI loopback hall-office app** (`127.0.0.1`) managing verified paper cards, withdrawals and copy clearance—no floor screens (`HAL-10`, `MIR-03`), no core changes (`company §6`, `PIP-10`), no elf data (`brief §7`, `brief §8`), zero AI in floor or office tools. A modest deterministic source-hygiene script (no AI) is optional/deferrable; draft-A [`tools/offline_prep/`](../../tools/offline_prep/prep_contract.py) is **not used in v3.1** (left in repo to remove or leave unused on build day). February 2027 proposes a **6-person-day feasibility cap** (draft assumption, brief §2) on existing print stock (`BRA-35`, `SAN-18`, `SAN-19`).

**Demo journey (5 min, elf-first, proving fail-closed recovery & AI-assisted delivery).**
1. *Orientation:* A newcomer and moved returner (`P-03`, `P-05`, `P-06`; Mira outside Electronics, `MIR-32`, `MIR-36`, `MIR-37`) locate trays via A6 card and Orientation/Change strip with blame-free *"if it looks wrong, stop and call"* wording (`HAL-60`), escalating Rev D meaning (`HAL-37`, `HAL-47`).
2. *October fail-closed hold:* A hesitant newcomer spots a mismatch and stops and calls (`HAL-60`). With no qualified tech free (`BRA-42`, `BRA-46`), the app refuses an unqualified replacement—even after hooks clear—holding the safety-relevant station behind the Stop Card.
3. *Qualified recovery & print/withdraw E2E:* Duty cover pulls the card exposing the Stop Card, alerts the shift verbally (`HAL-51`, `HAL-57`), withdraws Ed. 1 atomically (blocking reprints), clears active hooks while logging a missing spare (`UNRECOVERED_COPY`), runs the station (`HAL-61`, `HAL-62`), signs off by role, prints `SUPERSEDES ED. 2` and mounts it.
4. *Isolation & AI delivery (~45 s):* Run `python3 -B -m process.ci` and runtime isolation checks (blocked egress, zero AI imports `AF-E4`), plus a live delivery-AI catch (`process/check.py` rejecting a fabricated ID or `AF-E5` killing a mutant).

## 2. Scope: Built (Tue–Wed) vs. Deferred

**In scope (synthetic data):** Loopback Python + SQLite `STRICT` app (`app/`) with two views (*Prepare & Publish*, *Withdraw & Reconcile*) and local prints (A6 Card, Stop Card, Orientation/Change strip); blocking unclassified stations until technicians/Quality set safety vs. non-safety lists (`BRA-44`, `BRA-45`, `SAN-17`; non-safety open with `BRA-22`); `HOOK`/`SPARE` separation with `UNRECOVERED_COPY` (`HAL-57`, one reaction); conservative paper line (`LOCATE` incl. reject-bin spot `HAL-38` and pre-switch-on checks `HAL-23` group; hands-on skill, reject/FORGE logging `P-14`, `HAL-16` and revision meaning to `SHOW`/`ASK`, default `ASK`—accounts conflict across `HAL-15`, `HAL-23`, `HAL-37`, `HAL-47`, all keeping meaning off paper); runtime isolation and deterministic tests (`AF-R1`–`AF-R8`).

**Optional / deferrable (Wed AM if core is green):** Modest deterministic report (no AI) over screened synthetic wiki texts and slides listing staleness signals—age, blank/deactivated owner, placeholders, "outdated" notes (`DAT-14`–`DAT-18`)—and exact/alias conflicts (FORGE/Rev D, `DAT-18`, `P-14`) for human resolution; deferred if core work needs the hours. Draft-A [`tools/offline_prep/`](../../tools/offline_prep/prep_contract.py) is unused in v3.1.

**Deferred:** **Bilingual drafting** (`SAG-36`, `OQ-33`, `HAL-58`, `HAL-59`; `card_translation` dormant); **Multi-hall rollout** (`SAN-16`, Santa alone; Tue–Wed adds a second-hall **separate single-hall DB** fixture matching `hall (h = 1)`); **HR/survey analytics** (`brief §7`, `brief §8`, `EIR-36`, `SAG-50`, `DAT-10`, `EIR-30`, `OQ-58`); **Vacancy timeouts & AI hosting** (deputy/halt replaces timeouts `PIP-30`, `SAN-17`, `SAN-18`; zero product AI avoids hosting/sizing blockers `PIP-18`, `PIP-32`, `OQ-24`).

## 3. Architecture

- **Hall-office app (`app/`, zero AI):** Deterministic `127.0.0.1` server, zero AI or outbound network imports (`AF-E4`, `PIP-18`, `PIP-31`). *Prepare & Publish* records bench-verified items (station-qualified role confirming a station run, `HAL-61`, `HAL-62`, Halvard alone—his practice; protocol to be agreed with technicians/Quality), binds immutable `station_safety_block`, logs change history (`MISSING`/`PARTIAL`/`VERIFIED`, `HAL-49`, `BRA-39`) and prints numbered copies. *Withdraw & Reconcile* withdraws atomically, blocks reprints, tracks `HOOK`/`SPARE` takedown, logs `UNRECOVERED_COPY` (`HAL-57`), unlocks replacement only after hook clearance + qualified station-run sign-off, and writes permanent `k4_failure` on missed deadlines (`BRA-22`, `HAL-57`, `SAN-17`).
- **Paper outputs:** *Exact-Spot Card* (A6 landscape, gloved arm's-length readable `HAL-23` group, `HAL-38`: safety block, location, stop-and-call route, helper spot, `SUPERSEDES`, serial, date, verifier role only—never a person in reports); *Stop Card* (exposed on pull, zero peak paperwork, `HAL-51`, `HAL-57`, `HAL-60`); *Orientation/Change Strip* + static First-Hour Walk (no revisions/sensory cues `HAL-53`), universal including late starters (`SAG-35`), written optionality, blame-free stop-and-call wording (`HAL-60`) and zero logging (`EIR-40`, Eira alone; `MIR-32`).
- **Optional source check (no AI):** Read-only script flagging staleness/exact-alias matches (`DAT-14`–`DAT-18`); zero `app/` imports or SQLite writes.
- **Schema & Tue AM patches:** [`bench-guide-schema.sql`](../../proposals/bench-guide-schema.sql) defines **25 `STRICT` tables, 1 `issuable` view, 16 triggers, 1 unique index (`one_live_edition`)**, zero `elf` tables (`AF-E3`). Tue AM patches (+ `ALLOWED_SCHEMA`): (1) `station.safety_class` defaulting to `UNCLASSIFIED` (blocked in `issuable`, `BRA-44`, `BRA-45`) + qualified run check (`HAL-61`, `HAL-62`); (2) immutable `HOOK`/`SPARE` class, authorising role, spare deadlines (`HAL-57`), station-scoped `k4_failure`; (3) `DRAFT -> LIVE` trigger enforcing `BENCH`-verified, unexpired, review-cleared preconditions; (4) `role_duty_state(r, active, deputy_active)` halting on dual vacancy (`PIP-30`); (5) post-hackathon multi-hall keys (`hall (h = 1)` stays, `SAN-16`).

```mermaid
flowchart LR
    S["Synthetic Hollow + slides"] -. "Optional rule check (no AI)" .-> R["Staleness & alias report"]
    R -. "Qualified run" .-> O["Hall-office app (127.0.0.1, zero AI)"]
    Q["Qualified tech / lead"] -->|"Role sign-off"| O
    IT["Individual IT login"] -->|"Role only"| O
    IT --> LOG["Separate IT log"]
    O --> DB[("SQLite STRICT (no elf table)")]
    O --> PR["Local print (A6, Stop, Strip)"]
    PR --> FL["Bench hook + duty cover"]
```

**Boundaries:** Synthetic `sample_data/` only; zero floor disruption (`brief §7`, `BRA-06`); zero NPE egress without Helga's written approval (`company §6`); runs fully offline on loopback.

| Component | Verified in Git (14 Dec) | Built Tue–Wed |
| --- | --- | --- |
| **Schema** | [`bench-guide-schema.sql`](../../proposals/bench-guide-schema.sql): 25 `STRICT` tables, 1 view, 16 triggers | 5 Tue AM patches + `ALLOWED_SCHEMA` |
| **Floor app** | None (`app/` absent) | Loopback app (2 views), prints, binder timing |
| **Source check** | Draft-A `tools/offline_prep/` (**unused in v3.1**; retire/remove Tue–Wed) | Optional deterministic report (no AI; deferrable) |
| **CI & tests** | [`check.py`](../../process/check.py), [`guard.py`](../../process/guard.py), [`ci.py`](../../process/ci.py), [`test_ai_failures.py`](../../tests/ai_failures/test_ai_failures.py): **44 passing tests** (`AF-E1`–`AF-E7`, `AF-R2`, 7-mutant `AF-E5` + K4). *Limits:* `AF-E4` fixture-tested (`app/` pending); `ci.py` lints `proposals/gate-1-bench-guide-zero-runtime-ai.md` & `tools/offline_prep/` until lock. | Wire `AF-E4` to `app/`, `AF-R1`/`R3`/`R4`/`R6`–`R8`, runtime isolation (G2) |
| **Data & log** | `sample_data/` (6 CSVs; `OQ-37`), [`ai-usage-log.md`](../../process/ai-usage-log.md) (1/8 reviewed) | Second-hall DB fixture, demo fixtures |

## 4. How We Use AI to Deliver (AI-First Execution)

We satisfy *AI-first execution* inside engineering delivery—requirements, design, build, test and review—while keeping the hall tool zero-AI. Interventions live in [`process/ai-usage-log.md`](../../process/ai-usage-log.md).

- **Requirements & discovery:** Under [`interviewing.md`](../../process/interviewing.md) and [`posting-with-an-agent.md`](../../process/posting-with-an-agent.md), a supervised browser agent (`flash`) synced 7 unrecorded 12 Dec sessions (36 answers) before posting 4 targeted 13 Dec solo checks (`HAL-57`, `EIR-39`, `EIR-40`), preventing duplicates. Claude + [`check.py`](../../process/check.py) reconciled 3 conflicting evidence bases against transcripts (41 fixed, 19 added, old IDs retired; **team-reviewed 11 Dec**). Every Gate 1 draft gets cross-vendor blind reviews (Claude, GPT-6.3 Astra, Gemini 4 Neon).
- **Design & critique:** Three GPT-6.3 Astra workers + Gemini 4 Neon devil's advocate scored and rejected six runtime-AI tasks on accountability/hosting/charter grounds. An independent Gemini critic killed HR/survey analytics (`DAT-10`, `EIR-36`, `SAG-50`); GPT-6.3 Astra caught 4 overstatements and reproduced 2 live SQLite defects (`card_translation` digest, `HOOK`/`SPARE`). Blind grilling caught 33 claim slips (`AF-E6`) and cut ~35–40% prose; a 6-worker PR #11 audit caught confidentiality leaks across 11 ancillary files and safety-clause loss (`AF-E2`, `AF-R2`).
- **Build & test:** AI pair-programming builds `app/`, schema patches and prints under `AF-E3`/`AF-E4`. GPT-6.3 Astra authored [`test_ai_failures.py`](../../tests/ai_failures/test_ai_failures.py) blind to [`guard.py`](../../process/guard.py), catching a Python 3.11 `ImportError` (`AbstractSet`) and `## P-nn` heading drift cold; [`ci.py`](../../process/ci.py) runs all 44 tests incl. `AF-E5` mutation kills (7 guards + K4 trigger).
- **Human gates:** [`check.py`](../../process/check.py) blocks fabricated/absorbed IDs and broken links; humans verify transcript support, approve every chat post (`AGENTS.md`), review every PR and sign off [`ai-usage-log.md`](../../process/ai-usage-log.md) (row 1 reviewed; rows 2–8 pending; adoption needs a dated entry in [`proposals/README.md`](../../proposals/README.md)).

## 5. AI Failure Scenarios and Testing (G3 Gate)

**Zero product AI removes runtime AI failures by design:** no hallucinated instruction can reach a bench because no AI runs in floor or office tools, enforced in CI by `AF-E4`. Gate G3 (slides; repo copy `OQ-38`) tests **delivery-AI failures** plus deterministic app invariants; `AF-E5` fails CI if guards are disabled.

| Delivery-AI / safety failure | Guard | Test / control | Status |
| --- | --- | --- | --- |
| AI invents ID, fact, or link | ID/link checker + citation linter + human check | `check.py`, `AF-E1` | **CI**; human per PR |
| AI claims stakeholder approval | Claim linter + Rule 5 review grep | `AF-E6` | **CI** (point to `gate-1/*.md`) |
| AI adds AI SDK, egress, or table | AST/manifest/URL scan (`AF-E4`), allowlist (`AF-E3`), unused-prep firewall (`AF-E7`), egress test | `AF-E3`, `AF-E4`, `AF-E7`, isolation | `AF-E3`/`E7` **CI**; `AF-E4` fixture **CI** (`app/` Tue); runtime Wed AM |
| Weak AI tests / disabled guards | Mutation harness disables 7 guards + drops K4 trigger | `AF-E5` | **CI** (44 passing) |
| AI leaks confidential remark | Zero-echo scanner (SHA-256 trigram digests + synthetic markers) | `AF-E2` | **CI** |
| Unapproved chat post / repeat | Human approval (`AGENTS.md`, `interviewing.md`) + `sessions.csv` sync | Process | **Active** (7 sessions caught 13 Dec) |
| Works Council limit breach | Zero `elf` tables (`AF-E3`) + `< 5` (`EIR-05`), single-tech/shift, weekly differencing (`EIR-50`, `EIR-51`) | `AF-E3`, `AF-R8` | `AF-E3` **CI**; `AF-R8` Tue PM |
| Dropped safety copy / bypassed check | Exact safety copy (`AF-R2`), `topic.mode` (`AF-R1`), restart (`AF-R3`), escaping (`AF-R4`), `UNCLASSIFIED`/unqualified block (`AF-R6`, `BRA-44`, `BRA-45`, `HAL-61`, `HAL-62`), vacancy halt (`AF-R7`, `PIP-30`) | `AF-R2`; `AF-R1`, `AF-R3`, `AF-R4`, `AF-R6`, `AF-R7` | `AF-R2` **CI**; `AF-R1`/`R3`/`R4`/`R6`/`R7` Tue PM |

## 6. Security, Privacy, Measurement and Works Council

- **Hall-level only:** Zero `elf` tables (`company §6`, `brief §8`, `EIR-02`, `SAG-36`, `EIR-40`, `AF-E3`); operational fields (`card_version.owner`, `verified_week`) stay out of reports (`EIR-33`, `EIR-39`).
- **S2 coverage & Council guards:** **S2** tracks a proposed baseline then weeks 1–4 over all in-scope spots, reporting **verified current**, **active Stop Card** and **unchecked** separately (unresolved spares = unchecked; `HAL-44`, `HAL-56`). Eira alone called these hall-only counts an equipment/hall record and would not open with "no", pending Council review (`EIR-49`, `EIR-14`, `EIR-34`; her view, not approval). To block indirect identification (`EIR-50`, Eira alone; no threshold/interval given `EIR-05`), suppress `< 5` cells (proposed floor) and single-tech/shift units, cap refresh rate (weekly snapshots tested against differencing, `AF-R8`) and ban hall-vs-hall verdicts on people or *"whose station?"* queries (`EIR-51`, Eira alone). `S1`, `S3` (`EIR-35`, `EIR-42`–`EIR-48`, collector open `BRA-37`, `SAG-52`), `S4`–`S5` stay off-app; `S6`–`S7` outside pilot; time to work alone unmeasured (`P-11`).
- **IT logins & Helga:** No shared accounts (`PIP-33`, open to IT/Council/Helga); app sees role only under Eira's five safeguards (`EIR-39`, her view: IT-log readers/purpose/retention unknown `PIP-28`, `OQ-53`; never joined to app data or used for rostering/performance/contracts/rehiring; secondary uses to Council first; Council minimum size `EIR-33`; Council review first). Keep all NPE data in the data centre: require **Helga's written approval** before any export (`company §6`, `PIP-31`, `PIP-35`, `HEL-02`, `HST-04`) and her **written view** on internal card text/roles before real data (`PIP-32`, `OQ-35`).
- **G2 gate:** Static checks pass today; claim **G2 only after Wednesday's runtime isolation tests (blocked egress, loopback bind, `AF-E4` on `app/`) and `AF-R8` pass**.

## 7. Demo Plan, Schedule and Roles

**5-min demo (governance & AI-delivery ≤ 45 s):** Runs §1 journey on synthetic data, ending with `python3 -B -m process.ci`, isolation output and a live delivery-AI catch (`check.py` fabricated-ID rejection or `AF-E5` mutant kill).
- **Tue AM:** SQLite patches + `ALLOWED_SCHEMA`, loopback 2-view `app/` + prints, print/withdraw E2E smoke test.
- **Tue PM:** October fail-closed hold & qualified recovery (`HAL-60`–`HAL-62`, `BRA-44`–`BRA-46`), binder timing, `AF-R1`/`R3`/`R4`/`R6`–`R8`.
- **Wed AM:** Wire `AF-E4` to `app/`, **runtime isolation (G2)**, second-hall DB fixture (`SAN-16`), optional deterministic source check (deferrable), retire/remove unused `tools/offline_prep/` if agreed.
- **Wed PM:** **Curveball** buffer; rehearsals (hesitant newcomer, absent lead, hidden copy, restart/double-submit, 10-min sweep drill `BRA-40`, `HAL-57`) + 45 s AI-delivery demo.

**Roles (3–4):** (1) *Floor App & Prints*; (2) *SQLite, Guardrails & Isolation*; (3) *QA, Comparator & Demo*; (4) *Governance & Product* (shared if 3).

## 8. Risks and Open Conditions

- **October capacity & verification (`BRA-41`–`BRA-46`, `HAL-60`–`HAL-62`):** Unassigned checks (`BRA-41`), stretched techs (`BRA-42`), off-bench leads (`BRA-43`), hesitant newcomers (`HAL-60`) and Bram's warning that *"send them to a person"* idles stations and costs October output, amount unknown (`BRA-46`, Bram alone). Technicians/Quality classify stations (`BRA-44`, `BRA-45`, `SAN-17`) and verify by running them (`HAL-61`, `HAL-62`). *Control:* block unclassified stations, require funded cover to launch, settle non-safety handling openly (`BRA-22`).
- **Spares & handover (`HAL-57`, `BRA-40`, `OQ-41`):** `HOOK`/`SPARE` separation and sweeps mitigate, not eliminate, floor risk.
- **Year-2 owner & funding (`SAN-16`–`SAN-19`, `OQ-11`, `OQ-54`):** Multi-hall proof (`SAN-16`), under-€50k payer (`OQ-11`) and Year-2 owner (`SAN-18`, `SAN-19`—Mrs. Claus, Bram and Pip named to ask, not an owner) stay open.
- **Unmeasured independence (`brief §9`, `P-11`, `SAN-10`):** Coverage proves paper currency only (`SAN-10`); Halvard's tally share is unproven (`HAL-05`, `OQ-15`, `OQ-37`).

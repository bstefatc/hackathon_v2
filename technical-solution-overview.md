> **Status.** Proposed by Oleg Kuts on 14 December 2026; v3.2 drafted by AI agent (Gemini Neon) from the author's decisions in a structured Q&A session. Not reviewed by the team. Not a team decision.

# Technical Solution Overview — Bench Guide v3.2

**The solution contains no AI. AI is how the team builds it.**

## 1. Summary and 5-Minute Demo Journey

Bench Guide v3.2 serves one **Electronics** hall: first-timers, moved returners, late starters (`P-01`, `SAG-15`), setup technicians, and hall leads (`P-03`, `P-05`, `P-06`, `P-12`, `P-14`). Electronics comes first because Bram singled out its soldering and test stations (`BRA-05`) and 9 of 14 technicians are retirement-eligible over three seasons with departure dates unknown and no named successors reported by Halvard (`HAL-13`, `SAG-10`).

**Tue–Wed proof slice (aligned with [Business statement](business-statement.md)).** Python + SQLite (`STRICT`), bound to `127.0.0.1`, local PDF print, zero AI, zero network. Synthetic data only (`brief §6`): 8–10 synthetic Electronics stations with an **invented** safety classification (stated openly as invented; Bram could not list them, `BRA-44`, `BRA-45`), plus read-only imports from `sample_data/hollow_page_index.csv` and `hollow_page_texts.csv`. Reuses [`proposals/bench-guide-schema.sql`](../../proposals/bench-guide-schema.sql) and the 44 passing tests. Draft-A [`tools/offline_prep/`](../../tools/offline_prep/prep_contract.py) is unused.

**Demo journey (~5 min, 6 steps):**
1. *Author and verify with optional Hollow source:* Technician picks a synthetic station and links a Hollow page by hand. Deterministic labels flag placeholders and three conflicting FORGE versions (`DAT-18`). Technician writes station steps (`HAL-63`, `HAL-64`) and verifies by running the station (`HAL-61`, `HAL-62`) → `ST-07 · Rev A`, date, role.
2. *Print outputs (PDF):* Print A6 Bench Card (large revision code, date, role, pre-switch-on checks `HAL-23` group, exact safety copy `AF-R2`, stop-and-call wording `HAL-60`), First-Hour Walk, and Change strip (hall changes + current revisions; universal for every arrival, `SAG-35`, `EIR-40`).
3. *Instruction changes and withdrawal:* Shift lead pulls the card (team proposal, `BRA-48`, `HAL-65`). Hook free → technician hangs verified `Rev B` at once; old `Rev A` spare logs as *unrecovered*, not blocking (`HAL-57`, Halvard alone).
4. *October hold with no verifier:* Safety station with no free verifier (`BRA-46`, `SAN-17`) shows the Stop Card (*"This station is not checked right now. Do not start it. Call the shift lead."*) and the app blocks any unverified print.
5. *Hall-level metrics:* Show weekly S2 coverage (verified current, active Stop Card, unchecked) and revision-history share with `< 5` and single-tech/shift suppression (`EIR-05`, `EIR-49`–`EIR-51`).
6. *AI-first delivery (~45 s):* Run `python3 -B -m process.ci`, show runtime isolation (`127.0.0.1`, `AF-E4`), and show a live catch (`check.py` rejecting a fabricated ID or `AF-E5` killing a mutant).

## 2. Architecture

Runs on **one hall-office PC** (`127.0.0.1`) with existing printer and stock (`BRA-35`). No floor screens (`HAL-10`), no core changes (`company §6`, `PIP-18`), no network, no product AI. Newcomers get paper only.

- **Read-only Hollow import:** Imports `hollow_page_index.csv` and `hollow_page_texts.csv` locally; never writes back during the season (`PIP-24`). Post-season publish-back with owner and last-verified date (`PIP-05`) is outside the pilot, with Pip.
- **Technician authoring and history:** Cards today are made at the hall and pen-fixed, not copied from the wiki (`HAL-63`, Halvard alone). Technicians write station steps (`HAL-64`) and link wiki pages by hand (`PIP-07`, `DAT-16`). Full revision history stays in SQLite (`P-12`, `HAL-13`); reports show role only.
- **PDF prints:** (1) A6 Bench Card (`ST-07 · Rev C`, date, role, steps, pre-switch-on checks `HAL-23` group, exact safety copy `AF-R2`, who to call by role, stop-and-call line `HAL-60` — closing untrusted pen fixes `HAL-67`); (2) Stop Card; (3) static First-Hour Walk; (4) hall Change strip (changes in this hall + current revisions, never a personal diff). English-only (`SAG-36`, `HAL-58`, `HAL-59`, `OQ-33`).

```mermaid
flowchart LR
    H["Synthetic Hollow CSVs (read-only)"] -->|"Import + rule labels"| O["Hall-office app (127.0.0.1, no AI, no network)"]
    IT["Personal IT login"] -->|"Role only"| O
    IT -->|"Never joined"| LOG["Separate IT log"]
    U["Setup tech / shift lead"] -->|"Author, verify, pull"| O
    O --> DB[("SQLite STRICT (no elf table, history)")]
    O --> PDF["PDF print (Card, Stop, Walk, Strip)"]
    PDF --> FL["Production floor (paper only)"]
    O --> REP["Weekly hall report (cells < 5 hidden)"]
```

| Component | Verified in Git (14 Dec) | Built Tue–Wed |
| --- | --- | --- |
| **Schema** | [`bench-guide-schema.sql`](../../proposals/bench-guide-schema.sql): 25 `STRICT` tables, 1 view, 16 triggers | Tue AM delta patches + `ALLOWED_SCHEMA` |
| **Hall-office app** | None (`app/` absent) | Loopback app, Hollow import, PDF prints, weekly report |
| **Draft-A prep** | `tools/offline_prep/` (**unused in v3.2**) | Retire or remove if agreed |
| **CI & tests** | [`check.py`](../../process/check.py), [`guard.py`](../../process/guard.py), [`ci.py`](../../process/ci.py), [`test_ai_failures.py`](../../tests/ai_failures/test_ai_failures.py): **44 passing tests** | Wire `AF-E4` to `app/`, label tests, `AF-R1`/`R3`–`R8`, G2 isolation |
| **Fixtures** | `sample_data/` (6 CSVs; `OQ-37`), [`ai-usage-log.md`](../../process/ai-usage-log.md) | 8–10 synthetic stations (invented safety class), 2nd-hall DB (`SAN-16`) |

## 3. Data Model Delta, Source Labels, Roles and Security

### Data model delta vs. v3.1 schema

We keep [`proposals/bench-guide-schema.sql`](../../proposals/bench-guide-schema.sql) unchanged today (25 `STRICT` tables, `issuable` view, 16 triggers, `one_live_edition`, zero `elf` tables under `AF-E3`). Tue AM adds four changes (+ `ALLOWED_SCHEMA` updates):

1. **Hollow table and page-to-station link:** Read-only `hollow_page(page_id, title, owner, last_edited, text, labels_json)` + nullable `hollow_page_id` on `card_version` (`PIP-07`, `DAT-16`), plus `card_version.body` for technician-authored steps (`HAL-63`, `HAL-64`).
2. **Revision code and date:** Human-readable `rev_code` (`Rev A`, `Rev B`, `Rev C`) and ISO `verified_date` on `edition`/`card_version` beside verifier role (`HAL-67`, `HAL-62`, `HAL-55`).
3. **Safety class and withdrawal state:** `station.safety_class` defaulting to `UNCLASSIFIED` (blocked in `issuable`, `BRA-44`, `BRA-45`, `SAN-17`); immutable `copy_class` (`HOOK`/`SPARE`) on `print_issue` so a free hook unlocks replacement while missing spares log in `unrecovered_copy_exception` (`HAL-57`); `k4_failure` scoped to safety-station breaches so plain-station handover swaps do not halt the floor (`HAL-66`, `BRA-49`, `BRA-22`).
4. **Verification and vacancy guards:** `DRAFT -> LIVE` trigger enforcing `BENCH` station-run verification (`HAL-61`, `HAL-62`), unexpired date, and cleared flags; `role_duty_state(r, active, deputy_active)` halting issuance on vacancy (`PIP-30`).

### Deterministic source-label rules (no AI)

Pure Python rules label linked Hollow pages from `hollow_page_index.csv` and `hollow_page_texts.csv` (`DAT-16`, `DAT-18`), replacing the separate source-check report:

- **`placeholder`:** Blank/too-short `text`, or matches the nine stub classes (`DAT-18`: `"Step 1: log in"`, `"Information correct as of"`, `"Old page - do not use"`, `"This page is being updated"`, `"Contents moved to the team spreadsheet"`, `"See the newer page"`, `"Ask your team lead"`, `"TODO"`, `"See Halvard."`).
- **`no live owner`:** `owner` is blank or `"(deactivated user)"` (`DAT-16`), or `page_id` is missing from the index (e.g. `HOL-90000`–`HOL-90002`, `DAT-18`).
- **`another version exists`:** Normalised title/topic tokens match another page (duplicate titles, `v2`, `Copy of`, `(old)`, or shared aliases like `FORGE` + `reject`, `Rev D`, `soldering station`, `lathe guard`), listing competing `page_id`s (`DAT-18`, `P-14`). `last_edited` is context only (`DAT-17`).

### Roles and login model

No shared IT accounts (`PIP-33`, open to IT/Council/Helga). Personal IT login maps to a **role** (`setup_technician`, `shift_lead`, `quality_classifier`, `hall_admin`); the app stores role only. IT logs stay separate and never join to app data or feed rostering, performance, contracts, or rehiring (`EIR-39`, Eira's five safeguards; IT-log specifics unknown `PIP-28`, `OQ-53`). Demo uses synthetic roles. Quality + technicians classify stations (`BRA-44`, `BRA-45`, `SAN-17`); technicians author and verify (`HAL-61`–`HAL-63`). **Team proposal:** shift leads pull cards and run handover swaps (`BRA-48`, `HAL-65`, `HAL-66`); at safety stations only a technician puts a new revision up.

### Works Council suppression, security and privacy (G2)

- **Zero elf data:** Zero `elf` tables (`company §6`, `brief §8`, `EIR-02`, `EIR-40`, `AF-E3`); role fields never appear in hall reports (`EIR-33`, `EIR-49`).
- **Council suppression:** Shown hall-only card counts (no names, roles, shifts, or durations), Eira alone called them an equipment/hall record and *"wouldn't open with 'no'"*, pending Council review (`EIR-49`, `EIR-14`, `EIR-34` — her view, not approval). Weekly exports suppress `< 5` cells (proposed floor `EIR-05`), complementary counts, and single-tech/shift units (`EIR-50`), export weekly snapshots only (`AF-R8`), and ban hall-vs-hall people verdicts or *"whose station?"* queries (`EIR-51`).
- **Data protection (Helga Vinter):** All NPE data stays in the data centre. Require **Helga's written approval** before any export (`company §6`, `PIP-31`, `PIP-35`, `HEL-02`, `HST-04` — `PIP-35` does not waive approval for non-family text) and her **written view** on wiki text and roles before real data (`PIP-32`, `PIP-24`, `OQ-35`).
- **G2 gate:** Static checks pass today; claim **G2 only after Wednesday's runtime isolation tests** (`127.0.0.1` bind, blocked egress, `AF-E4` on `app/`, `AF-R8` suppression) pass.

## 4. How We Use AI to Deliver (AI-First Execution)

We satisfy *AI-first execution* inside engineering delivery—requirements, design, build, test, and review—while keeping the hall tool zero-AI. Interventions live in [`process/ai-usage-log.md`](../../process/ai-usage-log.md).

- **Requirements & discovery:** Under [`interviewing.md`](../../process/interviewing.md) and [`posting-with-an-agent.md`](../../process/posting-with-an-agent.md), a supervised browser agent (`flash`) synced 7 unrecorded 12 Dec sessions (36 answers) before posting 4 targeted 13 Dec solo checks (`HAL-57`, `EIR-39`, `EIR-40`), preventing duplicates. Claude + [`check.py`](../../process/check.py) reconciled 3 conflicting evidence bases against transcripts (41 fixed, 19 added, old IDs retired; **team-reviewed 11 Dec**). Every Gate 1 draft gets cross-vendor blind reviews (Claude, GPT-6.3 Astra, Gemini 4 Neon).
- **Design & critique:** Three GPT-6.3 Astra workers + Gemini 4 Neon devil's advocate scored and rejected six runtime-AI tasks on accountability, hosting, and charter grounds. An independent Gemini critic killed HR/survey analytics (`DAT-10`, `EIR-36`, `SAG-50`); GPT-6.3 Astra caught 4 overstatements and reproduced 2 live SQLite defects (`card_translation` digest, `HOOK`/`SPARE`). Blind grilling caught 33 claim slips (`AF-E6`) and cut ~35–40% prose; a 6-worker PR #11 audit caught confidentiality leaks across 11 ancillary files and safety-clause loss (`AF-E2`, `AF-R2`).
- **Build & test:** AI pair-programming builds `app/`, schema patches, and PDF prints under `AF-E3`/`AF-E4`. GPT-6.3 Astra authored [`test_ai_failures.py`](../../tests/ai_failures/test_ai_failures.py) blind to [`guard.py`](../../process/guard.py), catching a Python 3.11 `ImportError` (`AbstractSet`) and `## P-nn` heading drift cold; [`ci.py`](../../process/ci.py) runs all 44 tests including `AF-E5` mutation kills (7 guards + K4 trigger).
- **Human gates:** [`check.py`](../../process/check.py) blocks fabricated or absorbed IDs and broken links; humans verify transcript support, approve every chat post (`AGENTS.md`), review every PR, and sign off [`ai-usage-log.md`](../../process/ai-usage-log.md) (row 1 reviewed; rows 2–8 pending; adoption needs a dated entry in [`proposals/README.md`](../../proposals/README.md)).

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
| Dropped safety copy / bypassed check | Exact safety copy (`AF-R2`), `topic.mode` (`AF-R1`), restart (`AF-R3`), escaping (`AF-R4`), deterministic labels (`AF-R9`), `UNCLASSIFIED`/unqualified block (`AF-R6`, `BRA-44`, `BRA-45`, `HAL-61`, `HAL-62`), vacancy halt (`AF-R7`, `PIP-30`) | `AF-R2`; `AF-R1`, `AF-R3`–`AF-R7` | `AF-R2` **CI**; `AF-R1`, `AF-R3`–`AF-R7` Tue PM |

## 6. Tue–Wed Build Plan and Roles

- **Tue AM:** Schema delta patches + `ALLOWED_SCHEMA`; read-only Hollow CSV import + deterministic source labels; 8–10 synthetic Electronics stations (invented safety class).
- **Tue PM:** Loopback `app/` (author/verify, PDF prints for Card/Stop/Walk/Change strip, withdrawal + unrecovered spares, October Stop Card hold, suppressed weekly report); `AF-R1`, `AF-R3`–`AF-R8`.
- **Wed AM:** Wire `AF-E4` to `app/`; **runtime isolation tests (G2)**; second-hall separate DB fixture (`SAN-16`); retire/remove unused `tools/offline_prep/` if agreed.
- **Wed PM:** Curveball buffer; rehearse all 6 demo steps + 45 s AI-delivery proof (`check.py` / `AF-E5`).

**Roles (3–4):** (1) *Hall-Office App & PDF Prints*; (2) *SQLite Schema, Guardrails & Isolation*; (3) *Hollow Rules, QA & Demo*; (4) *Governance & Product* (shared if 3).

## 7. Open Risks and Questions

- **October verifier hours (`BRA-41`–`BRA-47`, `HAL-60`–`HAL-62`, `SAN-17`):** Bram wants to know whose hours it is before saying yes and has no procedure to set October time aside (`BRA-47`, Bram alone). Unclassified stations stay blocked (`BRA-44`, `BRA-45`); non-safety October handling stays open (`BRA-46`, `BRA-22`).
- **Spares and handover (`HAL-57`, `HAL-66`, `BRA-40`, `BRA-49`, `OQ-41`):** Hook/spare separation and handover checks reduce, not remove, floor risk; night handover is unverified (`HAL-21`).
- **Governance gates:** Council review (`EIR-04`, `EIR-34`, `EIR-49`), IT log specifics (`PIP-28`, `OQ-53`), and Helga's written view on wiki text and roles (`PIP-32`, `PIP-24`, `OQ-35`) precede real data.
- **Funding, ownership, and unmeasured claims:** Tally is unclassified (`HAL-05`, `OQ-15`, `OQ-37`). Under-€50k payer (`OQ-11`), Year-2 owner (`OQ-54`, `SAN-18`, `SAN-19` — Mrs. Claus, Bram, and Pip named to ask, not owners), and multi-hall proof (`SAN-16`) stay open. Time to work alone is unmeasured (`brief §9`, `P-11`, `SAN-10`).

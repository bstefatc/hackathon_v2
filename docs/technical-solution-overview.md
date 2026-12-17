> **Status.** Proposed by Oleg Kuts on 14 December 2026; v3.2 drafted by AI agent (Gemini Neon) from the author's decisions in a structured Q&A session. Reviewed by the team. Adopted by the team on 17 December 2026 ([`decisions.md` D-02](decisions.md#d-02)).
> On 14 December 2026, at a teammate's request, an AI agent (Claude) brought this document in line with the points added to the [business statement](business-statement.md) from the 10 December pack: revision-seen re-verification, bench card-session hours, the spoken returner welcome, and tally-fed card steps. It then removed the inline citations: this overview now cites one source, [appendices.md](appendices.md). Not yet reviewed by Oleg or the team.

# Technical Solution Overview — Bench Guide v3.2

**The solution contains no AI. AI is how the team builds it.**

**Source.** Every claim about NPE here rests on [appendices.md](appendices.md): [Appendix A](appendices.md#appendix-a-where-each-figure-comes-from) gives each figure's source and limit, [Appendix B](appendices.md#appendix-b-blocking-open-questions) the open questions, and [Appendix C](appendices.md#appendix-c-sources) every finding with the sentence it records. Who said what, with their own words, is in the [business statement](business-statement.md).

## 1. Summary and 5-Minute Demo Journey

Bench Guide v3.2 serves one **Electronics** hall: first-timers, moved returners, late starters, setup technicians, and hall leads. Electronics comes first because Bram singled out its soldering and test stations and 9 of 14 technicians are retirement-eligible over three seasons with departure dates unknown and no named successors.

**Tue–Wed proof slice (aligned with [Business statement](business-statement.md)).** Python + SQLite (`STRICT`), bound to `127.0.0.1`, local PDF print, zero AI, zero network. Synthetic data only: 8–10 synthetic Electronics stations with an **invented** safety classification (stated openly as invented: nobody has a list yet), plus read-only imports from `docs/sample_data/hollow_page_index.csv` and `docs/sample_data/hollow_page_texts.csv`. Reuses `proposals/bench-guide-schema.sql` (in Git at `09446be`) and the 44 passing tests (not run on this branch; `tests/` and `process/` are removed here, in Git at `09446be`). Draft-A `tools/offline_prep/` (in Git at `09446be`, file `prep_contract.py`) is unused.

**Demo journey (~5 min, 6 steps):**
1. *Author and verify with optional Hollow source:* Technician picks a synthetic station and links a Hollow page by hand. Deterministic labels flag placeholders and three conflicting FORGE versions. Technician writes station steps and verifies by running the station → `ST-07 · Rev A`, date, role.
2. *Print outputs (PDF):* Print A6 Bench Card (large revision code, date, role, pre-switch-on checks, exact safety copy `AF-R2`, stop-and-call wording), First-Hour Walk, and Change strip (hall changes + current revisions; universal for every arrival).
3. *Revision seen, changes and withdrawal:* The technician marks "revision seen" on `ST-07`, because no upstream notice is known and the bench hears first. `Rev A` becomes superseded, and the card and the Change strip go on the lead's handover list. Because `ST-07` is a safety station, it shows its Stop Card until `Rev B` is verified. Separately, the shift lead pulls a wrong card (team proposal). Hook free → technician hangs verified `Rev B` at once; old `Rev A` spare logs as *unrecovered*, not blocking.
4. *October hold with no verifier:* Safety station with no free verifier shows the Stop Card (*"This station is not checked right now. Do not start it. Call the shift lead."*) and the app blocks any unverified print.
5. *Hall-level metrics:* Show weekly S2 coverage (verified current, active Stop Card, unchecked), revision-history share, the hall median of days from revision seen to verified card, and total bench card-session hours for the hall, with `< 5` and single-tech/shift suppression.
6. *AI-first delivery (~45 s):* Run `python3 -B -m process.ci` (`process/` is not on this branch; in Git at `09446be`), show runtime isolation (`127.0.0.1`, `AF-E4`), and show a live catch (`check.py` (in Git at `09446be`) rejecting a fabricated ID or `AF-E5` killing a mutant).

## 2. Architecture

Runs on **one hall-office PC** (`127.0.0.1`) with existing printer and stock. No floor screens, no core changes, no network, no product AI. Newcomers get paper only.

- **Read-only Hollow import:** Imports `docs/sample_data/hollow_page_index.csv` and `docs/sample_data/hollow_page_texts.csv` locally; never writes back during the season. Post-season publish-back with owner and last-verified date is outside the pilot, with Pip.
- **Technician authoring and history:** Cards today are made at the hall and pen-fixed, not copied from the wiki. Technicians write station steps and link wiki pages by hand. Full revision history stays in SQLite; reports show role only. Cards come from bench card sessions held January to August: a 20–30 minute talk at the technician's bench, with a colleague taking pencil notes. An admin keys the notes in as a `DRAFT`. The app records only the hall total of session hours. Once the tally is classified, routine lookups it lists may become card steps. Soldering feel and joint quality never do.
- **Revision seen → re-verify:** One action by the technician supersedes a station's `LIVE` card and puts the card and the Change strip on the lead's handover list until a new revision is verified. A safety station shows its Stop Card meanwhile. This closes the gap between flagging a change and the card changing, and stops a static page from showing an outdated revision. Who announces revisions upstream stays open.
- **Spoken returner welcome:** The lead's copy of the First-Hour Walk carries one prompt: "Have you worked other seasons, here or in another hall?" The answer is spoken only, and the app stores nothing about it.
- **PDF prints:** (1) A6 Bench Card (`ST-07 · Rev C`, date, role, steps, pre-switch-on checks, exact safety copy `AF-R2`, who to call by role, stop-and-call line, closing untrusted pen fixes); (2) Stop Card; (3) static First-Hour Walk; (4) hall Change strip (changes in this hall + current revisions, never a personal diff). English-only.

```mermaid
flowchart LR
    H["Synthetic Hollow CSVs (read-only)"] -->|"Import + rule labels"| O["Hall-office app (127.0.0.1, no AI, no network)"]
    IT["Personal IT login"] -->|"Role only"| O
    IT -->|"Never joined"| LOG["Separate IT log"]
    U["Setup tech / shift lead"] -->|"Author, verify, revision seen, pull"| O
    O --> DB[("SQLite STRICT (no elf table, history)")]
    O --> PDF["PDF print (Card, Stop, Walk, Strip)"]
    PDF --> FL["Production floor (paper only)"]
    O --> REP["Weekly hall report (cells < 5 hidden)"]
```

| Component | Verified in Git (14 Dec) | Built Tue–Wed |
| --- | --- | --- |
| **Schema** | `bench-guide-schema.sql` (in Git at `09446be`, under `proposals/`): 25 `STRICT` tables, 1 view, 16 triggers | Tue AM delta patches + `ALLOWED_SCHEMA` |
| **Hall-office app** | None on this branch (`app/` (source on `develop-vox`; not on this branch) is not in the tree; its source is on `develop-vox`) | Loopback app, Hollow import, PDF prints, weekly report |
| **Draft-A prep** | `tools/offline_prep/` (in Git at `09446be`; **unused in v3.2**) | Retire or remove if agreed |
| **CI & tests** | `check.py` (in Git at `09446be`), `guard.py` (in Git at `09446be`), `ci.py` (in Git at `09446be`), `test_ai_failures.py` (in Git at `09446be`, under `process/` and `tests/`; not on this branch, so not run here): **44 passing tests** (claimed, not re-run) | Wire `AF-E4` to `app/` (source on `develop-vox`; not on this branch), label tests, `AF-R1`/`R3`–`R8`, G2 isolation |
| **Fixtures** | `docs/sample_data/` (6 CSVs), `ai-usage-log.md` (in Git at `09446be`, under `process/`) | 8–10 synthetic stations (invented safety class), 2nd-hall DB |

## 3. Data Model Delta, Source Labels, Roles and Security

### Data model delta vs. v3.1 schema

We keep `proposals/bench-guide-schema.sql` (in Git at `09446be`) unchanged today (25 `STRICT` tables, `issuable` view, 16 triggers, `one_live_edition`, zero `elf` tables under `AF-E3`). Tue AM adds six changes (+ `ALLOWED_SCHEMA` updates):

1. **Hollow table and page-to-station link:** Read-only `hollow_page(page_id, title, owner, last_edited, text, labels_json)` + nullable `hollow_page_id` on `card_version`, plus `card_version.body` for technician-authored steps.
2. **Revision code and date:** Human-readable `rev_code` (`Rev A`, `Rev B`, `Rev C`) and ISO `verified_date` on `edition`/`card_version` beside verifier role.
3. **Safety class and withdrawal state:** `station.safety_class` defaulting to `UNCLASSIFIED` (blocked in `issuable`); immutable `copy_class` (`HOOK`/`SPARE`) on `print_issue` so a free hook unlocks replacement while missing spares log in `unrecovered_copy_exception`; `k4_failure` scoped to safety-station breaches so plain-station handover swaps do not halt the floor.
4. **Verification and vacancy guards:** `DRAFT -> LIVE` trigger enforcing `BENCH` station-run verification, unexpired date, and cleared flags; `role_duty_state(r, active, deputy_active)` halting issuance on vacancy.
5. **Revision seen:** Reuse `change_event`, adding a `kind` column (`REVISION_SEEN`, `PULLED`) and an ISO `seen_date`. A trigger on `REVISION_SEEN` moves the station's `LIVE` edition to a new `SUPERSEDED` state (added to the `edition.state` CHECK). The station then leaves `issuable`, the Stop Card prints at safety stations, and the station lands on the handover list. The `verified_date` of the next `LIVE` edition minus `seen_date` gives the days-to-verified measure. Reports show it only as a hall median.
6. **Card-session hours:** A new `card_session(hall, iso_week, minutes)` table with no station, role or person column, because one bench points to one technician. The weekly report shows the hall total, under the same `< 5` and differencing suppression. The spoken returner welcome adds nothing to the schema, and `AF-E3` keeps it that way.

### Deterministic source-label rules (no AI)

Pure Python rules label linked Hollow pages from `docs/sample_data/hollow_page_index.csv` and `docs/sample_data/hollow_page_texts.csv`, replacing the separate source-check report:

- **`placeholder`:** Blank/too-short `text`, or matches the nine stub classes (`"Step 1: log in"`, `"Information correct as of"`, `"Old page - do not use"`, `"This page is being updated"`, `"Contents moved to the team spreadsheet"`, `"See the newer page"`, `"Ask your team lead"`, `"TODO"`, `"See Halvard."`).
- **`no live owner`:** `owner` is blank or `"(deactivated user)"`, or `page_id` is missing from the index (e.g. `HOL-90000`–`HOL-90002`).
- **`another version exists`:** Normalised title/topic tokens match another page (duplicate titles, `v2`, `Copy of`, `(old)`, or shared aliases like `FORGE` + `reject`, `Rev D`, `soldering station`, `lathe guard`), listing competing `page_id`s. `last_edited` is context only.

### Roles and login model

No shared IT accounts (open to IT, the Works Council and Helga). Personal IT login maps to a **role** (`setup_technician`, `shift_lead`, `quality_classifier`, `hall_admin`); the app stores role only. IT logs stay separate and never join to app data or feed rostering, performance, contracts, or rehiring (the Works Council's five written safeguards; what IT logs by default is still unknown). Demo uses synthetic roles. Quality + technicians classify stations; technicians author, verify and mark "revision seen"; `hall_admin` keys in bench-session notes and session minutes. **Team proposal:** shift leads pull cards and run handover swaps; at safety stations only a technician puts a new revision up.

### Works Council suppression, security and privacy (G2)

- **Zero elf data:** Zero `elf` tables (`AF-E3`); role fields never appear in hall reports.
- **Council suppression:** Shown hall-only card counts (no names, roles, shifts, or durations), the Works Council's representative called them an equipment/hall record and *"wouldn't open with 'no'"*, pending Council review (her view, not approval). Weekly exports suppress `< 5` cells (proposed floor), complementary counts, and single-tech/shift units, export weekly snapshots only (`AF-R8`), and ban hall-vs-hall people verdicts or *"whose station?"* queries.
- **Data protection (Helga Vinter):** All NPE data stays in the data centre. Require **Helga's written approval** before any export and her **written view** on wiki text and roles before real data. Pip's later account, which ties the approval to family data, does not waive it for other text.
- **G2 gate:** Static checks are not run on this branch (`process/` is removed here; in Git at `09446be`); claim **G2 only after Wednesday's runtime isolation tests** (`127.0.0.1` bind, blocked egress, `AF-E4` on `app/` (source on `develop-vox`; not on this branch), `AF-R8` suppression) pass.

## 4. How We Use AI to Deliver (AI-First Execution)

We satisfy *AI-first execution* inside engineering delivery—requirements, design, build, test, and review—while keeping the hall tool zero-AI. Interventions live in `process/ai-usage-log.md` (in Git at `09446be`).

- **Requirements & discovery:** Under `process/interviewing.md` (in Git at `09446be`) and `process/posting-with-an-agent.md` (in Git at `09446be`), a supervised browser agent (`flash`) synced 7 unrecorded 12 Dec sessions (36 answers) before posting 4 targeted 13 Dec solo checks, preventing duplicates. Claude + `check.py` (in Git at `09446be`) reconciled 3 conflicting evidence bases against transcripts (41 fixed, 19 added, old IDs retired; **team-reviewed 11 Dec**). Every Gate 1 draft gets cross-vendor blind reviews (Claude, GPT-6.3 Astra, Gemini 4 Neon).
- **Design & critique:** Three GPT-6.3 Astra workers + Gemini 4 Neon devil's advocate scored and rejected six runtime-AI tasks on accountability, hosting, and charter grounds. An independent Gemini critic killed HR/survey analytics; GPT-6.3 Astra caught 4 overstatements and reproduced 2 live SQLite defects (`card_translation` digest, `HOOK`/`SPARE`). Blind grilling caught 33 claim slips (`AF-E6`) and cut ~35–40% prose; a 6-worker PR #11 audit caught confidentiality leaks across 11 ancillary files and safety-clause loss (`AF-E2`, `AF-R2`).
- **Build & test:** AI pair-programming builds `app/` (source on `develop-vox`; not on this branch), schema patches, and PDF prints under `AF-E3`/`AF-E4`. GPT-6.3 Astra authored `test_ai_failures.py` (in Git at `09446be`, under `tests/`) blind to `guard.py` (in Git at `09446be`), catching a Python 3.11 `ImportError` (`AbstractSet`) and `## P-nn` heading drift cold; `ci.py` (in Git at `09446be`; not run on this branch) runs all 44 tests including `AF-E5` mutation kills (7 guards + K4 trigger).
- **Human gates:** `check.py` (in Git at `09446be`; not run on this branch) blocks fabricated or absorbed IDs and broken links; humans verify transcript support, approve every chat post (`AGENTS.md`), review every PR, and sign off `ai-usage-log.md` (in Git at `09446be`) (row 1 reviewed; rows 2–8 pending; adoption needs a dated entry in `proposals/README.md`, in Git at `09446be`).

## 5. AI Failure Scenarios and Testing (G3 Gate)

**Zero product AI removes runtime AI failures by design:** no hallucinated instruction can reach a bench because no AI runs in floor or office tools, enforced in CI by `AF-E4` (CI is not run on this branch). Gate G3 tests **delivery-AI failures** plus deterministic app invariants; `AF-E5` fails CI if guards are disabled.

| Delivery-AI / safety failure | Guard | Test / control | Status (**CI** rows: not run on this branch; `process/` and `tests/` are in Git at `09446be`) |
| --- | --- | --- | --- |
| AI invents ID, fact, or link | ID/link checker + citation linter + human check | `check.py` (in Git at `09446be`), `AF-E1` | **CI**; human per PR |
| AI claims stakeholder approval | Claim linter + Rule 5 review grep | `AF-E6` | **CI** (point to `gate-1/*.md`, in Git at `09446be`) |
| AI adds AI SDK, egress, or table | AST/manifest/URL scan (`AF-E4`), allowlist (`AF-E3`), unused-prep firewall (`AF-E7`), egress test | `AF-E3`, `AF-E4`, `AF-E7`, isolation | `AF-E3`/`E7` **CI**; `AF-E4` fixture **CI** (`app/` (source on `develop-vox`; not on this branch) Tue); runtime Wed AM |
| Weak AI tests / disabled guards | Mutation harness disables 7 guards + drops K4 trigger | `AF-E5` | **CI** (44 passing) |
| AI leaks confidential remark | Zero-echo scanner (SHA-256 trigram digests + synthetic markers) | `AF-E2` | **CI** |
| Unapproved chat post / repeat | Human approval (`AGENTS.md`, `interviewing.md` (in Git at `09446be`)) + `docs/knowledge/sessions.csv` sync | Process | **Active** (7 sessions caught 13 Dec) |
| Works Council limit breach | Zero `elf` tables (`AF-E3`) + `< 5`, single-tech/shift, weekly differencing | `AF-E3`, `AF-R8` | `AF-E3` **CI**; `AF-R8` Tue PM |
| Dropped safety copy / bypassed check | Exact safety copy (`AF-R2`), `topic.mode` (`AF-R1`), restart (`AF-R3`), escaping (`AF-R4`), deterministic labels (`AF-R9`), `UNCLASSIFIED`/unqualified block (`AF-R6`), vacancy halt (`AF-R7`) | `AF-R2`; `AF-R1`, `AF-R3`–`AF-R7` | `AF-R2` **CI**; `AF-R1`, `AF-R3`–`AF-R7` Tue PM |

## 6. Tue–Wed Build Plan and Roles

- **Tue AM:** Schema delta patches + `ALLOWED_SCHEMA`; read-only Hollow CSV import + deterministic source labels; 8–10 synthetic Electronics stations (invented safety class).
- **Tue PM:** Loopback `app/` (source on `develop-vox`; not on this branch) (author/verify, PDF prints for Card/Stop/Walk/Change strip, the lead's walk copy with the welcome prompt, revision seen → superseded → handover list, withdrawal + unrecovered spares, October Stop Card hold, card-session minutes, suppressed weekly report); `AF-R1`, `AF-R3`–`AF-R8`; tests that a superseded edition is never issuable and that `card_session` has no station, role or person column.
- **Wed AM:** Wire `AF-E4` to `app/` (source on `develop-vox`; not on this branch); **runtime isolation tests (G2)**; second-hall separate DB fixture; retire/remove unused `tools/offline_prep/` (in Git at `09446be`) if agreed.
- **Wed PM:** Curveball buffer; rehearse all 6 demo steps + 45 s AI-delivery proof (`check.py`, in Git at `09446be` / `AF-E5`).

**Roles (3–4):** (1) *Hall-Office App & PDF Prints*; (2) *SQLite Schema, Guardrails & Isolation*; (3) *Hollow Rules, QA & Demo*; (4) *Governance & Product* (shared if 3).

## 7. Open Risks and Questions

- **October verifier hours:** Bram wants to know whose hours it is before saying yes and has no procedure to set October time aside. Unclassified stations stay blocked; non-safety October handling stays open.
- **Spares and handover:** Hook/spare separation and handover checks reduce, not remove, floor risk; night handover is unverified.
- **Revision route and card ownership:** Nobody knows who announces board revisions, so "revision seen" depends on the technician noticing at the bench. A change nobody notices at the bench stays up. Nobody has named a card owner. The pilot's station records are the hall-level evidence Mrs. Claus said she would want after the Night. They do not settle ownership.
- **Card sessions and the welcome:** Session hours need cover agreed with Bram. Halvard would rather teach in October. Eira doubted that a welcome asked by the lead is truly voluntary in practice. The returner options for Year 2 (summer message, placement, classroom track) are not in this build.
- **Governance gates:** Council review, IT log specifics, and Helga's written view on wiki text and roles precede real data.
- **Funding, ownership, and unmeasured claims:** Tally is unclassified. Under-€50k payer, Year-2 owner (Mrs. Claus, Bram and Pip were named as people to ask, not as owners), and multi-hall proof stay open. Time to work alone is unmeasured.

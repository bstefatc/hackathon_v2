> **Status.** Proposed by Oleg Kuts on 14 December 2026; v3.2 drafted by AI agent (Gemini Neon) from the author's decisions in a structured Q&A session. Not reviewed by the team. Not a team decision.

# Bench Guide v3.2 · Business statement

**The solution contains no AI. AI is how the team builds it.**

Bench Guide v3.2 serves one **Electronics** hall. On Tue–Wed we build a synthetic-data proof slice (`brief §6`): a zero-AI hall-office app for verified cards, Stop Cards, withdrawals, and handover strips. For February 2027 (`brief §2`), we propose a small internal trial on existing print stock (`BRA-35`).

## Who needs help

Each October ~4,000 first-timers and ~5,500 returners arrive; leads take over after three classroom days (`brief §1`, `§3`, `§5`). Our pilot serves one Electronics intake: **first-timers, moved returners, late starters, setup technicians, and hall leads**. Sample figures are synthetic (`brief §6`; [Appendix A](#appendix-a-where-each-figure-comes-from), [numbers.md](../../knowledge/numbers.md)).

| Group | Scale | Gap |
| --- | --- | --- |
| First-timers | ~40% of ~9,500 (`brief §5`); ~5,900 in halls (`brief §3`); sample 41.2% (`DAT-01`) | Classroom names no hall (`DAT-14`), then floor (`P-02`, `P-04`). |
| Moved returners | ~60% return (`brief §5`); ~45% same hall, unknown denominator (`SAG-02`, `SAG-55`); ~half elsewhere (`BRA-29`); `DAT-04` | Start over in a new hall (`P-03`). |
| Late starters | ~900 last season (`SAG-15`, `SAG-47`, repeated) | One-day course (`P-01`). |
| Techs & leads | 14 Electronics setup techs (`HAL-13`) | Unplanned teaching; unowned cards (`P-05`–`P-07`). |

About 30% prefer a language outside EN/DE (`SAG-07`, `SAG-36`; sample 31.8%, `DAT-02`), relying on peer translation (`P-08`). Pilot is English-only; translation waits for a station-fluent reader (`SAG-36`, `HAL-58`, `HAL-59`, `OQ-33`). The ~3,600 non-hall elves (`brief §3`) sit outside scope (group rounds only, `P-13`).

## The problem: four problems and honest promises

1. **(b) Wrong or stale bench cards (`P-06`) — SOLVE (core).** Nobody named a card owner (`BRA-20`, `HAL-34`, `TOV-02` group). Cards are hall-written and pen-fixed, never copied from the wiki (`HAL-63`, alone). Pen fixes hold *"no mark or date I'd trust"*, and the next shift hears only aloud (`HAL-67`, alone; `HAL-33`, nights unverified `HAL-21`, `BRA-40`). Halvard caught one stale-card setup before harm, unlogged (`HAL-11`, once, alone). The Hollow lacks a station field (`PIP-07`, `DAT-16`), anyone can edit (`PIP-27`), and 165/203 sample texts are placeholders with three conflicting FORGE versions (`DAT-18`; age ≠ accuracy `DAT-17`). Saga put ~58% of ~190 incidents (`brief §5`) in the first three hall weeks (`SAG-08`, once, alone; no cause `DAT-12`).
2. **(a) Repeat interruptions (`P-05`, `P-07`) — REDUCE AND MEASURE ONLY.** One tech recalled ~1,100 questions, ~70% across ~25 items (`HAL-03`, `HAL-19`, repeated; mostly days, unseen tally, no minutes, mixes routine/supervised `HAL-04`, `HAL-05`, `OQ-37`). Teaching is unplanned (`HAL-48`, `BRA-32`); Bram's ~30% October drop is a guess (`BRA-24`) with no Finance link to overtime (`BRA-27`, `EDW-02` group). Before rollout, classify Halvard's tally (`HAL-26` group, `OQ-15`, `OQ-37`); drop claim (a) if routine demand is negligible.
3. **(c) Moved returners starting over (`P-03`, `P-04`) — REDUCE.** ElfHR treats returners as new hires (`SAG-01`, `MIR-01`). Mira—the only seasonal elf interviewed—needed help anew (`MIR-09`, `MIR-17`, alone). Only 38% of exit respondents felt prepared, finishers only (`brief §5`, `SAG-04`).
4. **(d) Retiring know-how (`P-12`) — PRESERVE.** Nine of 14 Electronics setup techs are retirement-eligible over three seasons, dates unknown, no named successors (`HAL-13`, `SAG-10`). Know-how sits in heads and pen-fixed cards (`HAL-63`).

## Hypothesis: one solution

One zero-AI app runs on **one hall-office PC** with existing printer and stock (`BRA-35`), touching no core systems (`company §6`, `PIP-18`). Floor benches have no screens; phones stay in lockers (`HAL-10`); technicians and leads use the app, newcomers get paper only.

- **Technician-written cards.** Techs write station steps (`HAL-64`, alone: board revision, spare trays, pre-switch-on checks; factory basics stay in classroom/office). **Current** = latest verified revision after a tech runs the station (`HAL-61`, `HAL-62`, alone—his practice; protocol agreed with techs/Quality), never wiki edit date (`DAT-17`, `PIP-27`).
- **Read-only Hollow source.** Never writes to The Hollow in-season (`PIP-24`). Techs may link a page by hand (`PIP-07`, `DAT-16`). Deterministic rules (no AI) flag **placeholder**, **no live owner**, or **another version exists** (`DAT-16`, `DAT-18`). Post-season (out of pilot), with Pip, verified revisions publish back with owner and last-verified date (`PIP-05`), making the wiki a store of technician experience.
- **Revision code on card.** Cards print a large code (`ST-07 · Rev C`), last-verified date, verifier **role** (never a name in reports, `HAL-55`, `EIR-31`), steps, pre-switch-on checks (`HAL-23` group), exact safety copy, call role, and blame-free *"if it looks wrong, stop and call"* wording (`HAL-60`), closing untrusted pen fixes (`HAL-67`).
- **Stop Card.** Unclassified stations stay blocked until techs and Quality classify them (`BRA-44`, `BRA-45`, `SAN-17`). Newcomers stop and call (*"They'll think they are the mistake"*, `HAL-60`, alone). Pulling exposes a Stop Card: *"This station is not checked right now. Do not start it. Call the shift lead."* (`HAL-60`).
- **Withdrawal and handover.** Pulling is *"the lead's call"*, unwritten; Bram expects tech input at safety stations (`BRA-48`, alone); Halvard says whoever sees a fault fetches him and station experts decide what goes back up (`HAL-65`, alone). **Team proposal:** shift lead pulls; at safety stations only a tech puts a new revision up. Hook free → hang new revision at once; missing spares count as *unrecovered* (`HAL-57`, alone). **Team proposal:** at handover the lead compares cards against the Change strip and swaps stale ones. A stale card at handover does not stop the pilot (*"You don't stop the whole floor for one, but you don't leave it hanging either"*, `HAL-66`, alone; *"a floor problem, not a paperwork problem"*, `BRA-49`, alone); safety and plain stations differ. A wrong card at a **safety** station stops the pilot (`BRA-22`). In October, an unverified safety station stays stopped (`SAN-17`, `BRA-46`); non-safety stays open (`BRA-46`, `BRA-22`).
- **First-Hour Walk & Change strip (c).** Built from verified revisions. Change strip lists changes **in this hall** since last season plus current revisions—never a personal diff. Paper for **every** arrival (~900 late starters, `SAG-35`), optional, zero logging (`EIR-40`, alone; `MIR-32`).
- **Revision history (d).** Full verified history stays in the app (role-only in reports), preserving know-how (`HAL-63`, `P-12`).

## How we measure success

Reports stay **hall-level only**. Shown hall-only card counts (no names, roles, shifts, durations), Eira alone called them an equipment/hall record and *"wouldn't open with 'no'"*, pending Council review (`EIR-49`, `EIR-14`, `EIR-34` — her view, **not** approval). We suppress `< 5` cells (proposed floor `EIR-05`) and single-tech/shift units (`EIR-50`, alone), publish weekly snapshots, and ban hall-vs-hall people verdicts or *"whose station?"* queries (`EIR-51`, alone).

| Problem | Metric | Method and limit |
| --- | --- | --- |
| (b) Wrong cards | **S2 · Verified-edition coverage (primary)** | Baseline + weeks 1–4 over all spots (`HAL-44`, `HAL-56`); **verified current**, **Stop Card**, **unchecked** separate. |
| (a) Questions | **S1 · Questions / newcomer** | Neutral-observer hall tally after Council review; silence ≠ readiness (`HAL-12`, `EIR-08`, `EIR-21`, `EIR-22`). |
| (c) Returners | **S3 · First weeks felt better** | Anonymous tea-break slips after Council review (`EIR-35`, `EIR-42`–`EIR-48`; collector open `BRA-37`, `SAG-52`). |
| (d) Know-how | **Verified history share** | Share of stations with verified revision history (role-only in reports). |

**Outside the pilot (S4–S7).** S4 (grouped incidents after Council review `EIR-12` group; cause open `P-10`, `OQ-56`), S5 (output/overtime no worse; splits unseen `BRA-34`, `SAG-45`), S6 (leaving ≤ 3 weeks), and S7 (exit survey; callbacks/finishers only, no hall in sample `SAG-04`, `SAG-05`, `DAT-07`, `DAT-10`) sit outside. Time to work alone is unmeasured (`brief §9`, `P-11`, `EIR-19`, `EIR-20`); coverage cannot show saved minutes or skill transfer (`SAN-03`, `SAN-10`).

## Conditions for starting, stopping, and expanding

- **Before real elves.** Council reviews written design (`EIR-04`, `EIR-34`, `EIR-49`; no approval yet). Personal IT logins (no shared accounts, `PIP-33`, open to IT/Council/Helga); app stores **role only**, IT logs stay separate and unjoined (`EIR-39`, five safeguards; specifics unknown `PIP-28`, `OQ-53`). Seek **Helga Vinter's written view** on wiki text and roles before real data (`PIP-32`, `PIP-24`, `OQ-35`); without it, synthetic only. Any export needs her written approval (`company §6`, `PIP-31`, `PIP-35`, `HEL-02`, `HST-04` — `PIP-35` does not waive non-family text). No core changes (`company §6`, `PIP-18`).
- **Launch.** Safety-station list (`SAN-17`, `BRA-44`); station-run check (`HAL-62`); tally classified (`HAL-26` group, `OQ-15`, `OQ-37`); Bram must know *"whose hours it is before I say yes"* and has no procedure to set October time aside (`BRA-47`, alone); no extra Oct–Dec veteran work (`BRA-24`, `BRA-46`); written IT/hall split (`PIP-29`). Pull/put-back and handover rules are **team proposals**.
- **Stop.** Wrong/stale card at a **safety** station (`BRA-22`); veterans pulled when Bram cannot spare them (`BRA-22`); an elf hurt, or a veteran *"treated as a source to be mined instead of asked"* (`SAN-09`).
- **Expand.** Fewer October interruptions and lower shadowing hours, safety/output/overtime no worse (`BRA-22`), plus multi-hall proof (`SAN-16`, alone).

## Money and Year 2

Budget is decided in February (`brief §2`). Our ask is a few Jan–Feb person-days—technicians have slack, though *"hours exist, but they aren't free"* (`BRA-35`)—on existing stock, with a predeclared go/no-go rule (walk + card vs. spoken orientation; app vs. binder). **"6 person-days"** is the team's draft assumption, unbudgeted (`SAN-12`, `SAN-18`).

Under-€50k payer (`OQ-11`, `BRA-31`, `SAN-12`, `EDW-01` group) and Year-2 owner (`OQ-54`) are **unknown**. People to ask: Mrs. Claus, Bram, Pip, Edwin (`SAN-18`, `SAN-19`, `PIP-26` — Santa named Mrs. Claus, Bram, and Pip to ask, not as owners or deciders). **Team assumption:** IT hosts; a hall role holds floor accuracy (`PIP-29`). Santa wants whole-year cost, whose time, a named carer, and cover if they leave (`SAN-18`).

## Appendix A: Where each figure comes from

**Document** = organisers' text. **Measured** = synthetic `sample_data/` count (`brief §6`, not NPE records). **Heard** = interview figure (grades in [problems.md](../../knowledge/problems.md)). **Draft assumption** = team working value. Full ledger: [numbers.md](../../knowledge/numbers.md).

| Figure | Kind | Source | Key limit |
| --- | --- | --- | --- |
| ~9,500 seasonals (~4,000 new, ~5,500 returning); ~5,900 in 6 halls | Document | `brief §1`, `§3`, `§5` | ~3,600 non-hall elves out of scope (`P-13`) |
| 41.2% first-season (1,237 of 3,000) | Measured | `DAT-01` | Synthetic sample |
| ~45% returners same hall/team; sample 45.0% | Heard / Measured | `SAG-02`, `SAG-55`, `BRA-29`, `DAT-04` | Denominator unknown; sample 31.7% on raw names |
| ~900 late starters (1-day course) | Heard | `SAG-15`, `SAG-47` | Repeated; last season; no hall split |
| ~30% non-EN/DE first language; sample 31.8% | Heard / Measured | `SAG-07`, `SAG-36`, `DAT-02` | Preferred-language proxy; comprehension unmeasured |
| 9 of 14 Electronics setup techs retirement-eligible | Heard | `HAL-13`, `SAG-10` | Hall-level 3-season window; departure dates unknown |
| ~1,100 questions; ~70% across ~25 items | Heard | `HAL-03`, `HAL-19` | One tech, mostly days; unseen; mixes routine/supervised (`HAL-05`) |
| 1 stale-card wrong setup caught before harm | Heard | `HAL-11` | Once, alone; unlogged |
| ~30% October output loss while teaching | Heard | `BRA-24` | Bram's guess; no overtime link (`BRA-27`, `EDW-02`) |
| ~190 incidents; ~58% in first 3 weeks in hall | Document / Heard | `brief §5`, `SAG-08`, `DAT-12` | Share only, once; sample lacks cause field |
| 38% exit respondents felt well prepared | Document | `brief §5`, `SAG-04`, `DAT-10` | Finishers only; sample lacks hall field |
| 1,421/9,000 wiki pages without live owner; 165/203 texts placeholders | Measured | `DAT-16`, `DAT-17`, `DAT-18` | Synthetic sample; age ≠ accuracy; unknown selection (`PIP-03`) |
| €50,000 / €500,000 spending thresholds | Document | `company §6` | Under-€50k payer and Year-2 owner undecided (`SAN-12`, `SAN-19`) |
| 6 person-days (Feb cap); weeks 1–4; `< 5` floor | Draft assumption | This draft | Unbudgeted; pending team and Council review (`EIR-05`) |

## Appendix B: Blocking open questions

Full list in [open-questions.md](../../knowledge/open-questions.md); stated conditions in [constraints.md](../../knowledge/constraints.md).

- `OQ-15` / `OQ-37` (Organisers & Halvard): tally transcription and sorting routine vs. supervised questions.
- `OQ-35` (Helga / Pip): written view on wiki text and role names before real data (`PIP-32`, `PIP-24`), and written approval before any export (`company §6`, `PIP-31`).
- `OQ-53` (IT / Council): default IT security log fields, readers, and retention (`PIP-28`, `EIR-39`).
- `OQ-56` (Quality / Elf People): how Quality hears when a wrong instruction harms an elf.
- `OQ-11` / `OQ-54` / `OQ-58`: under-€50k payer, Year-2 owner (`SAN-19`), and cross-hall visibility (`EIR-30`).

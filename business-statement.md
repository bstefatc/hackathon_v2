> **Status.** Proposed by Oleg Kuts on 14 December 2026; v3.2 drafted by AI agent (Gemini Neon) from the author's decisions in a structured Q&A session. Not reviewed by the team. Not a team decision.

# Bench Guide v3.2 · Business statement

**The solution contains no AI. AI is how the team builds it.**

Bench Guide v3.2 serves one **Electronics** hall. On Tue–Wed we build a synthetic-data proof slice : a zero-AI hall-office app for verified cards, Stop Cards, withdrawals, and handover strips. For February 2027, we propose a small internal trial on existing print stock.

## Who needs help

Each October ~4,000 first-timers and ~5,500 returners arrive; leads take over after three classroom days. Our pilot serves one Electronics intake: **first-timers, moved returners, late starters, setup technicians, and hall leads**. Sample figures are synthetic (see Appendix A).

| Group | Scale | Gap |
| --- | --- | --- |
| First-timers | ~40% of ~9,500; ~5,900 in halls; sample 41.2% | Classroom names no hall, then floor. |
| Moved returners | ~60% return; ~45% same hall, unknown denominator; ~half elsewhere | Start over in a new hall. |
| Late starters | ~900 last season (repeated) | One-day course. |
| Techs & leads | 14 Electronics setup techs | Unplanned teaching; unowned cards. |

About 30% prefer a language outside EN/DE (sample 31.8%), relying on peer translation. Pilot is English-only; translation waits for a station-fluent reader. The ~3,600 non-hall elves sit outside scope (group rounds only).

## The problem: four problems and honest promises

1. **(b) Wrong or stale bench cards — SOLVE (core).** Nobody named a card owner (group round). Cards are hall-written and pen-fixed, never copied from the wiki (alone). Pen fixes hold *"no mark or date I'd trust"*, and the next shift hears only aloud (alone; nights unverified). Halvard caught one stale-card setup before harm, unlogged (once, alone). The Hollow lacks a station field, anyone can edit, and 165/203 sample texts are placeholders with three conflicting FORGE versions (age ≠ accuracy). Saga put ~58% of ~190 incidents in the first three hall weeks (once, alone; no cause).
2. **(a) Repeat interruptions — REDUCE AND MEASURE ONLY.** One tech recalled ~1,100 questions, ~70% across ~25 items (repeated; mostly days, unseen tally, no minutes, mixes routine/supervised). Teaching is unplanned; Bram's ~30% October drop is a guess with no Finance link to overtime (group round). Before rollout, classify Halvard's tally (group round); drop claim (a) if routine demand is negligible.
3. **(c) Moved returners starting over — REDUCE.** ElfHR treats returners as new hires. Mira—the only seasonal elf interviewed—needed help anew (alone). Only 38% of exit respondents felt prepared, finishers only.
4. **(d) Retiring know-how — PRESERVE.** Nine of 14 Electronics setup techs are retirement-eligible over three seasons, dates unknown, no named successors. Know-how sits in heads and pen-fixed cards.

## Hypothesis: one solution

One zero-AI app runs on **one hall-office PC** with existing printer and stock, touching no core systems. Floor benches have no screens; phones stay in lockers; technicians and leads use the app, newcomers get paper only.

- **Technician-written cards.** Techs write station steps (alone: board revision, spare trays, pre-switch-on checks; factory basics stay in classroom/office). **Current** = latest verified revision after a tech runs the station (alone—his practice; protocol agreed with techs/Quality), never wiki edit date.
- **Read-only Hollow source.** Never writes to The Hollow in-season. Techs may link a page by hand. Deterministic rules (no AI) flag **placeholder**, **no live owner**, or **another version exists**. Post-season (out of pilot), with Pip, verified revisions publish back with owner and last-verified date, making the wiki a store of technician experience.
- **Revision code on card.** Cards print a large code (`ST-07 · Rev C`), last-verified date, verifier **role** (never a name in reports), steps, pre-switch-on checks (group round), exact safety copy, call role, and blame-free *"if it looks wrong, stop and call"* wording, closing untrusted pen fixes.
- **Stop Card.** Unclassified stations stay blocked until techs and Quality classify them. Newcomers stop and call (*"They'll think they are the mistake"*, alone). Pulling exposes a Stop Card: *"This station is not checked right now. Do not start it. Call the shift lead."*
- **Withdrawal and handover.** Pulling is *"the lead's call"*, unwritten; Bram expects tech input at safety stations (alone); Halvard says whoever sees a fault fetches him and station experts decide what goes back up (alone). **Team proposal:** shift lead pulls; at safety stations only a tech puts a new revision up. Hook free → hang new revision at once; missing spares count as *unrecovered* (alone). **Team proposal:** at handover the lead compares cards against the Change strip and swaps stale ones. A stale card at handover does not stop the pilot (*"You don't stop the whole floor for one, but you don't leave it hanging either"*, alone; *"a floor problem, not a paperwork problem"*, alone); safety and plain stations differ. A wrong card at a **safety** station stops the pilot. In October, an unverified safety station stays stopped; non-safety stays open.
- **First-Hour Walk & Change strip (c).** Built from verified revisions. Change strip lists changes **in this hall** since last season plus current revisions—never a personal diff. Paper for **every** arrival (~900 late starters), optional, zero logging (alone).
- **Revision history (d).** Full verified history stays in the app (role-only in reports), preserving know-how.

## How we measure success

Reports stay **hall-level only**. Shown hall-only card counts (no names, roles, shifts, durations), Eira alone called them an equipment/hall record and *"wouldn't open with 'no'"*, pending Council review (her view, **not** approval). We suppress `< 5` cells (proposed floor) and single-tech/shift units (alone), publish weekly snapshots, and ban hall-vs-hall people verdicts or *"whose station?"* queries (alone).

| Problem | Metric | Method and limit |
| --- | --- | --- |
| (b) Wrong cards | **S2 · Verified-edition coverage (primary)** | Baseline + weeks 1–4 over all spots; **verified current**, **Stop Card**, **unchecked** separate. |
| (a) Questions | **S1 · Questions / newcomer** | Neutral-observer hall tally after Council review; silence ≠ readiness. |
| (c) Returners | **S3 · First weeks felt better** | Anonymous tea-break slips after Council review (collector open). |
| (d) Know-how | **Verified history share** | Share of stations with verified revision history (role-only in reports). |

**Outside the pilot (S4–S7).** S4 (grouped incidents after Council review, group round; cause open), S5 (output/overtime no worse; splits unseen), S6 (leaving ≤ 3 weeks), and S7 (exit survey; callbacks/finishers only, no hall in sample) sit outside. Time to work alone is unmeasured; coverage cannot show saved minutes or skill transfer.

## Conditions for starting, stopping, and expanding

- **Before real elves.** Council reviews written design (no approval yet). Personal IT logins (no shared accounts, open to IT/Council/Helga); app stores **role only**, IT logs stay separate and unjoined (five safeguards; specifics unknown). Seek **Helga Vinter's written view** on wiki text and roles before real data; without it, synthetic only. Any export needs her written approval (does not waive non-family text). No core changes.
- **Launch.** Safety-station list; station-run check; tally classified (group round); Bram must know *"whose hours it is before I say yes"* and has no procedure to set October time aside (alone); no extra Oct–Dec veteran work; written IT/hall split. Pull/put-back and handover rules are **team proposals**.
- **Stop.** Wrong/stale card at a **safety** station; veterans pulled when Bram cannot spare them; an elf hurt, or a veteran *"treated as a source to be mined instead of asked"*.
- **Expand.** Fewer October interruptions and lower shadowing hours, safety/output/overtime no worse, plus multi-hall proof (alone).

## Money and Year 2

Budget is decided in February. Our ask is a few Jan–Feb person-days—technicians have slack, though *"hours exist, but they aren't free"*—on existing stock, with a predeclared go/no-go rule (walk + card vs. spoken orientation; app vs. binder). **"6 person-days"** is the team's draft assumption, unbudgeted.

Under-€50k payer (group round) and Year-2 owner are **unknown**. People to ask: Mrs. Claus, Bram, Pip, Edwin (Santa named Mrs. Claus, Bram, and Pip to ask, not as owners or deciders). **Team assumption:** IT hosts; a hall role holds floor accuracy. Santa wants whole-year cost, whose time, a named carer, and cover if they leave.

## Appendix A: Where each figure comes from

**Document** = organisers' text. **Measured** = synthetic `sample_data/` count (not NPE records). **Heard** = interview figure. **Draft assumption** = team working value.

| Figure | Kind | Key limit |
| --- | --- | --- |
| ~9,500 seasonals (~4,000 new, ~5,500 returning); ~5,900 in 6 halls | Document | ~3,600 non-hall elves out of scope |
| 41.2% first-season (1,237 of 3,000) | Measured | Synthetic sample |
| ~45% returners same hall/team; sample 45.0% | Heard / Measured | Denominator unknown; sample 31.7% on raw names |
| ~900 late starters (1-day course) | Heard | Repeated; last season; no hall split |
| ~30% non-EN/DE first language; sample 31.8% | Heard / Measured | Preferred-language proxy; comprehension unmeasured |
| 9 of 14 Electronics setup techs retirement-eligible | Heard | Hall-level 3-season window; departure dates unknown |
| ~1,100 questions; ~70% across ~25 items | Heard | One tech, mostly days; unseen; mixes routine/supervised |
| 1 stale-card wrong setup caught before harm | Heard | Once, alone; unlogged |
| ~30% October output loss while teaching | Heard | Bram's guess; no overtime link |
| ~190 incidents; ~58% in first 3 weeks in hall | Document / Heard | Share only, once; sample lacks cause field |
| 38% exit respondents felt well prepared | Document | Finishers only; sample lacks hall field |
| 1,421/9,000 wiki pages without live owner; 165/203 texts placeholders | Measured | Synthetic sample; age ≠ accuracy; unknown selection |
| €50,000 / €500,000 spending thresholds | Document | Under-€50k payer and Year-2 owner undecided |
| 6 person-days (Feb cap); weeks 1–4; `< 5` floor | Draft assumption | Unbudgeted; pending team and Council review |

## Appendix B: Blocking open questions

- **Organisers & Halvard:** tally transcription and sorting routine vs. supervised questions.
- **Helga / Pip:** written view on wiki text and role names before real data, and written approval before any export.
- **IT / Council:** default IT security log fields, readers, and retention.
- **Quality / Elf People:** how Quality hears when a wrong instruction harms an elf.
- Under-€50k payer, Year-2 owner, and cross-hall visibility.

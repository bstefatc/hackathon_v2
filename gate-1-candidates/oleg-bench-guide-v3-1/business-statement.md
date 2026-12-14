> **Status.** Proposed by Oleg Kuts on 14 December 2026, drafted by AI agent (GPT-6.3 Astra) from the team's [solution-neutral draft](../../monday-14-docs/deliverables/01-business-statement.md), revised 14 Dec 2026 by AI agent (Gemini Neon) after blind reviews by GPT-6.3 Astra and Gemini Neon. Not reviewed by the team. Not a team decision.

# Bench Guide v3.1 · Business statement

**Two-stage scope.** On Tue–Wed we build an Electronics synthetic-data proof slice: a zero-runtime-AI local hall-office app for verified bench cards and an offline contradiction/stale-source CLI (brief §6, §7). For February 2027 (brief §2), our **proposed feasibility ask** (draft assumption, unbudgeted) is up to **six internal person-days** on existing print stock (`BRA-35`, `SAN-18`, `SAN-19`). **Decision rule:** predeclare trials and minimum gain; compare spoken orientation vs. walk plus card on mock tasks and the app vs. a locked master/numbered binder; advance to a full-year pilot estimate (screening, hosting, displaced maintenance, relief, printing, support, Year-2 payer) only with higher unaided tray-finding accuracy, zero missed safety escalations and the app beating the binder on safety or effort.

## Who needs help

Each October ~4,000 first-timers and ~5,500 returners arrive; after three classroom days, hall leads take over (brief §1, §3). Our pilot serves one **Electronics** intake (**first-timers, moved returners, late starters, setup technicians and hall leads**). Sample counts are synthetic (brief §6); see [Appendix A](#appendix-a-where-each-figure-comes-from) and [numbers.md](../../knowledge/numbers.md).

| Group | Wider scale | Challenge |
| --- | --- | --- |
| First-timers | ~40% of ~9,500 (brief §5); ~5,900 in halls (brief §3); sample 41.2% (`DAT-01`) | 3 classroom days (sample names no hall, `DAT-14`), then floor (`P-02`, `P-04`) |
| Moved returners | ~60% return (brief §5); ~45% same hall, unknown denominator (`SAG-02`); ~half elsewhere (`BRA-29`); `DAT-04` | Starting over in a new hall (`P-03`) |
| Late starters | ~900 last season (`SAG-15`, `SAG-47`, repeated) | One-day course (`P-01`) |
| Technicians & leads | 14 Electronics setup technicians (`HAL-13`) | Unplanned teaching (`P-05`, `P-07`) |

~30% of newcomers have a non-English/German preferred-language proxy (`SAG-07`, `SAG-36`; `DAT-02`), relying on ad hoc peer translation (`P-08`). The ~3,600 non-hall elves (brief §3) are out of scope (group rounds only, `P-13`).

## Why the bench matters

**Repeated interruptions.** One Electronics technician recalled ~1,100 questions last season, ~70% across ~25 items (`P-05`, `HAL-03`, `HAL-19`, repeated; mostly daytime, mixes routine queries and supervised tasks, transcription/minutes unseen `HAL-04`, `HAL-05`, `OQ-37`). Teaching is unplanned (`P-07`); Bram's 30% October output loss is a guess (`BRA-24`) with no link to December overtime (`BRA-27`, `EDW-02`, group).

**Wrong guidance and handover.** Nobody named a card owner (`P-06`), and Bram could not verify changes reach incoming shifts (`BRA-40`). Halvard caught one stale-card setup before harm, unlogged (`HAL-11`, once). Saga placed ~58% of ~190 reported incidents (brief §5) in the first three weeks in that hall (`SAG-08`, once, share only); the sample lacks a cause field (`DAT-12`).

**Starting over and retirements.** Mira, the only seasonal elf interviewed, needed help anew with locations and contacts in a new hall (`MIR-09`, `P-03`). Only 38% of exit respondents felt well prepared, finishers only (brief §5, `SAG-04`). Meanwhile 9 of 14 Electronics setup technicians are retirement-eligible over three seasons, departure dates unknown and no named successors reported by Halvard (`HAL-13`, `SAG-10`, `P-12`).

## Hypothesis

Three controls should cut wrong bench guidance and routine location queries without tracking individuals:

1. **Verified paper plus universal walk and strip.** Offer a static First-Hour Walk and Orientation/Change strip to **every** arrival (including late starters, `SAG-35`) with written optionality, zero logging (`EIR-40`, Eira alone; `MIR-32`, one returner) and blame-free **"if it looks wrong, stop and call"** permission (`HAL-60`). Keep pre-switch-on checks on paper (`HAL-23`, group); leave revision meaning, safety judgement and teaching to people (`HAL-37`, `MIR-20`; no floor screens, phones in lockers `HAL-10`). Replacements count as verified only after a qualified person runs the station with them (`HAL-61`, `HAL-62`, Halvard alone—his practice; check protocol to be agreed with technicians and Quality), storing verifier role on the card, never a person in reports.
2. **Fail-closed withdrawal and qualified recovery.** Do not rely on newcomers to pull cards: Halvard alone warned October leads are overloaded and newcomers will not pull a card told to be right ("They'll think they are the mistake", `HAL-60`). Newcomers stop and call; duty cover pulls the card immediately, exposing a permanent **Stop Card**, and alerts the shift verbally. Clear active hooks before mounting a verified replacement; track missing spares separately and check hooks at handover (`BRA-40`, `HAL-51`, `HAL-57`).
3. **One offline pre-season AI task.** Before printing, a local model flags contradictory or possibly stale screened sources with exact quotes for human review (never publishes or runs on the floor; synthetic FORGE/Rev D cases, `DAT-18`, `P-14`).

**October trade-off and deferrals.** Setup technicians and Quality—not Bram—must set which stations require Stop Card holds; Bram could list neither safety-relevant nor no-card stations (`BRA-44`, `BRA-45`, Bram alone; `SAN-17`). In October, card checks are unassigned, technicians are stretched teaching and leads work off the bench (`BRA-41`–`BRA-43`). Bram alone warned that when no technician is free to check a card, nobody is free to be the "send them to a person" fallback either—idling the station and costing October output, amount unknown (`BRA-46`). **Design response:** block unclassified stations; hold safety-relevant stations (`SAN-17`) with funded qualified cover as a launch gate; leave non-safety handling (run without a card vs. flagged "under review" card) as an open decision with Bram, Quality and technicians consistent with `BRA-22`. Defer bilingual drafting (no station-fluent reader identified, `SAG-36`, `HAL-58`, `HAL-59`, `OQ-33`) and multi-hall rollout (post-pilot bar `SAN-16`, Santa alone).

## How we would judge success

**S2 · Primary pilot measure — hall-level verified-edition coverage.** Proposed pre-rollout baseline, then weeks 1–4 checks on one fixed inventory of **all in-scope spots** (no comparison made, `HAL-44`, `HAL-56`). Report **verified current**, **active Stop Card** and **unchecked** separately; unresolved spares count as unchecked; a stopped hall scores zero. Log wrong cards before withdrawal.

**Council guards on S2.** Shown these hall-only counts (no names, roles, shifts or durations), Eira alone called them an equipment/hall record and would not open with "no", pending Council review (`EIR-49`, `EIR-14`, `EIR-34`; her position, not approval). Because small units or frequent updates can still identify someone (`EIR-50`, Eira alone; no threshold/interval given, `EIR-05`), suppress `< 5` cells (proposed floor), complementary counts and single-technician/single-shift units, cap refresh frequency (weekly snapshots tested against differencing) and ban hall-vs-hall verdicts on people or "whose station?" queries (`EIR-51`, Eira alone).

| Secondary measure (outside app) | Scope | Limit |
| --- | --- | --- |
| S1 · Questions / newcomer | Informs | Council review first; neutral observer; silence ≠ readiness (`HAL-12`, `EIR-08`, `EIR-21`, `EIR-22`). |
| S3 · First weeks felt better | Informs | Optional off-app tea-break slips after Council review (`EIR-35`, `EIR-42`–`EIR-48`; collector open `BRA-37`, `SAG-52`). |
| S4 · Incidents by start week | Informs | Grouped reports after Council review (`EIR-12`, group); cause review open (`P-10`, `OQ-56`). |
| S5 · Output & overtime | Informs | Neither worsens; weekly/hall figures unseen (`BRA-34`, `SAG-45`). |
| S6 · Leaving ≤ 3 wk / S7 · Prepared | Outside | Selective callbacks / finishers only; sample lacks hall (`SAG-04`, `SAG-05`, `DAT-07`, `DAT-10`). |

**Time to work alone stays unmeasured** (brief §9, `P-11`, `EIR-19`, `EIR-20`); coverage cannot prove saved minutes or knowledge transfer (`SAN-03`, `SAN-10`).

**AI quality.** Freeze a blinded human-labelled truth key over screened synthetic texts and paraphrases (including wrong-station quote mismatches). Compare local AI vs. keyword/alias search across **precision, recall, unsupported claims and reviewer minutes** (age ≠ accuracy, `DAT-17`). Drop AI unless it improves ≥1 measure without worsening another, with zero safety escapes or accepted fabrications.

## Conditions for starting, stopping and expanding

- **Privacy, IT logins and data (before involving elves).** No individual tracking/ranking (company §6, brief §7, §8); Council reviews written design first (`EIR-04`, `EIR-34`, `EIR-49`, [constraints.md](../../knowledge/constraints.md)). No shared IT accounts (`PIP-33`, open to IT/Council/Helga): individual logins stay in separate IT logs while the app sees role only, under Eira's five safeguards (readers/purpose/retention unknown `PIP-28`, `OQ-53`; never joined to app data or used for rostering/performance/contracts/rehiring; secondary uses to Council first; Council minimum size `EIR-33`; pre-launch review, `EIR-39`, Eira alone). Keep all NPE data inside the data centre: require **Helga Vinter's written approval** before any export (`company §6`, `PIP-31`, `PIP-35`, `HEL-02`, `HST-04`) and seek her **written view** on internal card text and roles before using real data (`PIP-32`, `OQ-35`). No core changes during freeze (company §6); no LLM on core servers (`PIP-18`).
- **Before rollout.** Classify Halvard's tally (`HAL-26`, group, `OQ-15`, `OQ-37`; drop interruption claim if routine demand is negligible) and pass the February six-day decision rule.
- **No launch** without an agreed safety-station list (`BRA-44`, `BRA-45`), agreed station-run check (`HAL-61`, `HAL-62`), funded October cover + deputy, withdrawal authority, December support, cause review (`OQ-56`) and zero extra October–December veteran work (`BRA-24`, `BRA-35`, `BRA-46`, `PIP-29`).
- **Stop pilot** on any wrong/stale card or pulling veterans when Bram cannot spare them (`BRA-22`, one reaction), missed hook clearance or handover (`HAL-57`, `BRA-40`), injury or pressuring veterans (`SAN-09`). Preserve evidence.
- **No expansion** without fewer October interruptions and lower shadowing hours with safety, output and overtime no worse (`BRA-22`), plus multi-hall proof (`SAN-16`, Santa alone). Cross-hall visibility (`OQ-58`), under-€50k payer (`OQ-11`) and Year-2 owner (`OQ-54`, `SAN-18`, `SAN-19`—Mrs. Claus, Bram and Pip named to ask, not an owner) stay open.

## Appendix A: Where each figure comes from

**Document** = organisers' text. **Measured** = synthetic `sample_data/` count (brief §6, not NPE records). **Heard** = interview estimate (grades in [problems.md](../../knowledge/problems.md)). **Draft assumption** = team working value. Full ledger: [numbers.md](../../knowledge/numbers.md).

| Figure | Kind | Source | Key limit |
| --- | --- | --- | --- |
| ~9,500 seasonals (~4,000 new, ~5,500 returning); ~5,900 in 6 halls | Document | brief §1, §3, §5 | ~3,600 non-hall elves out of scope (`P-13`) |
| 41.2% first-season (1,237 of 3,000) | Measured | `DAT-01` | Synthetic sample |
| ~45% returners same hall/team; sample 45.0% | Heard / Measured | `SAG-02`, `BRA-29`, `DAT-04` | Denominator unknown; sample 31.7% on exact names |
| ~900 late starters (1-day course) | Heard | `SAG-15`, `SAG-47` | Repeated; last season; no hall split |
| ~30% non-EN/DE first language; sample 31.8% | Heard / Measured | `SAG-07`, `SAG-36`, `DAT-02` | Preferred-language proxy; comprehension unmeasured |
| 9 of 14 Electronics setup techs retirement-eligible | Heard | `HAL-13`, `SAG-10` | Hall-level 3-season window; departure dates unknown |
| ~1,100 questions; ~70% across ~25 items | Heard | `HAL-03`, `HAL-19` | One tech, mostly days; unseen; mixes routine/supervised (`HAL-05`) |
| 1 stale-card wrong setup caught before harm | Heard | `HAL-11` | Once, alone; unlogged |
| ~30% October output loss while teaching | Heard | `BRA-24` | Bram's guess; no overtime link (`BRA-27`, `EDW-02`) |
| ~190 incidents; ~58% in first 3 weeks in hall | Document / Heard | brief §5, `SAG-08`, `DAT-12` | Share only, once; sample lacks cause field |
| 38% exit respondents felt well prepared | Document | brief §5, `SAG-04`, `DAT-10` | Finishers only; sample lacks hall field |
| 668/900 wiki pages pre-2024; 81.3% of 203 texts stubs | Measured | `DAT-17`, `DAT-18` | Synthetic sample; age ≠ accuracy; unknown selection (`PIP-03`) |
| €50,000 / €500,000 spending thresholds | Document | company §6 | Under-€50k payer & Year-2 owner undecided (`SAN-12`, `SAN-19`) |
| 6 person-days (Feb cap); weeks 1–4; `< 5` floor | Draft assumption | This draft | Pending team & Council review (`EIR-05`) |

## Appendix B: Blocking open questions

Full list in [open-questions.md](../../knowledge/open-questions.md); stated conditions in [constraints.md](../../knowledge/constraints.md).

- `OQ-15` / `OQ-37` (Organisers & Halvard): tally transcription and sorting routine vs. supervised questions.
- `OQ-35` (Helga / Pip): written approval for any export and written view on internal card text and role names (`PIP-32`).
- `OQ-53` (IT / Council): default IT security log fields, readers and retention (`PIP-28`, `EIR-39`).
- `OQ-56` (Quality / Elf People): how Quality hears when a wrong instruction harms an elf.
- `OQ-11` / `OQ-54` / `OQ-58`: under-€50k payer, Year-2 owner (`SAN-19`) and cross-hall visibility (`EIR-30`).

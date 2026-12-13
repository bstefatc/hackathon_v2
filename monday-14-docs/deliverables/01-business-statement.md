# Business statement: seasonal elves' first weeks in a hall

> **Status.** Draft v0.6, written by an AI agent (Claude) for Oleg Kuts on 13 December 2026, revised after two blind citation reviews (GPT and Gemini) and a third review pass on 13 December 2026. **Not reviewed by the team. No solution has been chosen**: [`proposals/README.md`](../../proposals/README.md) records no team decision. Nobody at NPE has approved anything here. This version cuts v0.2 ("Bench Answers", 12 December) down to the four parts Gate 1 asks for: who has the problem, why it matters, the hypothesis, and how success is measured (brief §10). v0.2's design-specific hypothesis H1, its metrics M1–M4, its kill criteria K1–K5, its sensitivity box and its decisions D1–D5 are in Git history. D1–D5 were never recorded in `proposals/README.md`, so under the repo rules they are not team decisions. Candidate designs are in [`proposals/`](../../proposals/README.md). Finding IDs are rows of [`knowledge/findings.csv`](../../knowledge/findings.csv), `P-nn` are entries in [`knowledge/problems.md`](../../knowledge/problems.md), and grades come from that file. `DAT-nn` rows are the team's own counts from the organisers' synthetic sample data (brief §6). They describe the sample, not NPE.

## Summary

Every October ~4,000 first-time and ~5,500 returning seasonal elves arrive (brief §1). After three classroom days, each hall's lead decides what happens (brief §3), and newcomers learn from nearby veterans (`P-04`, `P-07`). Four things go wrong: one Electronics technician's tally shows the same questions reaching him every season (`P-05`); station guidance can be out of date, with no keeper anyone asked could name (`P-06`); a returner moved to a new hall can start over (`P-03`); and nobody can tell whether anyone works alone sooner (`P-11`).

We expect stable answers kept current at the station, with hands-on teaching left to people as planned work, to spare veterans needless questions without losing safety or output. No design is chosen ([Appendix B](#appendix-b-open-questions)).

## Who has the problem

| Who | How many | What they face |
| --- | --- | --- |
| First-timers in their first weeks in a hall | ~40% of ~9,500 seasonal elves (brief §5); ~5,900 work in the six halls (brief §3). Sample: 41.2% (`DAT-01`) | Three classroom days (sample deck names no hall, `DAT-14`), then the floor (`P-02`, `P-04`) |
| Returners in a hall new to them | ~60% return (brief §5). Saga: ~45% back in same hall/team, denominator unknown (`SAG-02`); Bram puts roughly half elsewhere (`BRA-29`). Sample: `DAT-04` | Starting over in a new hall (`P-03`) |
| Late starters | ~900 last season (`SAG-15`, `SAG-47`; Repeated) | A one-day course (`P-01`) |
| Veterans, setup technicians, hall leads | Electronics has 14 setup technicians (`HAL-13`) | They absorb the questions and the teaching (`P-05`, `P-07`) |
| Elf People (Saga Mistel) | — | "After that, the halls have them" (brief §4); no formal route for early-leaver callbacks to reach the course or halls (`SAG-17`, group round) |

~30% of new elves have a first language other than English or German, by preferred-language proxy (`SAG-07`, `SAG-36`; sample `DAT-02`); some rely on unplanned peer translation (`P-08`). The ~3,600 elves outside the halls (brief §3) are out of scope; interview evidence on their onboarding comes only from group rounds (`P-13`).

## The problem

1. **One veteran's questions repeat every season (`P-05`).** One Electronics technician's paper tally held ~1,100 marks last season; ~25 questions made up ~70%, the same every year (`HAL-03`, `HAL-19`; Repeated). From memory he sorted them into three piles: where things are, which thing is which (board revision), and system tasks (logging a FORGE reject). *Limits:* one technician, mostly days, transcription unseen (`HST-02`); counts questions, not minutes, and mixes in supervised tasks (`HAL-04`, `HAL-05`).
2. **Station guidance can be out of date, and nobody asked could name its owner (`P-06`).** Bram says each hall keeps its own cards, with no list or sign-off (`BRA-20`); Halvard checks his own changes, the lead perhaps glancing (`HAL-24`, group round). Nobody asked described how a notice of a board revision reaches the hall (`HAL-17`, `HAL-35`, `BRA-36`, `TOV-03`; Repeated). To Halvard a stale card looks current (`HAL-10`); he caught one wrong setup from a stale card before harm, unlogged (`HAL-11`; Once, alone).
3. **Teaching falls on veterans, planned and counted nowhere (`P-07`; `BRA-32`, `BRA-34`, `HAL-48`; Repeated).** Halvard recalls six learners at once (`HAL-08`, `HAL-40`). Bram's "30%" lower October output for a teaching veteran is "a guess from walking the floor" (`BRA-24`).
4. **A returner moved to a new hall can start over, unknown to the hall (`P-03`, `P-04`).** ElfHR treats every returning contract as a new hire (`SAG-01`, `SAG-22`; Repeated). Mira, the only seasonal elf heard, asks where everything is in a new hall, like a first-timer (`MIR-17`; `MIR-09`, group round); a new hall learns of her seasons "Only if I tell them" (`MIR-28`; Once, alone). Sample survey: 123 "I know the job, but not this hall" answers, none recorded as first-season (`DAT-09`).
5. **Nobody can tell whether an elf works alone sooner (`P-11`; brief §9).** Halvard recalls about two weeks beside a first-timer (`HAL-09`); Bram described about two weeks of shadowing in a group round (`BRA-10`).

## Business impact

**Elves.** 38% of exit-survey respondents, finishers only, said onboarding prepared them well (brief §5, `SAG-04`). In the sample, first-season respondents score 4–5 less often than returners, 25.7% against 42.0% (`DAT-08`). ~14% of new seasonal elves left within three weeks, most often not knowing what to do or feeling in the way, from calls to a sample Saga "didn't choose carefully" (`SAG-05`; Once, alone; sample `DAT-03`).

**Safety.** ~190 hall incidents were reported last season (brief §5); Saga puts ~58% in an elf's first three weeks in that hall, a share, not a rate (`SAG-08`; Once, alone). In the sample, 31 of Electronics' 44 incidents are at soldering stations, which also lead all halls' 41 lost-time or serious incidents, with 9 (`DAT-11`). The sample log has no cause field, no description mentions a card (`DAT-12`), and no near-miss record is known (`P-10`), so no link between guidance and harm is shown or ruled out.

**Veterans and output.** The halls worked 410,000 overtime hours on 1–15 December (brief §5). Bram believes October teaching feeds them but "can't show you a record that proves it" (`BRA-27`); Edwin called the link "a claim, not something Finance has checked" (`EDW-02`, group round). We claim no hours or euros saved.

**Know-how.** ~1,900 permanent elves are eligible to retire over three seasons (`SAG-10`; Once, alone), including 9 of 14 Electronics setup technicians (`HAL-13`, `SAG-10`; Two people), and Halvard reported no named successors (`HAL-13`). Eligibility is a planning window, not a departure date (`P-12`).

**Why now.** About four in ten seasonal elves will be new again next year, and the Season 2027 budget is decided in February (brief §2).

## Hypothesis

**Proposed explanation (untested).** Newcomers may take questions to a veteran that do not need one; the tally cannot yet show how many (`HAL-05`, `OQ-15`).

**If**, in one hall for one intake:

- unchanging answers, the kinds paper can carry (`HAL-38`, `MIR-20`; Two people), are reachable at the station in a form elves trust, where today they can be hard to find (`HAL-01`, one row) or trust (`MIR-03`, `MIR-19`, one returner);
- a named role withdraws guidance when a station changes (`P-06`) and, as Eira's condition, never becomes one blamed elf (`EIR-14`, group round);
- hands-on, safety-relevant and "is this right?" teaching stays with a person and counts as work (`HAL-37`, `HAL-42`);
- returners learn what differs in the new hall, which Mira wished she had known before starting (`MIR-18`) rather than starting from zero (`MIR-28`), with nothing recorded about them;

**then**, for the hall in weeks 1–4: fewer recurring questions per newcomer reach veterans; hands-on questions do not fall, since a fall can mean elves have gone quiet (`HAL-12`); incidents do not rise, and no harm from out-of-date guidance is found (absence of a record is not zero, see S4); output and overtime are no worse; and elves say it felt better "without anyone being ranked or watched" (`SAN-11`).

**It is wrong if** the recurring questions need a person (`HAL-05`, `OQ-15`); elves ignore station guidance (Halvard knows no clean case of unaided card use, but never counted, `HAL-38`); or upkeep costs veterans more time than it saves.

**Against brief §9.** It covers look-ups, not hands-on learning, and for returners only what differs in a new hall. It spares veterans' December only if upkeep fits Bram's limits (below). It shows nothing about know-how surviving a retirement, Santa's other test (`SAN-03`). "Half the time" is his hope, not a formula (`SAN-16`).

## Success metrics

Measures are per hall and intake, or per department where no hall is recorded (S7). Beyond Works Council rules (Constraints), Eira said the Council would not accept counting or timing individual elves to prove veterans' teaching load (`EIR-08`, group round). This draft proposes suppressing cells under 5, for Council review; Eira gave no minimum (`EIR-05`).

| # | Measure | Direction | Baseline | Status |
| --- | --- | --- | --- | --- |
| S1 | Recurring questions to veterans per newcomer in weeks 1–4, split into "answer does not change" and "must be shown" | First down, second not down | None comparable; the tally is one technician's season, unsplit (`HAL-03`, `HAL-05`) | Halvard would share it, standing by as it is read (`HAL-26`, group). Eira: hall level, marker not the lead who rosters or rehires, elves told, full written conditions to Council first (`EIR-21`, `EIR-22`) |
| S2 | Checked stations whose guidance matches the current setup | Up | None: no card list (`HAL-49`) or comparison known (`HAL-44`) | Eira, group: "equipment, not elves" if nobody can be re-identified (`EIR-14`); alone: "a role is often one person" (`EIR-33`) |
| S3 | Elves saying the first weeks went better, asked anonymously and voluntarily | Up | None | Eira: earlier slip wording was self-assessment (`EIR-35`); anonymous check-in discussable once she sees design (`EIR-10`, group). Bram expects hall-lead-run October slips forgotten when behind (`BRA-37`) |
| S4 | Incidents by weeks since start, hall level, no names | Not up | ~190 (brief §5); 58% early (`SAG-08`) | For grouped counts only, Eira (group): in principle, with suppression and Council review first (`EIR-12`). Harm from wrong guidance is not a measure but a stop condition (see below): with no cause field (`DAT-12`), no known near-miss record (`P-10`) and no known Quality route (`OQ-56`), its result stays "unknown", not zero, until a cause review is agreed |
| S5 | Hall output against plan; overtime | No worse | Bram's weekly figures, unseen (`BRA-34`) | No cause claim (`EDW-02`, group); hall overtime is a new request to Saga, for Council review, small groups combined (`SAG-45`) |
| S6 | Newcomers leaving within three weeks | Watch only | ~14% (`SAG-05`). Sample: first-season contracts ending within 21 days of start, 9.1–17.0% by hall (`DAT-07`); a contract date, not a recorded last day worked | Needs Saga (`SAG-44`); reasons uncertain (`SAG-05`, `DAT-03`) |
| S7 | Exit survey "prepared well", first-season and returning separately | Watch only | 38% (brief §5); sample `DAT-08` | No hall field in sample (`DAT-10`); misses leavers (`SAG-04`) |

**No baseline and no accepted method yet:** time to work alone (brief §9, `P-11`), since a lead judging elf by elf assesses individuals, Eira said (`EIR-19`, `EIR-20`; Not accepted); and teaching hours, unrecorded (`BRA-24`) and not provable by counting or timing individuals (`EIR-08`, group round).

Santa asked for honesty about what cannot be shown (`SAN-10`) and a result that holds in more than one hall (`SAN-16`). Who may compare halls is undecided (`EIR-30`).

## Validation plan and kill criteria

Both depend on the design (Appendix B). Stated stop conditions:

- Bram, shown an earlier proposal on 11 December: a wrong or stale card at a bench, or veterans pulled off the floor when he cannot spare them (`BRA-22`).
- Santa, shown the same: an elf getting hurt, or a veteran "treated as a source to be mined instead of asked" (`SAN-09`). At a station that can hurt an elf, he would "rather see a person there than a card nobody has checked" (`SAN-17`).
- This draft's proposal, not a stated condition: confirmed harm from wrong or out-of-date guidance stops a pilot. Today it cannot be confirmed or ruled out (S4), so the team needs an agreed way to review incident causes before a pilot starts.

Nothing may disrupt production before the Night (brief §7), so any earlier demonstration uses the synthetic data (brief §6).

## Constraints that bind any solution

Stated conditions, not approvals: no finding records an approval at any gate; Eira's views are her own, not Council decisions ([constraints.md](../../knowledge/constraints.md)).

- **Works Council.** Nothing may track or rank individual elves' productivity; hall-level measures are fine (company §6); shift-scheduling changes are consulted on first (brief §7). Eira said the Council needs in writing, before starting, who sees figures, what for, and no breakdown to a person or small team (`EIR-34`); not mid-season (`EIR-04`). Saga understands a written design goes via Eira for the agenda; no formal procedure or turnaround is established (`EIR-29`, `SAG-46`).
- **Elf data.** Identifying or assessing an elf needs the Council and Elf People (brief §8). Saga needs the exact questions and cuts first, nothing for one elf, small groups combined, and Council review (`SAG-44`); she would not join HR and incident records at elf level (`SAG-42`).
- **Safety.** Halvard and Mira would leave judgement and hands-on safety to a person, not paper (`HAL-37`, `MIR-20`); Halvard wants pre-switch-on checks on a soldering card (`HAL-23`, group round).
- **Veterans' time.** Bram declined rostered veteran hours in October–December and promised no September hours (`BRA-24`); January–August hours exist but displace maintenance or evergreen work, and a role covered only then "is empty when the cards go wrong" (`BRA-35`). He would tolerate an incidental fifteen-minute October card fix without promising a formal rule (`BRA-38`).
- **Money.** New spending over €50,000 needs Edwin, over €500,000 Santa (company §6). Neither Santa nor the host could say whether rostered hours count as spending (`SAN-12`, `HST-07`). Edwin wants cost beyond the first build, what it replaces and who pays next year (`EDW-01`, group round); Santa, whole-year cost, whose time, who looks after it and whether the payer benefits (`SAN-15`, `SAN-18`). Below €50,000, nobody asked could say who pays or signs (`BRA-31`, `SAN-12`) or who decides a second season; Santa named Mrs. Claus, Bram and, for IT, Pip as people to ask (`SAN-19`).
- **Data and AI.** Data stays in the data centre unless Helga Vinter approves (company §6); she would see anything that leaves, then say whether it is hers to approve (`HEL-02`; not among the seven, `HST-04`). Pip's accounts differ: anything sent outside needs her written approval, even without names or family data (`PIP-31`); the rule concerns family data, other text not exempted (`PIP-35`); and even for an internal tool he wants her written view on whether card text and role names are a new use of data (`PIP-32`). This draft treats her sign-off as required for anything that leaves and asks her first about any design. Pip would run no language model on core servers (`PIP-18`). An obvious security, privacy or responsible-AI risk cannot win (organisers' slides, "How we judge").
- **Floor.** Halvard reports no floor screens and phones in lockers in Electronics (`HAL-10`); Mira reports the same at her Wrapping workstation (`MIR-03`, `MIR-16`).
- **Freeze.** From 1 December, no change goes live in LISTA, FORGE, StockKeeper or Compass without Pip's and Mrs. Claus's sign-off (company §6).
- **Ownership.** On card ownership (`P-06`), Mrs. Claus said she would have room to look at it after the Night's retrospective, promising no date or decision (`MRS-02`, group round).

## Appendix A: Where each figure comes from

This table lists every quantity in the body and appendices (excluding calendar dates and years), plus supporting sample detail. **Measured** means the team counted it from the organisers' synthetic sample (brief §6). **Document** means an organisers' document states it. **Heard** means one or more people said it; grades come from `problems.md`. **Draft assumption** is a proposed working value in this draft, not an NPE figure or a team decision. **Earlier team figure** is an unrecorded count the sample does not reproduce, kept only in Appendix C.

| Number | Kind | Source | Grade or limit |
| --- | --- | --- | --- |
| ~4,000 first-time and ~5,500 returning each October | Document | brief §1 | |
| 3 classroom days | Document | brief §3 | |
| ~9,500 seasonal elves; ~40% new, ~60% returning | Document | brief §5 | ElfHR |
| ~5,900 in the six halls | Document | brief §3 | |
| ~3,600 outside the halls | Document, our arithmetic | brief §3 (9,500 less 5,900) | Interview evidence on their onboarding comes only from group rounds (`P-13`) |
| 1,237 of 3,000 (41.2%) in their first season | Measured | `DAT-01` | Synthetic sample |
| ~45% of returners back in the same hall or team | Heard | `SAG-02`, `BRA-02`, `BRA-29` | Two people: Saga's figure, denominator unknown; Bram's rough "half elsewhere", not from a record |
| 45.0% (512 of 1,137 with a previous hall) | Measured | `DAT-04` | Only with names normalised and blanks left out; 31.7% on exact names; 29.0% of all 1,763 returners |
| ~900 late starters on a one-day course | Heard | `SAG-15`, `SAG-47` | Repeated; last season; no hall breakdown |
| 14 setup technicians, 9 of them eligible to retire | Heard | `HAL-13`, `SAG-10` | Two people; a planning window, not a departure date; successors reported by Halvard only |
| ~30% with a first language other than English or German | Heard | `SAG-07`, `SAG-36` | Repeated; preferred language as a proxy; comprehension not measured |
| 31.8% (393 of 1,237) | Measured | `DAT-02` | After expanding language codes; 50.9% on raw strings |
| ~1,100 tally marks; ~25 questions ≈ 70%; 3 piles | Heard | `HAL-03`, `HAL-19` | Repeated; one technician, mostly day shifts; a whole season, not weeks 1–4; not seen by the team; three piles sorted from memory, no count per pile |
| 1 wrong setup caught from a stale card before harm | Heard | `HAL-11` | Once, alone; unlogged |
| Six learners at once | Heard | `HAL-08`, `HAL-40` | Repeated; one technician |
| ~30% lower October output while teaching | Heard | `BRA-03`, `BRA-24` | Repeated; Bram's guess |
| 123 "not this hall" answers, none recorded as first-season | Measured | `DAT-09` | 115 returning, 8 with no season recorded; fixed strings counted as written |
| ~Two weeks beside a first-timer / shadowing | Heard | `HAL-09`, `BRA-10` | Halvard's recalled duration beside a first-timer, no timing baseline; Bram's about two weeks of shadowing, group round |
| 38% prepared "well" | Document | brief §5 | Finishers only (`SAG-04`) |
| 25.7% first-season vs 42.0% returning scoring 4–5 | Measured | `DAT-08` | Reading 4–5 as "well" is the team's; 106 with no season; sample total 36.4% |
| ~14% of new seasonal elves leave within three weeks | Heard | `SAG-05` | Once, alone; reasons from about a third, phoned |
| 8.1% flagged, 13.3% with blank flags; 9.1–17.0% by hall | Measured | `DAT-03`, `DAT-07` | 13.3% counts blank flags with an early contract end; contract end, not attendance; small hall denominators |
| ~190 incidents | Document | brief §5 | Reported only |
| ~58% in the first three weeks in the hall | Heard | `SAG-08` | Once, alone; a share, not a rate; no exposure hours; some start weeks missing. Sample `weeks_since_start` is 0-indexed (24 of 190 blank): 0–3 (four calendar weeks) is 101 of 166 (60.8%); 0–2 (first three calendar weeks) is 69 of 166 (41.6%; 36.3% of all 190); comparability with Saga's "first three weeks in that hall" is unknown (`DAT-12`) |
| 44 of 190 in Electronics; 31 at soldering stations, 6 at hot-air rework; soldering 9 of 41 lost-time or serious, all halls | Measured | `DAT-11` | After mapping hall spellings; counts, not rates; per-hall cells under 5 omitted |
| 0 incident descriptions mention a card | Measured | `DAT-12` | Short free text; no cause field in the sample log |
| 410,000 overtime hours, 1–15 December | Document | brief §5 | All causes; no hall or permanent/seasonal split seen (`SAG-45`) |
| ~1,900 permanent elves eligible to retire over three seasons | Heard | `SAG-10` | Once, alone; a planning window; Saga has not checked how ElfHR calculates the date |
| Four in ten new again next year | Document | brief §2 | |
| "Half the time" | Document | brief §9 | Santa's hope, not a formula (`SAN-16`) |
| €50,000 and €500,000 thresholds | Document | company §6 | New spending; brief §7 repeats only €50,000 |
| Fifteen minutes fixing a wrong card | Heard | `BRA-38` | Once, alone; a described October revision scenario; no formal rule promised |
| Seven people who can be interviewed | Heard | `HST-04` | The host's list; Helga, Edwin, Tove and Mrs. Claus are not on it |
| Weeks 1–4 | Draft assumption | — | Proposed measurement window; no team decision |
| Cells under 5 suppressed | Draft assumption | — | Proposed floor, for the Council to review; Eira gave no minimum (`EIR-05`); no team decision |
| Roughly two thirds of returner incidents in a hall new to the elf | Heard | `SAG-09` | Once, alone; Saga could not reproduce it |
| 29 of 78 returner incidents (37.2%) across 3 markers; 11 "new to this hall" | Measured | `DAT-13` | Three team-chosen free-text markers; a lower bound |
| 3 accounts yes vs 1 "never" on board revisions on a card | Heard | `HAL-15`, `HAL-23`, `HAL-47`, `HAL-37` | Conflicting; all four accounts keep what a revision means off the card |
| 668 of the top 900 pages last edited before 2024; 112 of them with no live owner | Measured | `DAT-17` | Share depends on the cutoff; age is not accuracy |
| ~1,400 Hollow pages without an owner | Heard | `PIP-01` | Pip's 2025 audit; ownership, not accuracy; fits the sample (`DAT-16`) |
| 98% completed onboarding | Document | brief §5 | Attended all three days |
| 98.0% on-time starters complete; late starters (after 6 October) 19.2% complete, 19.2% not, 61.6% blank | Measured | `DAT-06` | A recorded flag, not readiness; "late" is the team's definition |
| "38 of 44" Electronics at soldering; 738 stale pages, 110 without an owner | Earlier team figure | `DAT-11`, `DAT-17` | Not reproduced from the sample |

## Appendix B: Open questions

**For the team.** These depend on the solution choice. Record each one, with its date, in `proposals/README.md`.

1. Which candidate design in `proposals/` goes forward, or which parts are merged.
2. The pilot hall and intake. The only question tally identified belongs to one Electronics technician (`HAL-03`); Bram does not know whether other halls write questions down (`BRA-14`). 31 of Electronics' 44 sample incidents are at soldering stations (`DAT-11`).
3. The budget band (company §6), and who pays below €50,000 (`OQ-11`) and in the second season (`OQ-54`).
4. Which measure is the headline (S1, S2 or S3), and which are guardrails.
5. Target values and kill thresholds. Santa set no bar (`SAN-14`) and called "half" a hope (`SAN-16`).
6. Whether AI runs in what elves see, only in preparation, or not at all. This draft's precaution: Helga is asked first about any design, including an internal tool (`OQ-35`, `PIP-32`).
7. Who withdraws out-of-date guidance in October, given Bram's refusal of rostered October–December hours alongside his tolerance of an incidental fifteen-minute card fix (`BRA-24`, `BRA-35`, `BRA-38`).
8. Whether the first pilot covers returners' "what is different here" (`P-03`) and late starters (`SAG-15`).
9. S3 wording that is not a self-assessment, to take to Eira (`EIR-35`).
10. Whether to keep 5 as the suppression floor, or propose another to the Council.
11. The February ask: preconditions only (the tally sort, a written design for the Council, baselines), or a pilot.

**For stakeholders.**

- `OQ-37` Organisers: Halvard's tally transcription. The datasets have arrived; the tally has not.
- `OQ-15` Halvard: which tally questions a written answer can carry.
- `OQ-02` Saga: given the exact cuts, how much work they are, and whether the paperwork lets someone outside Elf People receive them.
- `OQ-03` Saga: where returners were placed, since the sample reproduces 45% only one way (`DAT-04`).
- `OQ-05` Saga: how the incident shares were counted. The team chose not to ask on 11 December, and the sample does not reproduce the returner share (Appendix C).
- `OQ-58` Eira: whether one hall's figures may be shown beside another's.
- `OQ-35` Helga: whether text leaving the data centre is hers to approve, and whether she would still want to see text that never leaves it; Pip wants her written view even for an internal tool on whether card text and role names are a new use of data (`PIP-32`). Ask before any design is built.
- `OQ-56` Tove: how Quality hears when a wrong instruction hurts someone. Tove is not among the seven (`HST-04`).
- `OQ-55` Santa: whose budget carries something he approves after its first season.
- `OQ-28`: how a design reaches the Council, and how long that takes. This cannot be answered in the chat.

## Appendix C: Discrepancies and unresolved definitions

- **Returner incidents.** Saga put roughly two thirds of returner incidents in a hall new to the elf (`SAG-09`; Once, alone; she could not reproduce it). In the sample, 29 of 78 returner incidents (37.2%) match one of three team-chosen free-text markers; "new to this hall" alone gives 11 (`DAT-13`). Unmarked rows may also be new to the hall, so this is a lower bound. Her figure is not reproduced, but it is not disproved either.
- **Same hall on return.** The 45% (`SAG-02`) appears in the sample only with names normalised and blanks left out. Exact name matching gives 31.7% (`DAT-04`).
- **Electronics soldering.** An earlier, unrecorded team figure of "38 of 44" is not reproduced. The sample has 31 at soldering stations and 6 at hot-air rework (`DAT-11`).
- **Stale Hollow pages.** An earlier, unrecorded figure of 738 stale pages, 110 of them without an owner, is not reproduced. The sample gives 668 of the top 900 pages last edited before 2024, and 112 of those have no live owner (`DAT-17`). Pip's ~1,400 pages without an owner (`PIP-01`) fits the sample (`DAT-16`).
- **Board revisions on a card.** Halvard said yes three times and "never" once (`HAL-15`, `HAL-23`, `HAL-47` against `HAL-37`; Conflicting). All four accounts keep what a revision means off the card. Sample Hollow pages disagree with each other about revision D (`DAT-18`).
- **98% completion.** The brief's figure counts elves who attended all three days (brief §5), and the sample reproduces it for on-time starters (98.0%). Of the sample's late starters (after 6 October, one-day course), 19.2% are marked complete, 19.2% not and 61.6% are blank (`DAT-06`).
- **First three weeks in the hall.** Saga put ~58% of reported incidents in an elf's first three weeks in that hall (`SAG-08`; Once, alone). In the sample, `weeks_since_start` is 0-indexed (24 of 190 blank): 0–3 covers four calendar weeks (101 of 166, 60.8%), while the first three calendar weeks (0–2) give 69 of 166 (41.6%, or 36.3% of all 190); comparability with Saga's definition is unknown (`DAT-12`).
- **October.** Bram declined rostered veteran hours in October–December (`BRA-24`), though he would tolerate an incidental fifteen-minute October card fix without promising a formal rule (`BRA-38`). Halvard: October is when he would teach, if it counts as his job (`HAL-42`).
- **Outside services.** Pip said Helga's written approval covers any text sent outside, even without names or family data (`PIP-31`); later he described it in terms of family data without saying other text is exempt (`PIP-35`), and for an internal tool he wants her written view on whether card text and role names are a new use of data (`PIP-32`). Helga said she would say whether it is hers to approve once she has seen what goes out (`HEL-02`; not among the seven, `HST-04`). Until then this draft treats her sign-off as required.

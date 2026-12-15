# Gate 1 pack — Challenge F, Candy Cane Crew

> **Status.** Restored verbatim from `origin/main:findings/gate-1-pack.md` (10 December 2026) for team reference on 13 December 2026 · **Unadopted.** Predates the merged knowledge base and uses retired challenge numbers `C1`–`C17` (mapped to `P-01`–`P-15` in [`../knowledge/problems.md`](../knowledge/problems.md)).

10 December 2026 · Candy Cane Crew

Live doc: https://claude.ai/artifact/AkMJFDG9zhbHByhAKQHBkK

## Recommendation

We recommend three priorities for Challenge F, in this order. They come from 150 interview answers given by 13 NPE people across three sessions on 10 December 2026.

| # | Priority | Challenges | Scale | People who confirmed it | Works Council risk | Who decides |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Station knowledge has no owner | C13, C4, C14 | Every station; 58% of ~190 hall incidents happen in an elf's first 3 weeks in a hall | 8 | Low: stations are equipment, not elves | Mrs. Claus, after the Night |
| 2 | Returners are treated as strangers | C1, C11, C10 | ~5,500 returners; only ~45% placed back in their previous hall | 6, plus an approved data extract | Medium: preference flag and schedule change | Saga Mistel and the Works Council |
| 3 | Veterans' know-how leaves with them | C8, C3, C5 | 9 of 14 Electronics setup technicians can retire | 6 | High: no record of individual readiness allowed | Bram Tinselwood and the Works Council |

Each fix is a small web app that runs beside the existing systems in the North Pole data centre, with no change to the frozen systems. Santa did not rank the three. His test for all of them: ask the elves and veterans in December whether it felt different.

## Evidence base

The findings rest on 150 answers in the NPE stakeholder chat. Each claim below cites the person who said it.

| Session | Answers | People | Purpose |
| --- | --- | --- | --- |
| 01 | 60 | Santa, Saga Mistel, Bram Tinselwood, Halvard Pine, Mira Tallow, Pip Kettleby, Eira Lund | Get to know each role, find challenges |
| 02 | 60 | The same seven, plus Juno Brightwater, Tove Ambersmith, Helga Vinter, Greta Nordberg | Second sources, new challenges, playback to Santa |
| 03 | 30 | Eira, Tove, Bram, Saga, Pip, Halvard, Mira, Edwin Ledgerwood, Mrs. Claus | Test the top 3 against constraints, data and owners |

Limits:

- No dataset has been analysed yet. Every number is quoted from an interview.
- Hall leads and night-shift leads were not available. The floor view comes from one returner (Mira) and one setup technician (Halvard).
- We asked about no individual elf. Full transcripts are in the team repository, `findings/session-01.md` to `session-03.md`.

## Priority 1 — Station knowledge has no owner

Nobody owns the instruction cards at the stations or the notice that a board revision has changed. New elves follow cards that may be out of date, and nobody learns from near misses.

**Evidence**

- Nobody checks a card before it goes up: "Mostly nobody, if I'm honest" (Halvard). Bram knows no rule for taking down a wrong card.
- Nobody claims the cards. Quality says they "aren't something I've been told is ours" (Tove). Bram and Halvard both decline to name an owner, because "that's a call about who carries the blame".
- Nobody knows who decides a board revision. It "just turns up at the bench" (Halvard), and Tove, Bram and Halvard can't name a source.
- Out-of-date cards are found "when somebody follows one and it's wrong" (Halvard). One wrong revision idled a row for a morning.
- The incident log is not reviewed after the season, and no near-miss form exists (Saga, Bram, Halvard).
- Cards are English only, with no screens on the floor and phones in lockers (Halvard, Mira, Pip).

**Impact.** 58% of ~190 hall incidents last season involved elves in their first 3 weeks in that hall (Saga). Soldering and Glowbot stations carry the risk: a station set for one revision "will quietly ruin a run on the next" (Halvard).

**Root cause.** Cards fall between the halls, Workshops and Quality. There is no change process from whoever decides revisions to the bench.

**Proposed web app: station instruction register**

- One record per station: the current card version, an owner *role* (not a named elf), and a review date.
- A revision change raises a notice to the hall and prints a new card. The old card is flagged as superseded.
- Anonymous near-miss notes per station, read only by the station owner role, used only to fix the station.
- The output is printed cards, because the floor has no screens.

**Pilot.** Glowbot board stations in Electronics, February–August, when the halls are quieter (Bram, Halvard).

**Measures.** Days from a revision change to the correct card at the station. Share of cards with an owner role and review date. Near-miss notes per hall. Incidents in an elf's first 3 weeks in a hall, season on season.

**Santa's test.** No elf "should get hurt, or get it wrong, because a card said something that stopped being true", as told by the elf and the veteran next to them.

**Conditions** (Eira). Station records are "equipment, not elves", but the Council still reads the design. Near-miss notes must not identify anyone by time or place, and the owner role must not become one named elf who is blamed.

**Who decides.** Mrs. Claus decides ownership between departments. After the Night and the retrospective, she wants evidence from the halls and Quality on who writes and reads cards today, what went wrong, and what the owner gives up. An owner needs time, notice of revision changes, and to have stood at the station (Halvard).

## Priority 2 — Returners are treated as strangers

About 5,500 returning elves come back each October, and NPE treats each one as a new hire. Most land in a hall new to them, sit the full classroom course again, and meet a lead who knows nothing about them.

**Evidence**

- Rostering ignores the previous hall. Only ~45% of returners went back to their old hall or team last season (Saga, from her 2025 review). "Half my returning elves are in someone else's hall" (Bram).
- The roster PDF gives the lead only a name, shift and station: "No history, no 'this one's done three seasons'" (Bram).
- Returners repeat all three classroom days, because ElfHR "doesn't treat them as anything but new" (Saga).
- "Fourth season, fourth first day" (Mira). What the lead needed to know was "that I'd done this before", then her preferred language.
- "Nobody is assigned to meet them today" (Bram). Nobody asks returners which hall they want, and there's no contact from 23 December to the next hire (Saga, Mira).
- ElfHR's previous-hall field is often empty, and nobody knows who fills it in (Saga, Pip).

**Impact.** Two thirds of returner incidents happen in a hall new to the elf (Saga). Up to 3 classroom days per returner fall in the busiest weeks (an upper bound, not measured). Mira would come back for a fifth season if put "back where I know the work".

**Root cause.** Each season is a new contract in ElfHR. The rostering rule uses start date and availability only. Nobody owns returner placement or the welcome in the hall.

**Proposed web app: returner placement and welcome**

- An optional summer question to last season's elves: which hall would you like to return to? Answering, or not answering, has no effect on rehiring.
- An Elf People view that shows preferences next to the ElfHR roster, so staff can place returners by hand.
- A hall intake list for the lead that shows only "returning elf, asked for this hall", plus a planned first morning.
- A returner classroom track that keeps safety, the Children's Data Charter and payroll.

**Data available now.** Saga's anonymised 2025-review extract is already approved by Elf People and the Works Council for team-level analysis. It holds hall or team, seasons worked, previous hall, contract dates, left-early flag and course attended, plus anonymised exit survey comments.

**Measures.** Share of returners placed in their previous or preferred hall (from ~45%). Early leaving among returners. Incidents among returners in a hall new to them. All at hall level.

**Santa's test.** "A returner walks in on a first morning and someone at the bench already knows she's been here before", confirmed by asking returners in December.

**Conditions** (Eira, Saga). The lead's flag is still individual. The Council needs to know what a lead may do with it, that it never reaches rehiring, contracts or pay, and what happens to the answers. Moving returners from the classroom into the hall is probably a scheduling change, so it needs consultation, and the hall must be ready to receive them. Saga must check how long ElfHR keeps contact details after 23 December.

## Priority 3 — Veterans' know-how leaves with them

The veterans who teach every October and hold the station know-how are retiring, with no successors named. Their teaching time is planned nowhere and counted nowhere.

**Evidence**

- 9 of 14 Electronics setup technicians can retire, and ~1,900 permanent elves can retire within 3 seasons (Saga). Nobody has been named to take over their stations.
- When a setup technician leaves, a veteran takes on a second station, and "for a few weeks it runs slower and gets more rejects" (Bram).
- The key skill is tacit: a drifting station "sounds different before anything shows on a gauge" (Halvard).
- FORGE plans a new elf as a full pair of hands from day one. Shadowing takes about 2 weeks, and Bram estimates veterans lose ~30% of their output in October.
- Finance has never costed that 30% or linked it to the ~410,000 December overtime hours: "a link between the two is a claim" (Edwin).
- Every hall hears the same repeat questions, and nobody writes them down except Halvard, whose paper tally counted ~1,100 marks last season (Halvard, Bram, Mira).

**Impact.** Station capability and safety are at risk on the Glowbot stations. October output slips, which feeds December overtime (the link is not measured).

**Root cause.** There is no succession process and no ramp-up in the capacity plan. Teaching happens on top of production in the busiest month.

**Proposed web app: critical station coverage planner**

- A list of critical stations, starting with the Glowbot boards, each with the number of people who can run it, shown only above a minimum group size set by the Council.
- Planned knowledge-transfer sessions per station, rostered February–August, with cover for the veteran's own work.
- A hall-level record of transfer hours held. **No record of any individual's readiness.**
- Recurring questions captured at hall level, with no asker identity, to feed the cards in Priority 1.

**Measures.** Transfer hours held per critical station. Critical stations with two or more people able to run them, under the Council's rule. December overtime per hall, once Edwin can put a rate on it.

**Santa's test.** Someone new runs the bench "the way the old hand did", and the veteran is not worried about leaving. We hear this from veterans and successors in conversation. It is not stored as a field.

**Conditions** (Eira, Halvard). A veteran's sign-off is "an individual assessment, whatever name you give it". Halvard won't have his judgement "written down where the hall reads it". Readiness stays a conversation between the two elves, and the successor can decline. The Council must set a minimum group size, and nothing may feed contracts, rehiring, pay or promotion. Transfer time must be the veteran's job, with cover, not "one more thing on top". This is the most constrained of the three.

## Constraints and approvals

All three fixes must pass the same six gates. Every one of them was stated by the person who owns it.

| Constraint | Rule | Owner | Effect on the three |
| --- | --- | --- | --- |
| Works Council | Sees the design before anything starts. Hall or team level only. Each elf sees only their own data. No link to contracts, rehiring or pay. Elves may opt out. Shift scheduling changes need consultation. | Eira Lund | #1 light, #2 medium, #3 heavy |
| Minimum group size | Not set yet. The Council sets it with Elf People, and Helga advises. | Works Council | Blocks #3's coverage count until set |
| Elf data | ElfHR extracts need Saga's agreement as data owner. | Saga Mistel | #2 and #3 |
| Hosting | Data stays in the North Pole data centre. New tools run beside existing systems, never replace them. | Pip Kettleby, Helga Vinter | All three |
| Season freeze | From 1 December, LISTA, FORGE, StockKeeper and Compass change only with Pip's and Mrs. Claus's sign-off. ElfHR is not on the list. | Pip, Mrs. Claus | Build and pilot outside the season |
| Budget | Over €50,000 needs Edwin; over €500,000 needs Santa. Below that, the budget owner decides (not yet named). | Edwin Ledgerwood | Keep each fix under €50,000 |

The Children's Data Charter (Helga) covers family data only. None of the three fixes touches family data.

## Asks for Gate 1

We ask Gate 1 to approve the three priorities and to unblock four inputs. The design work cannot be finished without them.

- [ ] Approve the three priorities and their order.
- [ ] Access to Saga's approved 2025-review extract for team-level analysis. We will send Saga and the Council a one-page analysis plan first.
- [ ] A slot with Mrs. Claus after the Night to decide who owns station cards. We bring the evidence pack she asked for.
- [ ] A Works Council review of one-page designs for #2 and #3, including a minimum group size.
- [ ] A name for whoever decides board revisions. Nobody we interviewed knows.

**Open questions**

- Who owns the budget for a tool under €50,000? Edwin doesn't know.
- Does ElfHR keep returners' contact details after 23 December, and how is the previous hall carried over to a new contract? Neither Saga nor Pip knows.
- What does the Glowbot station failure look like, day by day? Halvard offered to walk us through it at the station.
- Can Edwin put a rate on December overtime if given the mix of who worked it? That is the only way to cost #3.

## Challenge register

The three priorities group 9 of the 17 challenges we found. C6 (dropout in the first weeks) is the runner-up. Every challenge has two or more sources and Medium or higher confidence.

| # | Challenge | Priority | Confidence | Sources |
| --- | --- | --- | --- | --- |
| C13 | No owner or change control for station instructions and revisions | 1 | High | Halvard, Bram, Tove, Mrs. Claus |
| C4 | Station knowledge stale and unreachable | 1 | High | Halvard, Bram, Mira, Pip |
| C14 | Incidents and near misses not learned from | 1 | High | Saga, Bram, Halvard, Tove, Eira |
| C1 | Returners rostered as strangers | 2 | High | Saga, Bram, Mira, Eira, Santa |
| C11 | Returners repeat the full course | 2 | High | Saga, Mira, Eira, Bram |
| C10 | Roster PDF tells the hall nothing | 2 | Medium-high | Bram, Saga, Mira, Pip, Eira |
| C8 | Retiring veterans, no successors | 3 | High | Saga, Bram, Halvard, Pip, Santa, Eira |
| C3 | Veteran teaching time invisible and unplanned | 3 | High | Bram, Halvard, Eira, Edwin |
| C5 | Same repeat questions every October, never captured | 3 | High | Halvard, Bram, Mira |
| C6 | First-weeks dropout, no early signal | Runner-up | High | Saga, Mira, Eira, Santa |
| C7 | No feedback from halls to the course | — | High | Saga, Mira, Santa, Bram, Halvard |
| C2 | Late headcount: ~900 mid-October starters get a 1-day course | — | High | Bram, Saga, Halvard |
| C12 | No seasonal-elf voice between seasons | — | Medium-high | Saga, Eira, Mira, Santa |
| C9 | Language gap covered by peer translation | — | Medium-high | Saga, Mira, Bram, Halvard, Eira |
| C15 | No joined-up onboarding view per hall | — | Medium-high | Saga, Juno, Pip, Bram |
| C16 | No owner for new elves outside the halls after day 3 | — | Medium | Greta, Saga |
| C17 | FORGE reject logging taught by nobody | — | Medium | Halvard, Bram, Greta |

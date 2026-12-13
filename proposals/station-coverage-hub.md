# Combined project: Station Coverage Hub

> **Status.** Bohdamyr Stefaniuk's document, committed on 10 December 2026 (commit `9ac032f`, then at `docs/station-coverage-hub.md`). It is a teammate's proposal for the team to discuss; the team has not adopted it. Restored here on 11 December 2026 with the text as written, apart from this note and one link.
>
> It was written before the evidence was merged, so it uses the old IDs. `C1` to `C17` are the old challenge numbers; [`../knowledge/problems.md`](../knowledge/problems.md) maps each to a problem in its "Formerly" lines. `P1` to `P3` in the "Source" column are the three priorities of the old Gate 1 pack, not problems `P-01` to `P-03`. What stakeholders later said about its parts is under ideas 5, 6 and 9 in [`earlier-options.md`](earlier-options.md).

This doc merges the three priorities in the Gate 1 pack (`findings/gate-1-pack.md`, in Git at commit `1c5ad16`) into one web app. The app runs beside ElfHR, FORGE and LISTA, and changes none of them.

**The idea:** every station has current knowledge, enough people who can run it, and the right elves arriving at it.

## Issues it covers

| # | Issue | Challenges | Source |
|---|---|---|---|
| 1 | Critical stations don't run short of people who can run them | C8, C3 | P3 |
| 2 | Elves are placed where their experience and preferences fit | C1, C10 | P2 |
| 3 | Every card has an owner role, a version and a review date | C13 | P1 |
| 4 | A board revision reaches the bench as a new printed card | C13, C4 | P1 |
| 5 | Near misses are recorded anonymously and used to fix the station | C14 | P1 |
| 6 | Returners skip the parts of the course they already know | C11 | P2 |
| 7 | Repeat questions are captured once and turned into cards | C5 | P3 → P1 |
| 8 | Veteran teaching is rostered with cover, not added on top | C3 | P3 |
| 9 | Cards are available in elves' languages, not English only | C9 | new |
| 10 | The ~900 mid-October starters get a station-specific first day, not only a 1-day course | C2 | new |
| 11 | Halls report course gaps through repeat questions and near misses | C7 | new |
| 12 | Hall leads get one onboarding view: who is arriving, which stations are short, which cards changed | C15 | new |
| 13 | Every new elf has a named role to go to after day 3, such as a buddy station or owner role | C16 | new |
| 14 | FORGE reject logging becomes a card and a recurring question, so someone teaches it | C17 | new |
| 15 | A hall-level early signal for dropout: early leavers per hall and per station | C6 (runner-up) | new |
| 16 | Seasonal elves have a voice between seasons through the summer preference question | C12 | new |

## Problem groups

The 16 issues fall into five groups. The hall-lead view spans all five. The challenge numbers are the old `C` IDs: [`../knowledge/problems.md`](../knowledge/problems.md) maps each one to a problem in its "Formerly" lines.

| Group | Issues | Challenges | Build phase |
|---|---|---|---|
| A. Station knowledge at the bench | 3, 4, 9, 14 | C13, C4, C9, C17 | 1 |
| B. Learning from the floor | 5, 7, 11 | C14, C5, C7 | 1 (near misses only) |
| C. Critical-station succession | 1, 8 | C8, C3 | 3 |
| D. Returners recognised | 2, 6, 16 | C1, C10, C11, C12 | 2 |
| E. The first weeks for new and late starters | 10, 13, 15 | C2, C16, C6 | none yet |
| Hall-lead view (spans all groups) | 12 | C15 | after the groups it shows |

### A. Station knowledge at the bench

Card change control. Issues 3 and 4 are one card lifecycle. Issue 14 is the first content for that lifecycle, not a separate feature.

Problems it solves:

- Station instructions have no owner and no change control, so they go stale when a board changes.
- Wrong pages, and pages whose author has left, are never handed over or corrected.
- Instructions exist in English only, so translation falls informally on the same few returners.
- Untaught steps, such as FORGE reject logging, become part of a known card.

### B. Learning from the floor

A feedback loop. Issue 11 is a hall-level summary of issues 5 and 7, so it is not a separate build. Group B feeds group A: every captured question or near miss should end in a new card version, with the reason for the change recorded.

Problems it solves:

- The same mistakes and the same repeat questions come back every October.
- Halls have no route back into the course content.
- Near misses produce no change at the station.

### C. Critical-station succession

Issue 8 is how issue 1 is delivered. Knowledge items from transfer sessions also feed group A.

Problems it solves:

- When veterans retire, tacit skill such as "the sound" of a drifting station leaves with them.
- Veteran teaching time is invisible and unplanned, and nothing measures how fast new elves get going.
- A station handover slows output and raises rejects for weeks.

### D. Returners recognised

The summer preference question (issue 16) feeds placement (issue 2). The whole group depends on the Council approving station history.

Problems it solves:

- Returners are rostered as strangers ("fourth season, fourth first day").
- The roster PDF tells a hall nothing about who is arriving.
- Returners repeat the full course.
- Seasonal elves have no contact between seasons.

### E. The first weeks for new and late starters

None of the build phases below covers this group yet.

Problems it solves:

- Late headcount leaves the ~900 mid-October starters with only a 1-day course.
- A new elf with nobody assigned "stands there looking busy".
- Elves drop out in the first weeks and nobody gets an early signal. The signal must stay at hall level.

### Hall-lead view

Issue 12 is not a problem group of its own. It shows group A (which cards changed), group C (which stations are short) and groups D and E (who is arriving), so it is built on top of them.

### What the grouping shows

1. Group E has no build phase. Issues 10, 13 and 15 are all new and unscheduled.
2. The Council constrains every group except A. Group B needs anonymity rules, group C needs a minimum group size, group D needs approval for station history, and group E's dropout signal must stay at hall level. That makes A the safest place to start.
3. The loop between A and B is the core of the idea. Cards without the feedback loop would go stale again.

## Domain objects

### Hall

- id, name, department (for example Electronics)
- hall lead *role*
- shifts (day or night)
- stations
- capacity: total positions per shift
- languages spoken, at hall level
- incident and near-miss counts per season, at hall level

### Station

- id, hall, station type (Glowbot board, soldering, and so on)
- criticality: critical, standard or low
- risk class: safety, quality or output
- capacity: positions per shift
- **target coverage**: how many people should be able to run it (for example, 2 or more)
- **current coverage count**: shown only at or above the Council's minimum group size
- coverage status: ok, at risk or critical
- current board revision
- current card versions
- owner *role* (never a named elf)
- last review date and next review date
- open recurring questions
- near-miss notes this season
- planned and held transfer sessions
- status: active, setup, idle or retired

### Card

- id, station
- version and status: draft, current or superseded
- linked board revision
- languages available
- author role and reviewer role
- dates issued, printed and placed at the station
- reason for change: revision, near miss, recurring question or review

### Revision (board revision change)

- id, station type
- from version and to version
- decided by *role* (still an open ask for Gate 1)
- effective date
- stations affected
- date the notice was sent
- date the correct card reached each station

### Knowledge item (tacit know-how)

- id, station
- type: tip, failure sign, setup step, or "sounds different when…"
- source: a transfer session or a recurring question, with no elf named
- converted to a card: yes or no, and which card

### Recurring question

- id, station or hall
- question text
- times asked this season, as a hall-level tally
- answer
- linked card
- the asker is never recorded

### Near-miss note

- id, station
- text and category
- season week, coarse enough that nobody can be identified by time or place
- action taken and the card change it led to
- readable only by the station owner role

### Transfer session

- id, station
- veteran *role* and number of successors attending
- planned date, between February and August
- hours planned and hours held
- cover arranged: yes or no
- outcome: held, moved or cancelled
- **no readiness score and no sign-off**

### Elf (kept minimal, pseudonymous)

- id, seasonal or permanent
- seasons worked
- preferred language
- last season's hall
- current hall, shift and station
- start date

### Return preference

- elf, season
- preferred hall (optional)
- whether the elf answered
- visible only to the elf and Elf People, and never used for rehiring

### Placement (roster entry)

- elf, hall, station, shift, dates
- whether it matches last season's hall or the preferred hall
- intake flag shown to the lead: only "returning elf, asked for this hall"
- planned first morning: the bench, the card and the buddy role

### Station history (a fact, not an assessment)

- elf and the station types they worked in past seasons, taken from rosters
- used only to suggest placements
- **needs Council approval**

### Course track

- type: new elf, returner, or late starter (1 day)
- modules; safety, the Children's Data Charter and payroll are always kept
- gaps flagged from recurring questions and near misses

### Owner role

- id and name (for example "Glowbot setup owner, Hall 3")
- stations owned
- time allocated
- whether the role holder has stood at the station (Halvard's condition)

### Council policy

- minimum group size
- retention periods
- allowed views per role
- opt-out rules

### Season

- year
- key dates: hiring, October intake, the Night, 23 December
- freeze dates

## Conflicts to settle before design

1. **"Correct skills" against "no individual readiness record."** The Works Council will block any skill or readiness score per elf. This design stores only which stations an elf has worked before, taken from rosters. Coverage is shown as a count, and only at or above the minimum group size. Even this station history needs Council approval.
2. **The number of people who can run a critical station needs a minimum group size first.** Until the Council sets one, coverage can show only "at risk" or "ok".
3. **The owner is always a role.** Mrs. Claus still has to decide which department owns the cards.
4. **Budget.** One combined app is more likely to cross the €50,000 threshold, above which Edwin must approve. To stay under it, phase the build:
   1. P1 objects: Station, Card, Revision and Near-miss note
   2. Placement
   3. Transfer sessions

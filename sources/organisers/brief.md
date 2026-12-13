# Challenge F: Elf onboarding and knowledge (brief)

Source: https://stakeholder-chat.vercel.app/brief (captured 2026-12-10, verbatim)

Given to teams. Read it with the company context. Everything here is what the business knows, or thinks it knows. It is not a specification. To learn more, interview the stakeholders.

Status: draft · 2026-11-25

On this page: 1. The situation · 2. Why now · 3. How onboarding works today · 4. Who is involved · 5. What we know in numbers · 6. Data that exists · 7. Constraints · 8. Privacy and safety · 9. Target outcome · 10. What you're expected to bring to Gate 1

## 1. The situation

Every October about four thousand elves walk through our doors for the first time, and about five and a half thousand walk back in after a year away. We give them three days in a classroom, a login to The Hollow and a handshake, and then we send them into the busiest ten weeks of the year.

By December some of them are as good as anyone. Others still ask the same questions they asked on their first morning, and some don't make it to December at all. Only 38% told us we'd prepared them well. Meanwhile the elves who really know how things work are getting older, and every season a few more of them retire.

I'd like to understand how an elf actually learns to do the job here, and what we lose every year when they leave.

Santa

## 2. Why now

- Seasonal contracts end on 23 December. The exit survey runs in the last week, and the season retrospective is in January.
- Recruitment for Season 2027 starts in May, and onboarding is planned over the summer. The Season 2027 budget is decided in February.
- Henrik Dahl, one of the two people who fully understand LISTA, retires in March (see the company context). He isn't the only long-serving elf close to retirement.
- About four in ten seasonal elves will be new again next year.

## 3. How onboarding works today

Elf People (Saga Mistel) hires, onboards and rosters the seasonal workforce in ElfHR. Seasonal elves work from October to 23 December.

| Where seasonal elves work | Seasonal elves (Season 2025) |
|---|---|
| The six production halls (Workshops) | ~5,900 |
| Central Depot and the 7 regional hubs | ~1,400 |
| Letters Office | ~1,100 |
| Family Relations | ~800 |
| Other departments | ~300 |
| Total | ~9,500 |

What happens to a seasonal elf:

1. **Hiring (May–September).** Departments send headcount requests to Elf People; Elf People hires against them and signs a contract in ElfHR.
2. **Classroom onboarding (first week of October).** Three days at the Training Hall, run by Elf People. Everyone in that week's group attends together.
3. **Rostering.** ElfHR assigns the elf to a hall or team and a shift. Rosters go to the halls as PDFs.
4. **On the job.** The elf starts work in their hall or team. What happens there is up to the hall or team lead.
5. **Exit (23 December).** The contract ends. The elf gets the exit survey.

Where knowledge lives:

- The Hollow, the internal wiki (2013): ~9,000 pages, run by IT.
- Training slides and handouts from Elf People.
- Whatever each hall and team keeps for itself.

What people say about onboarding:

- "We train four thousand elves in three days. Give me five days and I'll give you elves who are ready." (Elf People)
- "Every October I get strangers, and my best people turn into teachers." (Workshops)
- "It's all in The Hollow. Nobody looks." (IT)

## 4. Who is involved

You can interview any of these people. Ask for them by name or role.

| Person | Role | In one line |
|---|---|---|
| Saga Mistel | Head of Elf People | "We hire, we train, we roster. After that, the halls have them." |
| Bram Tinselwood | Chief Elf of the Workshops | "I don't need elves who've seen a slide. I need elves who can run a station." |
| Halvard Pine | Senior setup technician, Electronics hall (34 seasons) | "You don't learn a soldering station from a page." |
| Mira Tallow | Seasonal elf, fourth season | "Fourth season, fourth first day." |
| Pip Kettleby | Head of IT (runs The Hollow) | "If it isn't in The Hollow, it doesn't exist." |
| Eira Lund | Chair of the Elf Works Council | "Help elves learn. Don't count them." |

Santa is the sponsor and wrote this brief. He gives short answers and sends detail questions to his heads of department.

## 5. What we know in numbers

| Fact | Value | Note |
|---|---|---|
| Seasonal elves, Season 2025 | ~9,500 | ElfHR |
| New to NPE / returning | ~40% / ~60% | ElfHR |
| Permanent elves | ~14,000 | ElfHR |
| Classroom onboarding | 3 days, first week of October | Elf People |
| Onboarding completion | 98% | Elf People: elves who attended all three days |
| Seasonal elves who said onboarding prepared them "well" | 38% | Exit survey |
| Pages in The Hollow | ~9,000 | IT |
| Overtime hours in the halls, 1–15 December | 410,000 | ElfHR |
| Workplace incidents in the halls reported last season | ~190 | Elf People incident log |

Some of these numbers are disputed. Find out who disagrees, and why.

## 6. Data that exists

Synthetic samples of these datasets will be provided. They're realistic, so expect the same problems as the real data.

| Dataset | Owner | Main fields | Sample size | Known problems |
|---|---|---|---|---|
| ElfHR seasonal extract (anonymised) | Elf People | elf_key, department, hall_or_team, role, seasons_worked, previous_hall_or_team, contract_start, contract_end, left_early, onboarding_completed, preferred_language | ~3,000 elves | previous_hall_or_team is often empty; department and hall names aren't consistent; left_early isn't always filled in |
| Onboarding course materials | Elf People | Three-day agenda, slide text and speaker notes | ~120 slides | Last revised in 2022; some slides name systems or rules that have changed |
| The Hollow page index | IT | page_id, title, space, author, owner, created, last_edited, views_last_season; plus the text of ~200 pages | ~9,000 index rows | Many owners have left; duplicate pages; views are concentrated on a few pages |
| Exit survey | Elf People | response_id, department, seasons_worked, prepared_score (1–5), what_helped, what_was_missing | ~2,500 responses | Free-text answers vary in quality; see who answers it |
| Workplace incident log (halls) | Elf People | incident_id, date, hall, equipment, seasons_worked, weeks_since_start, severity, description | ~190 rows | Free-text descriptions; weeks_since_start is sometimes missing |

## 7. Constraints

- The Works Council agreement (see the company context): nothing may track or rank individual elves' productivity, and changes to how shifts are scheduled must be consulted on first. Any change to how elves are rostered or measured needs the Works Council.
- The season is running. Seasonal elves are in the halls until 23 December; nothing may disrupt production before the Night.
- Next season's onboarding is planned over the summer and starts in the first week of October.
- New spending over €50,000 needs the CFO's approval.

## 8. Privacy and safety

- ElfHR records, the exit survey and the incident log are employee personal data. The samples are anonymised. Any use that could identify or assess an individual elf needs the Works Council and Elf People.
- Workplace safety applies in every hall. Halls have machines, hot tools and heavy loads.

## 9. Target outcome

By next October, a new seasonal elf should be able to work without a veteran at their elbow in half the time it takes today, and a returning elf from their first day, without taking more of our veterans' December. And when our long-serving elves retire, what they know shouldn't retire with them.

Santa

Today nobody measures how long it takes an elf to work on their own. Deciding how to measure it, within the Works Council agreement, is part of your job.

## 10. What you're expected to bring to Gate 1

Defined in the event rules: who has the problem, why it matters, your hypothesis, and how you'll measure success. Nothing in this brief tells you which problem to solve first. Choosing is part of the challenge.

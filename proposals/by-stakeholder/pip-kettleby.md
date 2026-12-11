# Proposal for Pip Kettleby

Draft by an AI agent, 11 December 2026. Not reviewed by the team and not put to Pip Kettleby. Profile: [Pip Kettleby](../../knowledge/stakeholders/pip-kettleby.md).

## What Pip Kettleby has at stake

- About 1,400 wiki pages without an owner, no process he could describe for settling conflicting pages, and requests to "fix search" usually with nobody lined up to fix the content (`PIP-01`, `PIP-05`, `PIP-23`). → P-06
- Learning that the floor has no terminals and phones stay in lockers changed how he reads The Hollow's low views (`PIP-04`). → P-05
- LISTA: only two people fully understand it and one retires in March, "That worries me more than most things on my list" (`PIP-06`, `PIP-21`). → P-15
- Every band asks IT to host and support something, against 38 staff and the season freeze (`PIP-14`, `PIP-16`).

## What each band would change for him

No band addresses LISTA ([budget bands](../budget-tiers.md#which-problems-each-band-reaches)). His largest stated worry is outside this proposal.

### Band A, under €50,000

IT hosts one small web app used in one hall's office, inside the data centre, touching no core system. He said such an app does not need the freeze sign-off, and wants to know where it is hosted, who looks after it in January and who owns it afterwards (`PIP-17`, `PIP-18`). Answers carry an owner by role and an expiry date; he called that more than most Hollow pages have, though for trusting a page he asked for a named owner (`PIP-16`, `PIP-05`). Whether a model is used is undecided; if one drafts anything, Helga Vinter wants to see what leaves (`HEL-02`). The Hollow itself does not change. → P-06 in one hall

### Band B, €50,000 to €500,000

The app runs in six halls, prints a page per hall and reads exports from ElfHR, which needs Saga's and the Council's agreement; no shared identifier is known and hall names may differ (`PIP-11`, group). Confirmed answers are published as owned, dated pages in The Hollow in place of stale ones (`PIP-05`). IT gives hosting, support and a security review (`PIP-16`). Devices or licences above €50,000 go to the CFO (`PIP-18`). → P-05, P-06

### Band C, over €500,000

Screens off the floor in every hall, with no map or known inventory of hall terminals to start from (`PIP-08`, `PIP-13`). A language model inside the data centre, where he knows of nothing set up for one; he would not put it on the core systems' servers or size it without someone doing the sizing (`PIP-18`). Changes to ElfHR and FORGE: a FORGE change going live from 1 December needs his and Mrs. Claus's sign-off (company §6), and neither he nor Saga could say who changes the ElfHR rule (`PIP-10`, `PIP-19`, `SAG-16`). → P-05, P-06 at scale

## What it would ask of Pip Kettleby

| What we would ask | Band | What he has said |
| --- | --- | --- |
| A place to host the app, inside the data centre | A, B, C | Normal in principle; no place promised (`PIP-18`). By his account, hosting outside needs Helga's written approval (`PIP-20`, group) |
| A named owner and support arrangement after January | A, B, C | Wants both in writing before saying yes (`PIP-18`) |
| Logins through the normal setup | A, B, C | Listed for any new tool (`PIP-20`) |
| A security review and logs | B, C | Wants logs (`PIP-16`), but could not say what they record by default or for how long (`PIP-28`) |
| Publishing owned, dated pages in The Hollow | B, C | IT runs the wiki; anyone with a login can edit most pages; nobody has checked which are correct (`PIP-05`, `PIP-27`) |
| Sizing and hosting a model, and hall screens | C | Knows of nothing set up; would not size it without someone doing the sizing (`PIP-18`) |
| People | A, B, C | 38 staff, 4 seasonal; January to September quieter (`PIP-14`, `PIP-18`) |

## Where it meets their conditions, and where it does not

- Runs beside the core systems, data in the data centre (`PIP-14`, `PIP-24`): bands A and B hold this. Band C changes ElfHR and FORGE. The FORGE change falls under the freeze (company §6); ElfHR is outside it (`PIP-10`), but a rostering change goes to the Council (brief §7).
- The freeze: he read it two ways for two designs. A hall-office app touching no core system does not need the sign-off (`PIP-17`); for a page reachable from elves' phones, the freeze and his headcount were his most likely reasons to refuse (`PIP-16`). Band A is the first kind; band B adds support for six halls in the same months.
- Hosting: by his account Helga's call as much as his (`PIP-20`, group); Helga reads her remit as family data and would want to look at anything that leaves (`HEL-01`, `HEL-02`).
- Logs (`PIP-16`) against Eira's conditions: she would take to the Council only a log holding nothing that points to an elf, kept briefly, for security only (`EIR-18`). His log design would need to meet hers.
- An outside model is "the real question" (`PIP-17`), and he cannot promise Hollow pages hold nothing sensitive. Bands A and B do not depend on a model; band C lists one inside the data centre.

## How Pip Kettleby would know it worked

What he said IT would need before trusting a page is a named owner who is still here and a date they confirmed it (`PIP-05`), and he wants content fixed, not just search (`PIP-23`).

- Band A: by the end of 2027, the share of one hall's answers with an owner role and an in-date review. Nothing about The Hollow.
- Band B: how many stale Hollow pages were replaced by owned, dated ones. Not whether the other pages are right: his audit did not test accuracy (`PIP-01`).
- Band C: whether screens are used cannot be shown before they exist.

## Their part in approving it

Outside reachability is his decision as owner of IT security (`PIP-15`, company §4); he calls hosting Helga's call as much as his (`PIP-20`, group); and he co-signs the freeze with Mrs. Claus (company §6). Capacity case: band A asks hosting and an owner; band B adds support and security review for six halls; band C adds hardware and a model. The team's estimates of build effort (35 to 50, 250 to 450 and more than 900 person-days) leave out IT's share, which nobody has been asked to estimate, and which budget pays is unknown: IT's budget is "spoken for" (`PIP-25`, group), and he has no rule for who pays in a second season and named Edwin (`PIP-26`; `EDW-01`; [estimates](../budget-tiers.md#how-the-estimates-were-made)). He would quote no time without a design (`PIP-14`). By the team's reading, a build could happen in his quieter months before the February 2027 budget, but nothing would be observed on a floor until October 2027 ([timing](../budget-tiers.md#timing-against-the-february-budget)).

## How we would put it to them

One version we are discussing is a small web application used in one hall's office, inside the North Pole data centre, connected to no core system. It holds answers to newcomers' common questions, each with an owner by role and an expiry date, and prints them as sheets and cards. It holds nothing about any elf. A larger version would run in all six halls, read exports from ElfHR, and publish its confirmed answers as owned, dated pages in The Hollow. Whether it uses a language model is not decided. What would IT need in writing, and from whom, before taking it on?

## Before we could put this to them

- What hosting and supporting a small app would cost IT, in its first and second season, and from which budget (`PIP-26`).
- Whether a freeze sign-off is needed, design by design.
- What a security log would hold by default, which he could not say (`PIP-28`).
- Who in IT could own it after January.

See [open questions for Pip Kettleby](../../knowledge/open-questions.md#pip-kettleby).

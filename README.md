# hackathon_v2

Candy Cane Crew's work on **Challenge F, "Elf onboarding and knowledge"**, in the Winter AI Hackathon. North Pole Enterprises wants seasonal elves to learn their jobs safely and sooner, and wants what its veterans know to survive their retirement. The organisers' challenge pack is [`AI Hackathon vol 2 — Santa's AI Pod Challenge.pdf`](<AI Hackathon vol 2 — Santa's AI Pod Challenge.pdf>).

## Where we are

- **Evidence: merged.** 80 chat sessions with 13 people, and the team's counts from the organisers' synthetic datasets (`DAT-01` to `DAT-18`), are in one table of findings (347 rows), each with its source and its limit. [Knowledge base](knowledge/README.md)
- **Problems: formulated.** Fifteen problems, `P-01` to `P-15`, each with how strong its evidence is. [Problems](knowledge/problems.md)
- **Stakeholders: profiled.** One profile per person, and a list of the people nobody has heard. [Profiles](knowledge/stakeholders/README.md)
- **Gate 1 documents: Bench Guide v3.2.** The business statement and technical solution overview at the root were proposed by Oleg Kuts on 14 December 2026 and drafted by an AI agent. The team has not reviewed them; they are not a team decision.
- **Prototype: Картки станцій (station cards).** A one-file working app built from the team's mockups of 14 December 2026, with screen captures, a data model and priority 1 requirements. Draft, not reviewed by the team, invented data. [Prototype](prototype/README.md)
- **Reviews.** AI review rounds of the Gate 1 versions and the problem coverage. Not reviewed by the team. [Reviews](review/README.md)

## What we deliver

- **Gate 1, Monday 14 December 2026, 18:00 Kyiv:** a business statement and a technical solution overview. Current drafts: [`business-statement.md`](business-statement.md) and [`technical-solution-overview.md`](technical-solution-overview.md), with [`appendices.md`](appendices.md).
- **Final:** a live end-to-end demonstration.

## Finding your way

| Path | What is in it |
| --- | --- |
| [`business-statement.md`](business-statement.md) | Gate 1 business statement draft (Bench Guide v3.2). |
| [`technical-solution-overview.md`](technical-solution-overview.md) | Gate 1 technical solution overview draft (Bench Guide v3.2). |
| [`appendices.md`](appendices.md) | Appendices to both Gate 1 documents: where each figure comes from, blocking open questions, and every cited finding. |
| [`knowledge/`](knowledge/README.md) | Findings, sessions, problems, open questions, constraints, numbers, glossary, stakeholder profiles. No solutions. |
| [`prototype/`](prototype/README.md) | The station-cards demo app ([`app/index.html`](prototype/app/index.html)), screen captures, data model (`domain-schema.sql`, `domain-schema.png`), priority 1 business requirements, and the unadopted 10 December Gate 1 pack. |
| [`review/`](review/README.md) | Review rounds and audits of the Gate 1 material. |
| [`sample_data/`](sample_data/) | The organisers' synthetic sample datasets (CSV), counted in the `DAT` findings. |

Earlier folders (`sources/`, `proposals/`, `process/`, `gate-1/`, `gate-1-candidates/` and the older prototypes) were removed from the tree and remain in Git history.

How to navigate and edit the repo, for people and for agents: [AGENTS.md](AGENTS.md).

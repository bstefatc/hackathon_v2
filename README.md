# hackathon_v2

Candy Cane Crew's work on **Challenge F, "Elf onboarding and knowledge"**, in the Winter AI Hackathon. North Pole Enterprises wants seasonal elves to learn their jobs safely and sooner, and wants what its veterans know to survive their retirement. The organisers' challenge pack is [`docs/AI Hackathon vol 2 — Santa's AI Pod Challenge.pdf`](<docs/AI Hackathon vol 2 — Santa's AI Pod Challenge.pdf>).

## Where we are

- **Evidence: merged.** 80 chat sessions with 13 people, and the team's counts from the organisers' synthetic datasets (`DAT-01` to `DAT-18`), are in one table of findings (347 rows), each with its source and its limit. [Knowledge base](docs/knowledge/README.md)
- **Problems: formulated.** Fifteen problems, `P-01` to `P-15`, each with how strong its evidence is. [Problems](docs/knowledge/problems.md)
- **Stakeholders: profiled.** One profile per person, and a list of the people nobody has heard. [Profiles](docs/knowledge/stakeholders/README.md)
- **Gate 1 documents: Bench Guide v3.2.** The business statement and technical solution overview in `docs/` were proposed by Oleg Kuts on 14 December 2026 and drafted by an AI agent. The team has reviewed and adopted them ([`docs/decisions.md`](docs/decisions.md) D-02, 17 December 2026).
- **Requirements and stories: adopted.** A requirements baseline and 87 user stories in 11 epics, each with its readiness, reviewed and adopted by the team ([`docs/decisions.md`](docs/decisions.md) D-04, 17 December 2026). [Requirements](docs/requirements.md), [stories](docs/stories/README.md)
- **Station Cards app: working.** A FastAPI and React demo with invented data, with its own tests and a separate QA suite. [How to run it](app/README.md)
- **Prototype: Картки станцій (station cards).** A one-file draft built from the team's mockups of 14 December 2026, with screen captures and a data model. Reviewed and adopted by the team ([`docs/decisions.md`](docs/decisions.md) D-03, 17 December 2026), invented data. [Prototype](docs/prototype/README.md)

## From interview to app

`stakeholder-interview -> requirements -> stories -> /entry -> /qa -> app`

[HARNESS.md](HARNESS.md) explains `/entry` and `/qa`: how AI agents build and test a story, what checks them, and measured results.

| Step | Done with | Result |
| --- | --- | --- |
| Interview | [`stakeholder-interview`](.claude/skills/stakeholder-interview/SKILL.md) | Transcripts and challenges. Findings from the interviews held so far are in [`docs/knowledge/`](docs/knowledge/README.md). |
| Requirements | drafted from the knowledge base | [`docs/requirements.md`](docs/requirements.md) |
| Stories | [`requirements-to-stories`](.claude/skills/requirements-to-stories/SKILL.md) | [`docs/stories/`](docs/stories/README.md) |
| Build | [`/entry`](.agents/skills/entry/SKILL.md) | Code and dev tests in [`app/`](app/README.md) |
| QA | [`/qa`](.agents/skills/qa/SKILL.md) | [`docs/test-cases/`](docs/test-cases/README.md) and Playwright tests in [`app/tests/`](app/tests/) |

## What we deliver

- **Gate 1, Monday 14 December 2026, 18:00 Kyiv:** a business statement and a technical solution overview. Current drafts: [`docs/business-statement.md`](docs/business-statement.md) and [`docs/technical-solution-overview.md`](docs/technical-solution-overview.md), with [`docs/appendices.md`](docs/appendices.md).
- **Final:** a live end-to-end demonstration.

## Finding your way

| Path | What is in it |
| --- | --- |
| [`docs/business-statement.md`](docs/business-statement.md) | Gate 1 business statement draft (Bench Guide v3.2). |
| [`docs/technical-solution-overview.md`](docs/technical-solution-overview.md) | Gate 1 technical solution overview draft (Bench Guide v3.2). |
| [`docs/appendices.md`](docs/appendices.md) | Appendices to both Gate 1 documents: where each figure comes from, blocking open questions, and every cited finding. |
| [`docs/knowledge/`](docs/knowledge/README.md) | Findings, sessions, problems, open questions, constraints, numbers, glossary, stakeholder profiles. No solutions. |
| [`docs/prototype/`](docs/prototype/README.md) | The station-cards demo app ([`docs/prototype/app/index.html`](docs/prototype/app/index.html)), screen captures, data model (`docs/prototype/domain-schema.sql`, `docs/prototype/domain-schema.png`), and the Gate 1 pack, rewritten on 15 December 2026 and adopted on 17 December 2026 ([`docs/decisions.md`](docs/decisions.md) D-03). |
| [`docs/sample_data/`](docs/sample_data/) | The organisers' synthetic sample datasets (CSV), counted in the `DAT` findings. |

Earlier folders (`sources/` (in Git at `09446be`), `proposals/` (in Git at `09446be`), `process/` (in Git at `09446be`), `gate-1/` (in Git at `09446be`), `gate-1-candidates/` (in Git at `09446be`) and the older prototypes) were removed from the tree and remain in Git history.

How to navigate and edit the repo, for people and for agents: [AGENTS.md](AGENTS.md).

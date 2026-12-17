# Working in this repo

Candy Cane Crew's repo for Challenge F, "Elf onboarding and knowledge", at North Pole Enterprises (NPE). The team interviews simulated stakeholders in a web chat, then submits a business statement and a technical solution overview, then demos a working solution. This file tells an agent or a teammate where things are and how to change them.

**The team has chosen its solution** ([`docs/decisions.md`](docs/decisions.md), 17 December 2026). The team has merged its evidence, formulated the problems and profiled the stakeholders. The two Gate 1 documents in `docs/` are Bench Guide v3.2, proposed by Oleg Kuts on 14 December 2026 and drafted by an AI agent; the team has reviewed them and adopted them (D-02). The prototype in `docs/prototype/` is a draft built from the team's mockups, also reviewed by the team and adopted with its Gate 1 pack (D-03). The requirements baseline `docs/requirements.md` is adopted too (D-04).

## Where things are

| Path | Holds | May you edit it? |
| --- | --- | --- |
| [`docs/business-statement.md`](docs/business-statement.md), [`docs/technical-solution-overview.md`](docs/technical-solution-overview.md) | The two Gate 1 documents due Monday 14 December 2026, 18:00 Kyiv. Current drafts: Bench Guide v3.2. | Yes. When the team decides, record the decision in `docs/decisions.md` and replace the status line of both documents. |
| [`docs/decisions.md`](docs/decisions.md) | Decisions the team has made, each with its date. | Yes, to record a decision the team made. |
| [`docs/knowledge/`](docs/knowledge/README.md) | What the team knows: the findings table, problems, open questions, constraints, numbers, glossary, stakeholder profiles. No solutions. | Yes, by the rules in its README. |
| [`HARNESS.md`](HARNESS.md) | Overview of the development harness: `/entry`, `/qa`, `/archive`, their gates, prerequisites and measured results. | Yes. |
| [`app/`](app/README.md) | The Station Cards app. `app/tests/` is its separate QA suite. | Yes. |
| [`docs/stories/`](docs/stories/README.md) | User stories `US-X.Y` by epic, with their readiness, from [`docs/requirements.md`](docs/requirements.md). | Yes. |
| [`docs/project-conventions.md`](docs/project-conventions.md) | Stack, run contract and rules for every feature of `app/`. | Yes. |
| [`docs/prototype/`](docs/prototype/README.md) | The station-cards demo app, its screen captures, data model, priority 1 business requirements, and the Gate 1 pack, rewritten on 15 December 2026 to match the prototype (adopted 17 December 2026, D-03). | Yes. |
| [`docs/organisers/`](docs/organisers/) | The organisers' welcome page (with the chat's "How this chat works" guide), company context and Challenge F brief, verbatim as captured on 10 December 2026. Cited as `welcome`, `company §n`, `brief §n`. Restored on 16 December 2026 from Git `09446be:sources/organisers/`. | No. |
| `docs/transcripts/` | Interview sessions run with the `stakeholder-interview` skill from 16 December 2026 on: `session-NN.md`, each holding the verbatim transcript, the challenges found and the next plan. The skill reads only these files, `docs/organisers/` and the challenge PDF, not `docs/knowledge/`. Older transcripts are in Git at `09446be`, under `sources/transcripts/`. | Add only. Never edit a saved transcript. |
| [`docs/sample_data/`](docs/sample_data/) | The organisers' synthetic sample datasets, counted in the `DAT` findings. | No. |
| `docs/AI Hackathon vol 2 — Santa's AI Pod Challenge.pdf` | The organisers' challenge pack. | No. |

Removed from the tree on 14 December 2026 and kept in Git at commit `09446be`: `sources/` (in Git at `09446be`) (the interview transcripts, verbatim; the organisers' documents are back in `docs/organisers/`), `proposals/` (in Git at `09446be`), `process/` (in Git at `09446be`) (interviewing guide, deliverables, `check.py` (in Git at `09446be`), `sample_data_stats.py` (in Git at `09446be`), `chat_to_transcript.py` (in Git at `09446be`)), `gate-1/` (in Git at `09446be`), `gate-1-candidates/` (in Git at `09446be`), `monday-14-docs/` (in Git at `09446be`) and the older prototypes. Read one with `git show 09446be:<path>`, for example `git show 09446be:sources/transcripts/14-december-afternoon-checks.md`.

## Read this first, by task

| You want to | Start with |
| --- | --- |
| Know what a stakeholder said | Their profile in [`docs/knowledge/stakeholders/`](docs/knowledge/stakeholders/README.md), then their rows in [`docs/knowledge/findings.csv`](docs/knowledge/findings.csv) (filter by Stakeholder). |
| Know what is wrong at NPE | [`docs/knowledge/problems.md`](docs/knowledge/problems.md): `P-01` to `P-15`, each with how strong its evidence is. |
| Check whether an idea is allowed | [`docs/knowledge/constraints.md`](docs/knowledge/constraints.md): who must approve what, and the conditions each person stated. |
| Quote a number | [`docs/knowledge/numbers.md`](docs/knowledge/numbers.md): what each figure counts and who disputes it. |
| Work on the Gate 1 documents | [`docs/business-statement.md`](docs/business-statement.md) and [`docs/technical-solution-overview.md`](docs/technical-solution-overview.md). |
| Build a story into `app/`, or test it | [`HARNESS.md`](HARNESS.md), then the story in [`docs/stories/`](docs/stories/README.md). |
| Work on the demo | [`docs/prototype/README.md`](docs/prototype/README.md), then [`docs/prototype/app/README.md`](docs/prototype/app/README.md). |
| Prepare a live-chat question | [`docs/knowledge/open-questions.md`](docs/knowledge/open-questions.md). The interviewing guide is in Git: `git show 09446be:process/interviewing.md`. |
| Record a new answer | The checklist in [`docs/knowledge/README.md`](docs/knowledge/README.md#changing-this-folder). |

## Rules

1. **One fact, one place.** A fact about NPE lives in one row of `docs/knowledge/findings.csv` or one section of an organisers' document. Every other file cites it by ID, like `(HAL-03)` or `(brief §7)`, and does not restate it at length. Before adding a file, a list or a table, check that none of the existing ones already holds that kind of thing. The repo was reorganised on 11 December 2026 because three parallel evidence bases had grown; do not start a fourth.
2. **Evidence and proposals stay apart.** `docs/knowledge/` says what was heard and how sure we are. The Gate 1 documents and `docs/prototype/` say what we might do. A proposal never becomes evidence, and a file in `docs/knowledge/` never recommends.
3. **Keep the limit with the claim.** Each finding has a "Scope or limitation" cell. If you quote the finding, carry the limit that changes its meaning: one person, an estimate, a question that carried the answer, a group round, a later contradiction.
4. **Grade before you lean.** Before a proposal relies on a claim, check its strength grade in `docs/knowledge/problems.md`, or grade it with the eleven grades in `docs/knowledge/README.md`. `Withdrawn`, `Conflicting` and `Not accepted` claims cannot carry a proposal.
5. **Nothing is approved.** No stakeholder has approved anything. They stated conditions. Write "Eira Lund said the Council would need", never "the Council approved". Words such as "validated", "confirmed" and "recommended" need a finding ID or a dated team decision behind them.
6. **Confidences stay out.** Halvard Pine told the team something about himself in confidence and asked that it stay out of write-ups (`HAL-43`). It is in a verbatim transcript and must not be repeated, summarised or hinted at anywhere else. Use only the hall-level facts he stated openly. Treat any similar request the same way.
7. **Team decisions are recorded in one place.** When the team decides something, write the decision and its date in [`docs/decisions.md`](docs/decisions.md). Until a decision is written there, it has not been made.
8. **Say who wrote it.** A new proposal or prototype file starts with a status line: author, date, reviewed by the team or not.
9. **Check IDs and links.** The checker `process/check.py` (in Git at `09446be`) was removed with `process/` (in Git at `09446be`). Until it is restored (`git show 09446be:process/check.py`), check by hand that every cited finding ID exists and is not absorbed, that every `P-nn` and `OQ-nn` has a heading, and that every link resolves. No checker can tell whether a row supports the sentence that cites it. That check is yours.

## IDs

| Pattern | Means | Defined in |
| --- | --- | --- |
| `HAL-03`, `SAG-40`, ... | A finding: one claim by one speaker. `DAT-01` and on are the team's counts from the organisers' synthetic sample datasets. Prefixes are listed in `docs/knowledge/README.md`. | `docs/knowledge/findings.csv` |
| `HAL-1`, `ROUND-2`, ... | A chat session. One digit, or a name. `DATA-ELFHR` and the other `DATA-*` keys are the organisers' sample datasets, counted by the team. | `docs/knowledge/sessions.csv` |
| `T07` | The seventh answer in a session. | the transcript (in Git at `09446be`, under `sources/transcripts/`) |
| `P-07` | A problem. The number is a position along a seasonal elf's path, not a priority. | `docs/knowledge/problems.md` |
| `OQ-12` | An open question. | `docs/knowledge/open-questions.md` |
| `brief §7`, `company §6` | A section of an organisers' document. | the challenge PDF; the markdown copies are in [`docs/organisers/`](docs/organisers/) |
| `SD-07` | A figure computed from the organisers' sample data, cited by the Gate 1 proposals. The findings from the same files are the `DAT` rows; `docs/knowledge/numbers.md` maps each `DAT` row to its `SD` rows. Which of the two registers the team keeps is not decided. | `docs/knowledge/numbers.md` |

IDs are never reused. A finding merged into another keeps its old ID in the kept row's `Absorbed IDs` cell; cite the kept ID.

Older IDs are retired: challenges `C1` to `C17`, review questions `Q-01` to `Q-12`, ledger claims `C-01` to `C-29`. They survive only where they help someone find an old file in Git history: the "Formerly" lines and mapping tables in `docs/knowledge/problems.md`, and the 10 December pack as written, in Git at `15161b1:prototype/gate-1-pack.md`. Do not use them in new text.

## Before talking to the stakeholder chat

The chat is shared by the team and read by the organisers, and each conversation has a turn limit. Do not post in it unless the person you are working for asked you to in this session. Check `docs/knowledge/sessions.csv` and the team's conversation list for what was already asked, and pick questions from `docs/knowledge/open-questions.md`.

## Pulling from GitLab

The remote is HTTPS and git asks for a password with no terminal to answer it. Pull with `glab` as the credential helper, for that command only:

```
git -c credential.helper= -c credential.helper='!glab auth git-credential' pull origin develop
```

Plain `git pull` failed on this machine with `could not read Password`. `glab` only talks to the API, so it cannot fetch git objects itself; it works here only as the credential helper.

## History

The layout before 11 December 2026 (`findings/` (in Git at `816b10b`), `evidence/` (in Git at `816b10b`), `docs/`) is in Git at commit `1c5ad16`. The layout before 14 December 2026 (`sources/` (in Git at `09446be`), `proposals/` (in Git at `09446be`), `process/` (in Git at `09446be`), `gate-1/` (in Git at `09446be`), `gate-1-candidates/` (in Git at `09446be`)) is in Git at commit `09446be`. `git show <commit>:<path>` prints an old file.

## Agent skills

### Issue tracker

Issues and specs are local markdown files under `.scratch/<feature>/`. See `docs/agents/issue-tracker.md`.

### Triage labels

The five default roles, written on each issue's `Status:` line. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context, using the existing `docs/knowledge/glossary.md`. See `docs/agents/domain.md`.

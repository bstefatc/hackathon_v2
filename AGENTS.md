# Working in this repo

Candy Cane Crew's repo for Challenge F, "Elf onboarding and knowledge", at North Pole Enterprises (NPE). The team interviews simulated stakeholders in a web chat, then submits a business statement and a technical solution overview, then demos a working solution. This file tells an agent or a teammate where things are and how to change them.

**No solution has been chosen.** The team has merged its evidence, formulated the problems and profiled the stakeholders. Everything under `proposals/` is an unreviewed draft. The two Gate 1 documents in `gate-1/` are AI drafts of 13 December 2026, written from one of those proposals; the team has not reviewed or signed them off.

## Where things are

| Folder | Holds | May you edit it? |
| --- | --- | --- |
| [`sources/`](sources/README.md) | The organisers' documents and the interview transcripts, verbatim. | No. Add new captures; never change one. |
| [`knowledge/`](knowledge/README.md) | What the team knows: the findings table, problems, open questions, constraints, numbers, glossary, stakeholder profiles. No solutions. | Yes, by the rules in its README. |
| [`proposals/`](proposals/README.md) | What the team might propose: budget tiers, one proposal per stakeholder, a teammate's Station Coverage Hub proposal, a digest of earlier ideas. None adopted by the team. | Yes. |
| [`gate-1-candidates/`](gate-1-candidates/README.md) | Full Gate 1 packages (business statement + technical overview) proposed by individual teammates, one folder each. None is a team decision. | Yes, your own folder only. |
| `gate-1/` | Drafts of the two documents due Monday 14 December 2026, 18:00 Kyiv: the business statement and the technical solution overview. AI agents wrote them on 13 December 2026 from [`proposals/gate-1-hub-proposal.md`](proposals/gate-1-hub-proposal.md). The team has not reviewed or signed them off. | Yes. When the team decides, record the decision in `proposals/README.md` and replace the status line of both documents. |
| [`process/`](process/interviewing.md) | How the team works: how to run a chat interview and record it, how agents post approved questions, what must be delivered and when. Also the two scripts: `check.py` checks every cited ID and every link, and `chat_to_transcript.py` turns raw chat captures into a transcript file. | Yes. |

## Read this first, by task

| You want to | Start with |
| --- | --- |
| Know what a stakeholder said | Their profile in [`knowledge/stakeholders/`](knowledge/stakeholders/README.md), then their rows in [`knowledge/findings.csv`](knowledge/findings.csv) (filter by Stakeholder). |
| Know what is wrong at NPE | [`knowledge/problems.md`](knowledge/problems.md): `P-01` to `P-15`, each with how strong its evidence is. |
| Check whether an idea is allowed | [`knowledge/constraints.md`](knowledge/constraints.md): who must approve what, and the conditions each person stated. |
| Quote a number | [`knowledge/numbers.md`](knowledge/numbers.md): what each figure counts and who disputes it. |
| Work on the proposal | [`proposals/README.md`](proposals/README.md), then [`proposals/budget-tiers.md`](proposals/budget-tiers.md). |
| Prepare a live-chat question | [`knowledge/open-questions.md`](knowledge/open-questions.md), then [`process/interviewing.md`](process/interviewing.md). |
| Record a new answer | [`process/interviewing.md`](process/interviewing.md#5-how-to-record-an-answer) and the checklist in [`knowledge/README.md`](knowledge/README.md#changing-this-folder). |
| Know what is due and when | [`process/deliverables.md`](process/deliverables.md). |
| Use the Claude Code skills to analyse inputs or draft documents | [`process/claude-skills.md`](process/claude-skills.md). |
| Continue the app build or the demo from a new session | [`process/prompts/README.md`](process/prompts/README.md): prompts to paste into Claude Code. Read [`review/gate-1-priority-coverage.md`](review/gate-1-priority-coverage.md) first. |

## Rules

1. **One fact, one place.** A fact about NPE lives in one row of `knowledge/findings.csv` or one section of an organisers' document. Every other file cites it by ID, like `(HAL-03)` or `(brief §7)`, and does not restate it at length. Before adding a file, a list or a table, check that none of the existing ones already holds that kind of thing. The repo was reorganised on 11 December 2026 because three parallel evidence bases had grown; do not start a fourth.
2. **Evidence and proposals stay apart.** `knowledge/` says what was heard and how sure we are. `proposals/` says what we might do. A proposal never becomes evidence, and a file in `knowledge/` never recommends.
3. **Keep the limit with the claim.** Each finding has a "Scope or limitation" cell. If you quote the finding, carry the limit that changes its meaning: one person, an estimate, a question that carried the answer, a group round, a later contradiction.
4. **Grade before you lean.** Before a proposal relies on a claim, check its strength grade in `problems.md`, or grade it with the eleven grades in `knowledge/README.md`. `Withdrawn`, `Conflicting` and `Not accepted` claims cannot carry a proposal.
5. **Nothing is approved.** No stakeholder has approved anything. They stated conditions. Write "Eira Lund said the Council would need", never "the Council approved". Words such as "validated", "confirmed" and "recommended" need a finding ID or a dated team decision behind them.
6. **Confidences stay out.** Halvard Pine told the team something about himself in confidence and asked that it stay out of write-ups (`HAL-43`). It is in a verbatim transcript and must not be repeated, summarised or hinted at anywhere else. Use only the hall-level facts he stated openly. Treat any similar request the same way.
7. **Team decisions are recorded where they apply.** When the team decides something about the proposal, write the decision and its date in `proposals/README.md`. Until a decision is written there, it has not been made.
8. **Say who wrote it.** A new proposal file starts with a status line: author, date, reviewed by the team or not.
9. **Run the checker.** `python process/check.py` must pass before a commit. It fails on a finding ID that does not exist or was merged into another row (in markdown and inside the table's own cells), on a `P-nn` or `OQ-nn` with no heading, on a broken link or anchor, and on a findings or sessions row that breaks the table's rules. It cannot tell whether a row supports the sentence that cites it. That check is yours.

## IDs

| Pattern | Means | Defined in |
| --- | --- | --- |
| `HAL-03`, `SAG-40`, ... | A finding: one claim by one speaker. `DAT-01` and on are the team's counts from the organisers' synthetic sample datasets. Prefixes are listed in `knowledge/README.md`. | `knowledge/findings.csv` |
| `HAL-1`, `ROUND-2`, ... | A chat session. One digit, or a name. `DATA-ELFHR` and the other `DATA-*` keys are the organisers' sample datasets, counted by the team. | `knowledge/sessions.csv` |
| `T07` | The seventh answer in a session. | the transcript |
| `P-07` | A problem. The number is a position along a seasonal elf's path, not a priority. | `knowledge/problems.md` |
| `OQ-12` | An open question. | `knowledge/open-questions.md` |
| `brief §7`, `company §6` | A section of an organisers' document. | `sources/organisers/` |
| `SD-07` | A figure computed from the organisers' sample data, cited by the Gate 1 proposals. The findings from the same files are the `DAT` rows; `knowledge/numbers.md` maps each `DAT` row to its `SD` rows. Which of the two registers the team keeps is not decided. | `knowledge/numbers.md` |

IDs are never reused. A finding merged into another keeps its old ID in the kept row's `Absorbed IDs` cell; cite the kept ID.

Older IDs are retired: challenges `C1` to `C17`, review questions `Q-01` to `Q-12`, ledger claims `C-01` to `C-29`. They survive only where they help someone find an old file in Git history: the "Formerly" lines and mapping tables in `problems.md`, the "Where it came from" lines in `proposals/earlier-options.md`, and `proposals/station-coverage-hub.md`, a teammate's document kept as written. Do not use them in new text.

## Before talking to the stakeholder chat

The chat is shared by the team and read by the organisers, and each conversation has a turn limit. Do not post in it unless the person you are working for asked you to in this session. Check `knowledge/sessions.csv` and the team's conversation list for what was already asked, pick questions from `knowledge/open-questions.md`, and follow `process/interviewing.md`.

## History

The layout before 11 December 2026 (`findings/`, `evidence/`, `docs/`) is in Git at commit `1c5ad16`. `git show 1c5ad16:docs/solution-options.md` prints an old file. One old document is kept in the tree because it is a teammate's own proposal: [`proposals/station-coverage-hub.md`](proposals/station-coverage-hub.md). The two Gate 1 drafts written for an earlier idea, the First-Morning Pack, were removed on 11 December 2026 because the team had not adopted them; they are at the same commit as `gate-1/business-statement.md` and `gate-1/technical-solution-overview.md`, and [`proposals/earlier-options.md`](proposals/earlier-options.md) digests what they proposed.

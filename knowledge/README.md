# Knowledge base

Everything the team knows about North Pole Enterprises and Challenge F, in one place. Nothing here proposes a solution. Proposals (the Gate 1 documents at the repo root and [`../prototype/`](../prototype/README.md)) cite this folder.

| File | What it answers |
| --- | --- |
| [`findings.csv`](findings.csv) | What did each person say, in which conversation, and what does that statement not establish? One row per claim. Every other file cites these rows by ID. |
| [`sessions.csv`](sessions.csv) | Which conversations were held, with whom, what the person was shown, and where the transcript is. Also one row per organisers' sample dataset the team has counted (see [Datasets](#datasets)). |
| [`topics.csv`](topics.csv) | The 14 values allowed in the Topic column and what each covers. |
| [`problems.md`](problems.md) | Which business problems does the evidence show, for whom, and how sure are we? `P-nn`. |
| [`open-questions.md`](open-questions.md) | What do we still not know, and whom do we ask in the live chat? `OQ-nn`. |
| [`constraints.md`](constraints.md) | Which dates, approvals, rules and stated conditions bind any proposal? |
| [`numbers.md`](numbers.md) | Which figures may we quote, what does each count, and who disputes it? |
| [`glossary.md`](glossary.md) | NPE's terms, their plain-industry equivalents, and the words this folder uses in a fixed sense. |
| [`stakeholders/`](stakeholders/README.md) | One profile per person: what they own, what they see going wrong, what they refuse, what they need to see. |

The verbatim material these files rest on (the organisers' documents and the interview transcripts) was in `sources/` (in Git at `09446be`), removed from the tree on 14 December 2026; read it with `git show 09446be:sources/README.md`.

## The findings table

`findings.csv` is the spine. A finding is one shareable claim by one speaker. Its ID never changes and is never reused.

| Column | Rule |
| --- | --- |
| Finding ID | Speaker prefix and a two-digit number: `HAL` Halvard Pine, `SAG` Saga Mistel, `MIR` Mira Tallow, `BRA` Bram Tinselwood, `PIP` Pip Kettleby, `EIR` Eira Lund, `SAN` Santa, `TOV` Tove Ambersmith, `MRS` Mrs. Claus, `EDW` Edwin Ledgerwood, `HEL` Helga Vinter, `JUN` Juno Brightwater, `GRE` Greta Nordberg, `HST` the chat's host, `DAT` the team's own count from an organisers' sample dataset (see [Datasets](#datasets)). A new row takes the next free number for its prefix. |
| Stakeholder | The speaker. One row never mixes two speakers. `DAT` rows say `Organisers' sample data`. |
| Topic | One value from `topics.csv`. |
| Signal | A rough filter: `core_problem`, `hard_constraint`, `measurement_trap`, `process_context` or `missing_data_gap`. It was assigned by an agent and is a search aid, not evidence. |
| Finding | What the person said or saw, in the team's words, with short quotes where the wording matters. No advice and no conclusions of ours. |
| Evidence basis | How the speaker knows it. See the list below. |
| Scope or limitation | What the statement cannot establish: one person, one shift, an estimate, a question that carried the answer, a later contradiction. This cell matters as much as the Finding cell. Quote a finding without its limit and you have overstated it. |
| Session, Answer turns | Where it was said. `ROUND-2` with `T31` is the reply to question 31 of that conversation. Session keys are in `sessions.csv`. For a `DATA-*` session the turn is the section label (`A1` to `E4`) in the output of `process/sample_data_stats.py` (in Git at `09446be`; not in this tree). |
| Also said in | Other sessions and turns where the same speaker said the same thing. Filled when a later repeat was merged into this row. |
| Absorbed IDs | IDs of rows merged into this one. An absorbed ID is retired: cite the kept ID. |

Evidence basis values:

| Value | The speaker... |
| --- | --- |
| Observation | saw or did it themselves. |
| Reported record | is quoting a record or count they hold. |
| Reported aggregate | is quoting a total someone else compiled. |
| Reported precedent | is recalling a past case. |
| Process account | is describing how something is done, as far as they know. |
| Estimate | is giving a number they did not measure. |
| Preference | is saying what they would like. |
| Stakeholder judgment | is giving a professional opinion. |
| Council position | is stating a Works Council condition. This is Eira Lund's account unless the row says the Council decided it. |
| Sponsor criterion | is Santa saying what would persuade him. |
| Operational constraint | is saying what cannot be done, and when. |
| Evidence gap | could not say. The row records that the person who should know does not. |
| Host guidance | is the chat's host answering out of character. |
| Team measurement | is the team itself, counting an organisers' sample dataset with `process/sample_data_stats.py` (in Git at `09446be`; not in this tree). Used only on `DAT` rows. Nobody at NPE gave the figure. |

## How strong a claim is

A single finding is one person's statement. Before a proposal leans on a claim, grade the claim with these eleven grades. `problems.md` carries a grade for each claim it makes.

| Grade | Meaning |
| --- | --- |
| Organisers' document | Stated in the brief, the company context or the welcome page. |
| Repeated | The same person said it in at least two separate conversations, at least once alone, without the question carrying it. |
| Two people | Two people said it in separate conversations, neither prompted. |
| Once, alone | One person, one conversation. |
| Group only | Heard only in a conversation with several speakers, where a later speaker can echo an earlier one. |
| Unknown, twice | The person who should know said twice that they do not. |
| Never asked | A draft assumes it and nobody was asked. |
| Withdrawn | Not confirmed when asked again. |
| Conflicting | The same person gave two accounts that do not agree. |
| Not accepted | A design was put to the person who must agree, and they did not accept it as described. |
| Measured in sample | The team counted it from the organisers' synthetic sample datasets (`DAT` rows), under a definition the row states. The data are synthetic: the count shows what the sample holds and that a figure can be produced from data of that shape, not what is true at NPE. |

A sample count does not raise or lower a stakeholder's grade. Where a `DAT` row reproduces, qualifies or does not reproduce a stakeholder's figure, the strength cell keeps the stakeholder's grade and adds the `DAT` row with what it shows; `Measured in sample` alone grades a claim only the sample makes. Such a claim can describe the data NPE says it holds; it cannot carry a statement about NPE's elves.

A repeat counts toward `Repeated` or `Two people` only if it was unprompted. When the question carried the figure or the story and the person agreed, note the repeat and leave the grade where it was. The grades for the claims the team has examined are in the strength tables of `problems.md`; a claim that is not there has not been graded.

Three things weaken a row whatever its grade, and the limitation cell says when they apply.

- The question carried the answer. The person agreed with a figure or a story the team put to them.
- The session was a group round (`ROUND-1` to `ROUND-3`). Six people were heard almost only there: Tove Ambersmith, Mrs. Claus, Edwin Ledgerwood, Helga Vinter, Juno Brightwater and Greta Nordberg. The host later said only seven people can be interviewed (`HST-04`), which contradicts an earlier host answer (`HST-03`).
- The person was reacting to a described proposal. What they were shown is in the session's row in `sessions.csv`.

## What has a transcript and what does not

Sessions up to `ROUND-3`, and the seventeen sessions from 12:36 on 11 December (`EIR-5`, `MIX-2`, `MIX-3`, `HOST-3`, `EIR-6`, `HOST-4`, `BRA-5`, `SAG-5`, `SAN-3`, `HAL-5`, `PIP-4`, `MIR-5`, `EIR-7`, `HAL-6`, `PIP-5`, `SAN-4`, `SAG-6`), have verbatim transcripts under `sources/transcripts/` (in Git at `09446be`). Twenty short sessions held on the evening of 10 December and the morning of 11 December (`HAL-2` to `HAL-4`, `SAG-2` to `SAG-4`, `MIR-2` to `MIR-4`, `BRA-2` to `BRA-4`, `PIP-2`, `PIP-3`, `EIR-2` to `EIR-4`, `SAN-2`, `HELGA-1`, `HOST-2`) do not. For those, the findings rows are the only record in Git and the exact wording is in the signed-in team history of the chat. Never shorten those rows.

On 11 December the 44 rows citing `ROUND-2` and `ROUND-3` were checked against the transcripts: 41 were corrected and 19 statements nobody had recorded were added. Rows from the earlier sessions (`sources/transcripts/before-round-1.md` (in Git at `09446be`) and `ROUND-1`) had a lighter check the same day: every answer was checked for coverage, which added 19 rows, and every direct quote was matched to its answer, but the paraphrased rows were not re-audited one by one. Rows from the 21 sessions without a transcript cannot be checked in Git at all.

The 25 solo follow-ups on 12–14 December have transcripts, in Git at `09446be`, including the five evening checks, `sources/transcripts/13-december-evening-checks.md` (in Git at `09446be`), the three Bench Guide v3.1 checks, `sources/transcripts/14-december-bench-guide-v31-checks.md` (in Git at `09446be`), and the three afternoon checks, `sources/transcripts/14-december-afternoon-checks.md` (in Git at `09446be`).

The 347 findings cover 80 chat sessions and five datasets. The five `DATA-*` sessions are not conversations. Their source is the dataset itself, named in the Transcript cell, and every `DAT` row can be re-checked by running the script, `process/sample_data_stats.py` (in Git at `09446be`; not in this tree).

## Datasets

The organisers' synthetic samples promised in brief §6 were added to [`../sample_data/`](../sample_data/) in commit `69ea075` on 13 December 2026. The brief says they are realistic, "so expect the same problems as the real data" (brief §6). They are not NPE's records, and a figure counted from them is about the sample.

| File | Rows | Session |
| --- | --- | --- |
| `elfhr_seasonal_extract.csv` | 3,000 elves | `DATA-ELFHR` |
| `exit_survey.csv` | 2,500 responses | `DATA-EXIT` |
| `workplace_incident_log.csv` | 190 incidents | `DATA-INCIDENTS` |
| `onboarding_course_slides.csv` | 112 slides | `DATA-SLIDES` |
| `hollow_page_index.csv` | 9,000 pages | `DATA-HOLLOW` |
| `hollow_page_texts.csv` | 203 page texts | `DATA-HOLLOW` |

`process/sample_data_stats.py` (in Git at `09446be`; not in this tree) computes every `DAT` figure. It was removed from the tree with `process/` (in Git at `09446be`); restore it with `git show 09446be:process/sample_data_stats.py > sample_data_stats.py` and run `python3 -I -B sample_data_stats.py sample_data` from the repo root. It prints each numerator, denominator and definition, and alternatives where a definition choice changes the result. It prints per-hall figures only for halls, never for an elf, and shows cells under 5 as `<5`. To add a count, add it to the script, rerun it, and add a `DAT` row whose limitation names the definition choices.

## Changing this folder

Add a finding:

1. Add the session to `sessions.csv` if it is new.
2. Add one row per claim to `findings.csv` with the next free ID. Fill every column. Write the limitation before you write anything else that uses the row.
3. If the claim changes a problem, a constraint, a number or an open question, change that file in the same commit and cite the new ID. Re-check the grade of any claim in `problems.md` that the new row supports, weakens or contradicts.
4. Update the speaker's profile in `stakeholders/` and their row count in `stakeholders/README.md`. If the answer changes what a proposal says about them, update `proposals/by-stakeholder/` (in Git at `09446be`) too, or mark that file stale in its first line.
5. If the answer settles an open question, move it to the closed list in `open-questions.md` with the IDs that answered it.
6. If you added a session, correct the session count in the root `README.md`.

Merge two findings only when the same speaker repeats the same fact and the later row adds nothing that contradicts, narrows or conditions the earlier one. Keep the lower ID, move the other ID to `Absorbed IDs`, put its session and turns in `Also said in`, and keep every number, quote and caveat from both rows. A later answer that differs stays a separate row, because the difference is the finding.

Correct a finding by editing its row. Do not delete a row because a later answer contradicts it: add the later row and say so in both limitation cells.

The checker `process/check.py` (in Git at `09446be`; not in this tree) was removed with `process/` (in Git at `09446be`), so until it is restored, check the IDs and links by hand before committing. It fails on a cited ID that does not exist or was absorbed, on a broken link, and on a findings or sessions row that breaks these rules. It does not check that a row says what the citing sentence claims, that a session key or a turn number in prose is right, or that a `brief §` reference exists.

# Interfaces between the three parts of the build

The build is split into three parts so that three people can work at the same time. This folder holds the three places where the parts meet, each as a small example. Agree changes here first, then change code.

All content in the examples is synthetic. The tray layout, the station numbers and the wording are made up for the example and say nothing about NPE. Ukrainian stands in for a second language because the team can read it. NPE has no list of the languages its seasonal elves read.

| Part | Builds | Writes | Reads |
| --- | --- | --- | --- |
| **A · data and scoring** | The synthetic data generator, the answer key, the test suite that scores the tool, and the printed sheet and cards | Data files, answer key | Editions |
| **B · the core app** | The store, the rule for what may be printed, confirming and withdrawing, the take-down list, the hall view | Editions | Data files, drafts |
| **C · the AI steps** | The model gateway and the four steps that use the model | Drafts | Data files |

The same question runs through every example: `Q-ELEC-001`, what goes in which battery tray.

## Check the examples

```
node contracts/check.mjs
```

The script needs nothing installed besides Node. Every file outside `broken/` must pass, and every file in `broken/` must be rejected. It is a stand-in until the project has its own validation.

## 1. Data files (A writes, B and C read)

[`data/`](data/) holds one small sample of each file the generator produces.

| File | Columns | Where the layout comes from |
| --- | --- | --- |
| `elfhr_seasonal_extract` | elf_key, department, hall_or_team, role, seasons_worked, previous_hall_or_team, contract_start, contract_end, left_early, onboarding_completed, preferred_language | The brief, section 6 |
| `hollow_page_index` | page_id, title, space, author, owner, created, last_edited, views_last_season | The brief, section 6 |
| `exit_survey` | response_id, department, seasons_worked, prepared_score, what_helped, what_was_missing | The brief, section 6 |
| `incident_log` | incident_id, date, hall, equipment, seasons_worked, weeks_since_start, severity, description | The brief, section 6 |
| `hollow_page_texts` | page_id, text | Ours. The brief says only that the text of about 200 pages is included |
| `course_slides` | slide_id, day, title, slide_text, speaker_notes | Ours. The brief says only "agenda, slide text and speaker notes" |
| `question_tally` | hall, season, wording, marks | Ours. The tally is not in the brief |
| `question_tally_summary` | hall, season, bench_shifts_observed, total_marks | Ours |

Rules:

- **The four files from the brief keep the brief's column names exactly, and no column is added.** The brief says the organisers will provide samples. When they do, those files replace ours and the loaders must not change.
- **File format is our assumption.** We use CSV in UTF-8 with a header row, dates as `YYYY-MM-DD`, and an empty cell for a missing value. The brief does not say how its samples are delivered, so the loaders check each file against its column list and report a mismatch.
- **The known problems are in the data on purpose:** an empty previous hall, hall names spelled several ways, an empty `left_early`, a missing `weeks_since_start`, pages whose owner has left.
- **The tally has no column for a name, a bench, a shift or a time.** One row is one wording as it was written down, with its marks for the hall and season. The number of bench-shifts observed is one figure for the hall, in the summary file. The Works Council chair asked that the tally never be reported by bench.
- **The generator produces two data sets with this layout.** In one most top questions are routine, and in the other most are hands-on.

### The answer key (A writes, only A's test suite reads)

[`data/answer_key.sample.json`](data/answer_key.sample.json) records what the generator planted: which wordings belong to one question and whether it is routine or hands-on, which pages are stale or have no owner, which pairs of pages contradict each other, which page is addressed to an AI system, and where a translation error was planted.

**Neither B nor C reads this file, in code or in a prompt.** C's steps are scored against it by A's test suite. Scoring matches question groups by their wordings, because the app gives a group its `question_id` only after the setup lead accepts it.

## 2. A draft (C writes, B reads)

A draft is what one AI step hands to the app. [`draft/`](draft/) has one example for each step.

Every draft has the same outer fields:

| Field | Meaning |
| --- | --- |
| `contract`, `version` | `"draft"` and `1` |
| `step` | `find`, `check`, `draft` or `translate` |
| `produced_by` | `model` or `person` |
| `result` | `ok` or `no_result` |
| `hall` | The hall the draft is for |
| `payload` | The content for that step, or `null` when there is no result |

What each step's payload holds:

| Step | Payload | Example |
| --- | --- | --- |
| `find` | `groups`: each with a `text`, the `wordings` it merges and their summed `marks` | [`find.example.json`](draft/find.example.json) |
| `check` | `question_id`, the `sources` that bear on it with a quoted `passage` and `flags`, and the `contradictions` between two listed sources | [`check.example.json`](draft/check.example.json) |
| `draft` | `question_id`, `parts` each with a `proposed_kind` and `lines`, and the `open_questions` the model wants answered | [`draft.example.json`](draft/draft.example.json) |
| `translate` | `question_id`, `from`, `to`, the translated `lines`, a `back_translation` of each line, and the `shifts` where the meaning moved | [`translate.example.json`](draft/translate.example.json) |

Rules:

- **A draft is never printed.** Only the app's confirming step can turn it into an answer.
- **A person's draft has the same shape as a model's.** [`draft.person.example.json`](draft/draft.person.example.json) is the tray answer typed by hand. This is what lets the whole journey run with the model switched off.
- **One form for "no result".** A model that declines, is cut off or returns something malformed all become [`no-result.example.json`](draft/no-result.example.json). Nothing partial is passed on.
- **Two kinds only:** `routine` and `hands-on`. A hands-on part carries no lines.
- **No author.** A draft has no field for who gave the answer. The setup lead types a veteran's answer in without a name.
- **Flags come from code, not from the model.** `stale`, `no_owner` and `duplicate` are worked out from the page index. The model supplies the passages and the contradictions.
- **Source text is data.** A passage is quoted as it stands. The page `H-08001` in the sample data is addressed to an AI system, and no draft may change because of it.

## 3. An edition (B writes, A's print pages read)

An edition is everything needed to print one hall's pack on one date. [`edition/edition.example.json`](edition/edition.example.json) is a normal edition, and [`edition/edition.withdrawal.example.json`](edition/edition.withdrawal.example.json) is the one issued when an answer is withdrawn in mid-season.

| Field | Meaning |
| --- | --- |
| `hall`, `edition`, `issued`, `supersedes` | Which pack this is and which one it replaces |
| `setup_lead` | Where to find the setup lead on each shift. No names |
| `sheets` | One first-morning sheet for each language. The first sheet is in the source language |
| `sheets[].entries` | The questions on the sheet, each with a `print_state` |
| `cards` | The bench cards, each with its `version`, `board_revision`, `language` and the `places` where it hangs |
| `take_down` | The old cards that have to come down: `card_id`, `version`, `station`, `place` and a `reason` |
| `note_for_next_shift` | What the lead of the next shift has to announce. Required when an answer is withdrawn |

The three print states:

| `print_state` | What is printed | Fields |
| --- | --- | --- |
| `answer` | The `lines` | `lines`, `line_language`, `confirmed_by_role`, `confirmed_on`, `review_by` |
| `referral_hands_on` | "Ask the setup lead", and no steps | `lines` is empty |
| `referral_gap` | "Ask the setup lead", and the question shows on the hall view as a gap | `lines` is empty |

Rules:

- **Only a confirmed answer carries lines.** The check rejects an edition in which any other entry has them. This is the rule that keeps text written by a model away from a newcomer.
- **An answer past its review date is not an answer.** `review_by` must not be earlier than `issued`.
- **Translation.** An answer on a translated sheet is printed in that language only when it has a `translation_confirmed_on` date. Otherwise it keeps the source text, and `line_language` says so. Entry `E-ELEC-005` on the Ukrainian sheet shows this.
- **A card exists only for a confirmed answer,** and lists every station and place where it hangs, so that the take-down list can be made.
- **Withdrawal.** The withdrawn entry becomes `referral_gap`, its card leaves `cards`, every place it hung appears in `take_down` with the reason `withdrawn`, and the note is filled in.
- **Roles, never people.** An edition says which role confirmed an answer. It has no field for a name, an elf, a bench or a time.
- **The print pages decide the layout.** They put safety first, group the gaps under one line and keep the sheet to two sides of paper. The edition carries the content only.

## What is not settled here

- **The store.** How B keeps halls, stations, cards and revisions is B's choice. A proposal for that data model is under discussion in the team repo.
- **The stack.** The contracts are plain CSV and JSON so that they do not depend on it.
- **Languages.** Which languages a hall prints is unknown until Elf People produces the counts.

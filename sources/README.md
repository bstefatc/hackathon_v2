# Sources

Verbatim captures. Nothing in this folder is edited after capture. If a transcript is wrong, capture it again and say so in the commit message. Everything the team concludes from these files goes in [`../knowledge/`](../knowledge/README.md).

| File | What it is | Captured |
| --- | --- | --- |
| [`organisers/welcome.md`](organisers/welcome.md) | The welcome page and the chat's "How this chat works" guide. | 10 December 2026 |
| [`organisers/company.md`](organisers/company.md) | North Pole Enterprises company context, shared by every challenge. Cite as `company §6`. | 10 December 2026 |
| [`organisers/brief.md`](organisers/brief.md) | The Challenge F brief. Cite as `brief §7`. | 10 December 2026 |
| [`transcripts/before-round-1.md`](transcripts/before-round-1.md) | Eleven early conversations by teammates. Sections 1 to 11 are sessions `ROSTER-1`, `HELLO-1`, `SAN-1`, `MIX-1`, `SAG-1`, `PIP-1`, `EIR-1`, `HAL-1`, `MIR-1`, `BRA-1`, `HOST-1`. | 10 December 2026 |
| [`transcripts/round-1.md`](transcripts/round-1.md) | Session `ROUND-1`: 60 answers from the six elves and Santa in one conversation. | 10 December 2026 |
| [`transcripts/round-2.md`](transcripts/round-2.md) | Session `ROUND-2`: 60 answers, including four department heads heard for the first time. | 10 December 2026 |
| [`transcripts/round-3.md`](transcripts/round-3.md) | Session `ROUND-3`: 30 answers, including Edwin Ledgerwood and Mrs. Claus. | 10 December 2026 |
| [`transcripts/11-december-afternoon.md`](transcripts/11-december-afternoon.md) | Four conversations a teammate ran on 11 December between 12:36 and 13:34: sessions `EIR-5`, `MIX-3`, `HOST-3`, `MIX-2`. | 11 December 2026 |
| [`transcripts/11-december-open-questions.md`](transcripts/11-december-open-questions.md) | Seven conversations of 11 December, 15:49 to 16:05, each asking one person alone the questions from `knowledge/open-questions.md`: sessions `EIR-6`, `HOST-4`, `BRA-5`, `SAG-5`, `SAN-3`, `HAL-5`, `PIP-4`. | 11 December 2026 |
| [`transcripts/11-december-open-questions-2.md`](transcripts/11-december-open-questions-2.md) | Six conversations of 11 December, 16:50 to 16:57, each asking one person alone: sessions `MIR-5`, `EIR-7`, `HAL-6`, `PIP-5`, `SAN-4`, `SAG-6`. | 11 December 2026 |
| [`transcripts/11-december-card-ownership-split.md`](transcripts/11-december-card-ownership-split.md) | Four solo conversations of 11 December, 19:38 to 19:42, testing a three-way card-ownership split (`PIP-6`, `BRA-6`, `HAL-7`), board revisions (`BRA-6` T02), and two-role overrides / hall-only figures (`EIR-8`). | 11 December 2026 |
| [`transcripts/card-ownership-split-description.md`](transcripts/card-ownership-split-description.md) | Exact shared wording shown to Pip, Bram and Halvard and the two checks shown to Eira on 11 December (19:38–19:42). | 11 December 2026 |
| [`transcripts/12-december-team-round.md`](transcripts/12-december-team-round.md) | Seven solo conversations run on 12 December (21:00–21:07) across all seven core stakeholders (`HAL-8`, `MIR-6`, `BRA-7`, `PIP-7`, `SAN-5`, `SAG-7`, `EIR-9`). | 13 December 2026 |
| [`transcripts/13-december-bench-guide-checks.md`](transcripts/13-december-bench-guide-checks.md) | Four solo conversations run on 13 December (11:30–11:35) covering `OQ-21`, Stop Card/slip stress test, October handoff, IT-login vs. role-only split, `OQ-52`, `OQ-08`, and `OQ-07` (`HAL-9`, `BRA-8`, `EIR-10`, `SAG-8`). | 13 December 2026 |
| [`transcripts/13-december-contradiction-checks.md`](transcripts/13-december-contradiction-checks.md) | Three solo conversations run on 13 December (15:40–15:48) to check apparent contradictions: when Mira learned her hall (`MIR-7`), who decides who looks after a small tool in its second season (`SAN-6`), and where the rule on written DPO approval for outside services is written (`PIP-8`). Captured by script with a length check; no proposal shown. | 13 December 2026 |
| [`transcripts/bench-guide-checks-description.md`](transcripts/bench-guide-checks-description.md) | Exact design descriptions shown to Halvard Pine (`HAL-9` T02) and Eira Lund (`EIR-10` T01) on 13 December 2026. | 13 December 2026 |
| [`transcripts/design-review-description.md`](transcripts/design-review-description.md) | The description of an earlier proposal that eight people were shown on 11 December, word for word, with a note on what else was shown and what is not in Git. The answers themselves have no transcript here. | compiled 11 December 2026 from the round's plan |
| [`../sample_data/`](../sample_data/) | The organisers' synthetic sample datasets promised in brief §6, as six CSV files: `elfhr_seasonal_extract.csv`, `exit_survey.csv`, `workplace_incident_log.csv`, `onboarding_course_slides.csv`, `hollow_page_index.csv` and `hollow_page_texts.csv`. Kept outside this folder and never edited. The team's counts from them are sessions `DATA-ELFHR`, `DATA-EXIT`, `DATA-INCIDENTS`, `DATA-SLIDES` and `DATA-HOLLOW` ([Datasets](../knowledge/README.md#datasets)). | added in commit `69ea075` on 13 December 2026 |

A finding cites a session key and answer turns. `T07` is the seventh answer in that conversation. In the three round files and the three 11 December files it is the reply to `Q7`.

The three 11 December files were made from the page text by script, and each conversation's text was checked against a length and checksum computed in the page, so nothing in them was retyped.

## What is missing

- Twenty short sessions of 10 December (evening) and the morning of 11 December have no transcript here. Their exact wording is in the signed-in team history at <https://stakeholder-chat.vercel.app/chat>. Until someone captures them into `transcripts/`, the rows in `knowledge/findings.csv` are the only record in Git.
- The transcription of Halvard Pine's question tally, promised in `brief §6`, has not been received (`HST-02`). The organisers' slides arrived and are in the repo root as `AI Hackathon vol 2 — Santa's AI Pod Challenge.pdf` (commit `08562fc`); the five synthetic datasets arrived on 13 December 2026 as six CSV files in [`../sample_data/`](../sample_data/) (commit `69ea075`). Neither is in this folder.

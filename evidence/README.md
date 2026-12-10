# Interview evidence

The [Excel workbook](stakeholder-evidence.xlsx) covers all six elves, Santa and the interview host. The checkpoint through 15:55 Kyiv on 10 December 2026 includes 143 answered questions across 12 conversations. A finding is a shareable claim with an identifiable source. A turn can support several findings, repeat an earlier one or contain only a greeting.

| Table | What a reviewer can do |
| --- | --- |
| [Stakeholder map](stakeholders.csv) | Find the person who sees a problem, what they personally know and where their account ends. |
| [Evidence](findings.csv) | Filter by speaker, topic or basis. Read each finding alongside its limitation and its exact session and answer numbers. |
| [Review questions](review-questions.csv) | Trace a team conclusion to findings from multiple speakers and identify what evidence could change it. |
| [Sources](sources.csv) | Match a session key to the conversation’s opening words and the last reviewed answer. The public notes summarize the account. |

To audit a claim, start with its finding ID. For example, `HAL-05` points to `HAL-1`, answer `T17`. In the team history, open the Halvard conversation beginning “Could we speak with Halvard Pine? Halvard, think…” and count answered questions from one. The letter T marks the answer number within that conversation. A speaker can appear in several sessions. [Signed-in team history](https://stakeholder-chat.vercel.app/chat) · [Session index](../docs/interviews/session-index.md)

**Evidence basis** describes how the speaker knows something. An observation is an event the speaker recalls. A reported record, aggregate or precedent describes material the speaker reported. An estimate or preference belongs to that speaker. Council positions and sponsor criteria describe what those stakeholders would accept. An evidence gap identifies exactly what the source could not establish. The Review questions sheet contains the team’s interpretation and proposed checks.

## Updating the matrix

Add material answers as rows inside the workbook’s Excel tables. Keep existing finding IDs, give new findings the next unused ID for that speaker, and cite the session and answer in the same row. Update the last reviewed answer in Sources and any review question that the new evidence changes. The Findings count on Stakeholder map updates from the Evidence table. Keep original transcripts in the signed-in history.

The CSV copies let teammates inspect changes directly in Git. From the repository root, run `python evidence/export_tables.py` after saving the workbook. Run `python evidence/export_tables.py --check` to verify that the copies match and that the finding, speaker and turn references resolve. The exporter uses Python 3.10+ and [openpyxl](https://pypi.org/project/openpyxl/).

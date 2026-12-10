# Interview evidence

The CSV tables below cover all **13 interviewed North Pole Enterprises stakeholders** plus the interview host across **14 sessions and 233 answered turns** through Session 03 (`findings/session-03.md`, 10 December 2026). A finding is a shareable claim with an identifiable source. A turn can support several findings, repeat an earlier one or contain only a greeting.

| Table | What a reviewer can do |
| --- | --- |
| [Stakeholder map](stakeholders.csv) | Find all 13 NPE stakeholders + host, what each person personally knows and where their account ends. |
| [Evidence (official terms)](findings.csv) | Filter all **139 findings** by speaker, topic or basis alongside limitations and exact session/answer citations. |
| [Evidence (normalized enterprise terms)](findings-normalized.csv) | Same **139 findings** translated 1-to-1 into plain industrial/IT terminology (no holiday theming) and tagged by `signal_type` (`core_problem`, `hard_constraint`, `measurement_trap`, `process_context`, `missing_data_gap`). |
| [Review questions](review-questions.csv) | Trace **12 cross-role conclusions** (`Q-01`–`Q-12`) to findings from multiple speakers and identify remaining gaps. |
| [Sources](sources.csv) | Match each session key (`HAL-1`..`ROUND-3`) to the conversation opening words, answer count and public notes. |

To audit a claim, start with its finding ID. For example, `EIR-15` points to `ROUND-3`, answers `T03, T30` (in [findings/session-03.md](../findings/session-03.md)). Earlier dedicated sessions (`HAL-1`..`HOST-1`) are indexed in [docs/interviews/session-index.md](../docs/interviews/session-index.md), and verbatim transcripts for all sessions are stored in `findings/docs/04-team-conversations.md` and `findings/session-01.md`–`session-03.md`.

**Evidence basis** describes how the speaker knows something (`Observation`, `Reported record`, `Reported aggregate`, `Reported precedent`, `Process account`, `Estimate`, `Preference`, `Stakeholder judgment`, `Council position`, `Sponsor criterion`, `Operational constraint`, `Evidence gap`, `Host guidance`).

## Note on the Excel workbook

The CSV files (`stakeholders.csv`, `findings.csv`, `findings-normalized.csv`, `review-questions.csv`, `sources.csv`) are the **current source of truth** through Session 03 (`139` findings). The earlier Excel copy (`stakeholder-evidence.xlsx`) reflects the Session 01 checkpoint (`95` findings) until regenerated in an environment with `openpyxl` installed.

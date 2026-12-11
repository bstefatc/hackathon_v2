# Interview evidence

The CSV tables below cover all **13 interviewed North Pole Enterprises stakeholders** plus the interview host across **35 sessions and 279 answered turns** through the four solo follow-up checks of 10 December 2026 (`HAL-2`, `SAG-2`, `MIR-2`, `BRA-2`, 19:36–19:48 Kyiv) and the four phone-channel checks of 11 December (`SAG-3`, `PIP-2`, `EIR-2`, `MIR-3`, 09:06–09:10 Kyiv) three solo re-asks (`HAL-3`, `BRA-3`, `EIR-3`, 09:36–09:38 Kyiv) a design-review round of nine conversations (`HAL-4` to `HOST-2`, 10:09–10:18 Kyiv) and one check of a coverage count (`EIR-5`, 12:36 Kyiv). A finding is a shareable claim with an identifiable source. A turn can support several findings, repeat an earlier one or contain only a greeting.

| Table | What a reviewer can do |
| --- | --- |
| [Stakeholder map](stakeholders.csv) | Find all 13 NPE stakeholders + host, what each person personally knows and where their account ends. |
| [Evidence (official terms)](findings.csv) | Filter all **185 findings** by speaker, topic or basis alongside limitations and exact session/answer citations. |
| [Evidence (normalized enterprise terms)](findings-normalized.csv) | Same **185 findings** translated 1-to-1 into plain industrial/IT terminology (no holiday theming) and tagged by `signal_type` (`core_problem`, `hard_constraint`, `measurement_trap`, `process_context`, `missing_data_gap`). |
| [Review questions](review-questions.csv) | Trace **12 cross-role conclusions** (`Q-01`–`Q-12`) to findings from multiple speakers and identify remaining gaps. |
| [Claim ledger](claim-ledger.csv) | Check how well each of the **29 claims** the Gate 1 drafts rely on is supported: where it was said, how the question was asked, and what to re-ask. |
| [Sources](sources.csv) | Match each session key (`HAL-1`..`HOST-2`) to the conversation opening words, answer count and public notes. |

To audit a claim, start with its finding ID. For example, `EIR-15` points to `ROUND-3`, answers `T03, T30` (in [findings/session-03.md](../findings/session-03.md)). Earlier dedicated sessions (`HAL-1`..`HOST-1`) and the four solo follow-ups (`HAL-2`..`BRA-2`) are indexed in [docs/interviews/session-index.md](../docs/interviews/session-index.md). Verbatim transcripts for the sessions up to Session 03 are stored in `findings/docs/04-team-conversations.md` and `findings/session-01.md`–`session-03.md`; the follow-ups' exact wording is in the signed-in team history.

A fact carries more weight when a speaker volunteers it in more than one separate conversation. A detail heard once, in a conversation with several speakers, may echo an earlier answer in the same thread. `HAL-31` records one such case: the Glowbot wording in `HAL-27` and `BRA-16` was not repeated when Halvard was asked alone which stations worry him most. He does name Glowbot boards alone in `HAL-35`, so only that ranking is in doubt. `MIR-18` records another: the roster email in `MIR-17` was not repeated when Mira was asked alone.

The claim ledger grades each claim by **Strength**. `Organisers' document`: stated in the brief, company context or welcome page. `Repeated`: the same person said it in at least two separate conversations, at least once alone, without the question carrying it. `Two people`: two people said it in separate conversations, neither prompted. `Once, alone`: one person, one conversation. `Group only`: heard only in a conversation with several speakers, where a later speaker can echo an earlier one. `Unknown, twice`: the person who should know said twice that they do not. `Never asked`: the drafts assume it and nobody was asked. `Withdrawn`: not confirmed when asked again. `Conflicting`: the same person gave two accounts that do not agree. `Not accepted`: a design the drafts assume was put to the person who must agree, and they did not accept it as described.

**Evidence basis** describes how the speaker knows something (`Observation`, `Reported record`, `Reported aggregate`, `Reported precedent`, `Process account`, `Estimate`, `Preference`, `Stakeholder judgment`, `Council position`, `Sponsor criterion`, `Operational constraint`, `Evidence gap`, `Host guidance`).

## Note on the Excel workbook

The CSV files (`stakeholders.csv`, `findings.csv`, `findings-normalized.csv`, `review-questions.csv`, `sources.csv`) are the **current source of truth** through the 11 December coverage count check (`185` findings). The earlier Excel copy (`stakeholder-evidence.xlsx`) reflects the Session 01 checkpoint (`95` findings) until regenerated in an environment with `openpyxl` installed.

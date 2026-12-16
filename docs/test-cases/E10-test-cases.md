# E10 test cases: hall-and-month report

> **Status:** draft by Claude Code (test-cases skill) for Maksym Dragomyrov, 16 December 2026. Not reviewed by the team. Conventions, evidence paths (`BE`, `FE`) and caveats: [README](README.md).

**Scope:** [E10 stories](../stories/E10-hall-and-month-report.md), FR-RPT-01 to 10, RULE-08, RULE-09, PERM-12, EC-18.

| ID | Source / risk | Pri | Technique | Layer | Preconditions / data | Action | Expected result | Disposition / evidence |
|---|---|---|---|---|---|---|---|---|
| TC-084 | FR-RPT-02/03/04/05/06, RULE-08; wrong figure | P1 | EP | api+ui | Seeded halls; 4 of 5 stations with a role = 80% | Read the report | Share of stations with a role; open requests at role-less stations; note, guide and sheet counts match stored data | covered: `BE/test_report.py::test_report_stations_with_role`, `::test_report_open_requests_no_role`, `::test_report_notes_by_hall_month`, `::test_report_guide_counts`, `::test_report_sheets_and_open_questions`; `FE/pages/Report.test.tsx` |
| TC-085 | FR-RPT-01, RULE-09 (month part); wrong month | P1 | BVA | api | Close time at a UTC month edge | Read the report | The figure is in the month the request closed | covered: `BE/test_report.py::test_report_avg_days_by_close_month`, `::test_report_groups_by_month_of_closing_in_utc_and_averages`, `::test_report_month_appears_for_a_close_only_month` |
| TC-086 | FR-RPT-01, RULE-09, DQ-21; the unit | P1 | EP | api | Filed 3 Feb, closed 7 Feb | Read the report | RULE-09: 4 days, February. The prototype reports an average per hall month (for example 2.1) | blocked: DQ-21; `BE/test_report.py::test_report_avg_days_by_close_month` |
| TC-087 | FR-RPT-07; a figure with no limit | P1 | EP | ui | Every figure on the report | Read it | Each figure has a non-empty limit beside it. Only some figures show one today. Wording is open (G-77) | candidate: `FE/pages/Report.test.tsx` checks one paragraph |
| TC-088 | FR-RPT-08, EC-18; a hall-month with one note | P0 | BVA | api | A hall-month with 1 note | Read the report | Suppressed. No size is set | blocked: DQ-22 |
| TC-089 | FR-RPT-09; ranking of halls | P1 | EG | ui | Report with several halls | Look for a sort, rank, league view | Fixed order; no sort control, rank or league table | candidate: no test covers it |
| TC-090 | FR-RPT-10; returner count | P1 | Review | api | Report and questionnaire data | Search fields and routes | No returner field or count anywhere | covered: `BE/test_privacy_schema.py::test_no_returner_measure_anywhere`; `BE/test_questionnaire.py::test_report_has_no_questionnaire_or_returner_count` |
| TC-091 | PERM-12; report readers | P1 | DT | api | S, HA, own HR, T, E | GET `/api/report` | PERM-12: S, HA and own HR. The prototype allows S only | blocked: PERM-12 is Inferred; `BE/test_report.py::test_report_santa_only` |

## Questions / deferred risks

- DQ-21: per card or per request, and the unit. The prototype shows a fractional average; RULE-09 gives whole calendar days.
- G-77: FR-RPT-07 gives one limit wording; the others are missing.
- G-78: the as-at date for monthly open-request counts, and empty hall-months, are not defined.
- DQ-22: no minimum group size, so TC-088 and EC-17 stay blocked.
- DQ-23: who runs the returner measure outside the tool.

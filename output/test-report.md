# Test report

status: **green**
run: 2026-12-16T00:59:50Z | slice: C1 | written by `harness/verify.py`

| Suite | Status | Passed | Failed | Skipped |
| --- | --- | ---: | ---: | ---: |
| backend pytest | passed | 349 | 0 | 0 |
| frontend Vitest | passed | 161 | 0 | 0 |
| frontend build | passed | - | - | - |
| smoke | passed | - | - | - |

## Gate

No required IDs given: the gate is the suite status only.

## Failures

None.

## Coverage by REQ ID (passing tagged tests)

| ID | pytest | Vitest | Failing | Test files |
| --- | ---: | ---: | ---: | --- |
| R1-01 | 11 | 3 | 0 | Hall.test.tsx, Halls.test.tsx, test_halls.py, test_positions.py, test_seed.py |
| R1-02 | 5 | 2 | 0 | StationCards.test.tsx, test_cards_read.py |
| R1-03 | 2 | 3 | 0 | StationCards.test.tsx, test_cards_read.py, test_seed.py |
| R1-04 | 9 | 2 | 0 | StationCards.test.tsx, test_atomicity.py, test_cards_read.py, test_confirm.py, test_requests.py, test_select.py |
| R1-05 | 12 | 6 | 0 | Requests.test.tsx, test_atomicity.py, test_requests.py |
| R1-06 | 7 | 0 | 0 | test_requests.py |
| R1-07 | 2 | 2 | 0 | StationCards.test.tsx, test_cards_read.py |
| R1-08 | 3 | 4 | 0 | Requests.test.tsx, StationCards.test.tsx, test_cards_read.py, test_requests.py |
| R1-09 | 9 | 3 | 0 | Requests.test.tsx, StationCards.confirm.test.tsx, test_atomicity.py, test_confirm.py, test_requests.py |
| R1-10 | 14 | 6 | 0 | CardEdit.test.tsx, StationCards.confirm.test.tsx, test_atomicity.py, test_cards_read.py, test_positions.py, test_revision.py, test_select.py |
| R1-11 | 5 | 2 | 0 | StationCards.test.tsx, test_cards_read.py, test_revision.py |
| R1-12 | 13 | 4 | 0 | StationCards.confirm.test.tsx, test_atomicity.py, test_confirm.py, test_select.py |
| R1-13 | 1 | 0 | 0 | test_privacy_schema.py |
| R1-14 | 6 | 3 | 0 | Hall.test.tsx, Halls.test.tsx, test_halls.py, test_select.py, test_waiting.py |
| R1-15 | 7 | 5 | 0 | Waiting.test.tsx, test_select.py, test_waiting.py |
| R1-16 | 8 | 2 | 0 | Hall.test.tsx, StationCards.confirm.test.tsx, test_confirm.py, test_halls.py, test_notes.py, test_report.py, test_requests.py, test_revision.py, test_waiting.py |
| R1-17 | 4 | 3 | 0 | Hall.test.tsx, RolePicker.test.tsx, Shell.test.tsx, test_halls.py, test_privacy_schema.py, test_roles.py |
| R1-18 | 6 | 1 | 0 | RolePicker.test.tsx, test_cards_read.py, test_guide_read.py, test_notes.py, test_privacy_schema.py, test_questionnaire.py, test_session.py |
| R1-19 | 3 | 0 | 0 | test_plumbing.py, test_positions.py, test_questionnaire.py |
| R1-20 | 1 | 0 | 0 | test_privacy_schema.py |
| R1-21 | 2 | 1 | 0 | CardEdit.test.tsx, test_revision.py |
| R1-22 | 2 | 0 | 0 | test_revision.py |
| R1-23 | 6 | 2 | 0 | StationCards.test.tsx, test_cards_read.py, test_positions.py, test_revision.py |
| R1-24 | 3 | 1 | 0 | PrintArea.test.tsx, test_cards_read.py |
| R1-25 | 1 | 1 | 0 | PrintArea.test.tsx, test_cards_read.py |
| R1-26 | 0 | 2 | 0 | StationCards.test.tsx |
| R1-27 | 5 | 2 | 0 | api.test.ts, test_infra.py, test_plumbing.py, test_questionnaire.py |
| R1-28 | 1 | 0 | 0 | test_infra.py |
| R1-29 | 4 | 0 | 0 | test_infra.py, test_questionnaire.py |
| R1-30 | 1 | 0 | 0 | test_infra.py |
| R1-31 | 1 | 0 | 0 | test_privacy_schema.py |
| R1-32 | 20 | 10 | 0 | Hall.test.tsx, Notes.test.tsx, StationCards.notes.test.tsx, test_halls.py, test_notes.py, test_report.py |
| R1-33 | 2 | 0 | 0 | test_halls.py, test_report.py |
| R1-34 | 10 | 3 | 0 | Report.test.tsx, test_questionnaire.py, test_report.py |
| R1-35 | 1 | 2 | 0 | build.test.ts, test_infra.py |
| R1-36 | 1 | 0 | 0 | test_infra.py |
| R1-37 | 3 | 1 | 0 | RolePicker.test.tsx, test_roles.py, test_session.py |
| R1-38 | 67 | 7 | 0 | RequireRole.test.tsx, RolePicker.test.tsx, Shell.test.tsx, roles.test.ts, test_infra.py, test_roles.py, test_session.py |
| R1-39 | 1 | 3 | 0 | Shell.test.tsx, test_session.py |
| R1-40 | 1 | 0 | 0 | test_infra.py |
| R1-41 | 4 | 3 | 0 | Questionnaire.test.tsx, test_questionnaire.py |
| R1-42 | 7 | 0 | 0 | test_questionnaire.py |
| R1-43 | 2 | 1 | 0 | Positions.test.tsx, test_positions.py |
| R1-44 | 3 | 3 | 0 | Questionnaire.test.tsx, test_questionnaire.py |
| R1-45 | 3 | 1 | 0 | Questionnaire.test.tsx, test_questionnaire.py |
| R1-46 | 4 | 4 | 0 | Hall.test.tsx, Positions.test.tsx, test_positions.py |
| R1-47 | 6 | 3 | 0 | Positions.select.test.tsx, Positions.test.tsx, test_positions.py, test_questionnaire.py, test_select.py |
| R1-48 | 4 | 1 | 0 | Positions.select.test.tsx, test_positions.py, test_select.py |
| R1-49 | 2 | 1 | 0 | Positions.test.tsx, test_positions.py |
| R1-50 | 4 | 1 | 0 | Positions.test.tsx, test_positions.py, test_select.py |
| R1-51 | 0 | 3 | 0 | Positions.select.test.tsx |
| R1-52 | 1 | 2 | 0 | Questionnaire.test.tsx, test_questionnaire.py |
| R1-53 | 7 | 5 | 0 | Positions.select.test.tsx, StationCards.confirm.test.tsx, StationCards.test.tsx, test_select.py |
| R1-54 | 5 | 2 | 0 | Positions.select.test.tsx, test_positions.py, test_select.py |
| R1-55 | 9 | 6 | 0 | Requests.test.tsx, test_confirm.py, test_requests.py |
| R1-56 | 3 | 3 | 0 | Questionnaire.test.tsx, test_questionnaire.py |
| R1-57 | 1 | 0 | 0 | test_privacy_schema.py |
| SG-01 | 7 | 1 | 0 | Guide.read.test.tsx, test_guide_read.py |
| SG-02 | 3 | 4 | 0 | Guide.read.test.tsx, test_guide_read.py |
| SG-03 | 3 | 2 | 0 | Guide.read.test.tsx, test_guide_read.py |
| SG-04 | 5 | 1 | 0 | Guide.write.test.tsx, test_guide_write.py |
| SG-05 | 10 | 4 | 0 | Guide.read.test.tsx, Guide.write.test.tsx, test_guide_write.py |
| SG-06 | 10 | 6 | 0 | Answer.test.tsx, test_guide_write.py |
| SG-07 | 7 | 2 | 0 | Guide.print.test.tsx, test_guide_print.py, test_positions.py |
| SG-08 | 5 | 2 | 0 | Guide.print.test.tsx, test_guide_print.py |
| SG-09 | 7 | 4 | 0 | Review.test.tsx, test_guide_review.py |
| SG-10 | 6 | 2 | 0 | Review.test.tsx, test_guide_review.py |
| SG-11 | 8 | 2 | 0 | Report.test.tsx, test_guide_review.py, test_guide_write.py, test_questionnaire.py, test_report.py |
| SG-12 | 5 | 2 | 0 | Guide.print.test.tsx, Guide.read.test.tsx, test_guide_print.py, test_guide_read.py |
| SG-13 | 3 | 1 | 0 | Guide.read.test.tsx, test_halls.py, test_positions.py |
| SG-14 | 2 | 3 | 0 | Hall.test.tsx, Halls.test.tsx, test_halls.py |

Untagged tests: 15.

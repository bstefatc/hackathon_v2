# E6 test cases: pre-season questionnaire

> **Status:** draft by Claude Code (test-cases skill) for Maksym Dragomyrov, 16 December 2026. Not reviewed by the team. Conventions, evidence paths (`BE`, `FE`) and caveats: [README](README.md).

**Scope:** [E6 stories](../stories/E6-pre-season-questionnaire.md), FR-QST-01 to 09, RULE-13, VAL-06 to 08, PERM-08, PERM-13, PERM-14, EC-08 to 10. Placing the elf is in [E7](E7-test-cases.md).

| ID | Source / risk | Pri | Technique | Layer | Preconditions / data | Action | Expected result | Disposition / evidence |
|---|---|---|---|---|---|---|---|---|
| TC-041 | FR-QST-04, ST-04; elf with a name or duplicate code | P0 | ST | api | E; valid answer | Submit | One free elf, unique new code, no name field; in every free list | covered: `BE/test_questionnaire.py::test_questionnaire_creates_free_elf`, `::test_next_code_after_largest`, `::test_new_elf_in_every_free_list`; `BE/test_positions.py::test_no_workers_api_route_and_worker_has_no_name` |
| TC-042 | VAL-07, RULE-13; bad or repeated email | P1 | EP | api | "elf", "elf@npe", "@npe.example", then "Elf@NPE.example" twice | Submit | Bad form 422 `EMAIL_INVALID`; repeat 409 `EMAIL_TAKEN` (case-insensitive) | covered: `BE/test_questionnaire.py::test_email_rules_and_taken` |
| TC-043 | VAL-08, RULE-13, EC-10; address rules | P1 | BVA | api | "Main street", "4 Main Street, Elfstadt", same address twice | Submit | First refused; second accepted; repeat accepted | covered: `BE/test_questionnaire.py::test_postal_address_rules_and_repeats` |
| TC-044 | FR-QST-03; both contact fields stored | P1 | EP | ui+api | By email, then By post | Choose each; send a mismatched payload | Only the chosen field shows and is sent; mismatch is a validation error; exactly one contact stored | covered: `FE/pages/Questionnaire.test.tsx` (3 tests); `BE/test_questionnaire.py::test_contact_field_mismatch_validation_error`, `::test_exactly_one_contact_stored_check_constraint` |
| TC-045 | FR-QST-01, VAL-06; required fields | P1 | BVA | api+ui | Years 0, 99 (valid), 100, -1, 3.5, blank; hall then station | Submit | Valid accepted; invalid 422 `YEARS_INVALID`; station list follows the hall | covered: `BE/test_questionnaire.py::test_years_rules`, `::test_questionnaire_error_order`; `FE/pages/Questionnaire.test.tsx` (station list depends on the hall). Required fields are Unresolved (DQ-25) |
| TC-046 | FR-QST-02, FR-POS-05; preferred station used to place | P1 | EP | api | Elves with and without a preferred station | Submit without it; sort the dropdown | Accepted; shown as a label only; order ignores years, language and preference | covered: `BE/test_questionnaire.py::test_questionnaire_creates_free_elf`; `BE/test_positions.py::test_free_elves_order_ignores_years_language_preference`, `::test_preferred_station_shown_as_prefers` |
| TC-047 | EC-08, DQ-25; first-season elf | P1 | EP | ui | An elf with no station of experience or years | Fill in the form | The expected answer is not defined | blocked: DQ-25 |
| TC-048 | FR-QST-05/06; unexplained or vague contact use | P1 | EP | ui | Email, then post | Read the note beside the field; submit | Note says the contact sends the season's station and position and asks the elf to check it; thank-you names the method and that purpose | candidate: `FE/pages/Questionnaire.test.tsx` checks the note and the method, but not the "purpose" wording |
| TC-049 | PERM-14, NFR-12; contact leaks | P0 | Error guessing | api+ui | A submitted email and address | Read every response; read the logs | Neither value appears in any response, screen, or log | covered: `BE/test_questionnaire.py::test_no_response_contains_email_or_address`, `::test_questionnaire_logs_no_email_or_address`; `FE/pages/Questionnaire.test.tsx` (email not shown back) |
| TC-050 | FR-QST-07, PERM-13; count shown to the wrong role | P2 | DT | api+ui | S, HA, E | Open the questionnaire | Only S sees "n elves have answered" | covered: `BE/test_questionnaire.py::test_answers_count_santa_only`; `FE/pages/Questionnaire.test.tsx` (R1-44) |
| TC-051 | FR-QST-09, NFR-10; real answers before Council | P0 | Review | manual | Before go-live | Check for a dated Council review record | A record exists with fields, readers, retention and purpose; none exists yet | manual: gate. `BE/test_questionnaire.py::test_readme_lists_questionnaire_fields_readers_retention` covers the README only |

## Questions / deferred risks

- G-01: how an elf not yet on site reaches the form (NFR-01, NFR-03 keep the tool inside the hall office).
- G-02: nothing stops one elf answering twice; a postal address may repeat, and a second email creates a second free elf.
- G-84: the language the form itself is shown in is not stated.
- EC-09, DQ-29: correcting a mistyped email; re-answering is refused as a repeat.
- FR-QST-08, DQ-15: "every elf answers" needs the elf list, which the solution does not use. No case.
- DQ-28, G-06: retention of email, postal address and preferred station, and freeing records at season end. Deletion cannot be tested until a period is set.

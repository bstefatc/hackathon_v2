# E2 test cases: card lifecycle, print and history

> **Status:** draft by Claude Code (test-cases skill) for Maksym Dragomyrov, 16 December 2026. Not reviewed by the team. Conventions, evidence paths (`BE`, `FE`) and caveats: [README](README.md).

**Scope:** [E2 stories](../stories/E2-card-lifecycle-print-and-history.md), FR-CARD-01 to 10, ST-01, RULE-16.

| ID | Source / risk | Pri | Technique | Layer | Preconditions / data | Action | Expected result | Disposition / evidence |
|---|---|---|---|---|---|---|---|---|
| TC-010 | FR-CARD-01, FR-ORG-01, G-05, G-93; a card saved with an attribute missing | P1 | EP | api | Card missing code, board, station, revision, status or steps | Create a card | Refused for each missing attribute. No create route exists (G-93 leaves its starting status open), so this cannot be tested | blocked: G-05, G-93 |
| TC-011 | FR-CARD-02, ST-01; a third status stored | P0 | ST | api | Card in each status | Set a status outside the three; attempt needs update → current | Value rejected; needs update → current refused (409) | covered: `BE/test_cards_read.py::test_status_check_constraint`; `BE/test_confirm.py::test_confirm_needs_update_409` |
| TC-012 | FR-CARD-03; history missing or naming a person | P0 | ST | api | One card taken through file, revision, confirm and language arrival | Read `/history` | One entry per transition holding revision, time and request; language arrival has a language and no request; no user field | covered: `BE/test_requests.py::test_flag_writes_history_with_request`; `BE/test_cards_read.py::test_history_rows_carry_no_person`; `BE/test_select.py::test_language_event_history_row_has_language_no_request` |
| TC-013 | FR-CARD-04, FR-CARD-05, RULE-16; a stale card prints | P0 | EP | api+ui | Cards in current, needs update, paper to replace | Print each | needs update refused (409) and the button disabled; the other two print; the payload holds code, revision, print date | covered: `BE/test_cards_read.py::test_print_blocked_for_needs_update`, `::test_print_current_and_needs_replacement`, `::test_print_payload_code_line_fields`; `FE/pages/StationCards.test.tsx` (print disabled); `FE/components/PrintArea.test.tsx` |
| TC-014 | FR-CARD-06, NFR-09, FR-SG-10; unreadable or two-page print | P1 | Exploratory | manual | A card and a guide sheet with every station language, on the hall printer | Print on real paper; a gloved tester reads at arm's length | Each fits one page; code, revision, date and checking role and date readable without handling | manual: needs real paper; NFR-14 names no printer |
| TC-015 | FR-CARD-07/08; the form misses its guidance | P2 | EG | ui | Card edit form | Open edit | Content guidance text shows (point to a person for hazards; state no revision meaning) | covered (display only): `FE/pages/CardEdit.test.tsx` (content hint). Enforcement is not testable: FR-CARD-07 is blocked by DQ-12, FR-CARD-08 is free text |
| TC-016 | FR-CARD-09/10, EC-21; a lapsed card goes unseen | P1 | ST | api | Card past its review date; a renewal | Renew; list overdue | The date is renewed and the revision unchanged; the overdue card is listed for its role. The prototype has no review date column and a test asserts that | blocked: DQ-09; `BE/test_privacy_schema.py::test_no_review_date_column` asserts the opposite |

## Questions / deferred risks

- G-94: every history entry needs a change request, but language arrival and review renewal have none. TC-012 asserts the language-arrival row without one, as the prototype does.
- G-95: "print date" is the date of this printing or a stored value. TC-013 asserts only that the payload carries a date.

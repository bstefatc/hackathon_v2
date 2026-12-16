# E4 test cases: new revision, print and replace

> **Status:** draft by Claude Code (test-cases skill) for Maksym Dragomyrov, 16 December 2026. Not reviewed by the team. Conventions, evidence paths (`BE`, `FE`) and caveats: [README](README.md).

**Scope:** [E4 stories](../stories/E4-new-revision-print-and-replace.md), FR-UPD-01 to 06, FR-VIS-05, RULE-01, VAL-04, ST-01. The per-language step count (FR-LNG-06, VAL-03) is in [E5](E5-test-cases.md) TC-035.

| ID | Source / risk | Pri | Technique | Layer | Preconditions / data | Action | Expected result | Disposition / evidence |
|---|---|---|---|---|---|---|---|---|
| TC-031 | FR-VIS-05, EC-03; cards stuck at a role-less station | P1 | EP | api+ui | A role-less station, a needs-update card | Save a revision; confirm | Refused with the reason; the Edit button hidden. Requirement is Unresolved (DQ-01), prototype blocks | covered: `BE/test_revision.py::test_station_without_role_409`; `BE/test_confirm.py::test_confirm_at_station_without_role_409`; `FE/pages/StationCards.confirm.test.tsx` |
| TC-032 | FR-UPD-02/03, RULE-01; revision off by one, print blocked after save | P0 | BVA | api | K-021, rev 3, needs update | Save new steps; print | Rev 4, paper to replace, history written; two saves give +2; print succeeds at once | covered: `BE/test_revision.py::test_save_revision_raises_revision_and_status`, `::test_two_saves_raise_twice`, `::test_print_after_save_succeeds` |
| TC-033 | FR-UPD-01, PERM-03; who may write | P0 | DT | api | S, HA, HR, T, E | Save a revision | S, HA and own HR succeed; T and E 403. DQ-02 caveat: nobody logs in as the station role | covered: `BE/test_revision.py::test_revision_allowed_for_acting_roles`, `::test_revision_refused_for_technician_and_elf_403` |
| TC-034 | FR-UPD-04/05, VAL-04, ST-01; replacement without proof | P0 | ST | api | Cards in each status | Confirm without tick; confirm on needs update, on current, and twice | No tick 422, state unchanged; needs update 409; current 409; second confirm 409; with the tick current, history written, no spare-copy field | covered: `BE/test_confirm.py::test_confirm_without_tick_422`, `::test_confirm_needs_update_409`, `::test_confirm_current_409`, `::test_second_confirm_409`, `::test_refused_confirm_writes_no_history` |
| TC-036 | FR-UPD-06, EC-16; night shift misses day changes | P1 | Scenario | manual | A card changed in the day | Look for a paper hand-over path | Not defined. A test asserts no night view route | blocked: DQ-11 |

## Questions / deferred risks

- G-97: a mistake found after a revision is saved but before replacement has no path.
- G-98, VAL-04: a language-arrival card keeps its revision, so read literally it can never be confirmed. See [E5](E5-test-cases.md) TC-060 and TC-062.
- DQ-10, DQ-31: what the replacement tick proves, and whether every position carries the card.

# E7 test cases: positions before the season

> **Status:** draft by Claude Code (test-cases skill) for Maksym Dragomyrov, 16 December 2026. Not reviewed by the team. Conventions, evidence paths (`BE`, `FE`) and caveats: [README](README.md).

**Scope:** [E7 stories](../stories/E7-positions-before-the-season.md), FR-POS-01 to 13, RULE-07, RULE-14, ST-04, PERM-09, PERM-10, EC-06, EC-11 to 13. Language arrival caused by a selection is in [E5](E5-test-cases.md).

| ID | Source / risk | Pri | Technique | Layer | Preconditions / data | Action | Expected result | Disposition / evidence |
|---|---|---|---|---|---|---|---|---|
| TC-052 | FR-POS-01/02; contact fields on the roster | P0 | EP | api+ui | A filled and a free position | Read positions | Filled shows code, years, language only; no email, address or preferred station | covered: `BE/test_positions.py::test_positions_read_shape`; `FE/pages/Positions.test.tsx` |
| TC-053 | FR-POS-03/04, RULE-07; wrong order or missing elves | P1 | DT | api+ui | 60 free elves | Open the dropdown at Soldering and at Flashing | Group 1 is elves whose most experience is this station; then one group per station in hall then station order; every free elf appears; in-group order not asserted | covered: `BE/test_positions.py::test_free_elves_order_station_first_then_hall_station`; `FE/pages/Positions.test.tsx` (group headers). G-85 (first-season elf) open |
| TC-054 | FR-POS-06/07, VAL-09/10; accidental placement | P0 | EP | ui+api | Free position | Select with no elf; Select then Cancel or Esc; Select then "Yes, select" | Message and no change; position stays free; saved only on Yes | covered: `FE/pages/Positions.select.test.tsx` (3 tests); `BE/test_select.py::test_select_error_order` |
| TC-055 | FR-POS-08, RULE-14; double placement | P0 | EP | api | Elf A placed; position P filled | Select A again; select B into P | A leaves every dropdown; 409 for A; 409 `POSITION_TAKEN` for P | covered: `BE/test_select.py::test_select_same_elf_twice_409`, `::test_selected_elf_leaves_every_dropdown`, `::test_select_error_order`; `BE/test_positions.py::test_worker_in_at_most_one_position` |
| TC-056 | PERM-09/10, FR-POS-10; wrong role removes | P0 | DT | api+ui | S, HA, own HR, other HR, T, E | Select; remove | Select: S, HA, own HR allowed. Remove: S and HA only; HR sees no Remove button | covered: `BE/test_select.py::test_select_roles`, `::test_remove_roles`; `BE/test_positions.py::test_can_place_and_can_remove_per_role`; `FE/pages/Positions.select.test.tsx` (no Remove) |
| TC-057 | FR-POS-09, EC-06/13, FR-LNG-05; removal side effects | P1 | ST | api+ui | Soldering, Polish elf placed | Remove | Position free; elf back in every dropdown; Polish drops from the languages; card statuses unchanged; Cancel keeps both | covered: `BE/test_select.py::test_remove_frees_elf_changes_no_card`, `::test_remove_drops_language_keeps_status`; `FE/pages/Positions.select.test.tsx` (R1-54) |
| TC-058 | EC-11; empty dropdown | P2 | EP | ui | No free elf | Open a free position | A message shows; position stays free | covered: `FE/pages/Positions.test.tsx` (red line) |
| TC-059 | FR-POS-11/12, OUT-07, EC-12; unplaced or unsent elf | P1 | Scenario | api | A placed elf | Send details by the chosen method | Not definable: no sending system, and NFR-03 forbids outbound calls | blocked: DQ-16, DQ-13 |

## Questions / deferred risks

- FR-POS-13 (no automatic placement) is an absence: inspect the route list when [TC-099](journeys-test-cases.md) runs. No separate row.
- G-86: an elf removed after working details were sent is never told.
- DQ-34, EC-06: whether a departed elf becomes free again. TC-057 asserts the prototype (freed).
- DQ-05, DQ-14: whether the tool may store and use station of experience, language and preferred station at all. TC-052 to TC-053 rest on the team design.

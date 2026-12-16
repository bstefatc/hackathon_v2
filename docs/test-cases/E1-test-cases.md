# E1 test cases: factory structure and station tiles

> **Status:** draft by Claude Code (test-cases skill) for Maksym Dragomyrov, 16 December 2026. Not reviewed by the team. Conventions, evidence paths (`BE`, `FE`) and caveats: [README](README.md).

**Scope:** [E1 stories](../stories/E1-factory-structure-and-station-tiles.md), FR-ORG-01 to 05, FR-VIS-04, IN-01. Register maintenance (US-1.5, G-05) is NOT READY; its create-card and create-station risk sits in [E2](E2-test-cases.md) TC-010.

| ID | Source / risk | Pri | Technique | Layer | Preconditions / data | Action | Expected result | Disposition / evidence |
|---|---|---|---|---|---|---|---|---|
| TC-008 | FR-ORG-01/02; level or board gaps | P1 | Scenario | api | Six seeded halls; board EL-03 used at six stations | List halls; open each station's EL-03 cards | Six halls; unique station names per hall; each station shows only its own EL-03 cards | covered: `BE/test_halls.py::test_halls_list_six_with_station_counts`, `::test_station_names_unique_in_hall`, `::test_board_has_cards_at_six_stations`; `BE/test_positions.py::test_position_number_unique_per_station` |
| TC-009 | FR-ORG-03/04/05, FR-VIS-04; role is a person, or tile counts are wrong | P1 | EP | api+ui | A station with a role and one without; 3 positions with 2 held | Read hall and station tiles | "not assigned" where there is no role; role is a role reference, never free text; "Positions: 2 of 3 filled"; guide sheet and open-question counts shown | covered: `BE/test_halls.py::test_station_without_role_shows_null`, `::test_station_tile_guide_counts`; `BE/test_privacy_schema.py::test_station_responsible_is_role_fk_nullable`; `FE/pages/Hall.test.tsx` |

## Questions / deferred risks

- US-1.5, G-05: nothing creates or retires halls, stations, boards or cards, and FR-SG-01 ("creating a station creates its guide") cannot be tested. No row until the team decides.
- G-91, G-92: the role list for FR-ORG-03 and the six hall names for IN-10 are not named, so a "free text refused" case has no data.

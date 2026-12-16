# E8 test cases: anonymous near-miss notes

> **Status:** draft by Claude Code (test-cases skill) for Maksym Dragomyrov, 16 December 2026. Not reviewed by the team. Conventions, evidence paths (`BE`, `FE`) and caveats: [README](README.md).

**Scope:** [E8 stories](../stories/E8-anonymous-near-miss-notes.md), FR-NM-01 to 04, RULE-12, VAL-05, PERM-06, PERM-07, EC-17. Note counts in the report are in [E10](E10-test-cases.md).

| ID | Source / risk | Pri | Technique | Layer | Preconditions / data | Action | Expected result | Disposition / evidence |
|---|---|---|---|---|---|---|---|---|
| TC-007 | PERM-06, G-04; no role can leave a note | P1 | DT | api | E, T, S, HA, HR | Leave a note against a card | PERM-06 says "anyone in the hall office"; E and T open nothing else, so it is unclear who may | blocked: G-04; `BE/test_notes.py::test_notes_refused_for_technician_and_elf` shows today's rule |
| TC-037 | FR-NM-01/02, RULE-12; note re-identifies | P0 | BVA | api | Clock 2026-12-31T23:59Z, then 2027-01-01T00:00Z | Leave a note | Only card, month and text stored (2026-12, then 2027-01); no name, role or time | covered: `BE/test_notes.py::test_leave_note_stores_card_month_text_only`, `::test_note_month_from_clock` (the 1 Jan case). The 31 Dec case is not asserted |
| TC-038 | VAL-05; time or shift in a note | P0 | EP | api+ui | Text "Seen at 14:00", "on the night shift" | Submit | 422, text kept in the form | covered: `BE/test_notes.py::test_note_with_clock_time_refused`, `::test_note_with_shift_refused`; `FE/pages/StationCards.notes.test.tsx`. Person-name rule undefined (G-71) |
| TC-039 | FR-NM-03, PERM-07; text read by the wrong roles | P0 | DT | api | S, HA, HR, T, E | Read the notes | AC: only the station's role. The prototype lets S, HA and HR read | blocked: DQ-02; `BE/test_notes.py::test_reader_roles_read_notes_sorted` |
| TC-040 | FR-NM-04; counts by station, bench or shift | P0 | Review | api | Seeded notes | Read tiles and report | Counts by hall and month only; no per-station note count | covered: `BE/test_halls.py::test_tile_has_no_note_count_only_reader_flag`; `BE/test_report.py::test_report_notes_by_hall_month`, `::test_report_has_no_station_or_person_keys` |

## Questions / deferred risks

- G-71: VAL-05 gives two examples (a time, a shift) and no rule for a note naming a person.
- G-72: note retention, read or deleted state, the stored month's year, and the link to the revision a note led to are not stated.
- EC-17, DQ-22: a note on a one-bench or single-technician station may point to one elf; the Council judges. No case.
- TC-037: the 31 December 23:59Z boundary is not asserted today; add it when the case is automated.

# E5 test cases: station languages and translation

> **Status:** draft by Claude Code (test-cases skill) for Maksym Dragomyrov, 16 December 2026. Not reviewed by the team. Conventions, evidence paths (`BE`, `FE`) and caveats: [README](README.md).

**Scope:** [E5 stories](../stories/E5-station-languages-and-translation.md), FR-LNG-01 to 10, RULE-04 to 06, VAL-03, EC-04, EC-05, EC-20. Selecting an elf (the trigger) is in [E7](E7-test-cases.md).

| ID | Source / risk | Pri | Technique | Layer | Preconditions / data | Action | Expected result | Disposition / evidence |
|---|---|---|---|---|---|---|---|---|
| TC-035 | FR-LNG-06, VAL-03; unequal step counts | P1 | BVA | api | English 4 steps | Save a translation with 3 and with 5 steps; with blank lines | Refused both ways, nothing saved; blank lines trimmed | covered: `BE/test_revision.py::test_step_count_mismatch_422`, `::test_language_mismatch_422`, `::test_refused_save_changes_nothing`, `::test_lines_trimmed_empty_dropped` |
| TC-060 | FR-LNG-02, RULE-01/05/06, EC-04; language arrival | P0 | DT | api | Soldering: current, needs-update and paper-to-replace cards; Polish, English, repeat-Polish elves | Select each | New Polish: only current cards move to paper to replace, revision unchanged, others and other stations unchanged, card names Polish. English or a language already there: no change. After removing the Polish elf, a Polish select arrives again | covered: `BE/test_select.py::test_new_language_sends_current_cards_to_replacement`, `::test_english_or_known_language_changes_nothing`, `::test_same_language_again_after_removal_triggers_again`. Language is DQ-17 |
| TC-061 | FR-LNG-03; unwarned select | P1 | EP | ui | New language; known language; no current cards | Open the dialog | Warning with the number of cards for the new language; none otherwise | covered: `FE/pages/Positions.select.test.tsx` (3 R1-53 tests) |
| TC-062 | FR-LNG-04; wrong confirm tick | P1 | EP | api+ui | A language-arrival card | Open the confirm form | Tick reads "The card in every language of the station hangs at every position"; the marker clears after revision or confirm | covered: `BE/test_select.py::test_confirm_tick_detail_for_new_language`, `::test_new_language_marker_cleared_by_revision_and_confirm`; `FE/pages/StationCards.confirm.test.tsx` (R1-53) |
| TC-063 | FR-LNG-01, RULE-04, EC-05; wrong print language | P1 | EP | api | Station with no holders; with a Polish holder; print "fr" | Read languages; print | English only, then English and Polish; a language the station lacks is refused | covered: `BE/test_positions.py::test_station_languages_derived_from_placed_elves`, `::test_card_texts_follow_placed_elves`; `BE/test_cards_read.py::test_print_language_must_be_station_language` |
| TC-064 | FR-LNG-07/08; unchecked safety translation | P0 | DT | api | A card with hazard steps; a new language with no checker | Print | Hazard steps print in the original only; an unchecked translation is not "checked". Nothing marks hazard text (G-81) | blocked: DQ-18, G-81 |
| TC-065 | FR-LNG-09; machine text unlabelled | P1 | EP | api+ui | Card and guide sheet in a translated language | Print | A machine marker shows on every machine-translated block; none on English | covered: `BE/test_cards_read.py::test_print_machine_flag_only_for_non_english`; `FE/components/PrintArea.test.tsx`; `FE/components/GuidePrintArea.test.tsx` |
| TC-066 | FR-LNG-10, EC-20; blank print | P1 | EP | api | A language with no text | Print a card and a guide sheet | One stated fallback. Cards print a machine translation, sheets print "Translation to come." | blocked: DQ-19 |

## Questions / deferred risks

- DQ-17: where station languages come from. TC-060 and TC-063 rest on the team-design source (placed elves) and would change if Elf People at hiring supplies them.
- G-82: no source holds the language-name list (IN-11, VAL-14), so a "free text refused" case has no data.
- G-98: VAL-04 needs a saved new revision, but a language-arrival card keeps its revision. TC-062 asserts the tick wording only; whether such a card can be confirmed is open.
- G-83: a guide answer is stored in one language but prints in every station language. No entity holds guide translations or the machine flag.

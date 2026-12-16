import { test, expect } from '../../fixtures';
import {
  CONFIRM_FORM_STATION,
  CONFIRM_TICK_LABEL,
  CURRENT_LABEL,
  ENGLISH,
  KNOWN_LANGUAGE_STATION,
  MACHINE_MARKER,
  NEW_LANGUAGE_TITLE_PATTERN,
  NO_CURRENT_STATION,
  POLISH,
  PLAIN_TICK_LABEL,
  PRINT_STATION,
  UKRAINIAN,
  UNTRANSLATED_STEPS,
  WARNING_STATION,
  newLanguageNotice,
  newLanguageWarning,
} from '../../data/e5-languages';
import { askToSelectElf, openPositionsAsSanta } from '../../steps/position.steps';
import { cardAt, openCardAsSanta, stationIdAt } from '../../steps/card.steps';

// Oracle: docs/test-cases/E5-test-cases.md (TC-061, TC-062, TC-065); docs/requirements.md FR-LNG-03, FR-LNG-04, FR-LNG-09.
// TC-061 opens the one-way select dialog and cancels it: nothing is written. The first two cases read only and run
// against the shared demo server; the others place an elf through the API first (the seatElf fixture, which skips
// them anywhere but a freshly seeded server on this machine) and own a station each.
// The browser print dialog is not driven: the sheet it would print is read with print media emulated.
// FR-LNG-09 is Unresolved (DQ-19): the oracle is the prototype's marker line. The guide-sheet half of TC-065 is not
// here (see e5-station-languages-writes.spec.ts).

test.describe('TC-061 the select dialog warns when the elf brings a new language', () => {
  test('FR-LNG-03: [TC-061] choosing a Polish elf at a station that reads English only warns how many current cards go to paper to replace', async ({
    page,
    hallsApi,
    positionsApi,
  }) => {
    const view = await positionsApi.view(await stationIdAt(hallsApi, WARNING_STATION));
    expect(view.languages, 'the station reads English only').toEqual([ENGLISH]);
    expect(view.current_cards, 'the station holds current cards').toBeGreaterThan(0);
    const positions = await openPositionsAsSanta(page, WARNING_STATION.hall, WARNING_STATION.station);

    await askToSelectElf(positions, 1, POLISH.name);

    const warning = newLanguageWarning(POLISH, view.current_cards);
    await expect(positions.warning).toContainText(warning.title);
    await expect(positions.warning).toContainText(warning.body);
    await positions.cancel();
  });

  test('FR-LNG-03: [TC-061] choosing an English elf shows no warning', async ({ page }) => {
    const positions = await openPositionsAsSanta(page, WARNING_STATION.hall, WARNING_STATION.station);

    await askToSelectElf(positions, 1, ENGLISH.name);

    await expect(positions.dialog).toBeVisible();
    await expect(positions.warning).toHaveCount(0);
    await positions.cancel();
  });

  test('FR-LNG-03: [TC-061] choosing a Polish elf at a station that already reads Polish shows no warning', async ({
    page,
    hallsApi,
    seatElf,
  }) => {
    await seatElf(await stationIdAt(hallsApi, KNOWN_LANGUAGE_STATION), POLISH.code);
    const positions = await openPositionsAsSanta(page, KNOWN_LANGUAGE_STATION.hall, KNOWN_LANGUAGE_STATION.station);

    await askToSelectElf(positions, 2, POLISH.name);

    await expect(positions.dialog).toBeVisible();
    await expect(positions.warning).toHaveCount(0);
    await positions.cancel();
  });

  test('FR-LNG-03: [TC-061] choosing an elf with a new language at a station with no current card warns that no card changes now', async ({
    page,
    hallsApi,
    positionsApi,
    seatElf,
  }) => {
    const stationId = await stationIdAt(hallsApi, NO_CURRENT_STATION);
    await seatElf(stationId, POLISH.code);
    expect((await positionsApi.view(stationId)).current_cards, 'the arrival left no current card').toBe(0);
    const positions = await openPositionsAsSanta(page, NO_CURRENT_STATION.hall, NO_CURRENT_STATION.station);

    await askToSelectElf(positions, 2, UKRAINIAN.name);

    const warning = newLanguageWarning(UKRAINIAN, 0);
    await expect(positions.warning).toContainText(warning.title);
    await expect(positions.warning).toContainText(warning.body);
    await expect(positions.warning).toContainText(NEW_LANGUAGE_TITLE_PATTERN);
    await positions.cancel();
  });
});

test.describe('TC-062 the confirm form of a language-arrival card', () => {
  test('FR-LNG-04: [TC-062] names the language that arrived and carries the language tick instead of the usual one; confirming makes the card current', async ({
    page,
    hallsApi,
    seatElf,
  }) => {
    const { stationId, card } = await cardAt(hallsApi, CONFIRM_FORM_STATION);
    await seatElf(stationId, POLISH.code);
    const cards = await openCardAsSanta(page, CONFIRM_FORM_STATION.hall, CONFIRM_FORM_STATION.station, card.code);

    await expect(cards.newLanguageNotice(newLanguageNotice(POLISH))).toBeVisible();
    await expect(cards.confirmTick(CONFIRM_TICK_LABEL)).toBeVisible();
    await expect(cards.confirmTick(PLAIN_TICK_LABEL)).toHaveCount(0);

    await cards.confirmReplacement(CONFIRM_TICK_LABEL);

    await expect(cards.statusBadge(CURRENT_LABEL)).toBeVisible();
    await expect(cards.confirmTick(CONFIRM_TICK_LABEL), 'the confirm form is gone').toHaveCount(0);
    await expect(cards.newLanguageNotice(newLanguageNotice(POLISH)), 'the marker is cleared').toHaveCount(0);
  });
});

test.describe('TC-065 a machine translation is marked on the printed sheet', () => {
  test('FR-LNG-09: [TC-065] a Polish text equal to the English one prints with the machine-translation line; the English sheet does not', async ({
    page,
    hallsApi,
    cardsApi,
    seatElf,
  }) => {
    const { stationId, card } = await cardAt(hallsApi, PRINT_STATION);
    await seatElf(stationId, POLISH.code);
    expect((await cardsApi.revise(stationId, card.code, UNTRANSLATED_STEPS)).status(), 'save').toBe(200);
    const cards = await openCardAsSanta(page, PRINT_STATION.hall, PRINT_STATION.station, card.code);

    await cards.print();
    await expect(cards.printMachineMarker(MACHINE_MARKER), 'the English sheet').toHaveCount(0);

    await cards.backToScreen();
    await cards.chooseLanguage(POLISH.name);
    await cards.print();
    await expect(cards.printMachineMarker(MACHINE_MARKER), 'the Polish sheet').toBeVisible();
  });
});

import { test, expect } from '../../fixtures';
import {
  DROPDOWN_STATIONS,
  ELF_REQUIRED,
  ENGLISH,
  NO_WRITE_STATION,
  SELECT_DIALOG_TITLE,
  experienceGroupLabel,
} from '../../data/e7-positions';
import { stationIdAt } from '../../steps/card.steps';
import { firstFreePosition, stationsInFactoryOrder } from '../../steps/placement.steps';
import { askToSelectElf, openPositionsAsSanta } from '../../steps/position.steps';

// Oracle: docs/test-cases/E7-test-cases.md (TC-053, TC-054); docs/requirements.md FR-POS-03, FR-POS-04, FR-POS-06,
// FR-POS-07, RULE-07, VAL-09, VAL-10. Read only against the shared demo server: the dropdown is opened, and Select is
// clicked without an elf, then with one and cancelled. Nothing is written. The cases that click "Yes, select" are in
// e7-positions-writes.spec.ts.

for (const where of DROPDOWN_STATIONS) {
  test.describe(`TC-053 the dropdown of free elves at ${where.station}`, () => {
    test(`RULE-07: [TC-053] the first group is the elves whose most experience is ${where.station}, then one group per station in hall then station order, and the line announces every elf listed`, async ({
      page,
      hallsApi,
    }) => {
      const order = await stationsInFactoryOrder(hallsApi);
      const positions = await openPositionsAsSanta(page, where.hall, where.station);
      const select = positions.anyFreeSelect;
      await expect(select).toBeVisible();

      const labels = await positions.groupLabels(select);

      expect(labels[0], 'group 1 is this station').toBe(experienceGroupLabel(where));
      expect(labels.slice(1), 'the other groups follow hall then station order').toEqual(
        order.map((s) => s.label).filter((label) => label !== labels[0] && labels.includes(label)),
      );
      await expect(positions.elfOptions(select), 'every free elf is listed once').toHaveCount(
        await positions.announcedFreeCount(select),
      );
    });
  });
}

test.describe('TC-054 Select does nothing until an elf is chosen and the choice is confirmed', () => {
  test('FR-POS-06: [TC-054] Select with no elf chosen shows "Choose a free elf from the list first." and opens no dialog; the position stays free', async ({
    page,
    hallsApi,
    positionsApi,
  }) => {
    const free = firstFreePosition(await positionsApi.view(await stationIdAt(hallsApi, NO_WRITE_STATION)));
    const positions = await openPositionsAsSanta(page, NO_WRITE_STATION.hall, NO_WRITE_STATION.station);

    await positions.clickSelect(free.number);

    await expect(positions.alert).toHaveText(ELF_REQUIRED.detail);
    await expect(positions.dialog).toBeHidden();
    await expect(positions.freeSelect(free.number), 'the position is still free').toBeVisible();
  });

  for (const closing of ['Cancel', 'Esc'] as const) {
    test(`FR-POS-07: [TC-054] Select then ${closing} closes the dialog and the position stays free`, async ({
      page,
      hallsApi,
      positionsApi,
    }) => {
      const stationId = await stationIdAt(hallsApi, NO_WRITE_STATION);
      const free = firstFreePosition(await positionsApi.view(stationId));
      const positions = await openPositionsAsSanta(page, NO_WRITE_STATION.hall, NO_WRITE_STATION.station);
      await askToSelectElf(positions, free.number, ENGLISH.name);
      await expect(positions.dialog).toContainText(SELECT_DIALOG_TITLE);

      if (closing === 'Cancel') await positions.cancel();
      else await positions.pressEscape();

      await expect(positions.dialog).toBeHidden();
      await expect(positions.freeSelect(free.number), 'the position is still free on the screen').toBeVisible();
      const after = (await positionsApi.view(stationId)).positions.find((p) => p.id === free.id);
      expect(after?.elf, 'nothing was saved').toBeNull();
    });
  }
});

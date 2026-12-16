import { test, expect } from '../../fixtures';
import {
  ENGLISH,
  HALL_RESPONSIBLE_UI_STATION,
  REMOVE_DIALOG_TEXT,
  ROLE_LABELS,
  SELECT_UI_STATION,
  SHAPE_UI_STATION,
  filledRowCells,
} from '../../data/e7-positions';
import { stationIdAt } from '../../steps/card.steps';
import { firstFreePosition } from '../../steps/placement.steps';
import { askToSelectElf, openPositionsAsRole, openPositionsAsSanta } from '../../steps/position.steps';

// Oracle: docs/test-cases/E7-test-cases.md (TC-052, TC-054, TC-056, TC-057); docs/requirements.md FR-POS-01, FR-POS-02,
// FR-POS-07, FR-POS-09, FR-POS-10, PERM-09, PERM-10, VAL-10, EC-13.
// These cases place or remove elves. Setup seats English elves through the API (the seatEnglishElves fixture frees them
// after the test); "Yes, select" is clicked on the screen and its elf is freed by restoreStation. English changes no
// card. The Santa cases share one station, so they run one after another; the hall responsible has a station of its own.
// TC-057: "Polish drops from the languages" is asserted in the API spec; here the screen's part is the freed position
// and the elf back in the list.

test.describe('Santa places and removes elves at one station', () => {
  test.describe.configure({ mode: 'serial' });

  test('FR-POS-01: [TC-052] a filled position shows the elf code, years and language and nothing else; a free position shows a dropdown', async ({
    page,
    hallsApi,
    positionsApi,
    seatEnglishElves,
  }) => {
    const stationId = await stationIdAt(hallsApi, SHAPE_UI_STATION);
    const [placed] = await seatEnglishElves(stationId, 1);
    const view = await positionsApi.view(stationId);
    const filled = view.positions.find((p) => p.id === placed.positionId)!;
    const free = firstFreePosition(view);

    const positions = await openPositionsAsSanta(page, SHAPE_UI_STATION.hall, SHAPE_UI_STATION.station);

    await expect(positions.cells(filled.number)).toHaveText(filledRowCells(filled.number, filled.elf!));
    await expect(positions.row(filled.number)).not.toContainText(/prefers|@/);
    await expect(positions.freeSelect(free.number), 'a free position offers the dropdown').toBeVisible();
  });

  test('FR-POS-07: [TC-054] Select then "Yes, select" saves the elf: the row names it and the position is filled for good', async ({
    page,
    hallsApi,
    positionsApi,
    restoreStation,
  }) => {
    const stationId = await stationIdAt(hallsApi, SELECT_UI_STATION);
    await restoreStation(stationId);
    const free = firstFreePosition(await positionsApi.view(stationId));
    const positions = await openPositionsAsSanta(page, SELECT_UI_STATION.hall, SELECT_UI_STATION.station);
    await askToSelectElf(positions, free.number, ENGLISH.name);

    await positions.confirmSelect();

    await expect(positions.removeButton(free.number), 'the row is now filled').toBeVisible();
    await expect(positions.freeSelect(free.number)).toHaveCount(0);
    const saved = (await positionsApi.view(stationId)).positions.find((p) => p.id === free.id);
    await expect(positions.elfCode(free.number), 'the row names the chosen elf').toHaveText(saved!.elf!.code);
  });

  test('FR-POS-09: [TC-057] Remove then Cancel keeps the elf and the position filled', async ({
    page,
    hallsApi,
    positionsApi,
    seatEnglishElves,
  }) => {
    const stationId = await stationIdAt(hallsApi, SELECT_UI_STATION);
    const [placed] = await seatEnglishElves(stationId, 1);
    const number = (await positionsApi.view(stationId)).positions.find((p) => p.id === placed.positionId)!.number;
    const positions = await openPositionsAsSanta(page, SELECT_UI_STATION.hall, SELECT_UI_STATION.station);
    await positions.askToRemove(number);
    await expect(positions.removeDialog).toContainText(REMOVE_DIALOG_TEXT);

    await positions.cancelRemove();

    await expect(positions.removeButton(number), 'the row still holds the elf').toBeVisible();
    const after = (await positionsApi.view(stationId)).positions.find((p) => p.id === placed.positionId);
    expect(after?.elf?.id, 'nothing was removed').toBe(placed.elfId);
  });

  test('FR-POS-09: [TC-057] Remove then "Yes, remove" frees the position and the elf is offered again', async ({
    page,
    hallsApi,
    positionsApi,
    seatEnglishElves,
  }) => {
    const stationId = await stationIdAt(hallsApi, SELECT_UI_STATION);
    const [placed] = await seatEnglishElves(stationId, 1);
    const view = await positionsApi.view(stationId);
    const row = view.positions.find((p) => p.id === placed.positionId)!;
    const positions = await openPositionsAsSanta(page, SELECT_UI_STATION.hall, SELECT_UI_STATION.station);
    await positions.askToRemove(row.number);
    await expect(positions.removeDialog).toContainText(row.elf!.code);

    await positions.confirmRemove();

    await expect(positions.freeSelect(row.number), 'the position is free again').toBeVisible();
    await expect(positions.elfOption(positions.freeSelect(row.number), row.elf!.code), 'the elf is in the dropdown').toHaveCount(1);
    const after = (await positionsApi.view(stationId)).positions.find((p) => p.id === placed.positionId);
    expect(after?.elf, 'the removal was saved').toBeNull();
  });
});

test.describe('TC-056 the Electronics hall responsible places elves but cannot remove them', () => {
  test('PERM-10: [TC-056] the Electronics hall responsible sees no Remove button on a filled position and still sees Select on a free one', async ({
    page,
    hallsApi,
    positionsApi,
    seatEnglishElves,
  }) => {
    const stationId = await stationIdAt(hallsApi, HALL_RESPONSIBLE_UI_STATION);
    const [placed] = await seatEnglishElves(stationId, 1);
    const view = await positionsApi.view(stationId);
    const filled = view.positions.find((p) => p.id === placed.positionId)!;
    const free = firstFreePosition(view);

    const positions = await openPositionsAsRole(page, ROLE_LABELS.hallResponsible, HALL_RESPONSIBLE_UI_STATION.station);

    await expect(positions.elfCode(filled.number), 'the filled position names its elf').toHaveText(filled.elf!.code);
    await expect(positions.removeButton(filled.number)).toHaveCount(0);
    await expect(positions.selectButton(free.number), 'the free position can be filled').toBeVisible();
  });
});

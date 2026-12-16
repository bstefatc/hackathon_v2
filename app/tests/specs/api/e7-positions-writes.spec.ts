import { test, expect } from '../../fixtures';
import type { PositionsView } from '../../api/types';
import { cardStatesAt, stationIdAt } from '../../steps/card.steps';
import { firstFreePosition, freeEnglishElves, placeFreeEnglishElf } from '../../steps/placement.steps';
import { jsonKeys } from '../../utils/json';
import {
  CONTACT_KEYS,
  DOUBLE_PLACEMENT_STATION,
  ELF_NOT_FREE,
  ENGLISH,
  FILLED_ELF_KEYS,
  FORBIDDEN_ROLE,
  OTHER_HALL_STATION,
  POLISH,
  POSITION_TAKEN,
  REMOVAL_STATION,
  ROLE_REMOVE_STATION,
  ROLE_SELECT_STATION,
  ROLES,
  SHAPE_API_STATION,
} from '../../data/e7-positions';

// Oracle: docs/test-cases/E7-test-cases.md (TC-052, TC-055, TC-056, TC-057); docs/requirements.md FR-POS-01, FR-POS-02,
// FR-POS-08, FR-POS-09, FR-POS-10, RULE-14, PERM-09, PERM-10, EC-06, EC-13, FR-LNG-05.
// These cases place elves. English elves change no card and are freed again after each test (the seatEnglishElves and
// restoreStation fixtures), so they may share the demo server. TC-057 places a Polish elf, which moves cards for good:
// it uses seatElf and so runs only against a server on this machine, freshly seeded. Each case that writes owns a
// station (data/e7-positions.ts); the cases that share one run one after another.
// TC-056: the demo has one hall responsible, for Electronics, so "other HR" is that role at a station of another hall.
// DQ-34 and EC-06: whether a departed elf becomes free again is open; TC-057 asserts the prototype (freed).

const positionOf = (view: PositionsView, positionId: number) => view.positions.find((p) => p.id === positionId);

test.describe('TC-052 a filled position names the elf by code, years and language only', () => {
  test('FR-POS-01: [TC-052] a filled position shows code, years and language and no contact detail or preference; a free one shows no elf', async ({
    hallsApi,
    positionsApi,
    seatEnglishElves,
  }) => {
    const stationId = await stationIdAt(hallsApi, SHAPE_API_STATION);
    const [placed] = await seatEnglishElves(stationId, 1);

    const view = await positionsApi.view(stationId);

    const filled = positionOf(view, placed.positionId);
    expect(filled?.elf, 'the filled position names its elf').not.toBeNull();
    expect(Object.keys(filled!.elf!).sort()).toEqual(FILLED_ELF_KEYS);
    expect(filled!.elf!.id).toBe(placed.elfId);
    expect(filled!.elf!.language).toEqual(ENGLISH);
    expect(filled!.elf!.code).toMatch(/^ELF-\d+$/);
    expect(filled!.elf!.years).toBeGreaterThanOrEqual(0);
    const free = view.positions.filter((p) => p.id !== placed.positionId);
    expect(free.length, 'the station has a free position too').toBeGreaterThan(0);
    for (const position of free) expect(position.elf, `position ${position.number} is free`).toBeNull();
    const keys = jsonKeys(JSON.stringify(view.positions));
    for (const key of CONTACT_KEYS) expect(keys, `no "${key}" in a position row`).not.toContain(key);
  });
});

test.describe('TC-055 an elf sits in one position, a position holds one elf', () => {
  test.describe.configure({ mode: 'serial' });

  test('RULE-14: [TC-055] a seated elf is in no dropdown and cannot be seated again: 409 ELF_NOT_FREE', async ({
    hallsApi,
    positionsApi,
    seatEnglishElves,
  }) => {
    const stationId = await stationIdAt(hallsApi, DOUBLE_PLACEMENT_STATION);
    const [placed] = await seatEnglishElves(stationId, 1);
    const view = await positionsApi.view(stationId);
    const secondPosition = firstFreePosition(view);

    for (const where of [DOUBLE_PLACEMENT_STATION, SHAPE_API_STATION, OTHER_HALL_STATION]) {
      const dropdown = await positionsApi.view(await stationIdAt(hallsApi, where));
      const listed = dropdown.free_groups.flatMap((g) => g.elves.map((e) => e.id));
      expect(listed, `the seated elf is not offered at ${where.station}`).not.toContain(placed.elfId);
    }
    const again = await positionsApi.select(secondPosition.id, placed.elfId);

    expect(again.status()).toBe(ELF_NOT_FREE.status);
    expect(await again.json()).toEqual({ detail: ELF_NOT_FREE.detail, code: ELF_NOT_FREE.code });
    const after = await positionsApi.view(stationId);
    expect(positionOf(after, secondPosition.id)?.elf, 'the second position is still free').toBeNull();
    expect(positionOf(after, placed.positionId)?.elf?.id, 'the elf stays where it was').toBe(placed.elfId);
  });

  test('RULE-14: [TC-055] a filled position refuses a second elf: 409 POSITION_TAKEN, and it keeps the first', async ({
    hallsApi,
    positionsApi,
    seatEnglishElves,
  }) => {
    const stationId = await stationIdAt(hallsApi, DOUBLE_PLACEMENT_STATION);
    const [placed] = await seatEnglishElves(stationId, 1);
    const other = freeEnglishElves(await positionsApi.view(stationId))[0];

    const taken = await positionsApi.select(placed.positionId, other.id);

    expect(taken.status()).toBe(POSITION_TAKEN.status);
    expect(await taken.json()).toEqual({ detail: POSITION_TAKEN.detail, code: POSITION_TAKEN.code });
    const after = await positionsApi.view(stationId);
    expect(positionOf(after, placed.positionId)?.elf?.id, 'the position keeps its elf').toBe(placed.elfId);
    expect(
      after.positions.map((p) => p.elf?.id),
      'the refused elf sits nowhere at the station',
    ).not.toContain(other.id);
  });
});

test.describe('TC-056 who may place and who may remove', () => {
  test.describe.configure({ mode: 'serial' });

  test('PERM-09: [TC-056] Santa, a halls administrator and the Electronics hall responsible place an elf at an Electronics station; the technician and the seasonal elf are refused, and so is the hall responsible at another hall', async ({
    hallsApi,
    positionsApi,
    positionsApiAs,
    restoreStation,
  }) => {
    const stationId = await stationIdAt(hallsApi, ROLE_SELECT_STATION);
    await restoreStation(stationId);
    const view = await positionsApi.view(stationId);
    const free = view.positions.filter((p) => p.elf === null);
    expect(free.length, 'four free positions').toBe(4);

    for (const [index, role] of [ROLES.santa, ROLES.administrator, ROLES.hallResponsible].entries()) {
      const { response, elfId } = await placeFreeEnglishElf(await positionsApiAs(role), view, free[index].id);
      expect(response.status(), `${role} places an elf`).toBe(200);
      expect((await response.json()).position.elf.id).toBe(elfId);
    }
    const left = free[3];
    for (const role of [ROLES.technician, ROLES.seasonalElf]) {
      const { response, elfId } = await placeFreeEnglishElf(await positionsApiAs(role), view, left.id);
      expect(response.status(), `${role} is refused`).toBe(FORBIDDEN_ROLE.status);
      expect(positionOf(await positionsApi.view(stationId), left.id)?.elf?.id, `${role} placed nothing`).not.toBe(elfId);
    }

    const otherStationId = await stationIdAt(hallsApi, OTHER_HALL_STATION);
    const otherView = await positionsApi.view(otherStationId);
    const target = firstFreePosition(otherView);
    const refused = await placeFreeEnglishElf(await positionsApiAs(ROLES.hallResponsible), otherView, target.id);
    expect(refused.response.status()).toBe(FORBIDDEN_ROLE.status);
    expect((await refused.response.json()).code).toBe(FORBIDDEN_ROLE.code);
    expect(
      positionOf(await positionsApi.view(otherStationId), target.id)?.elf?.id,
      'the other hall got no elf from the Electronics hall responsible',
    ).not.toBe(refused.elfId);

    const after = await positionsApi.view(stationId);
    expect(after.positions.filter((p) => p.elf !== null).map((p) => p.id), 'three seated, one free').toEqual(
      free.slice(0, 3).map((p) => p.id),
    );
    expect(positionOf(after, left.id)?.elf, 'the refused roles left the fourth position free').toBeNull();
  });

  test('PERM-10: [TC-056] Santa and a halls administrator remove an elf; the Electronics hall responsible, the technician and the seasonal elf are refused and the elf stays', async ({
    hallsApi,
    positionsApi,
    positionsApiAs,
    seatEnglishElves,
  }) => {
    const stationId = await stationIdAt(hallsApi, ROLE_REMOVE_STATION);
    const [first, second] = await seatEnglishElves(stationId, 2);

    for (const role of [ROLES.hallResponsible, ROLES.technician, ROLES.seasonalElf]) {
      const refused = await (await positionsApiAs(role)).remove(first.positionId);
      expect(refused.status(), `${role} may not remove`).toBe(FORBIDDEN_ROLE.status);
      expect((await refused.json()).code).toBe(FORBIDDEN_ROLE.code);
    }
    const seated = await positionsApi.view(stationId);
    expect(positionOf(seated, first.positionId)?.elf?.id, 'the elf stays after the refusals').toBe(first.elfId);

    const bySanta = await positionsApi.remove(first.positionId);
    const byAdministrator = await (await positionsApiAs(ROLES.administrator)).remove(second.positionId);

    expect(bySanta.status()).toBe(200);
    expect(byAdministrator.status()).toBe(200);
    const after = await positionsApi.view(stationId);
    expect(positionOf(after, first.positionId)?.elf).toBeNull();
    expect(positionOf(after, second.positionId)?.elf).toBeNull();
  });

  test('PERM-09: [TC-056] the position list tells each role whether it may place and whether it may remove', async ({
    hallsApi,
    positionsApiAs,
  }) => {
    const stationId = await stationIdAt(hallsApi, ROLE_SELECT_STATION);

    const permissions: Record<string, { place: boolean; remove: boolean }> = {};
    for (const role of [ROLES.santa, ROLES.administrator, ROLES.hallResponsible]) {
      const view = await (await positionsApiAs(role)).view(stationId);
      permissions[role] = { place: view.can_place, remove: view.can_remove };
    }

    expect(permissions).toEqual({
      [ROLES.santa]: { place: true, remove: true },
      [ROLES.administrator]: { place: true, remove: true },
      [ROLES.hallResponsible]: { place: true, remove: false },
    });
  });
});

test.describe('TC-057 removing an elf frees the position and changes no card', () => {
  test('FR-POS-09: [TC-057] removing a Polish elf frees the position, puts the elf back in the dropdowns and drops Polish from the languages; card statuses stay as they were', async ({
    hallsApi,
    positionsApi,
    seatElf,
  }) => {
    const stationId = await stationIdAt(hallsApi, REMOVAL_STATION);
    const placed = await seatElf(stationId, POLISH.code);
    const cardsAfterArrival = await cardStatesAt(hallsApi, stationId);
    const seated = await positionsApi.view(stationId);
    expect(seated.languages, 'Polish is read at the station while the elf sits there').toEqual([ENGLISH, POLISH]);
    expect(
      seated.free_groups.flatMap((g) => g.elves.map((e) => e.id)),
      'a seated elf is in no dropdown',
    ).not.toContain(placed.elfId);

    const removed = await positionsApi.remove(placed.positionId);

    expect(removed.status()).toBe(200);
    expect(await removed.json()).toEqual({ position: { id: placed.positionId, number: placed.result.position.number, elf: null } });
    const after = await positionsApi.view(stationId);
    expect(positionOf(after, placed.positionId)?.elf, 'the position is free').toBeNull();
    expect(
      after.free_groups.flatMap((g) => g.elves.map((e) => e.id)),
      'the elf is in the dropdowns again',
    ).toContain(placed.elfId);
    expect(after.languages, 'Polish drops from the languages').toEqual([ENGLISH]);
    expect(await cardStatesAt(hallsApi, stationId), 'removal changes no card status or revision').toEqual(cardsAfterArrival);
  });
});

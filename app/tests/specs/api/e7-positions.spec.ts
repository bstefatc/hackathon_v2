import { test, expect } from '../../fixtures';
import { DROPDOWN_STATIONS, ELF_REQUIRED, NO_WRITE_STATION, experienceGroupLabel } from '../../data/e7-positions';
import { stationIdAt } from '../../steps/card.steps';
import { firstFreePosition, stationsInFactoryOrder } from '../../steps/placement.steps';

// Oracle: docs/test-cases/E7-test-cases.md (TC-053, TC-054); docs/requirements.md FR-POS-03, FR-POS-04, FR-POS-06,
// RULE-07, VAL-09. Read only against the shared demo server: the free list is read, an elf-less select is refused and
// writes nothing. The cases that place elves are in e7-positions-writes.spec.ts.
// FR-POS-04 asks for no order inside a group, so none is asserted. G-85 (a first-season elf, with no station of
// experience) is open: every seeded elf has one.

for (const where of DROPDOWN_STATIONS) {
  test.describe(`TC-053 the free elves of ${where.station}, grouped`, () => {
    test(`RULE-07: [TC-053] group 1 is the elves whose most experience is ${where.station}, then one group per station in hall then station order, and every free elf is listed once`, async ({
      hallsApi,
      positionsApi,
    }) => {
      const stationId = await stationIdAt(hallsApi, where);
      const order = await stationsInFactoryOrder(hallsApi);

      const view = await positionsApi.view(stationId);

      expect(view.free_groups[0].station_id, 'group 1 is this station').toBe(stationId);
      expect(view.free_groups[0].label).toBe(experienceGroupLabel(where));
      const others = view.free_groups.slice(1);
      expect(
        others.map((g) => g.station_id),
        'the other groups follow hall then station order',
      ).toEqual(order.map((s) => s.id).filter((id) => id !== stationId && others.some((g) => g.station_id === id)));
      for (const group of view.free_groups) {
        expect(group.label, `label of group ${group.station_id}`).toBe(order.find((s) => s.id === group.station_id)?.label);
      }
      const listed = view.free_groups.flatMap((g) => g.elves.map((e) => e.id));
      expect(listed.length, 'every free elf is listed').toBe(view.free_count);
      expect(new Set(listed).size, 'no elf is listed twice').toBe(listed.length);
    });
  });
}

test.describe('TC-054 Select with no elf chosen', () => {
  test('FR-POS-06: [TC-054] a select that names no elf is refused with 422 ELF_REQUIRED and the position stays free', async ({
    hallsApi,
    positionsApi,
  }) => {
    const stationId = await stationIdAt(hallsApi, NO_WRITE_STATION);
    const position = firstFreePosition(await positionsApi.view(stationId));

    const response = await positionsApi.selectWithoutElf(position.id);

    expect(response.status()).toBe(ELF_REQUIRED.status);
    expect(await response.json()).toEqual({ detail: ELF_REQUIRED.detail, code: ELF_REQUIRED.code });
    const after = (await positionsApi.view(stationId)).positions.find((p) => p.id === position.id);
    expect(after?.elf, 'the position is still free').toBeNull();
  });
});

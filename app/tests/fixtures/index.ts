import { expect, test as base } from '@playwright/test';
import { HallsClient } from '../api/halls.client';
import { PositionsClient } from '../api/positions.client';
import { startSession, type AuthHeaders } from '../api/session.client';

type Fixtures = {
  /** Bearer header of a fresh Santa session. */
  santa: AuthHeaders;
  hallsApi: HallsClient;
  positionsApi: PositionsClient;
  /**
   * Seats `count` English-speaking free elves at a station through the real API; they are freed again
   * after the test, pass or fail. English is always a known station language, so no card is sent to paper
   * replacement and the seeded data returns to its previous state.
   */
  seatEnglishElves: (stationId: number, count: number) => Promise<void>;
};

export const test = base.extend<Fixtures>({
  santa: async ({ request }, use) => {
    await use(await startSession(request, 'santa'));
  },
  hallsApi: async ({ request, santa }, use) => {
    await use(new HallsClient(request, santa));
  },
  positionsApi: async ({ request, santa }, use) => {
    await use(new PositionsClient(request, santa));
  },
  seatEnglishElves: async ({ positionsApi }, use) => {
    const seated: number[] = [];
    await use(async (stationId, count) => {
      const view = await positionsApi.view(stationId);
      const freePositions = view.positions.filter((p) => p.elf === null);
      const english = view.free_groups.flatMap((g) => g.elves).filter((e) => e.language.code === 'en');
      expect(freePositions.length, 'free positions at the station').toBeGreaterThanOrEqual(count);
      let next = 0;
      let placed = 0;
      for (const position of freePositions) {
        if (placed === count) break;
        while (next < english.length) {
          const elf = english[next++];
          const response = await positionsApi.select(position.id, elf.id);
          if (response.status() === 200) {
            seated.push(position.id);
            placed++;
            break;
          }
          // 409: another worker took this elf first; try the next one.
          expect(response.status(), `select ${elf.code}`).toBe(409);
        }
      }
      expect(placed, 'elves seated').toBe(count);
    });
    for (const positionId of seated) await positionsApi.remove(positionId);
  },
});

export { expect };

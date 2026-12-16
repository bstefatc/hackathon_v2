import { test, expect } from '../../fixtures';
import { EL03_STATIONS, FLASHING_ROLE, HALL_NAMES, STATION_COUNTS } from '../../data/seed';

// Oracle: docs/test-cases/E1-test-cases.md (TC-008, TC-009); docs/requirements.md FR-ORG-01..05, FR-VIS-04.
// Seed facts live in data/seed.ts and match the in-process pytest suite (BE/test_halls.py).

test.describe('TC-008 hall → station → board structure', () => {
  test('FR-ORG-01: [TC-008] six halls, each reporting its own station count', async ({ hallsApi }) => {
    const halls = await hallsApi.halls();
    expect(halls.map((h) => h.name)).toEqual(HALL_NAMES);
    expect(halls.map((h) => h.station_count)).toEqual(STATION_COUNTS);
    for (const hall of halls) {
      expect((await hallsApi.hall(hall.id)).stations, `${hall.name} tiles match its station_count`).toHaveLength(
        hall.station_count,
      );
    }
  });

  test('FR-ORG-01: [TC-008] station names are unique inside every hall', async ({ hallsApi }) => {
    for (const hall of await hallsApi.halls()) {
      const names = (await hallsApi.hall(hall.id)).stations.map((s) => s.name);
      expect(new Set(names).size, `duplicate station name in ${hall.name}: ${names.join(', ')}`).toBe(names.length);
    }
  });

  test('FR-ORG-01: [TC-008] each station belongs to exactly one hall and numbers its positions 1..n once', async ({
    hallsApi,
    positionsApi,
  }) => {
    test.slow(true, 'walks every hall and station: about 50 calls to the remote demo server');
    const seen = new Set<number>();
    const halls = await hallsApi.halls();
    const hallTiles = await Promise.all(halls.map((hall) => hallsApi.hall(hall.id)));
    for (const [i, hall] of halls.entries()) {
      const checks = hallTiles[i].stations.map(async (tile) => {
        const [station, positions] = await Promise.all([hallsApi.station(tile.id), positionsApi.view(tile.id)]);
        expect(station.hall.name, `${tile.name} hall`).toBe(hall.name);
        expect(positions.positions.map((p) => p.number), `${tile.name} position numbers`).toEqual(
          Array.from({ length: tile.positions_total }, (_, n) => n + 1),
        );
      });
      for (const tile of hallTiles[i].stations) {
        expect(seen.has(tile.id), `${tile.name} listed in two halls`).toBe(false);
        seen.add(tile.id);
      }
      await Promise.all(checks);
    }
  });

  test('FR-ORG-02: [TC-008] board EL-03 has cards at six stations, each station shows only its own', async ({
    hallsApi,
  }) => {
    const holding: string[] = [];
    const cardAt = new Map<number, string>();
    for (const tile of await hallsApi.stationTiles('Electronics')) {
      const station = await hallsApi.station(tile.id);
      const board = station.boards.find((b) => b.code === 'EL-03');
      if (!board) continue;
      holding.push(station.name);
      expect(board.cards.length, `${station.name} EL-03 cards`).toBeGreaterThan(0);
      for (const card of board.cards) {
        expect(cardAt.get(card.id), `card ${card.code} shown at ${station.name} and ${cardAt.get(card.id)}`)
          .toBeUndefined();
        cardAt.set(card.id, station.name);
      }
    }
    expect(holding).toEqual(EL03_STATIONS);
  });
});

test.describe('TC-009 station tile: role, positions, guide counts', () => {
  test('FR-ORG-03: [TC-009] a station without a role reports null on tile and station page', async ({ hallsApi }) => {
    const lathe = await hallsApi.stationTile('Woodcraft', 'Lathe');
    expect(lathe.responsible_role).toBeNull();
    expect((await hallsApi.station(lathe.id)).responsible_role).toBeNull();
  });

  test('FR-ORG-03: [TC-009] a responsible is a role reference {id, label}, never free text', async ({ hallsApi }) => {
    const tiles = [];
    for (const hall of await hallsApi.halls()) tiles.push(...(await hallsApi.hall(hall.id)).stations);
    const withRole = tiles.filter((s) => s.responsible_role !== null);
    expect(withRole.length).toBeGreaterThan(0);
    for (const tile of withRole) {
      expect(typeof tile.responsible_role, `${tile.name} responsible is an object`).toBe('object');
      expect(Object.keys(tile.responsible_role!).sort(), `${tile.name} role keys`).toEqual(['id', 'label']);
    }
    const flashing = await hallsApi.stationTile('Electronics', 'Flashing');
    expect(flashing.responsible_role).toEqual(FLASHING_ROLE);
    expect((await hallsApi.station(flashing.id)).responsible_role).toEqual(FLASHING_ROLE);
  });

  test('FR-ORG-05: [TC-009] tiles carry printed-sheet and open-question counts that add up to the hall', async ({
    hallsApi,
  }) => {
    const flashing = await hallsApi.stationTile('Electronics', 'Flashing');
    const intake = await hallsApi.stationTile('Electronics', 'Board intake');
    expect([flashing.printed_sheets, flashing.open_questions]).toEqual([4, 1]);
    expect([intake.printed_sheets, intake.open_questions]).toEqual([2, 0]);
    for (const hall of await hallsApi.halls()) {
      const stations = (await hallsApi.hall(hall.id)).stations;
      expect(
        stations.reduce((sum, s) => sum + s.open_questions, 0),
        `${hall.name} open questions = sum of its stations`,
      ).toBe(hall.open_questions);
    }
  });

  // Writes: seats two English elves at Soldering (freed by the fixture afterwards). The UI spec uses a
  // different station so parallel workers never touch the same positions.
  test('FR-ORG-04: [TC-009] a station with 3 positions and 2 held reports 2 of 3 filled', async ({
    hallsApi,
    seatEnglishElves,
  }) => {
    const before = await hallsApi.stationTile('Electronics', 'Soldering');
    expect(before.positions_total).toBe(3);
    await seatEnglishElves(before.id, 2);
    const after = await hallsApi.stationTile('Electronics', 'Soldering');
    expect([after.positions_total, after.positions_filled]).toEqual([3, before.positions_filled + 2]);
    expect((await hallsApi.station(before.id)).position_count).toBe(3);
  });
});

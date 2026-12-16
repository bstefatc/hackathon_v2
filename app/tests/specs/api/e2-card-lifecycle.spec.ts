import { test, expect } from '../../fixtures';
import type { CardDetail, HistoryRow, PrintPayload, StationDetail } from '../../api/types';
import {
  CARD_STATUSES,
  CONFIRM_REFUSED,
  HISTORY_ROW_KEYS,
  ISO_UTC,
  K021,
  PRINT_REFUSED,
  PRINTABLE_CARDS,
  SEEDED_CARDS,
  SOLDERING,
} from '../../data/e2-cards';

// Oracle: docs/test-cases/E2-test-cases.md (TC-011, TC-012, TC-013); docs/requirements.md FR-CARD-02..05, RULE-16.
// Read-only against the shared demo server, except the refused confirm of TC-011, which writes nothing.
// Not automated here: TC-012 language arrival and the full file → revise → confirm walk. Both change the
// seeded cards for good (history is append-only and there is no reset), so they need an isolated server.

test.describe('TC-011 card status is one of three', () => {
  test('FR-CARD-02: [TC-011] every card at every station holds current, needs update or paper to replace', async ({
    hallsApi,
  }) => {
    test.slow(true, 'walks every hall and station: about 30 calls to the remote demo server');
    const stations: StationDetail[] = [];
    for (const hall of await hallsApi.halls()) {
      const tiles = (await hallsApi.hall(hall.id)).stations;
      stations.push(...(await Promise.all(tiles.map((tile) => hallsApi.station(tile.id)))));
    }
    const cards = stations.flatMap((s) => s.boards.flatMap((b) => b.cards));
    expect(cards.length, 'cards found across the factory').toBeGreaterThan(0);
    for (const card of cards) {
      expect(CARD_STATUSES, `status of ${card.code}`).toContain(card.status);
    }
  });

  test('FR-CARD-02: [TC-011] needs update → current is refused with 409 and the card is left as it was', async ({
    hallsApi,
    cardsApi,
  }) => {
    const station = await hallsApi.stationTile(SOLDERING.hall, SOLDERING.station);
    const before = (await (await cardsApi.card(station.id, K021.code)).json()) as CardDetail;
    // Guard: a card that is no longer under a STOP card would really be confirmed by the POST below.
    expect(before.status, `${K021.code} must still be under its STOP card`).toBe('needs_update');
    const historyBefore = (await (await cardsApi.history(station.id, K021.code)).json()) as HistoryRow[];

    const response = await cardsApi.confirm(station.id, K021.code, true);

    expect(response.status()).toBe(409);
    expect(await response.json()).toEqual(CONFIRM_REFUSED);
    const after = (await (await cardsApi.card(station.id, K021.code)).json()) as CardDetail;
    expect([after.status, after.revision]).toEqual([before.status, before.revision]);
    expect(await (await cardsApi.history(station.id, K021.code)).json(), 'no history row for a refused write').toEqual(
      historyBefore,
    );
  });
});

test.describe('TC-012 history: one entry per transition, no person', () => {
  for (const seeded of SEEDED_CARDS) {
    test(`FR-CARD-03: [TC-012] ${seeded.code} history lists each transition newest first with revision, time and request`, async ({
      hallsApi,
      cardsApi,
    }) => {
      const station = await hallsApi.stationTile(SOLDERING.hall, SOLDERING.station);
      const response = await cardsApi.history(station.id, seeded.code);
      expect(response.status()).toBe(200);
      const rows = (await response.json()) as HistoryRow[];

      expect(rows.map(({ revision, status, request_code }) => ({ revision, status, request_code }))).toEqual(
        seeded.history,
      );
      const times = rows.map((row) => row.at);
      for (const at of times) expect(at).toMatch(ISO_UTC);
      expect(times, 'newest first').toEqual([...times].sort().reverse());
    });
  }

  test('FR-CARD-03: [TC-012] a history entry never names a person and a filed or revised one has no language', async ({
    hallsApi,
    cardsApi,
  }) => {
    const station = await hallsApi.stationTile(SOLDERING.hall, SOLDERING.station);
    for (const seeded of SEEDED_CARDS) {
      const rows = (await (await cardsApi.history(station.id, seeded.code)).json()) as HistoryRow[];
      for (const row of rows) {
        expect(Object.keys(row).sort(), `${seeded.code} history entry keys`).toEqual(HISTORY_ROW_KEYS);
        expect(row.language, `${seeded.code} ${row.status} is not a language arrival`).toBeNull();
      }
    }
  });
});

test.describe('TC-013 print: stale card refused, others carry code, revision and date', () => {
  test('FR-CARD-04: [TC-013] printing a needs-update card is refused with 409 and nothing changes', async ({
    hallsApi,
    cardsApi,
  }) => {
    const station = await hallsApi.stationTile(SOLDERING.hall, SOLDERING.station);

    const response = await cardsApi.print(station.id, K021.code);

    expect(response.status()).toBe(409);
    expect(await response.json()).toEqual(PRINT_REFUSED);
    const card = (await (await cardsApi.card(station.id, K021.code)).json()) as CardDetail;
    expect([card.status, card.revision]).toEqual([K021.status, K021.revision]);
  });

  for (const seeded of PRINTABLE_CARDS) {
    test(`FR-CARD-05: [TC-013] ${seeded.code} (${seeded.status}) prints with its code, revision and print date`, async ({
      hallsApi,
      cardsApi,
    }) => {
      const station = await hallsApi.stationTile(SOLDERING.hall, SOLDERING.station);

      const response = await cardsApi.print(station.id, seeded.code);

      expect(response.status()).toBe(200);
      const payload = (await response.json()) as PrintPayload;
      expect(payload).toMatchObject({
        code: seeded.code,
        revision: seeded.revision,
        board_code: seeded.boardCode,
        station_name: SOLDERING.station,
        title: seeded.title,
        steps: seeded.steps,
      });
      expect(payload.printed_at).toMatch(ISO_UTC);
    });
  }
});

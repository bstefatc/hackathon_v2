import { test, expect } from '../../fixtures';
import type { CardDetail, HallDetail, RequestOut, StationDetail, WaitingLists, WaitingRow } from '../../api/types';
import { K015, K021, SOLDERING } from '../../data/e2-cards';
import {
  CURRENT,
  INCOMPLETE_REQUESTS,
  NEEDS_REPLACEMENT,
  NEEDS_UPDATE,
  REFUSED,
  SOLDERING_EL01,
  SOLDERING_EL02,
  SOLDERING_ROLE_LABEL,
  requestBody,
} from '../../data/e3-requests';
import { resolveBoard } from '../../steps/request.steps';

// Oracle: docs/test-cases/E3-test-cases.md (TC-017, 018, 019, 021, 028, 029); docs/requirements.md FR-CHG-01..03, 06,
// FR-VIS-01..03, RULE-03.
// Read-only against the shared demo server: every filing below is refused, so it writes nothing. The filings that
// succeed (TC-018 one tick, TC-020, TC-025, TC-027) are in e3-board-change-writes.spec.ts, for an isolated server.

const codes = (rows: { code: string }[]) => rows.map((row) => row.code);

test.describe('TC-017 an incomplete request is refused and nothing is stored', () => {
  for (const row of INCOMPLETE_REQUESTS) {
    test(`FR-CHG-01: ${row.tc} request without ${row.omit} is refused with 422 and its message, nothing changes`, async ({
      requestsApi,
      cardsApi,
    }) => {
      const target = await resolveBoard(requestsApi, SOLDERING_EL01);
      const k014 = target.cards.find((card) => card.code === 'K-014')!;
      const requestsBefore = (await (await requestsApi.list()).json()) as RequestOut[];
      const cardBefore = (await (await cardsApi.card(target.stationId, k014.code)).json()) as CardDetail;

      const response = await requestsApi.file(row.apply(requestBody(target, [k014.id])));

      expect(response.status()).toBe(422);
      expect(await response.json()).toEqual(row.refusal);
      expect(await (await requestsApi.list()).json(), 'no request was stored').toEqual(requestsBefore);
      const cardAfter = (await (await cardsApi.card(target.stationId, k014.code)).json()) as CardDetail;
      expect([cardAfter.status, cardAfter.revision], 'the ticked card was not flagged').toEqual([
        cardBefore.status,
        cardBefore.revision,
      ]);
    });
  }
});

test.describe('TC-019 a card already under a STOP card cannot be ticked again', () => {
  test('FR-CHG-03: [TC-019] ticking K-021, which needs update, is refused with 409 CARD_ALREADY_UNDER_STOP_CARD and no request is created', async ({
    requestsApi,
    cardsApi,
  }) => {
    const target = await resolveBoard(requestsApi, SOLDERING_EL02);
    const k021 = target.cards.find((card) => card.code === K021.code)!;
    // Guard: a card that is no longer under its STOP card would really be flagged by the POST below.
    expect(k021.status, `${K021.code} must still be under its STOP card`).toBe(NEEDS_UPDATE);
    const requestsBefore = (await (await requestsApi.list()).json()) as RequestOut[];

    const response = await requestsApi.file(requestBody(target, [k021.id]));

    expect(response.status()).toBe(409);
    expect(await response.json()).toEqual(REFUSED.alreadyUnderStopCard);
    expect(await (await requestsApi.list()).json(), 'no request was created').toEqual(requestsBefore);
    const card = (await (await cardsApi.card(target.stationId, K021.code)).json()) as CardDetail;
    expect([card.status, card.revision]).toEqual([K021.status, K021.revision]);
  });
});

test.describe('TC-028 bells count open requests and cards that are not current', () => {
  test('FR-VIS-01: [TC-028] a hall bell counts the hall’s open requests, a closed request adds nothing', async ({
    requestsApi,
    hallsApi,
  }) => {
    const requests = (await (await requestsApi.list()).json()) as RequestOut[];
    const closed = requests.filter((request) => request.state === 'closed');
    // Guard: with no closed request on file the "closed adds nothing" half of the case proves nothing.
    expect(closed.length, 'a closed request on file').toBeGreaterThan(0);

    for (const hall of await hallsApi.halls()) {
      const open = requests.filter((request) => request.hall.name === hall.name && request.state === 'open');
      expect(hall.open_requests, `open requests of ${hall.name}`).toBe(open.length);
    }
  });

  test('FR-VIS-02: [TC-028] a station bell counts the cards of the station that are not current', async ({
    hallsApi,
  }) => {
    test.slow(true, 'walks the nine stations of the Electronics hall');
    const hall = await hallsApi.hallByName(SOLDERING.hall);
    const detail: HallDetail = await hallsApi.hall(hall.id);
    const stations: StationDetail[] = await Promise.all(detail.stations.map((tile) => hallsApi.station(tile.id)));

    for (const tile of detail.stations) {
      const cards = stations.find((s) => s.id === tile.id)!.boards.flatMap((board) => board.cards);
      expect(tile.cards_not_current, `bell of ${tile.name}`).toBe(cards.filter((c) => c.status !== CURRENT).length);
    }
    const soldering = detail.stations.find((tile) => tile.name === SOLDERING.station)!;
    expect(soldering.cards_not_current, 'Soldering holds K-015 and K-021, so its bell is not zero').toBeGreaterThan(0);
  });
});

test.describe('TC-029 the waiting list has two groups, each row with its station and role', () => {
  test('FR-VIS-03: [TC-029] needs-update cards are in the first group and paper-to-replace cards in the second', async ({
    cardsApi,
  }) => {
    const response = await cardsApi.waiting();
    expect(response.status()).toBe(200);
    const lists = (await response.json()) as WaitingLists;

    expect(Object.keys(lists)).toEqual([NEEDS_UPDATE, NEEDS_REPLACEMENT]);
    expect(codes(lists.needs_update)).toContain(K021.code);
    expect(codes(lists.needs_replacement)).toContain(K015.code);
    for (const [group, status] of [
      [lists.needs_update, NEEDS_UPDATE],
      [lists.needs_replacement, NEEDS_REPLACEMENT],
    ] as const) {
      for (const row of group) {
        const card = (await (await cardsApi.card(row.station_id, row.code)).json()) as CardDetail;
        expect(card.status, `${row.code} sits in the ${status} group`).toBe(status);
      }
    }
  });

  test('FR-VIS-03: [TC-029] every row names its hall, station and responsible role', async ({ cardsApi }) => {
    const lists = (await (await cardsApi.waiting()).json()) as WaitingLists;
    const rows: WaitingRow[] = [...lists.needs_update, ...lists.needs_replacement];
    expect(rows.length, 'cards waiting').toBeGreaterThan(0);

    const k021 = lists.needs_update.find((row) => row.code === K021.code)!;
    expect(k021).toMatchObject({
      hall_name: SOLDERING.hall,
      station_name: SOLDERING.station,
      board_code: K021.boardCode,
      responsible_role: { label: SOLDERING_ROLE_LABEL },
    });
    for (const row of rows) {
      expect(row.hall_name, `${row.code} hall`).toBeTruthy();
      expect(row.station_name, `${row.code} station`).toBeTruthy();
      expect(row, `${row.code} carries the responsible role field`).toHaveProperty('responsible_role');
    }
  });
});

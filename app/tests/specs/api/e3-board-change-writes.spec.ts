import { test, expect } from '../../fixtures';
import type { CardDetail, ConfirmResult, HistoryRow, RequestOut, WaitingLists } from '../../api/types';
import { K014, K015 } from '../../data/e2-cards';
import {
  CALIBRATION_EL03,
  CURRENT,
  LATHE_WC02,
  MODULE_ASSEMBLY_EL03,
  NEEDS_UPDATE,
  REVISION_STEPS,
  SOLDERING_EL01,
  TICK_BOTH_OF_TWO,
  TICK_FIRST_ONLY,
  requestBody,
} from '../../data/e3-requests';
import { resolveBoard } from '../../steps/request.steps';

// Oracle: docs/test-cases/E3-test-cases.md (TC-018, TC-020, TC-025, TC-027); docs/requirements.md FR-CHG-02, 04, 08,
// RULE-02, ST-02, EC-03.
// Each case files a request for good: cards are flagged, history rows are never deleted and a request cannot be
// withdrawn. They run only against a server on this machine, seeded fresh for the run (the isolatedRequestsApi
// fixture skips them anywhere else). Each case owns its station, so parallel workers do not see each other:
// TC-018 Module assembly, TC-020 Calibration, TC-025 Soldering, TC-027 Lathe. TC-020 names Soldering in the case;
// Soldering is TC-025's, whose confirms would move its bell. A forced fault that files nothing (TC-020) needs a
// server hook and stays with the backend test BE/test_atomicity.py.

test.describe('TC-018 only the ticked cards are flagged', () => {
  test('FR-CHG-02: [TC-018] ticking one card of three flags that card, the other two stay current', async ({
    isolatedRequestsApi,
    cardsApi,
  }) => {
    const target = await resolveBoard(isolatedRequestsApi, MODULE_ASSEMBLY_EL03);
    expect(target.cards, 'the board has three cards at the station').toHaveLength(3);
    const ticked = TICK_FIRST_ONLY.map((i) => target.cards[i]);
    const untouched = target.cards.filter((card) => !ticked.includes(card));

    const response = await isolatedRequestsApi.file(
      requestBody(
        target,
        ticked.map((card) => card.id),
      ),
    );

    expect(response.status()).toBe(201);
    const request = (await response.json()) as RequestOut;
    expect(request).toMatchObject({ state: 'open', total: 1, updated: 0, replaced: 0 });
    expect(request.cards).toEqual(ticked.map((card) => ({ code: card.code, status: NEEDS_UPDATE })));
    for (const card of ticked) {
      expect(((await (await cardsApi.card(target.stationId, card.code)).json()) as CardDetail).status).toBe(NEEDS_UPDATE);
    }
    for (const card of untouched) {
      expect(
        ((await (await cardsApi.card(target.stationId, card.code)).json()) as CardDetail).status,
        `${card.code} was not ticked`,
      ).toBe(CURRENT);
    }
  });
});

test.describe('TC-020 filing flags the ticked cards in one write', () => {
  test('FR-CHG-04: [TC-020] two ticked cards become needs update with a history row each, the request is open and the station bell grows by two', async ({
    isolatedRequestsApi,
    cardsApi,
    hallsApi,
  }) => {
    const target = await resolveBoard(isolatedRequestsApi, CALIBRATION_EL03);
    const ticked = TICK_BOTH_OF_TWO.map((i) => target.cards[i]);
    const station = (await hallsApi.stationTiles(CALIBRATION_EL03.hall)).find((s) => s.id === target.stationId)!;

    const response = await isolatedRequestsApi.file(
      requestBody(
        target,
        ticked.map((card) => card.id),
      ),
    );

    expect(response.status()).toBe(201);
    const request = (await response.json()) as RequestOut;
    expect(request.state).toBe('open');
    expect(request.closed_at).toBeNull();
    expect(request.cards.map((card) => card.code).sort()).toEqual(ticked.map((card) => card.code).sort());
    for (const card of ticked) {
      const detail = (await (await cardsApi.card(target.stationId, card.code)).json()) as CardDetail;
      expect(detail.status, `${card.code} status`).toBe(NEEDS_UPDATE);
      const history = (await (await cardsApi.history(target.stationId, card.code)).json()) as HistoryRow[];
      expect(history[0], `${card.code} newest history row`).toMatchObject({
        revision: detail.revision,
        status: NEEDS_UPDATE,
        request_code: request.code,
      });
    }
    const after = (await hallsApi.stationTiles(CALIBRATION_EL03.hall)).find((s) => s.id === target.stationId)!;
    expect(after.cards_not_current, 'station bell').toBe(station.cards_not_current + ticked.length);
  });
});

test.describe('TC-025 a request closes with its last card, at that confirmation', () => {
  test('FR-CHG-08: [TC-025] a request flagging K-014 and K-015 stays open after the first confirm and closes with the second', async ({
    isolatedRequestsApi,
    cardsApi,
  }) => {
    const target = await resolveBoard(isolatedRequestsApi, SOLDERING_EL01);
    const filing = await isolatedRequestsApi.file(
      requestBody(
        target,
        target.cards.map((card) => card.id),
      ),
    );
    expect(filing.status()).toBe(201);
    const { code } = (await filing.json()) as RequestOut;
    const stateOfRequest = async () =>
      ((await (await isolatedRequestsApi.list()).json()) as RequestOut[]).find((r) => r.code === code)!;

    // Each card: its digital text is revised (needs update → paper to replace), then the paper is confirmed.
    for (const seeded of [K014, K015]) {
      expect((await cardsApi.revise(target.stationId, seeded.code, REVISION_STEPS)).status(), `revise ${seeded.code}`).toBe(
        200,
      );
    }
    const first = await cardsApi.confirm(target.stationId, K014.code, true);
    expect(first.status()).toBe(200);
    expect(((await first.json()) as ConfirmResult).closed_requests).not.toContain(code);
    expect(await stateOfRequest()).toMatchObject({ state: 'open', closed_at: null, total: 2, replaced: 1 });

    const last = await cardsApi.confirm(target.stationId, K015.code, true);
    expect(last.status()).toBe(200);
    expect(((await last.json()) as ConfirmResult).closed_requests).toContain(code);
    const closed = await stateOfRequest();
    expect(closed).toMatchObject({ state: 'closed', replaced: 2 });
    const history = (await (await cardsApi.history(target.stationId, K015.code)).json()) as HistoryRow[];
    expect(history[0]).toMatchObject({ status: CURRENT, request_code: code });
    expect(closed.closed_at, 'closed at the time of the last confirmation').toBe(history[0].at);
  });
});

test.describe('TC-027 a request at a station with no role is accepted', () => {
  test('EC-03: [TC-027] filing at the Lathe succeeds, its cards need update and the waiting list shows no role', async ({
    isolatedRequestsApi,
    cardsApi,
    hallsApi,
  }) => {
    const target = await resolveBoard(isolatedRequestsApi, LATHE_WC02);

    const response = await isolatedRequestsApi.file(
      requestBody(
        target,
        target.cards.map((card) => card.id),
      ),
    );

    expect(response.status()).toBe(201);
    const request = (await response.json()) as RequestOut;
    expect(request.station.name).toBe(LATHE_WC02.station);
    const lists = (await (await cardsApi.waiting()).json()) as WaitingLists;
    for (const card of target.cards) {
      const row = lists.needs_update.find((r) => r.code === card.code);
      expect(row, `${card.code} waits for an update`).toBeDefined();
      expect(row!.responsible_role, `${card.code} has no responsible role`).toBeNull();
    }
    expect((await hallsApi.station(target.stationId)).responsible_role, 'the Lathe has no role').toBeNull();
  });
});

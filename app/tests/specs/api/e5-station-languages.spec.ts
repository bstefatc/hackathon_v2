import { test, expect } from '../../fixtures';
import { ENGLISH, FRENCH, NO_HOLDERS_STATION, REFUSED } from '../../data/e5-languages';
import { cardAt, readCard } from '../../steps/card.steps';

// Oracle: docs/test-cases/E5-test-cases.md (TC-063); docs/requirements.md FR-LNG-01, RULE-04, EC-05.
// Read-only against the shared demo server. RULE-04 is Unresolved (DQ-17): the oracle is the team-design source,
// languages derived from placed elves. The placed-elf half of TC-063 and the other E5 cases write, and are in
// e5-station-languages-writes.spec.ts.

test.describe('TC-063 a station reads English plus the language of each elf in its positions', () => {
  test('FR-LNG-01: [TC-063] a station with no holders reads English only and refuses to print French', async ({
    hallsApi,
    positionsApi,
    cardsApi,
  }) => {
    const { stationId, card } = await cardAt(hallsApi, NO_HOLDERS_STATION);
    const view = await positionsApi.view(stationId);
    expect(
      view.positions.filter((p) => p.elf !== null),
      'the station has no holders',
    ).toEqual([]);

    expect(view.languages).toEqual([ENGLISH]);
    const { card: detail } = await readCard(cardsApi, stationId, card.code);
    expect(detail.station.languages).toEqual([ENGLISH]);
    expect(detail.texts.map((t) => t.language)).toEqual([ENGLISH.code]);
    const refused = await cardsApi.print(stationId, card.code, FRENCH.code);
    expect(refused.status()).toBe(422);
    expect((await refused.json()).code).toBe(REFUSED.languageNotRead);
    expect((await cardsApi.print(stationId, card.code, ENGLISH.code)).status(), 'English prints').toBe(200);
  });
});

import { test, expect } from '../../fixtures';
import { K021 } from '../../data/e2-cards';
import { CONFIRM_STATE_REFUSALS, DENIED_ROLES, LATHE, NEEDS_UPDATE_AT, NEW_STEPS, REFUSED } from '../../data/e4-revisions';
import { cardAt, readCard } from '../../steps/card.steps';

// Oracle: docs/test-cases/E4-test-cases.md (TC-031, TC-033, TC-034); docs/requirements.md FR-VIS-05, FR-UPD-01,
// FR-UPD-04, PERM-03, VAL-04, ST-01, EC-03.
// Refusals only: each case asserts that a write is refused and that the card and its history stay as they were, so
// it is safe on the shared demo server. The accepted writes of the same cases are in e4-new-revision-writes.spec.ts.
// FR-VIS-05 is Unresolved (DQ-01) and the prototype blocks the write: the oracle here is the prototype's refusal.
// Cards used are ones nobody writes to: Soldering K-021 (needs update, E2 reads it) and the first card of Board intake
// (current). The Lathe is shared with E3 TC-027, which flags its cards, so its snapshot compares what a refused write
// would change (the revision and every row except "needs update") and not the status.

test.describe('TC-031 no new revision at a station with no responsible role', () => {
  test('FR-VIS-05: [TC-031] saving a revision at the Lathe is refused with 409 STATION_NOT_ASSIGNED and nothing is written', async ({
    hallsApi,
    cardsApi,
  }) => {
    const { stationId, card } = await cardAt(hallsApi, LATHE);
    expect((await hallsApi.station(stationId)).responsible_role, 'the Lathe has no role').toBeNull();
    const before = await readCard(cardsApi, stationId, card.code);

    const response = await cardsApi.revise(stationId, card.code, NEW_STEPS);

    expect(response.status()).toBe(409);
    expect(await response.json()).toEqual(REFUSED.notAssigned);
    const after = await readCard(cardsApi, stationId, card.code);
    expect(after.card.revision, 'revision is not raised').toBe(before.card.revision);
    expect(after.card.texts, 'steps are not replaced').toEqual(before.card.texts);
    expect(after.history.filter((row) => row.status !== 'needs_update'), 'no revision row written').toEqual(
      before.history.filter((row) => row.status !== 'needs_update'),
    );
  });

  test('FR-VIS-05: [TC-031] confirming a replacement at the Lathe is refused with 409 STATION_NOT_ASSIGNED and nothing is written', async ({
    hallsApi,
    cardsApi,
  }) => {
    const { stationId, card } = await cardAt(hallsApi, LATHE);
    const before = await readCard(cardsApi, stationId, card.code);

    const response = await cardsApi.confirm(stationId, card.code, true);

    expect(response.status()).toBe(409);
    expect(await response.json()).toEqual(REFUSED.notAssigned);
    const after = await readCard(cardsApi, stationId, card.code);
    expect(after.card.revision).toBe(before.card.revision);
    expect(after.history.filter((row) => row.status !== 'needs_update'), 'no confirmation row written').toEqual(
      before.history.filter((row) => row.status !== 'needs_update'),
    );
  });
});

test.describe('TC-033 who may write a revision: the technician and the elf may not', () => {
  for (const role of DENIED_ROLES) {
    test(`FR-UPD-01: [TC-033] ${role.label} saving a revision is refused with 403 and the card is left as it was`, async ({
      hallsApi,
      cardsApiAs,
      cardsApi,
    }) => {
      const { stationId } = await cardAt(hallsApi, NEEDS_UPDATE_AT);
      const before = await readCard(cardsApi, stationId, K021.code);
      expect(before.card.status, `${K021.code} must still be under its STOP card`).toBe('needs_update');
      const denied = await cardsApiAs(role.id);

      const response = await denied.revise(stationId, K021.code, NEW_STEPS);

      expect(response.status()).toBe(403);
      expect((await response.json()).code).toBe(REFUSED.forbiddenRole);
      expect(await readCard(cardsApi, stationId, K021.code)).toEqual(before);
    });
  }
});

test.describe('TC-034 replacement needs a saved revision, the tick and a card awaiting paper', () => {
  for (const row of CONFIRM_STATE_REFUSALS) {
    test(`VAL-04: [TC-034] confirming a card that is ${row.title} is refused with 409 ${row.refusal.code} and changes nothing`, async ({
      hallsApi,
      cardsApi,
    }) => {
      const { stationId, card } = await cardAt(hallsApi, row.at);
      const before = await readCard(cardsApi, stationId, card.code);
      // Guard: a card that is awaiting paper would really be confirmed by the POST below.
      expect(before.card.status, `${card.code} must be ${row.status}`).toBe(row.status);

      const response = await cardsApi.confirm(stationId, card.code, row.tick);

      expect(response.status()).toBe(409);
      expect(await response.json()).toEqual(row.refusal);
      expect(await readCard(cardsApi, stationId, card.code), 'a refused confirm writes no history').toEqual(before);
    });
  }
});

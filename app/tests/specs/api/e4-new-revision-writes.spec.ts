import { test, expect } from '../../fixtures';
import type { CardDetail, ConfirmResult, PrintPayload } from '../../api/types';
import { HISTORY_ROW_KEYS, ISO_UTC, PRINT_REFUSED } from '../../data/e2-cards';
import {
  ACTING_ROLES,
  COMPONENT_FITTING_EL03,
  COMPONENT_FITTING_EL05,
  FLASHING_EL03,
  NEWER_STEPS,
  NEW_STEPS,
  NO_SPARE_FIELD_CARD,
  NO_TICK_CARD,
  PRINT_AFTER_SAVE_CARD,
  REFUSED,
  SAVE_ONCE_CARD,
  SAVE_TWICE_CARD,
  SECOND_CONFIRM_CARD,
  SPARE_COPY_FIELD,
  TICK_CARD,
} from '../../data/e4-revisions';
import { CURRENT, NEEDS_REPLACEMENT, NEEDS_UPDATE } from '../../data/e3-requests';
import { readCard } from '../../steps/card.steps';
import { fileForCard } from '../../steps/request.steps';

// Oracle: docs/test-cases/E4-test-cases.md (TC-032, TC-033, TC-034); docs/requirements.md FR-UPD-01 to 05, RULE-01,
// VAL-04, ST-01, PERM-03.
// Each case flags a card of its own by filing a request, then saves or confirms it. Filings, revisions and
// confirmations are permanent (history is append-only, there is no reset), so these cases run only against a server on
// this machine, seeded fresh for the run (the isolatedRequestsApi fixture skips them anywhere else). Each case owns
// its card and never reads another's: Component fitting EL-03 cards 0 to 2 (TC-032), Flashing EL-03 cards 0 to 2
// (TC-033), Component fitting EL-05 cards 0 to 3 (TC-034). A run needs a fresh seed: a flagged card cannot be flagged again.
// The case text says "rev 3 → rev 4"; the seeded cards are at revision 1 or 2, so the oracle is relative: revision + 1.
// The refused paths of these cases (denied roles, the Lathe, confirm on a card not awaiting paper) are in e4-new-revision.spec.ts.

const stepsOf = (card: CardDetail, language: string) => card.texts.find((t) => t.language === language)?.steps;

test.describe('TC-032 saving a revision: revision +1, paper to replace, printable at once', () => {
  test('FR-UPD-02: [TC-032] saving the steps of a needs-update card raises the revision by one, moves it to paper to replace and writes one history entry', async ({
    isolatedRequestsApi,
    cardsApi,
  }) => {
    const { target, card, request } = await fileForCard(isolatedRequestsApi, COMPONENT_FITTING_EL03, SAVE_ONCE_CARD);
    const before = await readCard(cardsApi, target.stationId, card.code);
    expect(before.card.status).toBe(NEEDS_UPDATE);

    const response = await cardsApi.revise(target.stationId, card.code, NEW_STEPS);

    expect(response.status()).toBe(200);
    const saved = (await response.json()) as CardDetail;
    expect(saved.revision).toBe(before.card.revision + 1);
    expect(saved.status).toBe(NEEDS_REPLACEMENT);
    expect(stepsOf(saved, 'en')).toEqual(NEW_STEPS.en);
    const after = await readCard(cardsApi, target.stationId, card.code);
    expect([after.card.revision, after.card.status]).toEqual([before.card.revision + 1, NEEDS_REPLACEMENT]);
    expect(after.history, 'one history entry for the save').toHaveLength(before.history.length + 1);
    expect(after.history[0]).toMatchObject({
      revision: before.card.revision + 1,
      status: NEEDS_REPLACEMENT,
      request_code: request.code,
      language: null,
    });
    expect(after.history[0].at).toMatch(ISO_UTC);
  });

  test('RULE-01: [TC-032] two saves in a row raise the revision by two', async ({ isolatedRequestsApi, cardsApi }) => {
    const { target, card } = await fileForCard(isolatedRequestsApi, COMPONENT_FITTING_EL03, SAVE_TWICE_CARD);
    const before = await readCard(cardsApi, target.stationId, card.code);

    const first = await cardsApi.revise(target.stationId, card.code, NEW_STEPS);
    expect(first.status(), 'first save').toBe(200);
    expect(((await first.json()) as CardDetail).revision).toBe(before.card.revision + 1);
    const second = await cardsApi.revise(target.stationId, card.code, NEWER_STEPS);

    expect(second.status(), 'second save').toBe(200);
    const saved = (await second.json()) as CardDetail;
    expect([saved.revision, saved.status]).toEqual([before.card.revision + 2, NEEDS_REPLACEMENT]);
    expect(stepsOf(saved, 'en')).toEqual(NEWER_STEPS.en);
    const after = await readCard(cardsApi, target.stationId, card.code);
    expect(after.history.slice(0, 2).map((row) => row.revision), 'newest first').toEqual([
      before.card.revision + 2,
      before.card.revision + 1,
    ]);
    expect(after.history).toHaveLength(before.history.length + 2);
  });

  test('FR-UPD-03: [TC-032] a card refused for print before the save prints at once after it, with the new revision and steps', async ({
    isolatedRequestsApi,
    cardsApi,
  }) => {
    const { target, card } = await fileForCard(isolatedRequestsApi, COMPONENT_FITTING_EL03, PRINT_AFTER_SAVE_CARD);
    const before = await readCard(cardsApi, target.stationId, card.code);
    const refused = await cardsApi.print(target.stationId, card.code);
    expect(refused.status(), 'print before the save').toBe(409);
    expect(await refused.json()).toEqual(PRINT_REFUSED);
    expect((await cardsApi.revise(target.stationId, card.code, NEW_STEPS)).status(), 'save').toBe(200);

    const response = await cardsApi.print(target.stationId, card.code);

    expect(response.status()).toBe(200);
    const payload = (await response.json()) as PrintPayload;
    expect(payload).toMatchObject({ code: card.code, revision: before.card.revision + 1, steps: NEW_STEPS.en });
    expect(payload.printed_at).toMatch(ISO_UTC);
  });
});

test.describe('TC-033 who may write a revision: Santa, the halls administrator and the hall responsible may', () => {
  for (const role of ACTING_ROLES) {
    test(`FR-UPD-01: [TC-033] ${role.label} saves a revision of a needs-update card`, async ({
      isolatedRequestsApi,
      cardsApiAs,
    }) => {
      const { target, card, request } = await fileForCard(isolatedRequestsApi, FLASHING_EL03, role.card);
      const roleApi = await cardsApiAs(role.id);
      const before = await readCard(roleApi, target.stationId, card.code);
      expect(before.card.can_edit, `${role.label} is offered the edit action`).toBe(true);

      const response = await roleApi.revise(target.stationId, card.code, NEW_STEPS);

      expect(response.status()).toBe(200);
      const saved = (await response.json()) as CardDetail;
      expect([saved.revision, saved.status]).toEqual([before.card.revision + 1, NEEDS_REPLACEMENT]);
      const after = await readCard(roleApi, target.stationId, card.code);
      expect(after.history[0]).toMatchObject({
        revision: before.card.revision + 1,
        status: NEEDS_REPLACEMENT,
        request_code: request.code,
      });
    });
  }
});

test.describe('TC-034 confirming the replacement: tick required, one confirm per replacement', () => {
  test('FR-UPD-04: [TC-034] confirming a saved revision without the tick is refused with 422 and the card stays paper to replace', async ({
    isolatedRequestsApi,
    cardsApi,
  }) => {
    const { target, card } = await fileForCard(isolatedRequestsApi, COMPONENT_FITTING_EL05, NO_TICK_CARD);
    expect((await cardsApi.revise(target.stationId, card.code, NEW_STEPS)).status(), 'save').toBe(200);
    const before = await readCard(cardsApi, target.stationId, card.code);
    expect(before.card.status).toBe(NEEDS_REPLACEMENT);

    const response = await cardsApi.confirm(target.stationId, card.code, false);

    expect(response.status()).toBe(422);
    expect(await response.json()).toEqual(REFUSED.noTick);
    expect(await readCard(cardsApi, target.stationId, card.code), 'state and history unchanged').toEqual(before);
  });

  test('FR-UPD-04: [TC-034] confirming with the tick makes the card current, writes a history entry and closes its request', async ({
    isolatedRequestsApi,
    cardsApi,
  }) => {
    const { target, card, request } = await fileForCard(isolatedRequestsApi, COMPONENT_FITTING_EL05, TICK_CARD);
    expect((await cardsApi.revise(target.stationId, card.code, NEW_STEPS)).status(), 'save').toBe(200);
    const before = await readCard(cardsApi, target.stationId, card.code);

    const response = await cardsApi.confirm(target.stationId, card.code, true);

    expect(response.status()).toBe(200);
    const result = (await response.json()) as ConfirmResult;
    expect([result.card.status, result.card.revision], 'revision is not raised by the confirm').toEqual([
      CURRENT,
      before.card.revision,
    ]);
    expect(result.closed_requests, 'the only card of the request is current again').toContain(request.code);
    const after = await readCard(cardsApi, target.stationId, card.code);
    expect(after.history).toHaveLength(before.history.length + 1);
    expect(after.history[0]).toMatchObject({
      revision: before.card.revision,
      status: CURRENT,
      request_code: request.code,
      language: null,
    });
    expect(Object.keys(after.history[0]).sort(), 'a history entry names no person').toEqual(HISTORY_ROW_KEYS);
  });

  test('FR-UPD-05: [TC-034] a confirmed card carries no spare-copy field, in the answer or in its history', async ({
    isolatedRequestsApi,
    cardsApi,
  }) => {
    const { target, card } = await fileForCard(isolatedRequestsApi, COMPONENT_FITTING_EL05, NO_SPARE_FIELD_CARD);
    expect((await cardsApi.revise(target.stationId, card.code, NEW_STEPS)).status(), 'save').toBe(200);

    const response = await cardsApi.confirm(target.stationId, card.code, true);

    expect(response.status()).toBe(200);
    const result = (await response.json()) as ConfirmResult;
    expect(Object.keys(result.card).filter((key) => SPARE_COPY_FIELD.test(key)), 'card fields about spare copies').toEqual([]);
    expect(Object.keys(result).filter((key) => SPARE_COPY_FIELD.test(key)), 'answer fields about spare copies').toEqual([]);
    const { history } = await readCard(cardsApi, target.stationId, card.code);
    for (const row of history) expect(Object.keys(row).filter((key) => SPARE_COPY_FIELD.test(key))).toEqual([]);
  });

  test('ST-01: [TC-034] a second confirm of the same card is refused with 409 and writes no second history entry', async ({
    isolatedRequestsApi,
    cardsApi,
  }) => {
    const { target, card } = await fileForCard(isolatedRequestsApi, COMPONENT_FITTING_EL05, SECOND_CONFIRM_CARD);
    expect((await cardsApi.revise(target.stationId, card.code, NEW_STEPS)).status(), 'save').toBe(200);
    expect((await cardsApi.confirm(target.stationId, card.code, true)).status(), 'first confirm').toBe(200);
    const before = await readCard(cardsApi, target.stationId, card.code);
    expect(before.card.status).toBe(CURRENT);

    const response = await cardsApi.confirm(target.stationId, card.code, true);

    expect(response.status()).toBe(409);
    expect(await response.json()).toEqual(REFUSED.notAwaitingPaper);
    expect(await readCard(cardsApi, target.stationId, card.code)).toEqual(before);
  });
});

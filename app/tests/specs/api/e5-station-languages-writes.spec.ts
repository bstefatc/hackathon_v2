import { test, expect } from '../../fixtures';
import type { CardDetail, ConfirmResult, PrintPayload } from '../../api/types';
import { CURRENT, NEEDS_REPLACEMENT, NEEDS_UPDATE } from '../../data/e3-requests';
import { NEW_STEPS } from '../../data/e4-revisions';
import {
  ENGLISH,
  ENGLISH_ELF_STATION,
  ENGLISH_FOUR_STEPS,
  FILED_CARD,
  FOUR_STEPS,
  FRENCH,
  MACHINE_STATION,
  MARKER_CONFIRM_STATION,
  MARKER_REVISION_STATION,
  PADDED_FOUR_STEPS,
  POLISH,
  POLISH_FOUR_STEPS,
  POLISH_HOLDER_STATION,
  PRINT_MACHINE_FLAGS,
  REFUSED,
  REMOVAL_STATION,
  REPLACEMENT_CARD,
  SECOND_POLISH_STATION,
  STEP_COUNT_MISMATCHES,
  STEP_COUNT_STATION,
  TESTING_EL05,
  TRANSLATED_STEPS,
  UNTOUCHED_STATION,
} from '../../data/e5-languages';
import { cardAt, cardStatesAt, readCard, stationIdAt } from '../../steps/card.steps';
import { fileForCard } from '../../steps/request.steps';

// Oracle: docs/test-cases/E5-test-cases.md (TC-035, TC-060, TC-062, TC-063, TC-065); docs/requirements.md FR-LNG-01,
// 02, 04, 05, 06, 09, RULE-04 to 06, VAL-03, EC-04, EC-05.
// Placing an elf who reads a language new to the station moves its current cards to paper to replace for good
// (history is append-only, there is no reset), so these cases run only against a server on this machine, seeded fresh
// for the run (the seatElf and isolatedRequestsApi fixtures skip them anywhere else). Each case owns its station and
// never reads another's; the elves are freed again after each test. A run needs a fresh seed.
// TC-060: the case text says "Soldering"; Soldering is E1, E2 and E3's, so the same rules are run at stations of their own.
// TC-062: G-98 leaves open whether a language-arrival card can be confirmed (VAL-04 needs a new revision); the oracle
// here is the prototype and the covered tests: it can, with the tick.
// TC-063 and TC-065: DQ-17 and DQ-19 are Unresolved. French is the only language with no stored text; the seed holds
// one free French-speaking elf, so only the TC-065 case places it.
// The guide-sheet half of TC-065 is not here: the only Electronics stations with a guide (Board intake, Flashing) are
// read or written as current by E1 and E4, and G-83 says no entity holds a guide's machine flag.

const stepsOf = (card: CardDetail, language: string) => card.texts.find((t) => t.language === language)?.steps;

test.describe('TC-060 a language new to the station moves only its current cards to paper to replace', () => {
  test('RULE-06: [TC-060] a new Polish elf moves the current cards, keeps their revision, leaves needs-update, paper-to-replace and other stations alone, and the card names Polish', async ({
    hallsApi,
    cardsApi,
    isolatedRequestsApi,
    seatElf,
  }) => {
    const { target, card: filed } = await fileForCard(isolatedRequestsApi, TESTING_EL05, FILED_CARD);
    const { card: replaced } = await fileForCard(isolatedRequestsApi, TESTING_EL05, REPLACEMENT_CARD);
    expect((await cardsApi.revise(target.stationId, replaced.code, NEW_STEPS)).status(), 'save').toBe(200);
    const before = await cardStatesAt(hallsApi, target.stationId);
    expect(before[filed.code].status).toBe(NEEDS_UPDATE);
    expect(before[replaced.code].status).toBe(NEEDS_REPLACEMENT);
    const current = Object.keys(before).filter((code) => before[code].status === CURRENT);
    expect(current.length, 'the station holds current cards').toBeGreaterThan(0);
    const elsewhere = await stationIdAt(hallsApi, UNTOUCHED_STATION);
    const elsewhereBefore = await cardStatesAt(hallsApi, elsewhere);

    const { result } = await seatElf(target.stationId, POLISH.code);

    expect(result.new_language).toEqual(POLISH);
    expect(result.cards_to_replace).toBe(current.length);
    const after = await cardStatesAt(hallsApi, target.stationId);
    for (const code of current) {
      expect(after[code], `${code} moves to paper to replace without a new revision`).toEqual({
        status: NEEDS_REPLACEMENT,
        revision: before[code].revision,
      });
    }
    expect(after[filed.code], 'the needs-update card keeps its status').toEqual(before[filed.code]);
    expect(after[replaced.code], 'the paper-to-replace card keeps its status').toEqual(before[replaced.code]);
    expect(await cardStatesAt(hallsApi, elsewhere), 'another station is unchanged').toEqual(elsewhereBefore);
    const moved = await readCard(cardsApi, target.stationId, current[0]);
    expect(moved.card.new_language, 'the card names the language that arrived').toEqual(POLISH);
    expect(moved.history[0]).toMatchObject({ status: NEEDS_REPLACEMENT, request_code: null, language: POLISH });
    expect((await readCard(cardsApi, target.stationId, filed.code)).card.new_language).toBeNull();
  });

  test('RULE-05: [TC-060] an English elf changes no card and brings no language', async ({
    hallsApi,
    cardsApi,
    seatElf,
  }) => {
    const { stationId, card } = await cardAt(hallsApi, ENGLISH_ELF_STATION);
    const before = await cardStatesAt(hallsApi, stationId);
    const cardBefore = await readCard(cardsApi, stationId, card.code);
    expect(before[card.code].status, 'the station holds a current card').toBe(CURRENT);

    const { result } = await seatElf(stationId, ENGLISH.code);

    expect(result.new_language).toBeNull();
    expect(result.cards_to_replace).toBe(0);
    expect(await cardStatesAt(hallsApi, stationId)).toEqual(before);
    expect(await readCard(cardsApi, stationId, card.code), 'no history entry is written').toEqual(cardBefore);
  });

  test('RULE-05: [TC-060] a second Polish elf at a station that already reads Polish changes no card', async ({
    hallsApi,
    cardsApi,
    seatElf,
  }) => {
    const { stationId, card } = await cardAt(hallsApi, SECOND_POLISH_STATION);
    expect((await seatElf(stationId, POLISH.code)).result.new_language, 'the first Polish elf brings Polish').toEqual(POLISH);
    const confirmed = await cardsApi.confirm(stationId, card.code, true);
    expect(confirmed.status(), 'confirm so that the card is current again').toBe(200);
    const before = await readCard(cardsApi, stationId, card.code);
    expect(before.card.status).toBe(CURRENT);

    const { result } = await seatElf(stationId, POLISH.code);

    expect(result.new_language).toBeNull();
    expect(result.cards_to_replace).toBe(0);
    expect(await readCard(cardsApi, stationId, card.code), 'the current card stays current, history unchanged').toEqual(before);
  });

  test('EC-05: [TC-060] removing the only Polish elf changes no card, drops Polish from the station, and a new Polish elf arrives again', async ({
    hallsApi,
    cardsApi,
    positionsApi,
    seatElf,
  }) => {
    const { stationId, card } = await cardAt(hallsApi, REMOVAL_STATION);
    const first = await seatElf(stationId, POLISH.code);
    expect(first.result.new_language).toEqual(POLISH);
    expect((await cardsApi.confirm(stationId, card.code, true)).status(), 'confirm').toBe(200);
    const before = await readCard(cardsApi, stationId, card.code);
    expect(before.card.status).toBe(CURRENT);

    expect((await positionsApi.remove(first.positionId)).status(), 'remove the elf').toBe(200);

    expect((await positionsApi.view(stationId)).languages, 'Polish is no longer a station language').toEqual([ENGLISH]);
    const removed = await readCard(cardsApi, stationId, card.code);
    expect([removed.card.status, removed.card.revision], 'removal changes no card status or revision').toEqual([
      CURRENT,
      before.card.revision,
    ]);
    expect(removed.history, 'removal writes no history entry').toEqual(before.history);
    expect(removed.card.texts.map((t) => t.language), 'the card no longer carries Polish').toEqual([ENGLISH.code]);
    const again = await seatElf(stationId, POLISH.code);
    expect(again.result.new_language, 'Polish arrives again').toEqual(POLISH);
    expect(again.result.cards_to_replace).toBe(1);
    const after = await readCard(cardsApi, stationId, card.code);
    expect([after.card.status, after.card.revision, after.card.new_language]).toEqual([
      NEEDS_REPLACEMENT,
      before.card.revision,
      POLISH,
    ]);
  });
});

test.describe('TC-035 every language of a card has as many steps as the English original', () => {
  // The cases share the one card of the station, so they run one after another; each reads its own before and after.
  test.describe.configure({ mode: 'serial' });

  for (const row of STEP_COUNT_MISMATCHES) {
    test(`FR-LNG-06: [TC-035] saving a translation with ${row.title} is refused with 422 and nothing is saved`, async ({
      hallsApi,
      cardsApi,
      seatElf,
    }) => {
      const { stationId, card } = await cardAt(hallsApi, STEP_COUNT_STATION);
      await seatElf(stationId, POLISH.code);
      const before = await readCard(cardsApi, stationId, card.code);

      const response = await cardsApi.revise(stationId, card.code, { en: ENGLISH_FOUR_STEPS, pl: row.polish });

      expect(response.status()).toBe(422);
      expect(await response.json()).toEqual(REFUSED.stepCount);
      expect(await readCard(cardsApi, stationId, card.code), 'revision, texts and history are unchanged').toEqual(before);
    });
  }

  test('VAL-03: [TC-035] blank lines are trimmed before the steps are counted and saved', async ({
    hallsApi,
    cardsApi,
    seatElf,
  }) => {
    const { stationId, card } = await cardAt(hallsApi, STEP_COUNT_STATION);
    await seatElf(stationId, POLISH.code);
    const before = await readCard(cardsApi, stationId, card.code);

    const response = await cardsApi.revise(stationId, card.code, PADDED_FOUR_STEPS);

    expect(response.status()).toBe(200);
    const saved = (await response.json()) as CardDetail;
    expect(stepsOf(saved, 'en')).toEqual(FOUR_STEPS.en);
    expect(stepsOf(saved, 'pl')).toEqual(POLISH_FOUR_STEPS);
    const after = await readCard(cardsApi, stationId, card.code);
    expect(after.card.revision).toBe(before.card.revision + 1);
    expect(stepsOf(after.card, 'pl')).toEqual(POLISH_FOUR_STEPS);
  });
});

test.describe('TC-062 a language-arrival card asks for a different tick and clears its marker', () => {
  test('FR-LNG-04: [TC-062] saving a revision of a language-arrival card clears the new-language marker', async ({
    hallsApi,
    cardsApi,
    seatElf,
  }) => {
    const { stationId, card } = await cardAt(hallsApi, MARKER_REVISION_STATION);
    await seatElf(stationId, POLISH.code);
    expect((await readCard(cardsApi, stationId, card.code)).card.new_language, 'the arrival is marked').toEqual(POLISH);

    const response = await cardsApi.revise(stationId, card.code, TRANSLATED_STEPS);

    expect(response.status()).toBe(200);
    expect(((await response.json()) as CardDetail).new_language).toBeNull();
    expect((await readCard(cardsApi, stationId, card.code)).card.new_language).toBeNull();
  });

  test('FR-LNG-04: [TC-062] confirming a language-arrival card without the tick is refused with the language wording; with the tick it clears the marker', async ({
    hallsApi,
    cardsApi,
    seatElf,
  }) => {
    const { stationId, card } = await cardAt(hallsApi, MARKER_CONFIRM_STATION);
    await seatElf(stationId, POLISH.code);

    const refused = await cardsApi.confirm(stationId, card.code, false);

    expect(refused.status()).toBe(422);
    expect(await refused.json()).toEqual(REFUSED.languageTick);
    expect((await readCard(cardsApi, stationId, card.code)).card.status, 'a refused confirm changes nothing').toBe(
      NEEDS_REPLACEMENT,
    );
    const confirmed = await cardsApi.confirm(stationId, card.code, true);
    expect(confirmed.status()).toBe(200);
    const result = (await confirmed.json()) as ConfirmResult;
    expect([result.card.status, result.card.new_language]).toEqual([CURRENT, null]);
    expect((await readCard(cardsApi, stationId, card.code)).card.new_language).toBeNull();
  });
});

test.describe('TC-063 a placed elf adds their language to the station and to what it can print', () => {
  test('FR-LNG-01: [TC-063] a Polish holder makes the station read English and Polish, the card carries both, and French is still refused', async ({
    hallsApi,
    positionsApi,
    cardsApi,
    seatElf,
  }) => {
    const { stationId, card } = await cardAt(hallsApi, POLISH_HOLDER_STATION);
    await seatElf(stationId, POLISH.code);

    expect((await positionsApi.view(stationId)).languages).toEqual([ENGLISH, POLISH]);
    const { card: detail } = await readCard(cardsApi, stationId, card.code);
    expect(detail.texts.map((t) => t.language)).toEqual([ENGLISH.code, POLISH.code]);
    const polish = await cardsApi.print(stationId, card.code, POLISH.code);
    expect(polish.status()).toBe(200);
    expect(await polish.json()).toMatchObject({ language: POLISH.code, language_name: POLISH.name });
    const french = await cardsApi.print(stationId, card.code, FRENCH.code);
    expect(french.status()).toBe(422);
    expect((await french.json()).code).toBe(REFUSED.languageNotRead);
  });
});

test.describe('TC-065 a machine translation is marked on the printed card, English never is', () => {
  test('FR-LNG-09: [TC-065] a printed French card, which has no stored text, carries the machine flag; English and the stored Polish text do not', async ({
    hallsApi,
    cardsApi,
    seatElf,
  }) => {
    const { stationId, card } = await cardAt(hallsApi, MACHINE_STATION);
    await seatElf(stationId, POLISH.code);
    await seatElf(stationId, FRENCH.code);

    for (const row of PRINT_MACHINE_FLAGS) {
      const response = await cardsApi.print(stationId, card.code, row.language.code);
      expect(response.status(), `print in ${row.language.name}`).toBe(200);
      const payload = (await response.json()) as PrintPayload;
      expect([payload.language_name, payload.machine], row.language.name).toEqual([row.language.name, row.machine]);
    }
  });
});

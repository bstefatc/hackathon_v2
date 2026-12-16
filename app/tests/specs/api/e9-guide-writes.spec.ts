import { test, expect } from '../../fixtures';
import {
  ANSWER_TEXT,
  CORRECTED_ANSWER_TEXT,
  GUIDE_EMPTY,
  HALL,
  INVALID_TOPIC,
  LANGUAGE_STATION,
  NOT_CLOSED,
  NOT_PRINTED,
  OPEN_ONLY_STATION,
  OTHER_STATION,
  PRINT_GUIDE_MESSAGE,
  PRINT_MESSAGE,
  QUESTION_NOT_FOUND,
  QUESTION_OPEN,
  READ_BACK_REQUIRED,
  READ_STATION,
  REFUSED_FOR_COUNTING,
  REFUSED_TOPIC,
  SEEDED_PRINTED,
  SEEDED_PRINTED_AT_WRITE_STATION,
  TABLE_QUESTION,
  TOPIC,
  TRANSLATION_TO_COME,
  VETERAN_ROLE,
  VETERAN_ROLE_LABEL,
  WRITE_STATION,
  confirmedMessageEnd,
  newQuestionText,
  removedMessage,
} from '../../data/e9-guide';
import { stationIdAt } from '../../steps/card.steps';
import { readReport } from '../../steps/note.steps';
import { guideAt, guideCounts, questionNamed, questionNow } from '../../steps/guide.steps';
import { currentUtcDate, currentUtcMonth } from '../../utils/date';

// Oracle: docs/test-cases/E9-test-cases.md (TC-069, 070, 072 to 077); docs/requirements.md FR-SG-05 to 13, RULE-10,
// RULE-16, VAL-11, VAL-12, ST-03. These cases record, answer, print, confirm or remove, and a counter is never lowered:
// they run only against a server on this machine, freshly seeded (the isolatedGuideApi fixture skips them elsewhere).
// Each makes its own questions from a unique text and the trackQuestion fixture answers and removes them afterwards, pass
// or fail. They share the Testing guide and the hall's counters, so they run one after another.
// The counters are the hall's, for the month: the cases that read them (TC-069, TC-077) are exact, so any other spec that
// records a question while they run breaks them. specs/ui/e9-guide-writes.spec.ts records questions too: run the two
// with one worker (npx playwright test e9-guide-writes --workers=1), as the shared hall counters need.
// TC-076: whether "print the whole guide" marks closed sheets as printed is open (G-74), so the state after is not asserted.
// TC-077: FR-SG-17 (review actions refused or flagged from October to December) is not decided (TC-080, blocked), so
// confirm and remove run in December as the prototype lets them.
// A check date is asserted as the server's UTC date today: nothing over HTTP can set the server's clock.
// TC-074 puts a Polish elf at Final check for the length of the case (the seatElf fixture frees it); the cards of that
// station move to paper to replace for good. E5 TC-060 seats an English elf at the same station: do not run the two at once.

test.describe('E9 station guide, writes', () => {
  test.describe.configure({ mode: 'serial' });

  test.describe('TC-069 counters', () => {
    test('FR-SG-05: [TC-069] a recorded question is open and adds one to the hall\'s new count for the month, nothing to the repeat count', async ({
      hallsApi,
      isolatedGuideApi,
      reportApi,
      trackQuestion,
    }) => {
      const stationId = await stationIdAt(hallsApi, WRITE_STATION);
      const month = currentUtcMonth();
      const before = guideCounts(await readReport(reportApi), HALL, month);
      const text = newQuestionText();

      const response = await isolatedGuideApi.record(stationId, TOPIC, text);

      expect(response.status()).toBe(201);
      const { question, message } = await response.json();
      trackQuestion(question.id);
      expect(question).toMatchObject({ state: 'open', question: text, topic: TOPIC, answer: null, checked_by_role: null });
      expect(message).toMatch(/^Recorded\. The question waits for the veteran: take it in the batch/);
      const after = guideCounts(await readReport(reportApi), HALL, month);
      expect(after.recorded, 'new count').toBe(before.recorded + 1);
      expect(after.repeated, 'repeat count').toBe(before.repeated);
    });

    test('FR-SG-06: [TC-069] each press of "already in the guide" adds one to the hall\'s repeat count and nothing to the new count', async ({
      hallsApi,
      isolatedGuideApi,
      questionAt,
      reportApi,
    }) => {
      const stationId = await stationIdAt(hallsApi, WRITE_STATION);
      const printed = await questionAt(stationId, 'printed');
      const month = currentUtcMonth();
      const before = guideCounts(await readReport(reportApi), HALL, month);

      for (let press = 1; press <= 2; press++) {
        const response = await isolatedGuideApi.shown(printed.id);
        expect(response.status(), `press ${press}`).toBe(200);
        expect(await response.json()).toMatchObject({ topic: TOPIC, question: printed.question });
      }

      const after = guideCounts(await readReport(reportApi), HALL, month);
      expect(after.repeated, 'repeat count').toBe(before.repeated + 2);
      expect(after.recorded, 'new count').toBe(before.recorded);
    });

    test('RULE-10: [TC-069] a refused question and a press on a question that is not printed count nothing', async ({
      hallsApi,
      isolatedGuideApi,
      questionAt,
      reportApi,
    }) => {
      const writeStationId = await stationIdAt(hallsApi, WRITE_STATION);
      const flashingId = await stationIdAt(hallsApi, READ_STATION);
      const closed = await questionAt(writeStationId, 'closed');
      const open = await questionAt(writeStationId, 'open');
      const month = currentUtcMonth();
      const before = guideCounts(await readReport(reportApi), HALL, month);
      const flashingBefore = await guideAt(isolatedGuideApi, flashingId);

      for (const { name, text, status } of REFUSED_FOR_COUNTING) {
        expect((await isolatedGuideApi.record(flashingId, TOPIC, text)).status(), name).toBe(status);
      }
      const badTopic = await isolatedGuideApi.record(flashingId, REFUSED_TOPIC.topic, newQuestionText());
      expect(badTopic.status(), `topic "${INVALID_TOPIC}"`).toBe(REFUSED_TOPIC.status);
      expect((await badTopic.json()).code).toBe(REFUSED_TOPIC.code);
      for (const question of [closed, open]) {
        const pressed = await isolatedGuideApi.shown(question.id);
        expect(pressed.status(), `press on a ${question.state} question`).toBe(NOT_PRINTED.status);
        expect((await pressed.json()).code).toBe(NOT_PRINTED.code);
      }

      expect(guideCounts(await readReport(reportApi), HALL, month)).toEqual(before);
      expect(await guideAt(isolatedGuideApi, flashingId), 'no refused question was stored').toEqual(flashingBefore);
    });
  });

  test('VAL-12: [TC-070] a question that another station already holds is accepted', async ({
    hallsApi,
    isolatedGuideApi,
    trackQuestion,
  }) => {
    const flashingId = await stationIdAt(hallsApi, READ_STATION);
    const otherId = await stationIdAt(hallsApi, OTHER_STATION);
    const flashingBefore = await guideAt(isolatedGuideApi, flashingId);

    const response = await isolatedGuideApi.record(otherId, TOPIC, SEEDED_PRINTED);

    expect(response.status()).toBe(201);
    const { question } = await response.json();
    trackQuestion(question.id);
    expect(question).toMatchObject({ state: 'open', question: SEEDED_PRINTED, station_id: otherId });
    expect(await guideAt(isolatedGuideApi, flashingId), 'the Flashing guide is as it was').toEqual(flashingBefore);
  });

  test.describe('TC-072 the veteran confirms the answer', () => {
    test('VAL-11: [TC-072] an answer saved without the read-back tick is refused with 422 and the question stays open', async ({
      hallsApi,
      isolatedGuideApi,
      questionAt,
    }) => {
      const stationId = await stationIdAt(hallsApi, WRITE_STATION);
      const open = await questionAt(stationId, 'open');

      const response = await isolatedGuideApi.answer(open.id, {
        question: open.question,
        answer: ANSWER_TEXT,
        checked_by_role: VETERAN_ROLE,
        read_back_confirmed: false,
      });

      expect(response.status()).toBe(READ_BACK_REQUIRED.status);
      expect(await response.json()).toEqual({ detail: READ_BACK_REQUIRED.detail, code: READ_BACK_REQUIRED.code });
      expect(await questionNow(isolatedGuideApi, open.id), 'the question is as it was').toEqual(open);
    });

    test('FR-SG-07: [TC-072] an answer saved with the tick closes the question, with the checking role and today\'s date', async ({
      hallsApi,
      isolatedGuideApi,
      questionAt,
    }) => {
      const stationId = await stationIdAt(hallsApi, WRITE_STATION);
      const open = await questionAt(stationId, 'open');

      const response = await isolatedGuideApi.answer(open.id, {
        question: open.question,
        answer: ANSWER_TEXT,
        checked_by_role: VETERAN_ROLE,
        read_back_confirmed: true,
      });

      expect(response.status()).toBe(200);
      const { question, message } = await response.json();
      expect(question).toMatchObject({
        id: open.id,
        state: 'closed',
        answer: ANSWER_TEXT,
        checked_by_role: { id: VETERAN_ROLE, label: VETERAN_ROLE_LABEL },
        checked_at: currentUtcDate(),
      });
      expect(message).toBe(`Answer saved. The question "${open.question}" is closed: print the sheet and the new contents page.`);
      expect(await questionNow(isolatedGuideApi, open.id)).toMatchObject({ state: 'closed', answer: ANSWER_TEXT });
    });
  });

  test.describe('TC-073 print one sheet', () => {
    test('FR-SG-09: [TC-073] printing a closed question returns its sheet and the contents, and the question is printed', async ({
      hallsApi,
      isolatedGuideApi,
      questionAt,
    }) => {
      const stationId = await stationIdAt(hallsApi, WRITE_STATION);
      const closed = await questionAt(stationId, 'closed');

      const response = await isolatedGuideApi.printQuestion(closed.id);

      expect(response.status()).toBe(200);
      const body = await response.json();
      expect(body.message).toBe(PRINT_MESSAGE);
      expect(body.sheets.map((s: { question_id: number }) => s.question_id)).toEqual([closed.id]);
      expect(body.sheets[0].heading).toBe(closed.question);
      const contents = body.contents.groups.flatMap((g: { items: { question: string }[] }) => g.items.map((i) => i.question));
      expect(contents, 'the contents list the question just printed').toContain(closed.question);
      expect((await questionNow(isolatedGuideApi, closed.id)).state).toBe('printed');
    });

    for (const state of ['open', 'printed'] as const) {
      test(`ST-03: [TC-073] printing ${state === 'open' ? 'an' : 'a'} ${state} question is refused with 409 and its state does not change`, async ({
        hallsApi,
        isolatedGuideApi,
        questionAt,
      }) => {
        const stationId = await stationIdAt(hallsApi, WRITE_STATION);
        const question = await questionAt(stationId, state);

        const response = await isolatedGuideApi.printQuestion(question.id);

        expect(response.status()).toBe(NOT_CLOSED.status);
        expect((await response.json()).code).toBe(NOT_CLOSED.code);
        expect(await questionNow(isolatedGuideApi, question.id)).toEqual(question);
      });
    }
  });

  test.describe('TC-074 one block per station language', () => {
    test('FR-SG-10: [TC-074] a sheet at a station that reads English and Polish has a block for each, with the table\'s Polish text, the checking role and the check date', async ({
      hallsApi,
      isolatedGuideApi,
      questionAt,
      seatElf,
    }) => {
      const stationId = await stationIdAt(hallsApi, LANGUAGE_STATION);
      await seatElf(stationId, 'pl');
      const closed = await questionAt(stationId, 'closed', {
        question: TABLE_QUESTION.question,
        answer: TABLE_QUESTION.answer,
      });

      const response = await isolatedGuideApi.printQuestion(closed.id);

      expect(response.status()).toBe(200);
      const [sheet] = (await response.json()).sheets;
      expect(sheet.blocks.map((b: { language: string }) => b.language)).toEqual(['en', 'pl']);
      const [english, polish] = sheet.blocks;
      expect(english).toMatchObject({
        kind: 'original',
        language_name: 'English',
        question: TABLE_QUESTION.question,
        answer: TABLE_QUESTION.answer,
      });
      expect(polish).toMatchObject({
        kind: 'machine',
        question: TABLE_QUESTION.polish.question,
        answer: TABLE_QUESTION.polish.answer,
      });
      expect(sheet.checked_by).toBe(VETERAN_ROLE_LABEL);
      expect(sheet.checked_at).toBe(currentUtcDate());
    });

    test('RULE-16: [TC-074] a text the table does not hold is printed as "Translation to come." in the Polish block, and not in the contents', async ({
      hallsApi,
      isolatedGuideApi,
      questionAt,
      seatElf,
    }) => {
      const stationId = await stationIdAt(hallsApi, LANGUAGE_STATION);
      await seatElf(stationId, 'pl');
      const closed = await questionAt(stationId, 'closed');

      const response = await isolatedGuideApi.printQuestion(closed.id);

      expect(response.status()).toBe(200);
      const body = await response.json();
      const polish = body.sheets[0].blocks.find((b: { language: string }) => b.language === 'pl');
      expect(polish).toMatchObject({ kind: 'missing', question: TRANSLATION_TO_COME, answer: TRANSLATION_TO_COME });
      const item = body.contents.groups
        .flatMap((g: { items: { question: string; translations: object }[] }) => g.items)
        .find((i: { question: string }) => i.question === closed.question);
      expect(item.translations, 'the contents carry no invented translation').toEqual({});
    });
  });

  test('FR-SG-11: [TC-075] changing the answer of a printed question returns it to closed, listed for reprint', async ({
    hallsApi,
    isolatedGuideApi,
    questionAt,
  }) => {
    const stationId = await stationIdAt(hallsApi, WRITE_STATION);
    const printed = await questionAt(stationId, 'printed');

    const response = await isolatedGuideApi.answer(printed.id, {
      question: printed.question,
      answer: CORRECTED_ANSWER_TEXT,
      checked_by_role: VETERAN_ROLE,
      read_back_confirmed: true,
    });

    expect(response.status()).toBe(200);
    expect((await response.json()).question).toMatchObject({
      state: 'closed',
      answer: CORRECTED_ANSWER_TEXT,
      checked_at: currentUtcDate(),
    });
    const listed = (await guideAt(isolatedGuideApi, stationId)).questions.find((q) => q.id === printed.id);
    expect(listed, 'the question is in the guide').toMatchObject({ state: 'closed', answer: CORRECTED_ANSWER_TEXT });
    expect((await isolatedGuideApi.printQuestion(printed.id)).status(), 'it can be printed again').toBe(200);
  });

  test.describe('TC-076 print the whole guide', () => {
    test('FR-SG-12: [TC-076] the whole guide returns the contents and every closed and printed sheet in one action, and no open question', async ({
      hallsApi,
      isolatedGuideApi,
      questionAt,
    }) => {
      const stationId = await stationIdAt(hallsApi, WRITE_STATION);
      const closed = await questionAt(stationId, 'closed');
      const printed = await questionAt(stationId, 'printed');
      const open = await questionAt(stationId, 'open');
      const inBinder = (await guideAt(isolatedGuideApi, stationId)).questions.filter((q) => q.state !== 'open');

      const response = await isolatedGuideApi.printGuide(stationId);

      expect(response.status()).toBe(200);
      const body = await response.json();
      const sheetIds = body.sheets.map((s: { question_id: number }) => s.question_id).sort((a: number, b: number) => a - b);
      expect(sheetIds, 'one sheet for every closed and printed question').toEqual(inBinder.map((q) => q.id).sort((a, b) => a - b));
      expect(sheetIds).toEqual(expect.arrayContaining([closed.id, printed.id]));
      expect(sheetIds, 'no sheet for an open question').not.toContain(open.id);
      expect(body.contents.station_name).toBe(WRITE_STATION.station);
      expect(body.contents.groups.length, 'the contents page lists the printed questions').toBeGreaterThan(0);
      expect(body.message).toBe(PRINT_GUIDE_MESSAGE);
    });

    test('FR-SG-12: [TC-076] a guide with only open questions is refused with 409 and nothing is printed', async ({
      hallsApi,
      isolatedGuideApi,
    }) => {
      // The seeded sheet of this station is removed for good so that only its open question is left; a second run finds it gone.
      const stationId = await stationIdAt(hallsApi, OPEN_ONLY_STATION);
      for (const sheet of (await guideAt(isolatedGuideApi, stationId)).questions.filter((q) => q.state !== 'open')) {
        expect([200, 404], `remove sheet ${sheet.id}`).toContain((await isolatedGuideApi.remove(sheet.id)).status());
      }
      const before = await guideAt(isolatedGuideApi, stationId);
      expect(before.questions.length, 'an open question is left').toBeGreaterThan(0);

      const response = await isolatedGuideApi.printGuide(stationId);

      expect(response.status()).toBe(GUIDE_EMPTY.status);
      expect((await response.json()).code).toBe(GUIDE_EMPTY.code);
      expect(await guideAt(isolatedGuideApi, stationId), 'the guide is as it was').toEqual(before);
    });
  });

  test.describe('TC-077 review: confirm and remove', () => {
    test('FR-SG-13: [TC-077] confirming a printed sheet and a closed one sets today as the check date and keeps their state', async ({
      hallsApi,
      isolatedGuideApi,
      questionAt,
    }) => {
      const stationId = await stationIdAt(hallsApi, WRITE_STATION);
      const closed = await questionAt(stationId, 'closed');
      const seeded = await questionNamed(isolatedGuideApi, stationId, SEEDED_PRINTED_AT_WRITE_STATION);
      expect(seeded.state, 'the seeded sheet is printed').toBe('printed');

      for (const sheet of [seeded, closed]) {
        const response = await isolatedGuideApi.confirm(sheet.id);

        expect(response.status(), `confirm ${sheet.question}`).toBe(200);
        const body = await response.json();
        expect(body.question).toMatchObject({ id: sheet.id, state: sheet.state, checked_at: currentUtcDate() });
        expect(body.message.endsWith(confirmedMessageEnd(currentUtcDate()))).toBe(true);
      }
    });

    test('FR-SG-13: [TC-077] a removed sheet is gone and cannot be removed again, and the ask counts are kept', async ({
      hallsApi,
      isolatedGuideApi,
      questionAt,
      reportApi,
    }) => {
      const stationId = await stationIdAt(hallsApi, WRITE_STATION);
      const closed = await questionAt(stationId, 'closed');
      const month = currentUtcMonth();
      const before = guideCounts(await readReport(reportApi), HALL, month);

      const response = await isolatedGuideApi.remove(closed.id);

      expect(response.status()).toBe(200);
      expect((await response.json()).message).toBe(removedMessage(closed.question));
      const read = await isolatedGuideApi.question(closed.id);
      expect(read.status()).toBe(QUESTION_NOT_FOUND.status);
      expect((await read.json()).code).toBe(QUESTION_NOT_FOUND.code);
      expect((await guideAt(isolatedGuideApi, stationId)).questions.map((q) => q.id)).not.toContain(closed.id);
      const again = await isolatedGuideApi.remove(closed.id);
      expect(again.status(), 'a second removal').toBe(QUESTION_NOT_FOUND.status);
      expect((await again.json()).code).toBe(QUESTION_NOT_FOUND.code);
      expect(guideCounts(await readReport(reportApi), HALL, month), 'removing a sheet lowers no count').toEqual(before);
    });

    test('ST-03: [TC-077] an open question can be neither confirmed nor removed: 409 and it stays open', async ({
      hallsApi,
      isolatedGuideApi,
      questionAt,
    }) => {
      const stationId = await stationIdAt(hallsApi, WRITE_STATION);
      const open = await questionAt(stationId, 'open');

      for (const [action, response] of [
        ['confirm', await isolatedGuideApi.confirm(open.id)],
        ['remove', await isolatedGuideApi.remove(open.id)],
      ] as const) {
        expect(response.status(), action).toBe(QUESTION_OPEN.status);
        expect((await response.json()).code, action).toBe(QUESTION_OPEN.code);
      }
      expect(await questionNow(isolatedGuideApi, open.id)).toEqual(open);
    });
  });
});

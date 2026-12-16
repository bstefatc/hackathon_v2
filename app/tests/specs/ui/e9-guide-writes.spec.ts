import { test, expect } from '../../fixtures';
import {
  ANSWER_TEXT,
  BADGE_CLOSED,
  BADGE_PRINTED,
  CORRECTED_ANSWER_TEXT,
  HALL_RESPONSIBLE_UI,
  PRINT_MESSAGE,
  QUESTION_NOT_FOUND,
  VETERAN_SHOWS_THIS,
  WRITE_STATION,
  answerSavedMessage,
  confirmedMessageEnd,
  contentsHeading,
  removedMessage,
} from '../../data/e9-guide';
import { stationIdAt } from '../../steps/card.steps';
import { openAnswerOf, openGuideAs, openReview, questionNow } from '../../steps/guide.steps';
import { currentUtcDate } from '../../utils/date';

// Oracle: docs/test-cases/E9-test-cases.md (TC-072, 073, 075, 077); docs/requirements.md FR-SG-07 to 09, FR-SG-11,
// FR-SG-13, ST-03. These cases answer, print, confirm and remove: they run only against a server on this machine,
// freshly seeded (the questionAt fixture skips them elsewhere). Each makes its own question through the API and the
// trackQuestion fixture removes it afterwards. They share one station, so they run one after another, and the hall's
// counters move: see the note in specs/api/e9-guide-writes.spec.ts about running the two files with one worker.
// The browser print dialog is not driven: window.print() is a no-op in headless Chromium, so the sheet it would print is
// read with print media emulated.

test.describe('E9 station guide on screen, writes', () => {
  test.describe.configure({ mode: 'serial' });

  test('FR-SG-07: [TC-072] an answer saved with the tick closes the question and the guide says so', async ({
    page,
    hallsApi,
    questionAt,
  }) => {
    const stationId = await stationIdAt(hallsApi, WRITE_STATION);
    const open = await questionAt(stationId, 'open');
    const guide = await openGuideAs(page, HALL_RESPONSIBLE_UI, WRITE_STATION);
    const answer = await openAnswerOf(page, guide, guide.item(open.question));

    await answer.fillAnswer(ANSWER_TEXT);
    await answer.tick();
    await answer.save();

    await guide.expectLoaded();
    await expect(guide.flash(answerSavedMessage(open.question))).toBeVisible();
    await expect(guide.item(open.question).badge(BADGE_CLOSED)).toBeVisible();
  });

  test('FR-SG-08: [TC-072] the fixed line "A veteran shows this" is saved as the answer when the tick is given', async ({
    page,
    hallsApi,
    isolatedGuideApi,
    questionAt,
  }) => {
    const stationId = await stationIdAt(hallsApi, WRITE_STATION);
    const open = await questionAt(stationId, 'open');
    const guide = await openGuideAs(page, HALL_RESPONSIBLE_UI, WRITE_STATION);
    const answer = await openAnswerOf(page, guide, guide.item(open.question));

    await answer.useVeteranShowsThis();
    await answer.tick();
    await answer.save();

    await guide.expectLoaded();
    await expect(guide.item(open.question).badge(BADGE_CLOSED)).toBeVisible();
    expect(await questionNow(isolatedGuideApi, open.id)).toMatchObject({ state: 'closed', answer: VETERAN_SHOWS_THIS });
  });

  test('FR-SG-09: [TC-073] printing a closed question shows its sheet and the contents, and the question moves to printed; an open one has no print button', async ({
    page,
    hallsApi,
    questionAt,
  }) => {
    const stationId = await stationIdAt(hallsApi, WRITE_STATION);
    const closed = await questionAt(stationId, 'closed');
    const open = await questionAt(stationId, 'open');
    const guide = await openGuideAs(page, HALL_RESPONSIBLE_UI, WRITE_STATION);
    await expect(guide.item(open.question).printSheetButton, 'an open question cannot be printed').toHaveCount(0);

    await guide.printSheet(guide.item(closed.question));

    await expect(guide.printedHeading(closed.question)).toBeVisible();
    await expect(guide.printedHeading(contentsHeading(WRITE_STATION.station))).toBeVisible();
    await guide.backToScreen();
    await expect(guide.flash(PRINT_MESSAGE)).toBeVisible();
    await expect(guide.item(closed.question).badge(BADGE_PRINTED)).toBeVisible();
    await expect(guide.item(closed.question).printSheetButton).toHaveCount(0);
  });

  test('FR-SG-11: [TC-075] correcting a printed question warns that the sheet must be replaced and returns it to closed, ready to reprint', async ({
    page,
    hallsApi,
    questionAt,
  }) => {
    const stationId = await stationIdAt(hallsApi, WRITE_STATION);
    const printed = await questionAt(stationId, 'printed');
    const guide = await openGuideAs(page, HALL_RESPONSIBLE_UI, WRITE_STATION);
    const answer = await openAnswerOf(page, guide, guide.item(printed.question));
    await expect(answer.reprintWarning).toBeVisible();

    await answer.fillAnswer(CORRECTED_ANSWER_TEXT);
    await answer.tick();
    await answer.save();

    await guide.expectLoaded();
    await expect(guide.item(printed.question).badge(BADGE_CLOSED)).toBeVisible();
    await expect(guide.item(printed.question).printSheetButton, 'listed for reprint').toBeVisible();
  });

  test.describe('TC-077 the January review', () => {
    test('FR-SG-13: [TC-077] Confirmed gives a closed sheet today as its check date, and an open question is not in the review', async ({
      page,
      hallsApi,
      questionAt,
    }) => {
      const stationId = await stationIdAt(hallsApi, WRITE_STATION);
      const closed = await questionAt(stationId, 'closed');
      const open = await questionAt(stationId, 'open');
      const guide = await openGuideAs(page, HALL_RESPONSIBLE_UI, WRITE_STATION);
      const review = await openReview(page, guide);
      await expect(review.sheet(open.question).root, 'an open question cannot be confirmed or removed').toHaveCount(0);

      await review.sheet(closed.question).confirmedButton.click();

      await expect(review.flash(confirmedMessageEnd(currentUtcDate()))).toBeVisible();
      await expect(review.sheet(closed.question).root, 'a confirmed sheet stays in the review').toBeVisible();
    });

    test('FR-SG-13: [TC-077] Remove asks first, No keeps the sheet, and only "Remove for good" removes it', async ({
      page,
      hallsApi,
      isolatedGuideApi,
      questionAt,
    }) => {
      const stationId = await stationIdAt(hallsApi, WRITE_STATION);
      const closed = await questionAt(stationId, 'closed');
      const guide = await openGuideAs(page, HALL_RESPONSIBLE_UI, WRITE_STATION);
      const review = await openReview(page, guide);
      const sheet = review.sheet(closed.question);

      await sheet.removeButton.click();
      await expect(sheet.removeForGoodButton, 'the first press only asks').toBeVisible();
      expect((await isolatedGuideApi.question(closed.id)).status(), 'nothing is removed yet').toBe(200);
      await sheet.keepButton.click();
      await expect(sheet.removeButton, 'No puts the sheet back as it was').toBeVisible();
      await sheet.removeButton.click();
      await sheet.removeForGoodButton.click();

      await expect(review.flash(removedMessage(closed.question))).toBeVisible();
      await expect(sheet.root).toHaveCount(0);
      expect((await isolatedGuideApi.question(closed.id)).status()).toBe(QUESTION_NOT_FOUND.status);
    });
  });
});

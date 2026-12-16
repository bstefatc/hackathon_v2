import { test, expect } from '../../fixtures';
import {
  HALL_RESPONSIBLE_UI,
  READ_BACK_REQUIRED,
  READ_ONLY_GUIDE_ROLES,
  READ_STATION,
  REFUSED_QUESTIONS_ON_SCREEN,
  SEARCH_NO_MATCH,
  SEARCH_WORDS,
  SEEDED_CLOSED,
  SEEDED_OPEN,
  SEEDED_PRINTED,
  UNCONFIRMED_ANSWER,
  VETERAN_SHOWS_THIS,
} from '../../data/e9-guide';
import { openAnswerOf, openGuideAs } from '../../steps/guide.steps';

// Oracle: docs/test-cases/E9-test-cases.md (TC-068, 070, 072, 081); docs/requirements.md FR-SG-03, FR-SG-04, FR-SG-08,
// VAL-11, VAL-12, PERM-11. Read only against the shared demo server: a search, a refused question and an unconfirmed
// answer write nothing. The cases that record, answer, print, confirm or remove are in e9-guide-writes.spec.ts.
// Which states a search covers and whether punctuation counts are open (G-73), so only the seeded printed question is searched for.

test.describe('TC-068 search the guide on screen', () => {
  test('FR-SG-03: [TC-068] typing words shows only the questions that hold all of them', async ({ page }) => {
    const guide = await openGuideAs(page, HALL_RESPONSIBLE_UI, READ_STATION);

    await guide.searchFor(SEARCH_WORDS);

    await expect(guide.item(SEEDED_PRINTED).root).toBeVisible();
    await expect(guide.item(SEEDED_OPEN).root).toHaveCount(0);
    await expect(guide.item(SEEDED_CLOSED).root).toHaveCount(0);
    await expect(guide.noMatchNotice).toHaveCount(0);
  });

  test('FR-SG-04: [TC-068] a search with no match says so and copies the words into the new-question box', async ({ page }) => {
    const guide = await openGuideAs(page, HALL_RESPONSIBLE_UI, READ_STATION);

    await guide.searchFor(SEARCH_NO_MATCH);

    await expect(guide.noMatchNotice).toBeVisible();
    await expect(guide.newQuestion).toHaveValue(SEARCH_NO_MATCH);
  });
});

test.describe('TC-070 a refused question on screen', () => {
  for (const { name, text, refusal } of REFUSED_QUESTIONS_ON_SCREEN) {
    test(`VAL-12: [TC-070] ${name} shows the reason and keeps the text in the box`, async ({ page }) => {
      const guide = await openGuideAs(page, HALL_RESPONSIBLE_UI, READ_STATION);

      await guide.record(text);

      await expect(guide.refusal).toHaveText(refusal.detail);
      await expect(guide.newQuestion, 'the text is kept so it can be corrected').toHaveValue(text);
    });
  }
});

test.describe('TC-072 the answer form', () => {
  test('VAL-11: [TC-072] saving without the read-back tick shows the refusal and keeps the typed answer', async ({ page }) => {
    const guide = await openGuideAs(page, HALL_RESPONSIBLE_UI, READ_STATION);
    const answer = await openAnswerOf(page, guide, guide.item(SEEDED_OPEN));

    await answer.fillAnswer(UNCONFIRMED_ANSWER);
    await answer.save();

    await expect(answer.refusal).toHaveText(READ_BACK_REQUIRED.detail);
    await expect(answer.answer, 'the typed answer is kept').toHaveValue(UNCONFIRMED_ANSWER);
    await expect(page).toHaveURL(/\/guide\/\d+$/);
  });

  test('FR-SG-08: [TC-072] the button "A veteran shows this" fills the answer with the fixed line', async ({ page }) => {
    const guide = await openGuideAs(page, HALL_RESPONSIBLE_UI, READ_STATION);
    const answer = await openAnswerOf(page, guide, guide.item(SEEDED_OPEN));

    await answer.useVeteranShowsThis();

    await expect(answer.answer).toHaveValue(VETERAN_SHOWS_THIS);
  });
});

test.describe('TC-081 who sees the actions of the guide', () => {
  for (const role of READ_ONLY_GUIDE_ROLES) {
    test(`PERM-11: [TC-081] ${role.label} reads the guide and sees no button or link to write it`, async ({ page }) => {
      const guide = await openGuideAs(page, role, READ_STATION);

      await expect(guide.item(SEEDED_PRINTED).root, 'the sheets are readable').toBeVisible();
      await expect(guide.anyActionLink).toHaveCount(0);
      await expect(guide.anyPrintSheetButton).toHaveCount(0);
      await expect(guide.anyAlreadyInBinderButton).toHaveCount(0);
      await expect(guide.printWholeBinderButton).toHaveCount(0);
      await expect(guide.reviewLink).toHaveCount(0);
      await expect(guide.newQuestion).toHaveCount(0);
      await expect(guide.recordButton).toHaveCount(0);
    });
  }

  test('PERM-11: [TC-081] the hall responsible of the hall sees every action of the guide', async ({ page }) => {
    const guide = await openGuideAs(page, HALL_RESPONSIBLE_UI, READ_STATION);

    await expect(guide.item(SEEDED_PRINTED).alreadyInBinderButton).toBeVisible();
    await expect(guide.item(SEEDED_CLOSED).printSheetButton).toBeVisible();
    await expect(guide.item(SEEDED_OPEN).answerLink).toBeVisible();
    await expect(guide.printWholeBinderButton).toBeVisible();
    await expect(guide.reviewLink).toBeVisible();
    await expect(guide.recordButton).toBeVisible();
  });
});

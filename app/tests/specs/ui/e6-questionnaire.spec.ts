import { test, expect } from '../../fixtures';
import {
  ANSWERS_HEADING,
  ANSWERS_LINE,
  CHOOSE_HALL_FIRST,
  EXPERIENCE_STATION,
  OTHER_HALL_STATION,
} from '../../data/e6-questionnaire';
import { openQuestionnaireAsElf, openQuestionnaireAsSanta } from '../../steps/questionnaire.steps';

// Oracle: docs/test-cases/E6-test-cases.md (TC-044, TC-045, TC-050); docs/requirements.md FR-QST-01, 03, 07, VAL-06.
// Read-only: nothing is sent. The answer that is sent from the screen is in e6-questionnaire-writes.spec.ts.

test.describe('TC-044 the form shows the field of the chosen way only', () => {
  test('FR-QST-03: [TC-044] By email shows the email field alone, By post the address field alone', async ({ page }) => {
    const questionnaire = await openQuestionnaireAsElf(page);
    await expect(questionnaire.emailInput, 'no way chosen yet').toHaveCount(0);
    await expect(questionnaire.addressInput, 'no way chosen yet').toHaveCount(0);

    await questionnaire.chooseContact('email');
    await expect(questionnaire.emailInput).toBeVisible();
    await expect(questionnaire.addressInput).toHaveCount(0);

    await questionnaire.chooseContact('post');
    await expect(questionnaire.addressInput).toBeVisible();
    await expect(questionnaire.emailInput).toHaveCount(0);
  });
});

test.describe('TC-045 the station list follows the hall', () => {
  test('FR-QST-01: [TC-045] the station list waits for a hall, then lists that hall’s stations only', async ({ page }) => {
    const questionnaire = await openQuestionnaireAsElf(page);
    await expect(questionnaire.stationSelect, 'no hall chosen yet').toBeDisabled();
    await expect(questionnaire.stationSelect).toContainText(CHOOSE_HALL_FIRST);

    await questionnaire.chooseHall(EXPERIENCE_STATION.hall);
    await expect(questionnaire.stationOption(EXPERIENCE_STATION.station)).toHaveCount(1);
    await expect(questionnaire.stationOption(OTHER_HALL_STATION.station)).toHaveCount(0);

    await questionnaire.chooseHall(OTHER_HALL_STATION.hall);
    await expect(questionnaire.stationOption(OTHER_HALL_STATION.station)).toHaveCount(1);
    await expect(questionnaire.stationOption(EXPERIENCE_STATION.station)).toHaveCount(0);
  });
});

test.describe('TC-050 the count of answers is shown to Santa only', () => {
  test('FR-QST-07: [TC-050] Santa sees "n elves have filled in the questionnaire"', async ({ page }) => {
    const questionnaire = await openQuestionnaireAsSanta(page);

    await expect(questionnaire.answersHeading).toBeVisible();
    await expect(questionnaire.answersLine).toHaveText(ANSWERS_LINE);
  });

  test('FR-QST-07: [TC-050] the seasonal elf sees the form and no count', async ({ page }) => {
    const questionnaire = await openQuestionnaireAsElf(page);

    await expect(questionnaire.hallSelect).toBeVisible();
    await expect(questionnaire.answersHeading, ANSWERS_HEADING).toHaveCount(0);
    await expect(questionnaire.answersLine).toHaveCount(0);
  });
});

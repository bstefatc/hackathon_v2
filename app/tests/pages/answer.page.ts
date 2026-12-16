import { expect, type Locator, type Page } from '@playwright/test';
import {
  answerInEnglish,
  answerRefusal,
  checkingRole,
  questionInEnglish,
  readBackTick,
  reprintWarning,
  saveAnswerButton,
  veteranShowsThisButton,
} from '../locators/answer.locators';

/** The form where the veteran's answer is entered, or corrected. */
export class AnswerPage {
  readonly question: Locator;
  readonly answer: Locator;
  readonly readBackTick: Locator;
  readonly refusal: Locator;
  readonly reprintWarning: Locator;
  readonly checkingRole: Locator;

  constructor(private readonly page: Page) {
    this.question = questionInEnglish(page);
    this.answer = answerInEnglish(page);
    this.readBackTick = readBackTick(page);
    this.refusal = answerRefusal(page);
    this.reprintWarning = reprintWarning(page);
    this.checkingRole = checkingRole(page);
  }

  async expectLoaded() {
    await expect(this.question).toBeVisible();
  }

  async fillAnswer(text: string) {
    await this.answer.fill(text);
  }

  async useVeteranShowsThis() {
    await veteranShowsThisButton(this.page).click();
  }

  async tick() {
    await this.readBackTick.check();
  }

  async save() {
    await saveAnswerButton(this.page).click();
  }
}

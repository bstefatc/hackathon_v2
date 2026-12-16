import { expect, type Locator, type Page } from '@playwright/test';
import {
  alreadyInBinderButton,
  answerLink,
  anyActionLink,
  anyAlreadyInBinderButton,
  anyPrintSheetButton,
  flashNote,
  formRefusal,
  guidePrintArea,
  guidePrintHeading,
  newQuestionBox,
  newQuestionTopic,
  noMatchNotice,
  printSheetButton,
  printWholeBinderButton,
  questionItem,
  recordButton,
  reviewLink,
  searchBox,
  stateBadge,
} from '../locators/guide.locators';

/** One question of the guide list. */
export class GuideItemComponent {
  constructor(readonly root: Locator) {}

  badge(label: string): Locator {
    return stateBadge(this.root, label);
  }

  get answerLink(): Locator {
    return answerLink(this.root);
  }

  get printSheetButton(): Locator {
    return printSheetButton(this.root);
  }

  get alreadyInBinderButton(): Locator {
    return alreadyInBinderButton(this.root);
  }
}

/** The guide of one station: the search, the questions by state, the new-question form. */
export class GuidePage {
  readonly search: Locator;
  readonly noMatchNotice: Locator;
  readonly newQuestion: Locator;
  readonly newQuestionTopic: Locator;
  readonly recordButton: Locator;
  readonly refusal: Locator;
  readonly printWholeBinderButton: Locator;
  readonly reviewLink: Locator;
  readonly anyActionLink: Locator;
  readonly anyPrintSheetButton: Locator;
  readonly anyAlreadyInBinderButton: Locator;

  constructor(private readonly page: Page) {
    this.search = searchBox(page);
    this.noMatchNotice = noMatchNotice(page);
    this.newQuestion = newQuestionBox(page);
    this.newQuestionTopic = newQuestionTopic(page);
    this.recordButton = recordButton(page);
    this.refusal = formRefusal(page);
    this.printWholeBinderButton = printWholeBinderButton(page);
    this.reviewLink = reviewLink(page);
    this.anyActionLink = anyActionLink(page);
    this.anyPrintSheetButton = anyPrintSheetButton(page);
    this.anyAlreadyInBinderButton = anyAlreadyInBinderButton(page);
  }

  async expectLoaded() {
    await expect(this.page).toHaveURL(/\/stations\/\d+\/guide$/);
    await expect(this.search).toBeVisible();
  }

  item(question: string): GuideItemComponent {
    return new GuideItemComponent(questionItem(this.page, question));
  }

  flash(text: string | RegExp): Locator {
    return flashNote(this.page, text);
  }

  /** Types the words the newcomer asks. */
  async searchFor(words: string) {
    await this.search.fill(words);
  }

  /** Types the question and presses Record the question. */
  async record(question: string) {
    await this.newQuestion.fill(question);
    await this.recordButton.click();
  }

  /** Presses "Print the sheet and contents"; the browser print dialog is not driven, the sheet it would print is read. */
  async printSheet(item: GuideItemComponent) {
    await item.printSheetButton.click();
    await expect(guidePrintArea(this.page)).toBeAttached();
    await this.page.emulateMedia({ media: 'print' });
  }

  printedHeading(text: string): Locator {
    return guidePrintHeading(this.page, text);
  }

  async backToScreen() {
    await this.page.emulateMedia({ media: 'screen' });
  }

  async openAnswer(item: GuideItemComponent) {
    await item.answerLink.click();
    await expect(this.page).toHaveURL(/\/stations\/\d+\/guide\/\d+$/);
  }

  async openReview() {
    await this.reviewLink.click();
    await expect(this.page).toHaveURL(/\/stations\/\d+\/guide\/review$/);
  }
}

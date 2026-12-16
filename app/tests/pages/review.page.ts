import { expect, type Locator, type Page } from '@playwright/test';
import {
  confirmedButton,
  keepButton,
  removeButton,
  removeForGoodButton,
  reviewFlash,
  sheetRow,
  sheetsHeading,
} from '../locators/review.locators';

/** One sheet of the review table. */
export class SheetRowComponent {
  constructor(readonly root: Locator) {}

  get confirmedButton(): Locator {
    return confirmedButton(this.root);
  }

  get removeButton(): Locator {
    return removeButton(this.root);
  }

  get removeForGoodButton(): Locator {
    return removeForGoodButton(this.root);
  }

  get keepButton(): Locator {
    return keepButton(this.root);
  }
}

/** The January binder review: the sheets of the guide, each confirmed, corrected or removed. */
export class ReviewPage {
  constructor(private readonly page: Page) {}

  async expectLoaded() {
    await expect(sheetsHeading(this.page)).toBeVisible();
  }

  sheet(question: string): SheetRowComponent {
    return new SheetRowComponent(sheetRow(this.page, question));
  }

  flash(text: string | RegExp): Locator {
    return reviewFlash(this.page, text);
  }
}

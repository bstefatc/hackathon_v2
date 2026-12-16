import { expect, type Locator, type Page } from '@playwright/test';
import { contentHint, editForm } from '../locators/card-edit.locators';

/** The edit form of one card. */
export class CardEditPage {
  readonly contentHint: Locator;

  constructor(
    private readonly page: Page,
    private readonly code: string,
  ) {
    this.contentHint = contentHint(page, code);
  }

  async expectLoaded() {
    await expect(editForm(this.page, this.code)).toBeVisible();
  }
}

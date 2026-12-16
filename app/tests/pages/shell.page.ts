import type { Locator, Page } from '@playwright/test';
import { headerButtons, headerDropdowns, logoutButton, workingAs } from '../locators/shell.locators';

/** The header every screen after the role picker shares. */
export class ShellPage {
  readonly workingAs: Locator;
  readonly headerButtons: Locator;
  readonly headerDropdowns: Locator;

  constructor(private readonly page: Page) {
    this.workingAs = workingAs(page);
    this.headerButtons = headerButtons(page);
    this.headerDropdowns = headerDropdowns(page);
  }

  async logout() {
    await logoutButton(this.page).click();
  }
}

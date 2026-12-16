import { expect, type Locator, type Page } from '@playwright/test';
import { panel, panelHeading, panelRow } from '../locators/waiting.locators';

/** Cards waiting for action: "Update the card" and "Replace the paper". */
export class WaitingPage {
  constructor(private readonly page: Page) {}

  async expectLoaded() {
    await expect(this.page).toHaveURL(/\/waiting$/);
    await expect(panelHeading(this.page, /^Update the card/)).toBeVisible();
    await expect(panelHeading(this.page, /^Replace the paper/)).toBeVisible();
  }

  heading(heading: RegExp): Locator {
    return panelHeading(this.page, heading);
  }

  /** The row of a card inside one group's panel. */
  row(heading: RegExp, code: string): Locator {
    return panelRow(panel(this.page, heading), code);
  }
}

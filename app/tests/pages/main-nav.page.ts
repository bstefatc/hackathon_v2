import { expect, type Page } from '@playwright/test';
import { mainNavLink } from '../locators/main-nav.locators';

/** The role's tabs in the header: Halls, Cards, Requests, ... */
export class MainNavPage {
  constructor(private readonly page: Page) {}

  async open(tab: string, url: RegExp) {
    await mainNavLink(this.page, tab).click();
    await expect(this.page).toHaveURL(url);
  }
}

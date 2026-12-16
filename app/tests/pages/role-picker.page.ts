import { expect, type Locator, type Page } from '@playwright/test';
import { pickerHeading, roleButton } from '../locators/role-picker.locators';

/** The first screen: pick a role, there is no sign-in. */
export class RolePickerPage {
  readonly heading: Locator;

  constructor(private readonly page: Page) {
    this.heading = pickerHeading(page);
  }

  async goto() {
    await this.page.goto('/');
  }

  async choose(roleLabel: string) {
    await roleButton(this.page, roleLabel).click();
  }

  /** The picker is what is on screen: its heading shows and the address is the root. */
  async expectShown() {
    await expect(this.page).toHaveURL(/\/$/);
    await expect(this.heading).toBeVisible();
  }
}

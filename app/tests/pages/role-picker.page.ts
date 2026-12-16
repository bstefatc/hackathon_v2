import type { Page } from '@playwright/test';
import { roleButton } from '../locators/role-picker.locators';

/** The first screen: pick a role, there is no sign-in. */
export class RolePickerPage {
  constructor(private readonly page: Page) {}

  async goto() {
    await this.page.goto('/');
  }

  async choose(roleLabel: string) {
    await roleButton(this.page, roleLabel).click();
  }
}

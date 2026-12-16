import type { Page } from '@playwright/test';

/** The first screen: pick a role, there is no sign-in. */
export class RolePickerPage {
  constructor(private readonly page: Page) {}

  async goto() {
    await this.page.goto('/');
  }

  async choose(roleLabel: string) {
    await this.page.getByRole('button', { name: new RegExp(`^${roleLabel}\\b`) }).click();
  }
}

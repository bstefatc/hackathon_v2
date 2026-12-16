import type { Locator, Page } from '@playwright/test';

export const roleButton = (page: Page, roleLabel: string): Locator =>
  page.getByRole('button', { name: new RegExp(`^${roleLabel}\\b`) });

import type { Locator, Page } from '@playwright/test';

export const mainNavLink = (page: Page, tab: string): Locator =>
  page.getByRole('navigation', { name: 'Main' }).getByRole('link', { name: new RegExp(`^${tab}\\b`) });

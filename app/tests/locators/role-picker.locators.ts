import type { Locator, Page } from '@playwright/test';

export const roleButton = (page: Page, roleLabel: string): Locator =>
  page.getByRole('button', { name: new RegExp(`^${roleLabel}\\b`) });

/** The picker's own heading; the header of the other screens says "Working as" in a paragraph, not a heading. */
export const pickerHeading = (page: Page): Locator => page.getByRole('heading', { name: 'Working as' });

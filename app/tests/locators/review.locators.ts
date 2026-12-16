import type { Locator, Page } from '@playwright/test';

/** One sheet of the "Sheets in the binder" table, found by its question. */
export const sheetRow = (page: Page, question: string): Locator =>
  page.getByRole('row').filter({ has: page.getByText(question, { exact: true }) });

export const confirmedButton = (row: Locator): Locator => row.getByRole('button', { name: 'Confirmed' });

/** The first press of Remove only asks; "Remove for good" removes. */
export const removeButton = (row: Locator): Locator => row.getByRole('button', { name: 'Remove', exact: true });

export const removeForGoodButton = (row: Locator): Locator => row.getByRole('button', { name: 'Remove for good' });

export const keepButton = (row: Locator): Locator => row.getByRole('button', { name: 'No', exact: true });

export const reviewFlash = (page: Page, text: string | RegExp): Locator => page.getByRole('status').filter({ hasText: text });

export const sheetsHeading = (page: Page): Locator => page.getByRole('heading', { name: 'Sheets in the binder' });

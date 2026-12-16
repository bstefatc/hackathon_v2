import type { Locator, Page } from '@playwright/test';

export const hallSelect = (page: Page): Locator => page.getByLabel('Hall', { exact: true });
export const stationSelect = (page: Page): Locator => page.getByLabel('Station', { exact: true });
export const boardSelect = (page: Page): Locator => page.getByLabel('Board', { exact: true });

/** A card checkbox of the ticked-cards fieldset, by the card code in its label. */
export const cardCheckbox = (page: Page, code: string): Locator =>
  page.getByRole('group', { name: /^Cards that changed/ }).getByRole('checkbox', { name: new RegExp(`^${code} ·`) });

export const reasonInput = (page: Page): Locator => page.getByLabel('What changed');
export const stopCardTick = (page: Page): Locator => page.getByRole('checkbox', { name: /^STOP card hung in place/ });
export const fileButton = (page: Page): Locator => page.getByRole('button', { name: 'Board replaced' });
export const formAlert = (page: Page): Locator => page.getByRole('alert');

/** The requests table: one row per request, the code in bold in the first cell. */
export const requestRows = (page: Page): Locator => page.getByRole('row').filter({ has: page.getByText(/^R-\d+$/) });

/** An option of the board select, by board code ("EL-01 · Controller (2 cards)"). */
export const boardOption = (page: Page, code: string): Locator =>
  boardSelect(page).getByRole('option', { name: new RegExp(`^${code} ·`) });

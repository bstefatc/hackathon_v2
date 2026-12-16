import type { Locator, Page } from '@playwright/test';

/**
 * One of the two panels of the waiting list, found by its heading ("Update the card (n)").
 * The heading's parent is the panel's card; the rows live inside it.
 */
export const panel = (page: Page, heading: RegExp): Locator =>
  page.getByRole('heading', { level: 3, name: heading }).locator('..');

export const panelHeading = (page: Page, heading: RegExp): Locator =>
  page.getByRole('heading', { level: 3, name: heading });

export const panelRow = (panelLocator: Locator, code: string): Locator =>
  panelLocator.getByRole('row').filter({ has: panelLocator.page().getByRole('link', { name: code, exact: true }) });

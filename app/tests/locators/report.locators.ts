import type { Locator, Page } from '@playwright/test';

/** The first table of the report: one row per hall, with the role share, open requests, days and notes. */
export const hallTable = (page: Page): Locator =>
  page.getByRole('table').filter({ has: page.getByRole('columnheader', { name: 'Stations with a role' }) });

/** The second table: the newcomers' questions, sheets in binders and open questions. */
export const guideTable = (page: Page): Locator =>
  page.getByRole('table').filter({ has: page.getByRole('columnheader', { name: 'Sheets in binders' }) });

export const columnHeaders = (table: Locator): Locator => table.getByRole('columnheader');

export const hallRow = (page: Page, table: Locator, hall: string): Locator =>
  table.getByRole('row').filter({ has: page.getByRole('cell', { name: hall, exact: true }) });

export const cellAt = (row: Locator, index: number): Locator => row.getByRole('cell').nth(index);

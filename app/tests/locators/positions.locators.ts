import type { Locator, Page } from '@playwright/test';

export const positionsHeading = (page: Page): Locator => page.getByRole('heading', { name: /^Positions at / });

export const positionRow = (page: Page, number: number): Locator =>
  page.getByRole('row').filter({ has: page.getByRole('cell', { name: `Position ${number}`, exact: true }) });

/** The dropdown of free elves in a free position's row. */
export const freeElfSelect = (page: Page, number: number): Locator => page.getByLabel(`Free elf for position ${number}`);

/** The options of a free-elf dropdown whose text names the language: "ELF-1001 · 3 years · Polski". */
export const elfOptions = (select: Locator, languageName: string): Locator =>
  select.getByRole('option', { name: new RegExp(`· ${languageName}`) });

export const selectButton = (page: Page, number: number): Locator =>
  positionRow(page, number).getByRole('button', { name: 'Select', exact: true });

export const selectDialog = (page: Page): Locator => page.getByRole('dialog', { name: 'Select this elf?' });

/** The amber note of the dialog that says a language is new at the station. */
export const newLanguageWarning = (dialog: Locator): Locator => dialog.getByRole('status');

export const cancelButton = (dialog: Locator): Locator => dialog.getByRole('button', { name: 'Cancel' });

/** Any free row's dropdown: every free row carries the same list, so the first one on the page will do. */
export const anyFreeElfSelect = (page: Page): Locator => page.getByLabel(/^Free elf for position \d+$/).first();

/** The groups of a free-elf dropdown: "Most experience: Electronics › Soldering". */
export const elfGroups = (select: Locator): Locator => select.locator('optgroup');

/** The elves of a free-elf dropdown, the "— choose a free elf (N) —" line left out. */
export const groupedElfOptions = (select: Locator): Locator => select.locator('optgroup option');

/** The first line of a free-elf dropdown: "— choose a free elf (60) —". */
export const chooseLine = (select: Locator): Locator => select.getByRole('option', { name: /^— choose a free elf \(\d+\) —$/ });

/** The option of one elf, found by its worker code. */
export const elfOptionByCode = (select: Locator, code: string): Locator =>
  select.getByRole('option', { name: new RegExp(`^${code} ·`) });

export const rowCells = (row: Locator): Locator => row.getByRole('cell');

export const removeButton = (page: Page, number: number): Locator =>
  positionRow(page, number).getByRole('button', { name: 'Remove', exact: true });

export const refusalAlert = (page: Page): Locator => page.getByRole('alert');

export const removeDialog = (page: Page): Locator => page.getByRole('dialog', { name: 'Remove this elf from the station?' });

export const confirmButton = (dialog: Locator, label: 'Yes, select' | 'Yes, remove'): Locator =>
  dialog.getByRole('button', { name: label, exact: true });

/** The second cell of a filled row: the elf's worker code. */
export const elfCodeCell = (row: Locator): Locator => rowCells(row).nth(1);

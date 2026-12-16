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

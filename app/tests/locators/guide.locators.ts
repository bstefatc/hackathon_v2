import type { Locator, Page } from '@playwright/test';

export const searchBox = (page: Page): Locator =>
  page.getByLabel('What the newcomer asks (words from the question or the answer)');

export const noMatchNotice = (page: Page): Locator => page.getByText('Not in the binder. Write the new question down below.');

/** The new-question form: absent for a role that may not write. */
export const newQuestionTopic = (page: Page): Locator => page.getByLabel('Topic');

export const newQuestionBox = (page: Page): Locator => page.getByLabel('Question (no name, shift or time)');

export const recordButton = (page: Page): Locator => page.getByRole('button', { name: 'Record the question' });

/** The red refusal under the new-question form. */
export const formRefusal = (page: Page): Locator => page.getByRole('alert');

/** The note above the list that says what the last action did. */
export const flashNote = (page: Page, text: string | RegExp): Locator => page.getByRole('status').filter({ hasText: text });

/** One question of the list, found by its text. */
export const questionItem = (page: Page, text: string): Locator =>
  page
    .getByRole('main')
    .getByRole('listitem')
    .filter({ has: page.getByText(text, { exact: true }) });

export const stateBadge = (item: Locator, label: string): Locator => item.getByText(label, { exact: true });

export const answerLink = (item: Locator): Locator =>
  item.getByRole('link', { name: /^(Enter the veteran's answer|Change the answer)$/ });

export const printSheetButton = (item: Locator): Locator => item.getByRole('button', { name: 'Print the sheet and contents' });

export const alreadyInBinderButton = (item: Locator): Locator =>
  item.getByRole('button', { name: /^Already in the binder/ });

export const printWholeBinderButton = (page: Page): Locator => page.getByRole('button', { name: 'Print the whole binder' });

export const reviewLink = (page: Page): Locator => page.getByRole('link', { name: 'January binder review' });

/** Every action of the guide screen that only the hall responsible has. */
export const anyActionLink = (page: Page): Locator =>
  page.getByRole('link', { name: /^(Enter the veteran's answer|Change the answer)$/ });

export const anyPrintSheetButton = (page: Page): Locator => page.getByRole('button', { name: 'Print the sheet and contents' });

export const anyAlreadyInBinderButton = (page: Page): Locator => page.getByRole('button', { name: /^Already in the binder/ });

/** The sheet that only the print stylesheet shows (components/GuidePrintArea.tsx). */
export const guidePrintArea = (page: Page): Locator => page.locator('#print-area');

/** A heading of the printed sheet or the contents page, by its text. */
export const guidePrintHeading = (page: Page, text: string): Locator =>
  guidePrintArea(page).getByRole('heading', { level: 1, name: text });

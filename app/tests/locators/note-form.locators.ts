import type { Locator, Page } from '@playwright/test';

/** The anonymous near-miss form under the card buttons. */
export const noteForm = (page: Page): Locator =>
  page.locator('form').filter({ has: page.getByRole('heading', { name: 'A near miss with this card' }) });

export const noteText = (page: Page): Locator => noteForm(page).getByLabel('What happened, or nearly happened');

export const leaveNoteButton = (page: Page): Locator => noteForm(page).getByRole('button', { name: 'Leave a note' });

/** The red refusal under the form. */
export const noteRefusal = (page: Page): Locator => noteForm(page).getByRole('alert');

export const noteThanks = (page: Page): Locator => noteForm(page).getByText('Note left. Thank you.');

import type { Locator, Page } from '@playwright/test';

export const formHeading = (page: Page): Locator => page.getByRole('heading', { name: 'Before the season' });

export const hallSelect = (page: Page): Locator => page.getByLabel('Hall you have most experience in');

export const stationSelect = (page: Page): Locator => page.getByLabel('Station you have most experience with');

export const stationOption = (page: Page, name: string): Locator =>
  stationSelect(page).getByRole('option', { name, exact: true });

export const yearsInput = (page: Page): Locator => page.getByLabel('Years of experience at that station');

export const languageSelect = (page: Page): Locator => page.getByLabel('Language you read best');

export const contactRadio = (page: Page, way: 'email' | 'post'): Locator =>
  page.getByRole('radio', { name: way === 'email' ? 'By email' : 'By post' });

export const emailInput = (page: Page): Locator => page.getByLabel('Email', { exact: true });

export const addressInput = (page: Page): Locator => page.getByLabel('Postal address', { exact: true });

export const sendButton = (page: Page): Locator => page.getByRole('button', { name: 'Send' });

export const thankYou = (page: Page): Locator => page.getByRole('status').filter({ hasText: 'Thank you' });

export const answersHeading = (page: Page): Locator => page.getByRole('heading', { name: 'Answers so far' });

export const answersLine = (page: Page): Locator => page.getByRole('main').getByText(/filled in the questionnaire/).last();

/** The whole page: for the cases that look for a value anywhere on screen. */
export const pageBody = (page: Page): Locator => page.locator('body');

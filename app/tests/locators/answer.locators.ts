import type { Locator, Page } from '@playwright/test';

export const questionInEnglish = (page: Page): Locator => page.getByLabel('Question in English');

export const answerInEnglish = (page: Page): Locator => page.getByLabel('Answer in English');

export const veteranShowsThisButton = (page: Page): Locator => page.getByRole('button', { name: 'The veteran shows this' });

export const checkingRole = (page: Page): Locator => page.getByLabel('Which veteran checked it (role, no name)');

export const readBackTick = (page: Page): Locator =>
  page.getByLabel('I read the answer back to the veteran, and the veteran confirmed it');

export const saveAnswerButton = (page: Page): Locator => page.getByRole('button', { name: 'Save the answer' });

export const answerRefusal = (page: Page): Locator => page.getByRole('alert');

/** The amber note on a question whose sheet is already in the binder. */
export const reprintWarning = (page: Page): Locator => page.getByText('The sheet is already in the binder');

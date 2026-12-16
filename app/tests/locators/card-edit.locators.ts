import type { Locator, Page } from '@playwright/test';

export const editForm = (page: Page, code: string): Locator => page.getByRole('form', { name: `Edit ${code}` });

/** The content guidance shown above the language fields. */
export const contentHint = (page: Page, code: string): Locator =>
  editForm(page, code).getByText(/^Say how to check the marking/);

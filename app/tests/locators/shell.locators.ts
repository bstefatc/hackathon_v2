import type { Locator, Page } from '@playwright/test';

/** The header band: brand, tabs, "Working as" and the Log out button. */
export const header = (page: Page): Locator => page.getByRole('banner');

export const workingAs = (page: Page): Locator => header(page).getByText('Working as');

export const logoutButton = (page: Page): Locator => header(page).getByRole('button', { name: 'Log out' });

/** Every button of the header: a role switcher would add buttons beside Log out. */
export const headerButtons = (page: Page): Locator => header(page).getByRole('button');

/** Every dropdown of the header: the other way a role switcher could look. */
export const headerDropdowns = (page: Page): Locator => header(page).getByRole('combobox');

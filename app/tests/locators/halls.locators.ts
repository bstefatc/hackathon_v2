import type { Locator, Page } from '@playwright/test';

export const hallNames = (page: Page): Locator => page.getByRole('main').getByRole('heading', { level: 2 });

export const hallTile = (page: Page, name: string): Locator =>
  page
    .getByRole('main')
    .getByRole('listitem')
    .filter({ has: page.getByRole('heading', { name, exact: true }) });

export const hallTileLink = (tile: Locator): Locator => tile.getByRole('link');

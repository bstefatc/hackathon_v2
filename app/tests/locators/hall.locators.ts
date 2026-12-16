import type { Locator, Page } from '@playwright/test';

export const stationNames = (page: Page): Locator => page.getByRole('main').getByRole('heading', { level: 2 });

export const stationTile = (page: Page, name: string): Locator =>
  page
    .getByRole('main')
    .getByRole('listitem')
    .filter({ has: page.getByRole('heading', { name, exact: true }) });

export const positionsLink = (tile: Locator): Locator => tile.getByRole('link', { name: /^Positions:/ });

export const guideLink = (tile: Locator): Locator => tile.getByRole('link', { name: /^Station guide/ });

export const cardsLink = (tile: Locator): Locator => tile.getByRole('link', { name: /^Cards:/ });

export const hallsNavLink = (page: Page): Locator =>
  page.getByRole('navigation', { name: 'Main' }).getByRole('link', { name: /^Halls/ });

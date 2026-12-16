import type { Locator } from '@playwright/test';

/** The red bell of a hall tile or a station tile: "Cards need to be updated: n". Absent at zero. */
export const redBell = (tile: Locator): Locator => tile.getByRole('img', { name: /^Cards need to be updated/ });

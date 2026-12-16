import { expect, type Locator, type Page } from '@playwright/test';
import { redBell } from '../locators/bell.locators';
import { hallNames, hallTile, hallTileLink } from '../locators/halls.locators';

/** Halls overview: one tile per hall. */
export class HallsPage {
  readonly hallNames: Locator;

  constructor(private readonly page: Page) {
    this.hallNames = hallNames(page);
  }

  hallTile(name: string): Locator {
    return hallTile(this.page, name);
  }

  /** The red bell of a hall tile; absent when the hall has no open request. */
  redBell(name: string): Locator {
    return redBell(this.hallTile(name));
  }

  async expectLoaded() {
    await expect(this.page).toHaveURL(/\/halls$/);
    await expect(this.hallNames.first()).toBeVisible();
  }

  async openHall(name: string) {
    await hallTileLink(this.hallTile(name)).click();
    await expect(this.page).toHaveURL(/\/halls\/\d+$/);
  }
}

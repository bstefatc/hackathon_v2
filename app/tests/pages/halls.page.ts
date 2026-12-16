import { expect, type Locator, type Page } from '@playwright/test';

/** Halls overview: one tile per hall. */
export class HallsPage {
  readonly hallNames: Locator;

  constructor(private readonly page: Page) {
    this.hallNames = page.getByRole('main').getByRole('heading', { level: 2 });
  }

  hallTile(name: string): Locator {
    return this.page
      .getByRole('main')
      .getByRole('listitem')
      .filter({ has: this.page.getByRole('heading', { name, exact: true }) });
  }

  async expectLoaded() {
    await expect(this.page).toHaveURL(/\/halls$/);
    await expect(this.hallNames.first()).toBeVisible();
  }

  async openHall(name: string) {
    await this.hallTile(name).getByRole('link').click();
    await expect(this.page).toHaveURL(/\/halls\/\d+$/);
  }
}

import { expect, type Locator, type Page } from '@playwright/test';

/** One station tile on a hall page. */
export class StationTileComponent {
  constructor(readonly root: Locator) {}

  get positionsLink() {
    return this.root.getByRole('link', { name: /^Positions:/ });
  }

  get guideLink() {
    return this.root.getByRole('link', { name: /^Station guide/ });
  }
}

/** Hall page: the station tiles of one hall. */
export class HallPage {
  readonly stationNames: Locator;

  constructor(private readonly page: Page) {
    this.stationNames = page.getByRole('main').getByRole('heading', { level: 2 });
  }

  station(name: string): StationTileComponent {
    return new StationTileComponent(
      this.page
        .getByRole('main')
        .getByRole('listitem')
        .filter({ has: this.page.getByRole('heading', { name, exact: true }) }),
    );
  }

  async backToHalls() {
    await this.page.getByRole('navigation', { name: 'Main' }).getByRole('link', { name: /^Halls/ }).click();
    await expect(this.page).toHaveURL(/\/halls$/);
  }
}

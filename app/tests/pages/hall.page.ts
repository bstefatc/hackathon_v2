import { expect, type Locator, type Page } from '@playwright/test';
import { redBell } from '../locators/bell.locators';
import { cardsLink, guideLink, hallsNavLink, positionsLink, stationNames, stationTile } from '../locators/hall.locators';

/** One station tile on a hall page. */
export class StationTileComponent {
  constructor(readonly root: Locator) {}

  get positionsLink() {
    return positionsLink(this.root);
  }

  get guideLink() {
    return guideLink(this.root);
  }

  get cardsLink() {
    return cardsLink(this.root);
  }

  /** The red bell of the station tile; absent when every card is current. */
  get redBell() {
    return redBell(this.root);
  }
}

/** Hall page: the station tiles of one hall. */
export class HallPage {
  readonly stationNames: Locator;

  constructor(private readonly page: Page) {
    this.stationNames = stationNames(page);
  }

  station(name: string): StationTileComponent {
    return new StationTileComponent(stationTile(this.page, name));
  }

  async backToHalls() {
    await hallsNavLink(this.page).click();
    await expect(this.page).toHaveURL(/\/halls$/);
  }
}

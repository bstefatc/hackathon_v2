import type { Page } from '@playwright/test';
import { HallPage } from '../pages/hall.page';
import { HallsPage } from '../pages/halls.page';
import { StationCardsPage } from '../pages/station-cards.page';
import { signInAsSanta } from './session.steps';

/** Santa opens a station's cards from its tile on the hall page and selects one card. */
export async function openCardAsSanta(
  page: Page,
  hallName: string,
  stationName: string,
  code: string,
): Promise<StationCardsPage> {
  const halls: HallsPage = await signInAsSanta(page);
  await halls.openHall(hallName);
  await new HallPage(page).station(stationName).cardsLink.click();
  const cards = new StationCardsPage(page);
  await cards.expectLoaded();
  await cards.selectCard(code);
  await cards.expectLoaded();
  return cards;
}

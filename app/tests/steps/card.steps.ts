import { expect, type Page } from '@playwright/test';
import type { HallsClient } from '../api/halls.client';
import type { CardsClient } from '../api/cards.client';
import type { CardDetail, CardRef, CardStatus, HistoryRow } from '../api/types';
import { HallPage } from '../pages/hall.page';
import { HallsPage } from '../pages/halls.page';
import { StationCardsPage } from '../pages/station-cards.page';
import { signInAsSanta } from './session.steps';

/** Santa opens a station's cards from its tile on the hall page; the first card is selected by default. */
export async function openStationCardsAsSanta(
  page: Page,
  hallName: string,
  stationName: string,
): Promise<StationCardsPage> {
  const halls: HallsPage = await signInAsSanta(page);
  await halls.openHall(hallName);
  await new HallPage(page).station(stationName).cardsLink.click();
  const cards = new StationCardsPage(page);
  await cards.expectLoaded();
  return cards;
}

/** Santa opens a station's cards from its tile on the hall page and selects one card. */
export async function openCardAsSanta(
  page: Page,
  hallName: string,
  stationName: string,
  code: string,
): Promise<StationCardsPage> {
  const cards = await openStationCardsAsSanta(page, hallName, stationName);
  await cards.selectCard(code);
  await cards.expectLoaded();
  return cards;
}

/** A card of a station found by names through the API: its station id and the card as the station lists it. Without `code`, the first card. */
export async function cardAt(
  hallsApi: HallsClient,
  where: { hall: string; station: string; code?: string },
): Promise<{ stationId: number; card: CardRef }> {
  const tile = await hallsApi.stationTile(where.hall, where.station);
  const cards = (await hallsApi.station(tile.id)).boards.flatMap((board) => board.cards);
  const card = where.code ? cards.find((c) => c.code === where.code) : cards[0];
  expect(card, `card ${where.code ?? '(first)'} at ${where.hall} › ${where.station}`).toBeDefined();
  return { stationId: tile.id, card: card! };
}

/** Reads a card and its history, each expected to answer 200: the before and after of a write or a refused write. */
export async function readCard(
  cardsApi: CardsClient,
  stationId: number,
  code: string,
): Promise<{ card: CardDetail; history: HistoryRow[] }> {
  const card = await cardsApi.card(stationId, code);
  expect(card.status(), `GET card ${code}`).toBe(200);
  const history = await cardsApi.history(stationId, code);
  expect(history.status(), `GET history of ${code}`).toBe(200);
  return { card: (await card.json()) as CardDetail, history: (await history.json()) as HistoryRow[] };
}

/** The id of a station found by names through the API. */
export async function stationIdAt(hallsApi: HallsClient, where: { hall: string; station: string }): Promise<number> {
  return (await hallsApi.stationTile(where.hall, where.station)).id;
}

/** Status and revision of every card of a station, by code: the before and after of a language arrival. */
export async function cardStatesAt(
  hallsApi: HallsClient,
  stationId: number,
): Promise<Record<string, { status: CardStatus; revision: number }>> {
  const cards = (await hallsApi.station(stationId)).boards.flatMap((board) => board.cards);
  return Object.fromEntries(cards.map((c) => [c.code, { status: c.status, revision: c.revision }]));
}

import { expect, type Page } from '@playwright/test';
import type { RequestsClient } from '../api/requests.client';
import type { BoardTarget, RequestOptions } from '../api/types';
import type { BoardRef } from '../data/e3-requests';
import { MainNavPage } from '../pages/main-nav.page';
import { RequestsPage } from '../pages/requests.page';
import { WaitingPage } from '../pages/waiting.page';
import { signInAsSanta } from './session.steps';

/** Resolves a board at a station by name into the ids and cards the request endpoint needs, via the form options. */
export async function resolveBoard(requestsApi: RequestsClient, ref: BoardRef): Promise<BoardTarget> {
  const response = await requestsApi.options();
  expect(response.status(), 'request form options').toBe(200);
  const { halls } = (await response.json()) as RequestOptions;
  const station = halls.find((h) => h.name === ref.hall)?.stations.find((s) => s.name === ref.station);
  expect(station, `station ${ref.hall} › ${ref.station}`).toBeDefined();
  const board = station!.boards.find((b) => b.code === ref.board);
  expect(board, `board ${ref.board} at ${ref.station}`).toBeDefined();
  return { stationId: station!.id, boardId: board!.id, cards: board!.cards.map(({ id, code, status }) => ({ id, code, status })) };
}

/** Santa signs in and opens the Requests tab: the filing form and the progress table. */
export async function openRequestsAsSanta(page: Page): Promise<RequestsPage> {
  await signInAsSanta(page);
  await new MainNavPage(page).open('Requests', /\/requests$/);
  const requests = new RequestsPage(page);
  await requests.expectLoaded();
  return requests;
}

/** Santa signs in and opens the Cards tab: the two waiting lists. */
export async function openWaitingAsSanta(page: Page): Promise<WaitingPage> {
  await signInAsSanta(page);
  await new MainNavPage(page).open('Cards', /\/waiting$/);
  const waiting = new WaitingPage(page);
  await waiting.expectLoaded();
  return waiting;
}

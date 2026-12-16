import type { HallsClient } from '../api/halls.client';
import type { PageName, PageRead, PageTarget } from '../api/types';
import { cardAt } from './card.steps';

/** The hall, the station and the first card of a station found by names through the API: where the access sweep reads. */
export async function pageTargetAt(hallsApi: HallsClient, where: { hall: string; station: string }): Promise<PageTarget> {
  const hall = await hallsApi.hallByName(where.hall);
  const { stationId, card } = await cardAt(hallsApi, where);
  return { hallId: hall.id, stationId, cardCode: card.code };
}

/** The reads of a sweep for the named pages only, by page. */
export function readsOf(reads: PageRead[], pages: PageName[]): PageRead[] {
  return reads.filter((read) => pages.includes(read.page));
}

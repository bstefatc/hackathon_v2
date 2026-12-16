import type { APIResponse } from '@playwright/test';
import type { HallsClient } from '../api/halls.client';
import type { PositionsClient } from '../api/positions.client';
import type { PositionsView } from '../api/types';
import { ENGLISH, experienceGroupLabel } from '../data/e7-positions';

/** Every free elf who reads English, in the order the dropdown lists them. */
export function freeEnglishElves(view: PositionsView): { id: number; code: string }[] {
  return view.free_groups.flatMap((g) => g.elves).filter((e) => e.language.code === ENGLISH.code);
}

/** The first free position of a station. */
export function firstFreePosition(view: PositionsView): PositionsView['positions'][number] {
  const position = view.positions.find((p) => p.elf === null);
  if (!position) throw new Error(`no free position at station ${view.station.name}`);
  return position;
}

/**
 * Asks to place a free English elf in a position as the caller's role. Another worker may take the elf first (409
 * ELF_NOT_FREE); then the next one is tried. Any other answer, a refusal for the role included, is returned as it is,
 * with the elf that was asked for.
 */
export async function placeFreeEnglishElf(
  positionsApi: PositionsClient,
  view: PositionsView,
  positionId: number,
): Promise<{ response: APIResponse; elfId: number }> {
  const candidates = freeEnglishElves(view);
  let last: { response: APIResponse; elfId: number } | undefined;
  for (const elf of candidates) {
    const response = await positionsApi.select(positionId, elf.id);
    last = { response, elfId: elf.id };
    if (response.status() !== 409 || (await response.json()).code !== 'ELF_NOT_FREE') return last;
  }
  if (!last) throw new Error('no free English elf is left to ask for');
  return last;
}

/** Every station of the factory in the order the dropdown groups follow: hall order, then station order in the hall. */
export async function stationsInFactoryOrder(
  hallsApi: HallsClient,
): Promise<{ id: number; label: string }[]> {
  const ordered: { id: number; label: string }[] = [];
  for (const tile of await hallsApi.halls()) {
    const hall = await hallsApi.hall(tile.id);
    for (const station of hall.stations) {
      ordered.push({ id: station.id, label: experienceGroupLabel({ hall: hall.name, station: station.name }) });
    }
  }
  return ordered;
}

import { expect, type Page } from '@playwright/test';
import type { NotesClient } from '../api/notes.client';
import type { ReportClient } from '../api/report.client';
import type { HallsClient } from '../api/halls.client';
import type { ReportView, StationNotes, StationTile } from '../api/types';
import { NoteFormPage } from '../pages/note-form.page';
import { openCardAsSanta } from './card.steps';

/** A station's notes as a reader sees them; the read is expected to answer 200. */
export async function notesAt(notesApi: NotesClient, stationId: number): Promise<StationNotes> {
  const response = await notesApi.read(stationId);
  expect(response.status(), `GET notes of station ${stationId}`).toBe(200);
  return (await response.json()) as StationNotes;
}

/** The hall-and-month report as Santa reads it; the read is expected to answer 200. */
export async function readReport(reportApi: ReportClient): Promise<ReportView> {
  const response = await reportApi.read();
  expect(response.status(), 'GET report').toBe(200);
  return (await response.json()) as ReportView;
}

/** Notes counted for one hall in one month; a month the report does not list yet counts zero. */
export function notesCount(report: ReportView, hallName: string, month: string): number {
  const hall = report.halls.find((h) => h.name === hallName);
  expect(hall, `hall ${hallName} in the report`).toBeDefined();
  return hall!.months[month]?.notes ?? 0;
}

/** Santa opens a card from its station tile and finds the near-miss form under the card. */
export async function openNoteFormAsSanta(
  page: Page,
  where: { hall: string; station: string; code: string },
): Promise<NoteFormPage> {
  await openCardAsSanta(page, where.hall, where.station, where.code);
  return new NoteFormPage(page);
}

/** The station tiles of every hall, as the halls client's role reads them. */
export async function stationTilesOfEveryHall(hallsApi: HallsClient): Promise<StationTile[]> {
  const tiles: StationTile[] = [];
  for (const hall of await hallsApi.halls()) tiles.push(...(await hallsApi.hall(hall.id)).stations);
  return tiles;
}

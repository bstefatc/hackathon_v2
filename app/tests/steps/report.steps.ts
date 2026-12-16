import { expect, type Page } from '@playwright/test';
import type { HallsClient } from '../api/halls.client';
import type { NotesClient } from '../api/notes.client';
import type { ReportClient } from '../api/report.client';
import type { RequestsClient } from '../api/requests.client';
import type { ReportView, RequestOut, StationTile } from '../api/types';
import { MainNavPage } from '../pages/main-nav.page';
import { ReportPage } from '../pages/report.page';
import { differences } from '../utils/compare';
import { readReport } from './note.steps';
import { signInAsSanta } from './session.steps';

/** What the report says about one hall, in the figures this suite compares with the stored data. */
export interface HallFigures {
  stationsWithRole: number;
  stationsTotal: number;
  openRequestsNoRole: number;
  /** Notes by month; null in the stored figures of a hall with a station whose notes nobody may read. */
  notes: Record<string, number> | null;
  /** Closed requests by the UTC month they closed. */
  closedRequests: Record<string, number>;
  printedSheets: number;
  openQuestions: number;
}

export type FigureName = keyof HallFigures;

/** The readers of the stored data: stations, notes and requests, as Santa and the technician see them. */
export interface StoredSources {
  hallsApi: HallsClient;
  notesApi: NotesClient;
  requestsApi: RequestsClient;
}

/** The report as figures by hall name. */
export function reportedFigures(report: ReportView): Record<string, HallFigures> {
  const figures: Record<string, HallFigures> = {};
  for (const hall of report.halls) {
    figures[hall.name] = {
      stationsWithRole: hall.stations_with_role,
      stationsTotal: hall.stations_total,
      openRequestsNoRole: hall.open_requests_no_role,
      notes: Object.fromEntries(report.months.map((m) => [m, hall.months[m].notes])),
      closedRequests: Object.fromEntries(report.months.map((m) => [m, hall.months[m].closed_requests])),
      printedSheets: hall.printed_sheets,
      openQuestions: hall.open_questions,
    };
  }
  return figures;
}

/**
 * The same figures counted from what the station, note and request endpoints hold, for the months the report lists.
 * A station with no responsible role has no reader of its notes (PERM-07), so a hall with one cannot have its notes
 * counted from the endpoints: its stored notes are null.
 */
export async function storedFigures(sources: StoredSources, months: string[]): Promise<Record<string, HallFigures>> {
  const listed = await sources.requestsApi.list();
  expect(listed.status(), 'GET requests').toBe(200);
  const requests = (await listed.json()) as RequestOut[];
  const figures: Record<string, HallFigures> = {};
  for (const hall of await sources.hallsApi.halls()) {
    const stations: StationTile[] = (await sources.hallsApi.hall(hall.id)).stations;
    const roleless = new Set(stations.filter((s) => s.responsible_role === null).map((s) => s.id));
    const countable = stations.every((s) => s.can_read_notes);
    const notes = Object.fromEntries(months.map((m) => [m, 0]));
    for (const station of stations.filter((s) => s.can_read_notes)) {
      const read = await sources.notesApi.read(station.id);
      expect(read.status(), `GET notes of station ${station.id}`).toBe(200);
      for (const note of ((await read.json()) as { notes: { month: string }[] }).notes) {
        notes[note.month] = (notes[note.month] ?? 0) + 1;
      }
    }
    const ofHall = requests.filter((r) => r.hall.id === hall.id);
    const closedRequests = Object.fromEntries(months.map((m) => [m, 0]));
    for (const request of ofHall.filter((r) => r.closed_at !== null)) {
      const month = request.closed_at!.slice(0, 7); // closed_at is UTC ("...Z")
      closedRequests[month] = (closedRequests[month] ?? 0) + 1;
    }
    figures[hall.name] = {
      stationsWithRole: stations.filter((s) => s.responsible_role !== null).length,
      stationsTotal: stations.length,
      openRequestsNoRole: ofHall.filter((r) => r.closed_at === null && roleless.has(r.station.id)).length,
      notes: countable ? notes : null,
      closedRequests,
      printedSheets: stations.reduce((sum, s) => sum + s.printed_sheets, 0),
      openQuestions: stations.reduce((sum, s) => sum + s.open_questions, 0),
    };
  }
  return figures;
}

/**
 * Reads the report and the stored data and returns, by hall, where one figure of the report is not what the stored data
 * holds; empty when they agree. A write by another worker between the two reads shows up once and is gone on the next,
 * so callers poll it rather than read it once. Halls whose figure cannot be counted from the endpoints are left out.
 */
export async function reportAgainstStored(
  reportApi: ReportClient,
  sources: StoredSources,
  figure: FigureName,
): Promise<Record<string, { actual: unknown; expected: unknown }>> {
  const report = await readReport(reportApi);
  const stored = await storedFigures(sources, report.months);
  const reported = reportedFigures(report);
  const comparable = Object.keys(stored).filter((hall) => stored[hall][figure] !== null);
  const pick = (all: Record<string, HallFigures>) => Object.fromEntries(comparable.map((hall) => [hall, all[hall][figure]]));
  return differences(pick(reported), pick(stored));
}

/** One hall of the report, by name; the hall must be listed. */
export function hallOf(report: ReportView, name: string): ReportView['halls'][number] {
  const hall = report.halls.find((h) => h.name === name);
  expect(hall, `hall ${name} in the report`).toBeDefined();
  return hall!;
}

/** The last `count` months the report lists, oldest first: the months the seed fills when it is fresh. */
export function lastMonths(report: ReportView, count: number): string[] {
  return report.months.slice(-count);
}

/** Santa signs in and opens the Report tab. */
export async function openReportAsSanta(page: Page): Promise<ReportPage> {
  await signInAsSanta(page);
  await new MainNavPage(page).open('Report', /\/report$/);
  const report = new ReportPage(page);
  await report.expectLoaded();
  return report;
}

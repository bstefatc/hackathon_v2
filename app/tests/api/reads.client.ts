import type { APIRequestContext } from '@playwright/test';
import type { AuthHeaders } from './session.client';
import type { ReadResult } from './types';

/** Where the sweep reads: one hall, one station and one card of it. */
export interface SweepTarget {
  hallId: number;
  stationId: number;
  cardCode: string;
}

/** Reads every screen's data endpoint as one role, for the cases that look for a value in all of them. */
export class ReadsClient {
  constructor(
    private readonly request: APIRequestContext,
    private readonly headers: AuthHeaders,
  ) {}

  /** GET of every read endpoint the app has; a role that may not read one gets its refusal back, which is kept. */
  async readEverything({ hallId, stationId, cardCode }: SweepTarget): Promise<ReadResult[]> {
    const paths = [
      '/api/roles',
      '/api/session',
      '/api/nav',
      '/api/halls',
      `/api/halls/${hallId}`,
      `/api/stations/${stationId}`,
      `/api/stations/${stationId}/positions`,
      `/api/stations/${stationId}/cards/${cardCode}`,
      `/api/stations/${stationId}/cards/${cardCode}/history`,
      `/api/stations/${stationId}/notes`,
      `/api/stations/${stationId}/guide`,
      '/api/cards/waiting',
      '/api/requests',
      '/api/requests/options',
      '/api/report',
      '/api/questionnaire',
    ];
    const results: ReadResult[] = [];
    for (const path of paths) {
      const response = await this.request.get(path, { headers: this.headers });
      results.push({ path, status: response.status(), text: await response.text() });
    }
    return results;
  }
}

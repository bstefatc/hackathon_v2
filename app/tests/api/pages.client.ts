import type { APIRequestContext } from '@playwright/test';
import type { RequestHeaders } from './session.client';
import type { PageName, PageRead, PageTarget } from './types';

/**
 * Reads the data endpoint behind every page of the app with one set of headers: a role's token, a token the server
 * does not know, or none. A refusal is kept in the result, not thrown, so the caller can assert who gets what.
 */
export class PagesClient {
  constructor(
    private readonly request: APIRequestContext,
    private readonly headers: RequestHeaders,
  ) {}

  private routes({ hallId, stationId, cardCode }: PageTarget): [PageName, string][] {
    return [
      ['session', '/api/session'],
      ['nav', '/api/nav'],
      ['halls', '/api/halls'],
      ['hall', `/api/halls/${hallId}`],
      ['station', `/api/stations/${stationId}`],
      ['positions', `/api/stations/${stationId}/positions`],
      ['card', `/api/stations/${stationId}/cards/${cardCode}`],
      ['notes', `/api/stations/${stationId}/notes`],
      ['guide', `/api/stations/${stationId}/guide`],
      ['waiting', '/api/cards/waiting'],
      ['requests', '/api/requests'],
      ['requestOptions', '/api/requests/options'],
      ['questionnaire', '/api/questionnaire'],
    ];
  }

  /** GET of every page's endpoint, in a fixed order. */
  async readPages(target: PageTarget): Promise<PageRead[]> {
    const reads: PageRead[] = [];
    for (const [page, path] of this.routes(target)) {
      const response = await this.request.get(path, { headers: this.headers });
      const refused = response.status() >= 400;
      const body = refused ? ((await response.json()) as { code?: string; detail?: string }) : null;
      reads.push({ page, status: response.status(), code: body?.code ?? null, detail: body?.detail ?? null });
    }
    return reads;
  }
}

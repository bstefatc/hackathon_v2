import type { APIRequestContext, APIResponse } from '@playwright/test';
import type { AuthHeaders } from './session.client';

/** Thin client for /api/cards/waiting and /api/stations/{id}/cards/{code}. Returns the raw response so refusals stay observable. */
export class CardsClient {
  constructor(
    private readonly request: APIRequestContext,
    private readonly headers: AuthHeaders,
  ) {}

  private url(stationId: number, code: string, tail = '') {
    return `/api/stations/${stationId}/cards/${code}${tail}`;
  }

  waiting(): Promise<APIResponse> {
    return this.request.get('/api/cards/waiting', { headers: this.headers });
  }

  card(stationId: number, code: string): Promise<APIResponse> {
    return this.request.get(this.url(stationId, code), { headers: this.headers });
  }

  history(stationId: number, code: string): Promise<APIResponse> {
    return this.request.get(this.url(stationId, code, '/history'), { headers: this.headers });
  }

  print(stationId: number, code: string, lang = 'en'): Promise<APIResponse> {
    return this.request.get(this.url(stationId, code, `/print?lang=${lang}`), { headers: this.headers });
  }

  confirm(stationId: number, code: string, stopCardRemoved: boolean): Promise<APIResponse> {
    return this.request.post(this.url(stationId, code, '/confirm'), {
      headers: this.headers,
      data: { stop_card_removed: stopCardRemoved },
    });
  }

  revise(stationId: number, code: string, steps: Record<string, string[]>): Promise<APIResponse> {
    return this.request.post(this.url(stationId, code, '/revision'), { headers: this.headers, data: { steps } });
  }
}

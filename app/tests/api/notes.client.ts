import type { APIRequestContext, APIResponse } from '@playwright/test';
import type { AuthHeaders } from './session.client';

/** Thin client for the near-miss note endpoints. Returns the raw response so refusals stay observable. */
export class NotesClient {
  constructor(
    private readonly request: APIRequestContext,
    private readonly headers: AuthHeaders,
  ) {}

  /** POST /api/stations/{id}/cards/{code}/notes */
  leave(stationId: number, code: string, text: string): Promise<APIResponse> {
    return this.request.post(`/api/stations/${stationId}/cards/${code}/notes`, {
      headers: this.headers,
      data: { text },
    });
  }

  /** GET /api/stations/{id}/notes */
  read(stationId: number): Promise<APIResponse> {
    return this.request.get(`/api/stations/${stationId}/notes`, { headers: this.headers });
  }
}

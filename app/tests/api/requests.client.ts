import type { APIRequestContext, APIResponse } from '@playwright/test';
import type { AuthHeaders } from './session.client';
import type { RequestPayload } from './types';

/** Thin client for /api/requests. Returns the raw response so refusals stay observable. */
export class RequestsClient {
  constructor(
    private readonly request: APIRequestContext,
    private readonly headers: AuthHeaders,
  ) {}

  list(): Promise<APIResponse> {
    return this.request.get('/api/requests', { headers: this.headers });
  }

  options(): Promise<APIResponse> {
    return this.request.get('/api/requests/options', { headers: this.headers });
  }

  file(payload: RequestPayload): Promise<APIResponse> {
    return this.request.post('/api/requests', { headers: this.headers, data: payload });
  }
}

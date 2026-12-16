import type { APIRequestContext, APIResponse } from '@playwright/test';
import type { AuthHeaders } from './session.client';

/** Thin client for GET /api/report. Returns the raw response so the body text can be swept for keys. */
export class ReportClient {
  constructor(
    private readonly request: APIRequestContext,
    private readonly headers: AuthHeaders,
  ) {}

  read(): Promise<APIResponse> {
    return this.request.get('/api/report', { headers: this.headers });
  }
}

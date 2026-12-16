import type { APIRequestContext, APIResponse } from '@playwright/test';
import type { AuthHeaders } from './session.client';
import type { QuestionnairePayload } from './types';

/** Thin client for /api/questionnaire. Returns the raw response so refusals and 403s stay observable. */
export class QuestionnaireClient {
  constructor(
    private readonly request: APIRequestContext,
    private readonly headers: AuthHeaders,
  ) {}

  form(): Promise<APIResponse> {
    return this.request.get('/api/questionnaire', { headers: this.headers });
  }

  submit(payload: QuestionnairePayload): Promise<APIResponse> {
    return this.request.post('/api/questionnaire', { headers: this.headers, data: payload });
  }
}

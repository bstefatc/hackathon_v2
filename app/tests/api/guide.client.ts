import type { APIRequestContext, APIResponse } from '@playwright/test';
import type { AuthHeaders } from './session.client';
import type { AnswerPayload, TalkPayload } from './types';

/** Thin client for the station guide endpoints. Returns the raw response so refusals stay observable. */
export class GuideClient {
  constructor(
    private readonly request: APIRequestContext,
    private readonly headers: AuthHeaders,
  ) {}

  /** GET /api/stations/{id}/guide, with the search words when given. */
  guide(stationId: number, search?: string): Promise<APIResponse> {
    return this.request.get(`/api/stations/${stationId}/guide`, {
      headers: this.headers,
      params: search === undefined ? undefined : { q: search },
    });
  }

  /** GET /api/guide/questions/{id} */
  question(questionId: number): Promise<APIResponse> {
    return this.request.get(`/api/guide/questions/${questionId}`, { headers: this.headers });
  }

  /** POST /api/stations/{id}/guide/questions */
  record(stationId: number, topic: string, question: string): Promise<APIResponse> {
    return this.request.post(`/api/stations/${stationId}/guide/questions`, {
      headers: this.headers,
      data: { topic, question },
    });
  }

  /** PUT /api/guide/questions/{id}/answer */
  answer(questionId: number, payload: AnswerPayload): Promise<APIResponse> {
    return this.request.put(`/api/guide/questions/${questionId}/answer`, { headers: this.headers, data: payload });
  }

  /** POST /api/guide/questions/{id}/shown: "already in the guide", counted once per press. */
  shown(questionId: number): Promise<APIResponse> {
    return this.request.post(`/api/guide/questions/${questionId}/shown`, { headers: this.headers });
  }

  /** POST /api/guide/questions/{id}/print */
  printQuestion(questionId: number): Promise<APIResponse> {
    return this.request.post(`/api/guide/questions/${questionId}/print`, { headers: this.headers });
  }

  /** POST /api/stations/{id}/guide/print: the whole guide. */
  printGuide(stationId: number): Promise<APIResponse> {
    return this.request.post(`/api/stations/${stationId}/guide/print`, { headers: this.headers });
  }

  /** POST /api/guide/questions/{id}/confirm */
  confirm(questionId: number): Promise<APIResponse> {
    return this.request.post(`/api/guide/questions/${questionId}/confirm`, { headers: this.headers });
  }

  /** DELETE /api/guide/questions/{id} */
  remove(questionId: number): Promise<APIResponse> {
    return this.request.delete(`/api/guide/questions/${questionId}`, { headers: this.headers });
  }

  /** GET /api/stations/{id}/guide/talk */
  talk(stationId: number): Promise<APIResponse> {
    return this.request.get(`/api/stations/${stationId}/guide/talk`, { headers: this.headers });
  }

  /** PUT /api/stations/{id}/guide/talk */
  saveTalk(stationId: number, payload: TalkPayload): Promise<APIResponse> {
    return this.request.put(`/api/stations/${stationId}/guide/talk`, { headers: this.headers, data: payload });
  }
}

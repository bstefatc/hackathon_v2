import { expect, type APIRequestContext, type APIResponse } from '@playwright/test';
import type { AuthHeaders } from './session.client';
import type { PositionsView } from './types';

export class PositionsClient {
  constructor(
    private readonly request: APIRequestContext,
    private readonly headers: AuthHeaders,
  ) {}

  /** The raw answer, for the roles that may be refused. */
  read(stationId: number): Promise<APIResponse> {
    return this.request.get(`/api/stations/${stationId}/positions`, { headers: this.headers });
  }

  async view(stationId: number): Promise<PositionsView> {
    const response = await this.request.get(`/api/stations/${stationId}/positions`, { headers: this.headers });
    expect(response.status(), `GET positions of station ${stationId}`).toBe(200);
    return (await response.json()) as PositionsView;
  }

  select(positionId: number, workerId: number): Promise<APIResponse> {
    return this.request.post(`/api/positions/${positionId}/select`, {
      headers: this.headers,
      data: { worker_id: workerId },
    });
  }

  /** A select that names no elf: the body is empty. */
  selectWithoutElf(positionId: number): Promise<APIResponse> {
    return this.request.post(`/api/positions/${positionId}/select`, { headers: this.headers, data: {} });
  }

  remove(positionId: number): Promise<APIResponse> {
    return this.request.post(`/api/positions/${positionId}/remove`, { headers: this.headers });
  }
}

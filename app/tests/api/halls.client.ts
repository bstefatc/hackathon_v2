import { expect, type APIRequestContext } from '@playwright/test';
import type { AuthHeaders } from './session.client';
import type { HallDetail, HallTile, StationDetail, StationTile } from './types';

/** Thin typed client for /api/halls and /api/stations. Asserts 200 and returns the body. */
export class HallsClient {
  constructor(
    private readonly request: APIRequestContext,
    private readonly headers: AuthHeaders,
  ) {}

  private async get<T>(url: string): Promise<T> {
    const response = await this.request.get(url, { headers: this.headers });
    expect(response.status(), `GET ${url}`).toBe(200);
    return (await response.json()) as T;
  }

  halls() {
    return this.get<HallTile[]>('/api/halls');
  }

  hall(id: number) {
    return this.get<HallDetail>(`/api/halls/${id}`);
  }

  station(id: number) {
    return this.get<StationDetail>(`/api/stations/${id}`);
  }

  async hallByName(name: string): Promise<HallTile> {
    const hall = (await this.halls()).find((h) => h.name === name);
    expect(hall, `hall ${name}`).toBeDefined();
    return hall!;
  }

  async stationTiles(hallName: string): Promise<StationTile[]> {
    return (await this.hall((await this.hallByName(hallName)).id)).stations;
  }

  async stationTile(hallName: string, stationName: string): Promise<StationTile> {
    const tile = (await this.stationTiles(hallName)).find((s) => s.name === stationName);
    expect(tile, `station ${hallName} › ${stationName}`).toBeDefined();
    return tile!;
  }
}

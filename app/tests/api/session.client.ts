import { expect, type APIRequestContext, type APIResponse } from '@playwright/test';

export type AuthHeaders = { Authorization: string };

/** Headers of one request: a bearer token, a header of another scheme, or none at all. */
export type RequestHeaders = Record<string, string>;

/** POST /api/session: the demo has no password, picking a role is the whole sign-in. */
export async function startSession(request: APIRequestContext, roleId: string): Promise<AuthHeaders> {
  const response = await request.post('/api/session', { data: { role_id: roleId } });
  expect(response.status(), `start session as ${roleId}`).toBe(200);
  const { token } = await response.json();
  return { Authorization: `Bearer ${token}` };
}

/** Thin client for /api/roles and /api/session. Returns the raw response so refusals and bodies stay observable. */
export class SessionClient {
  constructor(private readonly request: APIRequestContext) {}

  /** GET /api/roles: the only list that needs no session. */
  roles(): Promise<APIResponse> {
    return this.request.get('/api/roles');
  }

  /** POST /api/session */
  start(roleId: string): Promise<APIResponse> {
    return this.request.post('/api/session', { data: { role_id: roleId } });
  }

  /** GET /api/session: the role of the token. */
  me(headers: RequestHeaders): Promise<APIResponse> {
    return this.request.get('/api/session', { headers });
  }

  /** DELETE /api/session: ends the session of the token. */
  end(headers: RequestHeaders): Promise<APIResponse> {
    return this.request.delete('/api/session', { headers });
  }
}

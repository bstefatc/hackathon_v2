import { expect, type APIRequestContext } from '@playwright/test';

export type AuthHeaders = { Authorization: string };

/** POST /api/session: the demo has no password, picking a role is the whole sign-in. */
export async function startSession(request: APIRequestContext, roleId: string): Promise<AuthHeaders> {
  const response = await request.post('/api/session', { data: { role_id: roleId } });
  expect(response.status(), `start session as ${roleId}`).toBe(200);
  const { token } = await response.json();
  return { Authorization: `Bearer ${token}` };
}

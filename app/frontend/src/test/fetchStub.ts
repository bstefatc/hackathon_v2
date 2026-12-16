import { vi } from "vitest";

export interface StubRequest {
  method: string;
  /** Path with its query string, as the client sent it. */
  path: string;
  body: unknown;
  headers: Record<string, string>;
}

type Handler = unknown | ((request: StubRequest) => unknown);

/** A JSON response with a status. A plain value in `stubApi` means 200. */
export function reply(status: number, body?: unknown): Response {
  return new Response(body === undefined ? null : JSON.stringify(body), {
    status,
    headers: { "Content-Type": "application/json" },
  });
}

/**
 * Replaces global fetch. Keys are "METHOD /api/path" (with or without the query string);
 * values are a JSON body, a Response from `reply`, or a function of the request.
 * Unknown routes answer 404 in the API's error shape. Returns the recorded calls.
 */
export function stubApi(routes: Record<string, Handler>) {
  const calls: StubRequest[] = [];
  const fetchMock = vi.fn(async (input: RequestInfo | URL, init?: RequestInit) => {
    const path = typeof input === "string" ? input : input.toString();
    const method = (init?.method ?? "GET").toUpperCase();
    const request: StubRequest = {
      method,
      path,
      body: init?.body ? JSON.parse(String(init.body)) : undefined,
      headers: Object.fromEntries(new Headers(init?.headers).entries()),
    };
    calls.push(request);
    const handler = routes[`${method} ${path}`] ?? routes[`${method} ${path.split("?")[0]}`];
    if (handler === undefined) return reply(404, { detail: "No such page.", code: "NOT_FOUND" });
    const value = typeof handler === "function" ? (handler as (r: StubRequest) => unknown)(request) : handler;
    return value instanceof Response ? value : reply(200, value);
  });
  vi.stubGlobal("fetch", fetchMock);
  return { calls, fetchMock };
}

import { vi } from "vitest";
import {
  ApiError,
  confirmReplacement,
  getCardPrint,
  getGuide,
  getToken,
  leaveNote,
  logout,
  request,
  setToken,
  setUnauthorizedHandler,
} from "@/lib/api";
import { reply, stubApi } from "@/test/fetchStub";

afterEach(() => setUnauthorizedHandler(null));

describe("token storage", () => {
  it("stores, reads and forgets the token", () => {
    expect(getToken()).toBeNull();
    setToken("t1");
    expect(getToken()).toBe("t1");
    setToken(null);
    expect(getToken()).toBeNull();
  });

  it("treats an empty token as none", () => {
    setToken("t1");
    setToken("");
    expect(getToken()).toBeNull();
  });
});

describe("request", () => {
  it("sends no Authorization header without a token", async () => {
    const { calls } = stubApi({ "GET /api/x": { ok: true } });
    await request("GET", "/api/x");
    expect(calls[0].headers.authorization).toBeUndefined();
  });

  it("sends a JSON body with its content type only when there is a body", async () => {
    const { calls } = stubApi({ "POST /api/x": {}, "GET /api/y": {} });
    await request("POST", "/api/x", { a: 1 });
    await request("GET", "/api/y");
    expect(calls[0].body).toEqual({ a: 1 });
    expect(calls[0].headers["content-type"]).toBe("application/json");
    expect(calls[1].headers["content-type"]).toBeUndefined();
  });

  it("returns undefined for 204", async () => {
    stubApi({ "DELETE /api/session": new Response(null, { status: 204 }) });
    await expect(logout()).resolves.toBeUndefined();
  });

  it("falls back to a generic error when the body is not JSON", async () => {
    stubApi({ "GET /api/x": new Response("<html>oops</html>", { status: 500 }) });
    const error = await request("GET", "/api/x").catch((e: unknown) => e);
    expect(error).toBeInstanceOf(ApiError);
    expect(error).toMatchObject({ status: 500, code: "HTTP_ERROR", detail: "Something went wrong." });
    expect((error as ApiError).message).toBe("Something went wrong.");
  });

  it("calls the unauthorized handler on 401 only", async () => {
    const handler = vi.fn();
    setUnauthorizedHandler(handler);
    stubApi({
      "GET /api/a": reply(401, { detail: "Who?", code: "UNAUTHORIZED" }),
      "GET /api/b": reply(403, { detail: "No.", code: "FORBIDDEN" }),
    });
    await expect(request("GET", "/api/b")).rejects.toMatchObject({ status: 403 });
    expect(handler).not.toHaveBeenCalled();
    await expect(request("GET", "/api/a")).rejects.toMatchObject({ status: 401, code: "UNAUTHORIZED" });
    expect(handler).toHaveBeenCalledTimes(1);
  });

  it("does not fail on 401 with no handler registered", async () => {
    stubApi({ "GET /api/a": reply(401, { detail: "Who?", code: "UNAUTHORIZED" }) });
    await expect(request("GET", "/api/a")).rejects.toBeInstanceOf(ApiError);
  });
});

describe("endpoint paths", () => {
  it("encodes card codes and languages", async () => {
    const { calls } = stubApi({});
    await getCardPrint(3, "K/015 a", "pt-BR&x").catch(() => undefined);
    expect(calls[0].path).toBe("/api/stations/3/cards/K%2F015%20a/print?lang=pt-BR%26x");
  });

  it("adds the guide search only when it has text", async () => {
    const { calls } = stubApi({});
    await getGuide(3).catch(() => undefined);
    await getGuide(3, "   ").catch(() => undefined);
    await getGuide(3, "solder iron").catch(() => undefined);
    expect(calls.map((c) => c.path)).toEqual([
      "/api/stations/3/guide",
      "/api/stations/3/guide",
      "/api/stations/3/guide?q=solder%20iron",
    ]);
  });

  it("sends the documented request bodies", async () => {
    const { calls } = stubApi({});
    await confirmReplacement(3, "K-015", true).catch(() => undefined);
    await leaveNote(3, "K-015", "Almost slipped").catch(() => undefined);
    expect(calls[0]).toMatchObject({
      method: "POST",
      path: "/api/stations/3/cards/K-015/confirm",
      body: { stop_card_removed: true },
    });
    expect(calls[1]).toMatchObject({
      method: "POST",
      path: "/api/stations/3/cards/K-015/notes",
      body: { text: "Almost slipped" },
    });
  });
});

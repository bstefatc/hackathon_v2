import { vi } from "vitest";
import { ApiError, getNav, getRoles, setToken } from "@/lib/api";
import { reply, stubApi } from "@/test/fetchStub";

it("R1-27: client calls only relative /api URLs with the Bearer token", async () => {
  const { calls } = stubApi({
    "GET /api/nav": { waiting_cards: 1, open_requests: 2 },
    "GET /api/roles": [],
  });
  setToken("abc");
  await getNav();
  await getRoles();
  expect(calls).toHaveLength(2);
  for (const call of calls) {
    expect(call.path.startsWith("/api/")).toBe(true);
    expect(call.headers.authorization).toBe("Bearer abc");
  }
});

it("R1-27: error responses become ApiError with code and detail", async () => {
  stubApi({ "GET /api/nav": reply(409, { detail: "Not now.", code: "NOT_NOW" }) });
  await expect(getNav()).rejects.toMatchObject({ status: 409, code: "NOT_NOW", detail: "Not now." });

  vi.stubGlobal("fetch", vi.fn().mockRejectedValue(new TypeError("offline")));
  const error = await getNav().catch((e: unknown) => e);
  expect(error).toBeInstanceOf(ApiError);
  expect(error).toMatchObject({ status: 0, code: "NETWORK" });
});

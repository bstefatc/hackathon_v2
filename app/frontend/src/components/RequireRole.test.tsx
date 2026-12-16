import { screen } from "@testing-library/react";
import { stubApi } from "@/test/fetchStub";
import { meFor } from "@/test/fixtures";
import { renderAt } from "@/test/render";

/** Opens `path` as `role` and returns the calls plus the unmount of that render. */
function open(path: string, role: string) {
  const { calls } = stubApi({
    "GET /api/session": meFor(role),
    "GET /api/nav": { waiting_cards: 0, open_requests: 0 },
    "GET /api/requests": [],
    "GET /api/requests/options": { halls: [] },
    "GET /api/questionnaire": { halls: [], languages: [], answers: null },
    "GET /api/halls/1": { id: 1, name: "Electronics", stations: [] },
  });
  return { calls, ...renderAt(path, { role }) };
}

const heading = (name: RegExp) => screen.findByRole("heading", { level: 1, name });

it("R1-38: the technician is sent from every other page to Requests", async () => {
  for (const path of ["/halls", "/halls/1", "/report", "/waiting", "/stations/3/positions", "/stations/3/workers", "/nonsense"]) {
    const { unmount, calls } = open(path, "electronics_technician");
    await heading(/Board change requests/);
    expect(calls.some((c) => c.path.startsWith("/api/halls") || c.path.startsWith("/api/report"))).toBe(false);
    unmount();
  }
});

it("R1-38: the seasonal elf is sent from every other page to the questionnaire", async () => {
  for (const path of ["/halls", "/report", "/requests", "/waiting", "/stations/3/positions", "/stations/3/workers", "/nonsense"]) {
    const { unmount, calls } = open(path, "seasonal_elf");
    await heading(/questionnaire/i);
    expect(calls.some((c) => c.path.startsWith("/api/halls") || c.path.startsWith("/api/report"))).toBe(false);
    unmount();
  }
});

it("R1-38: the Electronics hall responsible is sent from another hall and the admin pages to hall 1", async () => {
  for (const path of ["/halls", "/halls/2", "/report", "/requests", "/waiting", "/nonsense"]) {
    const { unmount, calls } = open(path, "hall_responsible");
    await heading(/Electronics/);
    expect(calls.some((c) => c.path === "/api/halls/2" || c.path === "/api/report")).toBe(false);
    unmount();
  }
});

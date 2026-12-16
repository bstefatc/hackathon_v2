import { screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { getToken } from "@/lib/api";
import { reply, stubApi } from "@/test/fetchStub";
import { ROLES, meFor } from "@/test/fixtures";
import { renderAt } from "@/test/render";

const NAV = { waiting_cards: 6, open_requests: 4 };

const TABS: Record<string, { path: string; nav: object; tabs: string[] }> = {
  santa: { path: "/halls", nav: NAV, tabs: ["Halls", "Cards (6)", "Requests (4)", "Report", "Questionnaire"] },
  halls_administrator: {
    path: "/halls",
    nav: { waiting_cards: 6, open_requests: null },
    tabs: ["Halls", "Cards (6)"],
  },
  hall_responsible: { path: "/halls/1", nav: { waiting_cards: null, open_requests: null }, tabs: ["Electronics"] },
  electronics_technician: {
    path: "/requests",
    nav: { waiting_cards: null, open_requests: 4 },
    tabs: ["Requests (4)"],
  },
  seasonal_elf: { path: "/questionnaire", nav: { waiting_cards: null, open_requests: null }, tabs: ["Questionnaire"] },
};

it("R1-38: tabs follow the role for all five roles", async () => {
  for (const [role, spec] of Object.entries(TABS)) {
    stubApi({
      "GET /api/session": meFor(role),
      "GET /api/nav": spec.nav,
      "GET /api/halls": [],
      "GET /api/halls/1": { id: 1, name: "Electronics", stations: [] },
      "GET /api/requests": [],
      "GET /api/requests/options": { halls: [] },
    });
    const view = renderAt(spec.path, { role });
    const nav = await screen.findByRole("navigation", { name: "Main" });
    await waitFor(() =>
      expect(within(nav).getAllByRole("link").map((a) => a.textContent)).toEqual(spec.tabs),
    );
    view.unmount();
  }
});

it("R1-39: the header shows Working as, the can text and Log out, and no role select", async () => {
  stubApi({ "GET /api/session": meFor("santa"), "GET /api/nav": NAV, "GET /api/halls": [] });
  renderAt("/halls", { role: "santa" });
  const banner = await screen.findByRole("banner");
  expect(within(banner).getByText("Santa", { selector: "b" })).toBeInTheDocument();
  expect(within(banner).getByText(/Working as/)).toBeInTheDocument();
  expect(within(banner).getByText("Superadmin: sees everything")).toBeInTheDocument();
  expect(within(banner).getByRole("button", { name: "Log out" })).toBeInTheDocument();
  expect(screen.queryByRole("combobox")).toBeNull();
  expect(screen.queryByLabelText("Working as")).toBeNull();
});

it("R1-39: Log out deletes the session, forgets the token and shows the picker", async () => {
  const { calls } = stubApi({
    "GET /api/session": meFor("santa"),
    "GET /api/nav": NAV,
    "GET /api/halls": [],
    "GET /api/roles": ROLES,
    "DELETE /api/session": reply(204),
  });
  renderAt("/halls", { role: "santa" });
  await userEvent.click(await screen.findByRole("button", { name: "Log out" }));
  expect(await screen.findByRole("heading", { name: "Working as" })).toBeInTheDocument();
  expect(getToken()).toBeNull();
  const del = calls.find((c) => c.method === "DELETE" && c.path === "/api/session")!;
  expect(del.headers.authorization).toBe("Bearer test-token");
});

it("R1-39: Log out with an unknown token still clears and shows the picker", async () => {
  stubApi({
    "GET /api/session": meFor("santa"),
    "GET /api/nav": NAV,
    "GET /api/halls": [],
    "GET /api/roles": ROLES,
    "DELETE /api/session": reply(401, { detail: "Pick a role first.", code: "UNAUTHENTICATED" }),
  });
  renderAt("/halls", { role: "santa" });
  await userEvent.click(await screen.findByRole("button", { name: "Log out" }));
  expect(await screen.findByRole("heading", { name: "Working as" })).toBeInTheDocument();
  expect(getToken()).toBeNull();
});

it("R1-17: a 401 clears the session and shows the picker", async () => {
  stubApi({
    "GET /api/session": reply(401, { detail: "Pick a role first.", code: "UNAUTHENTICATED" }),
    "GET /api/roles": ROLES,
  });
  renderAt("/halls", { role: "santa" });
  expect(await screen.findByRole("heading", { name: "Working as" })).toBeInTheDocument();
  expect(getToken()).toBeNull();
});

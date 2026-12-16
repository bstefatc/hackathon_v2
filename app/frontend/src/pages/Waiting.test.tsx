import { screen, waitFor, within } from "@testing-library/react";
import { stubApi } from "@/test/fetchStub";
import { meFor } from "@/test/fixtures";
import { renderAt } from "@/test/render";

const ROW = {
  code: "K-021",
  title: "Power check",
  station_id: 3,
  station_name: "Soldering",
  hall_name: "Electronics",
  board_code: "EL-02",
  board_name: "Power",
  responsible_role: { id: "setup_technician", label: "Setup technician" },
  revision: 2,
};
const LIST = {
  needs_update: [ROW, { ...ROW, code: "K-099", station_id: 11, station_name: "Lathe", responsible_role: null }],
  needs_replacement: [{ ...ROW, code: "K-015" }],
};
const NAV = { waiting_cards: 3, open_requests: 4 };

function setup(list = LIST) {
  stubApi({ "GET /api/session": meFor("santa"), "GET /api/nav": NAV, "GET /api/cards/waiting": list });
  renderAt("/waiting", { role: "santa" });
}

it("R1-15: two panels with counts in the headings", async () => {
  setup();
  expect(await screen.findByRole("heading", { name: /Update the card \(2\)/ })).toBeInTheDocument();
  expect(screen.getByRole("heading", { name: /Replace the paper \(1\)/ })).toBeInTheDocument();
  expect(screen.getAllByText("Electronics › Soldering").length).toBeGreaterThan(0);
});

it("R1-15: empty copy for both lists", async () => {
  setup({ needs_update: [], needs_replacement: [] });
  expect(await screen.findByText("Every digital card matches its board.")).toBeInTheDocument();
  expect(screen.getByText("No paper card is waiting to be replaced.")).toBeInTheDocument();
});

it("R1-15: not assigned in red", async () => {
  setup();
  const el = await screen.findByText("not assigned");
  expect(el.className).toContain("text-destructive");
  expect(screen.getAllByText("Setup technician").length).toBeGreaterThan(0);
});

it("R1-15: card link goes to the station card", async () => {
  setup();
  const link = await screen.findByRole("link", { name: "K-015" });
  expect(link).toHaveAttribute("href", "/stations/3/cards/K-015");
});

it("R1-15: tab counts hidden at zero", async () => {
  stubApi({
    "GET /api/session": meFor("santa"),
    "GET /api/nav": { waiting_cards: 0, open_requests: 0 },
    "GET /api/cards/waiting": { needs_update: [], needs_replacement: [] },
  });
  renderAt("/waiting", { role: "santa" });
  const nav = await screen.findByRole("navigation", { name: "Main" });
  await waitFor(() => expect(within(nav).getByRole("link", { name: "Cards" })).toBeInTheDocument());
  expect(within(nav).queryByText(/\(0\)/)).toBeNull();
});

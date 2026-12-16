import { screen, within } from "@testing-library/react";
import { stubApi } from "@/test/fetchStub";
import { meFor } from "@/test/fixtures";
import { renderAt } from "@/test/render";
import type { HallDetail, StationTile } from "@/lib/types";

const station = (over: Partial<StationTile>): StationTile => ({
  id: 1,
  name: "Soldering",
  responsible_role: { id: "setup_technician", label: "Setup technician" },
  card_count: 7,
  cards_not_current: 0,
  printed_sheets: 2,
  open_questions: 0,
  positions_total: 3,
  positions_filled: 0,
  can_read_notes: false,
  ...over,
});

function stub(stations: StationTile[], role = "santa") {
  const hall: HallDetail = { id: 1, name: "Electronics", stations };
  stubApi({
    "GET /api/session": meFor(role),
    "GET /api/nav": { waiting_cards: 6, open_requests: 4 },
    "GET /api/halls/1": hall,
  });
}

const tileOf = (name: string) => screen.getByRole("heading", { name }).closest("li")!;

it("R1-01: an empty hall shows No stations.", async () => {
  stub([]);
  renderAt("/halls/1", { role: "santa" });
  expect(await screen.findByText("No stations.")).toBeInTheDocument();
});

it("R1-16: a station with no role shows No responsible assigned", async () => {
  stub([station({ id: 11, name: "Lathe", responsible_role: null })]);
  renderAt("/halls/1", { role: "santa" });
  await screen.findByRole("heading", { name: "Lathe" });
  expect(within(tileOf("Lathe")).getByText("No responsible assigned")).toBeInTheDocument();
  expect(within(tileOf("Lathe")).queryByText(/Responsible:/)).toBeNull();
});

it("R1-17: responsible role shown in lower case", async () => {
  stub([station({})]);
  renderAt("/halls/1", { role: "santa" });
  await screen.findByRole("heading", { name: "Soldering" });
  expect(within(tileOf("Soldering")).getByText("Responsible: setup technician")).toBeInTheDocument();
});

it("R1-14: station bell shows cards not current", async () => {
  stub([station({ cards_not_current: 2 })]);
  renderAt("/halls/1", { role: "santa" });
  expect(await screen.findByLabelText("Cards need to be updated: 2")).toBeInTheDocument();
  expect(screen.getByRole("link", { name: "Cards: 7" })).toHaveAttribute("href", "/stations/1/cards");
});

it("SG-14: station guide link shows sheets and open questions (singular and plural)", async () => {
  stub([
    station({ id: 4, name: "Flashing", printed_sheets: 4, open_questions: 1 }),
    station({ id: 3, name: "Soldering", printed_sheets: 1, open_questions: 2 }),
  ]);
  renderAt("/halls/1", { role: "santa" });
  await screen.findByRole("heading", { name: "Flashing" });
  const flashing = within(tileOf("Flashing")).getByRole("link", { name: /Station guide/ });
  expect(flashing).toHaveTextContent("Station guide: 4 sheets · 1 open question");
  expect(flashing).toHaveAttribute("href", "/stations/4/guide");
  expect(within(tileOf("Soldering")).getByRole("link", { name: /Station guide/ })).toHaveTextContent(
    "Station guide: 1 sheet · 2 open questions",
  );
  expect(within(tileOf("Flashing")).getByLabelText("Instructions need to be updated: 1")).toBeInTheDocument();
});

it("SG-14: no open-question suffix at zero", async () => {
  stub([station({ printed_sheets: 0, open_questions: 0 })]);
  renderAt("/halls/1", { role: "santa" });
  const link = await screen.findByRole("link", { name: /Station guide/ });
  expect(link).toHaveTextContent(/^Station guide: 0 sheets$/);
  expect(screen.queryByLabelText(/Instructions need to be updated/)).toBeNull();
});

it("R1-32: near-miss link without a count, only where can_read_notes is true", async () => {
  stub([
    station({ id: 3, name: "Soldering", can_read_notes: true }),
    station({ id: 5, name: "Testing", can_read_notes: false }),
  ]);
  renderAt("/halls/1", { role: "santa" });
  await screen.findByRole("heading", { name: "Soldering" });
  const link = within(tileOf("Soldering")).getByRole("link", { name: "Near-miss notes" });
  expect(link).toHaveAttribute("href", "/stations/3/notes");
  expect(link).toHaveTextContent(/^Near-miss notes$/);
  expect(within(tileOf("Testing")).queryByText(/Near-miss/)).toBeNull();
});

it("R1-46: a station tile links Positions: n of m filled and Cards: n", async () => {
  stub([station({ id: 3, positions_total: 3, positions_filled: 1 })]);
  renderAt("/halls/1", { role: "santa" });
  await screen.findByRole("heading", { name: "Soldering" });
  const positions = within(tileOf("Soldering")).getByRole("link", { name: "Positions: 1 of 3 filled" });
  expect(positions).toHaveAttribute("href", "/stations/3/positions");
  expect(within(tileOf("Soldering")).getByRole("link", { name: "Cards: 7" })).toHaveAttribute(
    "href",
    "/stations/3/cards",
  );
});

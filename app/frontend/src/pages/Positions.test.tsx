import { screen, within } from "@testing-library/react";
import { stubApi } from "@/test/fetchStub";
import { meFor } from "@/test/fixtures";
import { renderAt } from "@/test/render";
import type { PositionsView } from "@/lib/types";

const EN = { code: "en", name: "English" };
const PL = { code: "pl", name: "Polski" };

const view = (over: Partial<PositionsView> = {}): PositionsView => ({
  station: { id: 3, name: "Soldering", hall: { id: 1, name: "Electronics" } },
  positions: [
    { id: 4, number: 1, elf: { id: 7, code: "ELF-1259", years: 1, language: PL } },
    { id: 5, number: 2, elf: null },
  ],
  can_place: true,
  can_remove: true,
  free_count: 3,
  free_groups: [
    {
      station_id: 3,
      label: "Most experience: Electronics › Soldering",
      elves: [{ id: 1, code: "ELF-1001", years: 3, language: PL, prefers: "Electronics › Flashing" }],
    },
    {
      station_id: 1,
      label: "Most experience: Electronics › Board intake",
      elves: [
        { id: 2, code: "ELF-1038", years: 12, language: EN, prefers: null },
        { id: 3, code: "ELF-1075", years: 20, language: EN, prefers: null },
      ],
    },
  ],
  languages: [EN, PL],
  current_cards: 2,
  ...over,
});

function stub(data: PositionsView, role = "santa") {
  stubApi({
    "GET /api/session": meFor(role),
    "GET /api/nav": { waiting_cards: 0, open_requests: 0 },
    "GET /api/stations/3/positions": data,
  });
}

const open = async (role = "santa") => {
  renderAt("/stations/3/positions", { role });
  await screen.findByRole("heading", { name: "Positions at Soldering" });
};

it("R1-46: the table lists positions; a filled one shows code, years and language", async () => {
  stub(view());
  await open();
  const row = screen.getByText("Position 1").closest("tr")!;
  expect(within(row).getByText("ELF-1259")).toBeInTheDocument();
  expect(within(row).getByText("1 year")).toBeInTheDocument();
  expect(within(row).getByText("Polski")).toBeInTheDocument();
  expect(within(row).getByRole("button", { name: "Remove" })).toBeInTheDocument();
  expect(screen.getByText("Position 2")).toBeInTheDocument();
});

it("R1-47: a free position shows the dropdown and Select for a placing role", async () => {
  stub(view());
  await open();
  const select = screen.getByLabelText("Free elf for position 2");
  expect(within(select).getByRole("option", { name: "— choose a free elf (3) —" })).toBeInTheDocument();
  expect(screen.getByRole("button", { name: "Select" })).toBeInTheDocument();
});

it("R1-49: option groups are headed Most experience: Hall › Station in API order", async () => {
  stub(view());
  await open();
  const groups = within(screen.getByLabelText("Free elf for position 2")).getAllByRole("group");
  expect(groups.map((g) => g.getAttribute("label"))).toEqual([
    "Most experience: Electronics › Soldering",
    "Most experience: Electronics › Board intake",
  ]);
});

it("R1-43: an option shows prefers Hall › Station only when set", async () => {
  stub(view());
  await open();
  expect(screen.getByRole("option", { name: "ELF-1001 · 3 years · Polski · prefers Electronics › Flashing" })).toBeInTheDocument();
  expect(screen.getByRole("option", { name: "ELF-1038 · 12 years · English" })).toBeInTheDocument();
});

it("R1-46: a free position with no free elves shows the red line", async () => {
  stub(view({ free_count: 0, free_groups: [] }));
  await open();
  expect(screen.getByText("Free: no free elves left")).toBeInTheDocument();
  expect(screen.queryByLabelText("Free elf for position 2")).toBeNull();
});

it("R1-47: a caller who cannot place sees the waiting for copy and no dropdown", async () => {
  stub(view({ can_place: false, can_remove: false, free_groups: [] }), "halls_administrator");
  await open("halls_administrator");
  expect(
    screen.getByText("Free: waiting for the Electronics hall responsible or the halls administrator"),
  ).toBeInTheDocument();
  expect(screen.queryByLabelText("Free elf for position 2")).toBeNull();
  expect(screen.queryByRole("button", { name: "Select" })).toBeNull();
  expect(screen.queryByRole("button", { name: "Remove" })).toBeNull();
});

it("R1-50: the languages line names the derived languages", async () => {
  stub(view());
  await open();
  expect(screen.getByText(/Cards at this station come in English, Polski: every language/)).toBeInTheDocument();
});

it("R1-46: /stations/:id/workers redirects to positions", async () => {
  stub(view());
  renderAt("/stations/3/workers", { role: "santa" });
  expect(await screen.findByRole("heading", { name: "Positions at Soldering" })).toBeInTheDocument();
});

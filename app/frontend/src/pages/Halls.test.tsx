import { screen, within } from "@testing-library/react";
import { reply, stubApi } from "@/test/fetchStub";
import { meFor } from "@/test/fixtures";
import { renderAt } from "@/test/render";
import type { HallTile } from "@/lib/types";

const NAMES = ["Electronics", "Woodcraft", "Textiles", "Books & Games", "Assembly & Wrapping", "Repair & Refurbish"];
const ICONS = ["chip", "saw", "sew", "book", "gift", "gear"] as const;
const COUNTS = [9, 3, 3, 3, 3, 3];

const HALLS: HallTile[] = NAMES.map((name, i) => ({
  id: i + 1,
  name,
  icon: ICONS[i],
  station_count: COUNTS[i],
  open_requests: i === 0 ? 4 : 0,
  open_questions: i === 0 ? 4 : 0,
}));

function stub(halls: HallTile[] = HALLS) {
  stubApi({
    "GET /api/session": meFor("santa"),
    "GET /api/nav": { waiting_cards: 6, open_requests: 4 },
    "GET /api/halls": halls,
  });
}

it("R1-01: shows six hall tiles with station counts", async () => {
  stub();
  renderAt("/halls", { role: "santa" });
  expect(await screen.findByRole("heading", { name: "Electronics" })).toBeInTheDocument();
  for (const name of NAMES) expect(screen.getByRole("heading", { name })).toBeInTheDocument();
  const tile = screen.getByRole("heading", { name: "Electronics" }).closest("a")!;
  expect(tile).toHaveAttribute("href", "/halls/1");
  expect(within(tile).getByText("9 stations")).toBeInTheDocument();
});

it("R1-14: hall tile shows a red bell with the open-request count and accessible name", async () => {
  stub();
  renderAt("/halls", { role: "santa" });
  const bell = await screen.findByLabelText("Cards need to be updated: 4");
  expect(bell).toHaveAttribute("title", "Cards need to be updated");
});

it("R1-14: no bell when the count is zero", async () => {
  stub(HALLS.map((h) => ({ ...h, open_requests: 0, open_questions: 0 })));
  renderAt("/halls", { role: "santa" });
  await screen.findByRole("heading", { name: "Electronics" });
  expect(screen.queryByLabelText(/Cards need to be updated/)).toBeNull();
  expect(screen.queryByLabelText(/Instructions need to be updated/)).toBeNull();
});

it("SG-14: hall tile shows a yellow bell for open questions", async () => {
  stub();
  renderAt("/halls", { role: "santa" });
  const bell = await screen.findByLabelText("Instructions need to be updated: 4");
  expect(bell).toHaveAttribute("title", "Instructions need to be updated");
});

it("R1-01: a failed load shows the alert with Try again", async () => {
  stubApi({
    "GET /api/session": meFor("santa"),
    "GET /api/nav": { waiting_cards: 0, open_requests: 0 },
    "GET /api/halls": reply(500, { detail: "Something went wrong.", code: "INTERNAL_ERROR" }),
  });
  renderAt("/halls", { role: "santa" });
  expect(await screen.findByRole("alert")).toHaveTextContent("Could not load the halls.");
  expect(screen.getByRole("button", { name: "Try again" })).toBeInTheDocument();
});

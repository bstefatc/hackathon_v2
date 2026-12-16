import { screen, within } from "@testing-library/react";
import { stubApi } from "@/test/fetchStub";
import { meFor } from "@/test/fixtures";
import { renderAt } from "@/test/render";

const M = { avg_days: null, closed_requests: 0, notes: 0, guide_new: 0, guide_repeat: 0 };
const REPORT = {
  months: ["2026-11", "2026-12"],
  halls: [
    {
      id: 1, name: "Electronics", stations_with_role: 9, stations_total: 9, open_requests_no_role: 0,
      printed_sheets: 17, open_questions: 4,
      months: {
        "2026-11": { ...M, notes: 1, guide_new: 7, guide_repeat: 16 },
        "2026-12": { ...M, notes: 2, guide_new: 2, guide_repeat: 9 },
      },
    },
    {
      id: 2, name: "Woodcraft", stations_with_role: 2, stations_total: 3, open_requests_no_role: 1,
      printed_sheets: 0, open_questions: 0,
      months: {
        "2026-11": { ...M, avg_days: 2.1, closed_requests: 1 },
        "2026-12": { ...M },
      },
    },
  ],
};

function setup() {
  stubApi({
    "GET /api/session": meFor("santa"),
    "GET /api/nav": { waiting_cards: 0, open_requests: 0 },
    "GET /api/report": REPORT,
  });
  renderAt("/report", { role: "santa" });
}

it("R1-34: halls table with stations with a role, open requests with no role and per-month days and notes", async () => {
  setup();
  expect(await screen.findByText("9 of 9")).toBeInTheDocument();
  expect(screen.getByText("2 of 3")).toBeInTheDocument();
  expect(screen.getByRole("columnheader", { name: "Stations with a role" })).toBeInTheDocument();
  expect(screen.getByRole("columnheader", { name: "Open requests with no role" })).toBeInTheDocument();
  expect(screen.getByRole("columnheader", { name: "Notes 2026-12" })).toBeInTheDocument();
  const row = screen.getByRole("row", { name: /Woodcraft.*2 of 3/ });
  expect(within(row).getByText("1")).toBeInTheDocument();
});

it("R1-34: days show — when null and (n requests) otherwise", async () => {
  setup();
  expect(await screen.findByText("2.1 (1 request)")).toBeInTheDocument();
  expect(screen.getAllByText("—").length).toBeGreaterThan(0);
});

it("SG-11: guide table with New and Already there per month, sheets and open questions", async () => {
  setup();
  expect(await screen.findByRole("heading", { name: "Newcomers' questions to the hall's responsible" })).toBeInTheDocument();
  expect(screen.getByRole("columnheader", { name: "New 2026-11" })).toBeInTheDocument();
  expect(screen.getByRole("columnheader", { name: "Already there 2026-12" })).toBeInTheDocument();
  expect(screen.getByRole("columnheader", { name: "Sheets in binders" })).toBeInTheDocument();
  expect(screen.getByRole("columnheader", { name: "Open questions" })).toBeInTheDocument();
  const row = screen.getAllByRole("row", { name: /^Electronics 7 2 16 9 17 4$/ });
  expect(row.length).toBe(1);
});

it("SG-11: limit paragraph shown", async () => {
  setup();
  expect(await screen.findByText(/Only questions put to the responsible are counted/)).toBeInTheDocument();
  expect(screen.getByText(/Fewer new questions is not yet success/)).toBeInTheDocument();
});

it("R1-34: hall and month only note shown", async () => {
  setup();
  expect(await screen.findByText(/No figure per position, shift or elf/)).toBeInTheDocument();
  expect(screen.getByText(/Elf Works Council/)).toBeInTheDocument();
});

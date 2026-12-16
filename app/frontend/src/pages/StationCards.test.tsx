import { screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { reply, stubApi } from "@/test/fetchStub";
import { meFor } from "@/test/fixtures";
import { renderAt } from "@/test/render";
import type { CardDetail, CardStatus, CardText, PrintPayload, StationDetail } from "@/lib/types";

const STATION: StationDetail = {
  id: 3,
  name: "Soldering",
  hall: { id: 1, name: "Electronics" },
  responsible_role: { id: "setup_technician", label: "Setup technician" },
  languages: [
    { code: "en", name: "English" },
    { code: "pl", name: "Polski" },
    { code: "fr", name: "Français" },
  ],
  is_owner: false,
  boards: [
    {
      id: 1,
      code: "EL-01",
      name: "Controller",
      cards: [
        { id: 13, code: "K-014", title: "Solder the connector", status: "current", revision: 2 },
        { id: 14, code: "K-015", title: "Inspect the joints", status: "needs_replacement", revision: 2 },
      ],
    },
    {
      id: 2,
      code: "EL-02",
      name: "Power",
      cards: [{ id: 15, code: "K-021", title: "Fit the terminal", status: "needs_update", revision: 1 }],
    },
  ],
};

const TEXTS: CardText[] = [
  {
    language: "en",
    language_name: "English",
    title: "Solder the connector",
    steps: ["Check the marking", "Solder it", "Call the responsible"],
    machine: false,
  },
  {
    language: "pl",
    language_name: "Polski",
    title: "Przylutuj złącze",
    steps: ["Sprawdź oznaczenie", "Przylutuj", "Wezwij odpowiedzialnego"],
    machine: false,
  },
  {
    language: "fr",
    language_name: "Français",
    title: "Solder the connector",
    steps: ["Check the marking", "Solder it", "Call the responsible"],
    machine: true,
  },
];

const card = (over: Partial<CardDetail> = {}): CardDetail => ({
  id: 13,
  code: "K-014",
  status: "current",
  revision: 2,
  board: { id: 1, code: "EL-01", name: "Controller" },
  station: { ...STATION, languages: STATION.languages, position_count: 3 },
  new_language: null,
  texts: TEXTS,
  open_request: null,
  can_edit: false,
  ...over,
});

const payload = (over: Partial<PrintPayload> = {}): PrintPayload => ({
  code: "K-014",
  title: "Solder the connector",
  steps: ["Check the marking", "Solder it", "Call the responsible"],
  language: "en",
  language_name: "English",
  machine: false,
  board_code: "EL-01",
  station_name: "Soldering",
  revision: 2,
  printed_at: "2026-12-14T09:00:00Z",
  ...over,
});

function stub(c: CardDetail, extra: Record<string, unknown> = {}) {
  return stubApi({
    "GET /api/session": meFor("santa"),
    "GET /api/nav": { waiting_cards: 6, open_requests: 4 },
    "GET /api/stations/3": STATION,
    [`GET /api/stations/3/cards/${c.code}`]: c,
    ...extra,
  });
}

const open = async (c: CardDetail, path?: string) => {
  renderAt(path ?? `/stations/3/cards/${c.code}`, { role: "santa" });
  await screen.findByRole("heading", { level: 2, name: c.texts[0].title });
};

it("R1-02: shows code, board, revision and numbered steps", async () => {
  const c = card();
  stub(c);
  await open(c);
  expect(screen.getByText("K-014 · EL-01 Controller · Revision 2")).toBeInTheDocument();
  const items = screen.getAllByRole("listitem").filter((li) => li.parentElement?.tagName === "OL");
  expect(items.map((li) => li.textContent)).toEqual(["Check the marking", "Solder it", "Call the responsible"]);
  expect(screen.getByText("Boards and cards", { selector: "h2" })).toBeInTheDocument();
  expect(screen.getByRole("link", { name: /K-014 · Solder the connector/ })).toHaveAttribute("aria-current", "true");
});

it("R1-02: the first card of the station is shown when the URL has no code", async () => {
  const c = card();
  stub(c);
  await open(c, "/stations/3/cards");
  expect(screen.getByText("K-014 · EL-01 Controller · Revision 2")).toBeInTheDocument();
});

it.each([
  ["current", "Current"],
  ["needs_update", "Needs update"],
  ["needs_replacement", "Replace the paper card"],
] as [CardStatus, string][])("R1-03: badge label per status (%s)", async (status, label) => {
  const c = card({ status });
  stub(c);
  await open(c);
  expect(screen.getAllByText(label).length).toBeGreaterThan(0);
  expect(screen.getByText(label, { selector: "span.rounded-full" })).toBeInTheDocument();
});

it("R1-08: needs-update card shows the STOP note with board, request and reason", async () => {
  const c = card({
    status: "needs_update",
    open_request: { id: 2, code: "R-2", reason: "Different power terminal." },
  });
  stub(c);
  await open(c);
  expect(screen.getByText("The board changed: a STOP card hangs at the positions")).toBeInTheDocument();
  expect(screen.getByText("Board EL-01, request R-2: Different power terminal.")).toBeInTheDocument();
  expect(screen.getByText("Update the card so the STOP card can be replaced with the new one.")).toBeInTheDocument();
});

it("R1-08: the note omits the request part when there is none", async () => {
  const c = card({ status: "needs_update", open_request: null });
  stub(c);
  await open(c);
  expect(screen.getByText("The board changed: a STOP card hangs at the positions")).toBeInTheDocument();
  expect(screen.queryByText(/request R-/)).toBeNull();
});

it("R1-07: Print card disabled with the red sentence for needs_update", async () => {
  const c = card({ status: "needs_update" });
  stub(c);
  await open(c);
  const button = screen.getByRole("button", { name: "Print card" });
  expect(button).toBeDisabled();
  const sentence = screen.getByText("Printing is not available: first update the card for the new board.");
  expect(button).toHaveAttribute("aria-describedby", sentence.id);
});

it("R1-07: a 409 at print time shows the message", async () => {
  const c = card();
  const message = "Printing is not available: first update the card for the new board.";
  stub(c, { "GET /api/stations/3/cards/K-014/print": reply(409, { detail: message, code: "CARD_NEEDS_UPDATE" }) });
  await open(c);
  await userEvent.click(screen.getByRole("button", { name: "Print card" }));
  expect(await screen.findByRole("alert")).toHaveTextContent(message);
  expect(window.print).not.toHaveBeenCalled();
});

it("R1-23: language tabs follow the station languages, English first", async () => {
  const c = card();
  stub(c);
  await open(c);
  const tabs = screen.getAllByRole("tab").map((t) => t.textContent);
  expect(tabs).toEqual(["English", "Polski", "Français"]);
  await userEvent.click(screen.getByRole("tab", { name: "Polski" }));
  expect(screen.getByText("Sprawdź oznaczenie")).toBeInTheDocument();
});

it("R1-23: machine translation label under the tab", async () => {
  const c = card();
  stub(c);
  await open(c);
  expect(screen.queryByText("Machine translation")).toBeNull();
  await userEvent.click(screen.getByRole("tab", { name: "Français" }));
  expect(screen.getByText("Machine translation")).toBeInTheDocument();
});

it("R1-04: change history table lists When, Revision, Event, Request newest first", async () => {
  const c = card();
  stub(c, {
    "GET /api/stations/3/cards/K-014/history": [
      { at: "2026-12-11T13:40:00Z", revision: 2, status: "current", request_code: "R-1" },
      { at: "2026-12-11T09:15:00Z", revision: 2, status: "needs_replacement", request_code: "R-1" },
      { at: "2026-09-20T10:00:00Z", revision: 1, status: "current", request_code: null },
    ],
  });
  await open(c, "/stations/3/cards/K-014/history");
  expect(screen.getByRole("heading", { name: "Change history of K-014" })).toBeInTheDocument();
  const table = await screen.findByRole("table");
  expect(within(table).getAllByRole("columnheader").map((h) => h.textContent)).toEqual([
    "When",
    "Revision",
    "Event",
    "Request",
  ]);
  const rows = within(table).getAllByRole("row").slice(1);
  expect(rows[0]).toHaveTextContent("2026-12-11 13:40");
  expect(rows[0]).toHaveTextContent("Current (paper in place)");
  expect(rows[1]).toHaveTextContent("New revision, paper waiting to be replaced");
  expect(rows[2]).toHaveTextContent("—");
});

it("R1-11: needs_replacement card shows the print-and-replace note", async () => {
  const c = card({ status: "needs_replacement", revision: 3 });
  stub(c);
  await open(c);
  expect(screen.getByText("Print revision 3 and replace the paper card")).toBeInTheDocument();
  expect(screen.getByRole("button", { name: "Print card" })).toBeEnabled();
});

it("R1-26: Print card fetches the payload then calls window.print", async () => {
  const c = card();
  const { calls } = stub(c, { "GET /api/stations/3/cards/K-014/print": payload() });
  await open(c);
  await userEvent.click(screen.getByRole("button", { name: "Print card" }));
  await waitFor(() => expect(window.print).toHaveBeenCalledTimes(1));
  expect(calls.some((r) => r.path === "/api/stations/3/cards/K-014/print?lang=en")).toBe(true);
  expect(document.getElementById("print-area")).not.toBeNull();
});

it("R1-26: the language of the selected tab is printed", async () => {
  const c = card();
  const { calls } = stub(c, {
    "GET /api/stations/3/cards/K-014/print": payload({ language: "pl", language_name: "Polski" }),
  });
  await open(c);
  await userEvent.click(screen.getByRole("tab", { name: "Polski" }));
  await userEvent.click(screen.getByRole("button", { name: "Print card" }));
  await waitFor(() => expect(window.print).toHaveBeenCalled());
  expect(calls.some((r) => r.path.endsWith("/print?lang=pl"))).toBe(true);
});

it("R1-53: a new-language card shows the language note", async () => {
  const c = card({ status: "needs_replacement", new_language: { code: "pl", name: "Polski" } });
  stub(c);
  await open(c);
  expect(screen.getByText("A new language at the station: Polski")).toBeInTheDocument();
  expect(
    screen.getByText(/An elf who reads Polski joined the station, so the paper card is missing a language\. Print revision 2 in every language of the station and replace the paper card at all 3 positions, then confirm below\./),
  ).toBeInTheDocument();
  expect(screen.queryByText(/Print revision 2 and replace the paper card/)).toBeNull();
});

it("R1-11: the replace-paper note names the number of positions", async () => {
  const c = card({ status: "needs_replacement" });
  stub(c);
  await open(c);
  expect(screen.getByText("Print revision 2 and replace the paper card")).toBeInTheDocument();
  expect(screen.getByText(/The station has 3 positions\. When the new card hangs/)).toBeInTheDocument();
});

it("R1-04: a history row with a language reads New language at the station (Polski), paper waiting to be replaced", async () => {
  const c = card({ status: "needs_replacement" });
  stub(c, {
    "GET /api/stations/3/cards/K-014/history": [
      { at: "2026-12-14T09:00:00Z", revision: 2, status: "needs_replacement", request_code: null,
        language: { code: "pl", name: "Polski" } },
      { at: "2026-12-01T09:00:00Z", revision: 2, status: "current", request_code: null, language: null },
    ],
  });
  await open(c, "/stations/3/cards/K-014/history");
  expect(
    await screen.findByText("New language at the station (Polski), paper waiting to be replaced"),
  ).toBeInTheDocument();
  expect(screen.getByText("Current (paper in place)")).toBeInTheDocument();
});

import { screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { reply, stubApi } from "@/test/fetchStub";
import { meFor } from "@/test/fixtures";
import { renderAt } from "@/test/render";
import type { RequestOptions, RequestOut } from "@/lib/types";

const OPTIONS: RequestOptions = {
  halls: [
    {
      id: 1,
      name: "Electronics",
      stations: [
        {
          id: 3,
          name: "Soldering",
          boards: [
            {
              id: 1,
              code: "EL-01",
              name: "Controller",
              cards: [
                { id: 13, code: "K-014", title: "a", status: "current" },
                { id: 14, code: "K-015", title: "b", status: "needs_replacement" },
              ],
            },
            { id: 2, code: "EL-02", name: "Power", cards: [{ id: 15, code: "K-021", title: "c", status: "current" }] },
          ],
        },
      ],
    },
    { id: 2, name: "Woodcraft", stations: [{ id: 10, name: "Cutting", boards: [] }] },
  ],
};

const REQ1: RequestOut = {
  id: 1,
  code: "R-1",
  created_at: "2026-12-10T08:30:00Z",
  closed_at: null,
  state: "open",
  hall: { id: 1, name: "Electronics" },
  station: { id: 3, name: "Soldering" },
  board: { id: 1, code: "EL-01", name: "Controller" },
  reason: "New controller revision.",
  cards: [
    { code: "K-014", status: "current" },
    { code: "K-015", status: "needs_replacement" },
  ],
  total: 2,
  updated: 2,
  replaced: 1,
};
const REQ4: RequestOut = {
  ...REQ1,
  id: 4,
  code: "R-4",
  state: "closed",
  closed_at: "2026-11-19T10:30:00Z",
  reason: "New saw blade.",
  cards: [{ code: "K-145", status: "current" }],
  total: 1,
  updated: 1,
  replaced: 1,
};

function routes(extra: Record<string, unknown> = {}, role = "electronics_technician") {
  return stubApi({
    "GET /api/session": meFor(role),
    "GET /api/nav": { waiting_cards: 6, open_requests: 4 },
    "GET /api/requests": [REQ1, REQ4],
    "GET /api/requests/options": OPTIONS,
    ...extra,
  });
}

async function openForm(role = "electronics_technician") {
  renderAt("/requests", { role });
  await screen.findByText("R-1");
  await screen.findByRole("option", { name: "Electronics" });
}

async function fillAll(user: ReturnType<typeof userEvent.setup>) {
  await user.selectOptions(screen.getByLabelText("Hall"), "1");
  await screen.findByRole("option", { name: "Soldering" });
  await user.selectOptions(screen.getByLabelText("Station"), "3");
  await screen.findByRole("option", { name: /EL-01/ });
  await user.selectOptions(screen.getByLabelText("Board"), "1");
}

const tick = () =>
  screen.getByRole("checkbox", { name: "STOP card hung in place of each selected card, at every position" });
const card = (name: RegExp) => screen.getByRole("checkbox", { name });

it("R1-08: Board replaced is hidden until the STOP tick and hides again when unticked", async () => {
  routes();
  const user = userEvent.setup();
  await openForm();
  expect(screen.queryByRole("button", { name: "Board replaced" })).toBeNull();
  await user.click(tick());
  expect(screen.getByRole("button", { name: "Board replaced" })).toBeInTheDocument();
  await user.click(tick());
  expect(screen.queryByRole("button", { name: "Board replaced" })).toBeNull();
});

it("R1-05: dependent selects reset when the hall changes", async () => {
  routes();
  const user = userEvent.setup();
  await openForm();
  expect(screen.getByLabelText("Station")).toBeDisabled();
  expect(screen.getByRole("option", { name: "choose a hall first" })).toBeInTheDocument();
  await fillAll(user);
  await user.selectOptions(screen.getByLabelText("Hall"), "2");
  await screen.findByRole("option", { name: "Cutting" });
  expect(screen.getByLabelText("Station")).toHaveValue("");
  expect(screen.getByLabelText("Board")).toHaveValue("");
  expect(screen.getByLabelText("Board")).toBeDisabled();
  expect(screen.getByRole("option", { name: "choose a station first" })).toBeInTheDocument();
});

it("R1-05: board options show the card count", async () => {
  routes();
  const user = userEvent.setup();
  await openForm();
  await fillAll(user);
  expect(screen.getByRole("option", { name: "EL-01 · Controller (2 cards)" })).toBeInTheDocument();
  expect(screen.getByRole("option", { name: "EL-02 · Power (1 card)" })).toBeInTheDocument();
});

it("R1-05: client errors Choose a hall / station / board", async () => {
  const { calls } = routes();
  const user = userEvent.setup();
  await openForm();
  await user.click(tick());
  await user.click(screen.getByRole("button", { name: "Board replaced" }));
  expect(await screen.findByRole("alert")).toHaveTextContent("Choose a hall.");
  await user.selectOptions(screen.getByLabelText("Hall"), "1");
  await screen.findByRole("option", { name: "Soldering" });
  await user.click(screen.getByRole("button", { name: "Board replaced" }));
  expect(await screen.findByRole("alert")).toHaveTextContent("Choose a station.");
  await user.selectOptions(screen.getByLabelText("Station"), "3");
  await screen.findByRole("option", { name: /EL-01/ });
  await user.click(screen.getByRole("button", { name: "Board replaced" }));
  expect(await screen.findByRole("alert")).toHaveTextContent("Choose a board.");
  expect(calls.some((c) => c.method === "POST")).toBe(false);
});

it("R1-05: API error detail shown and form values kept", async () => {
  routes({
    "POST /api/requests": reply(422, {
      detail: "Describe what changed (a few words at least).",
      code: "REASON_TOO_SHORT",
    }),
  });
  const user = userEvent.setup();
  await openForm();
  await fillAll(user);
  await user.click(card(/K-014/));
  await user.type(screen.getByLabelText("What changed"), "ab");
  await user.click(tick());
  await user.click(screen.getByRole("button", { name: "Board replaced" }));
  expect(await screen.findByRole("alert")).toHaveTextContent("Describe what changed (a few words at least).");
  expect(screen.getByLabelText("What changed")).toHaveValue("ab");
  expect(screen.getByLabelText("Board")).toHaveValue("1");
  expect(tick()).toBeChecked();
});

it("R1-05: success lists the request on top and resets the form", async () => {
  const filed: RequestOut = {
    ...REQ1,
    id: 6,
    code: "R-6",
    reason: "Rev E.",
    cards: [{ code: "K-014", status: "needs_update" }],
    total: 1,
    updated: 0,
    replaced: 0,
  };
  const { calls } = routes({ "POST /api/requests": reply(201, filed) });
  const user = userEvent.setup();
  await openForm();
  await fillAll(user);
  await user.click(card(/K-014/));
  await user.type(screen.getByLabelText("What changed"), "Rev E.");
  await user.click(tick());
  await user.click(screen.getByRole("button", { name: "Board replaced" }));
  await screen.findByText("R-6");
  expect(calls.find((c) => c.method === "POST")!.body).toEqual({
    station_id: 3,
    board_id: 1,
    card_ids: [13],
    reason: "Rev E.",
    stop_card_hung: true,
  });
  const rows = screen.getAllByRole("row");
  expect(within(rows[1]).getByText("R-6")).toBeInTheDocument();
  await waitFor(() => expect(screen.getByLabelText("Hall")).toHaveValue(""));
  expect(screen.getByLabelText("What changed")).toHaveValue("");
  expect(tick()).not.toBeChecked();
  expect(screen.queryByRole("alert")).toBeNull();
});

it("R1-05: the form loads its options from /api/requests/options", async () => {
  const { calls } = routes();
  await openForm();
  const paths = calls.map((c) => c.path);
  expect(paths).toContain("/api/requests/options");
  expect(paths.some((p) => p.startsWith("/api/halls") || p.startsWith("/api/stations"))).toBe(false);
  expect(screen.getByRole("option", { name: "Woodcraft" })).toBeInTheDocument();
});

it("R1-09: table shows Open/Closed badge and three progress pills", async () => {
  routes();
  renderAt("/requests", { role: "electronics_technician" });
  const row1 = (await screen.findByText("R-1")).closest("tr")!;
  expect(within(row1).getByText("Open")).toBeInTheDocument();
  expect(within(row1).getByText("Electronics › Soldering")).toBeInTheDocument();
  expect(within(row1).getByText("1. Board changed, STOP cards up")).toBeInTheDocument();
  expect(within(row1).getByText("2. Updated 2/2")).toBeInTheDocument();
  expect(within(row1).getByText("3. Paper replaced 1/2")).toBeInTheDocument();
  expect(within(row1).getByRole("link", { name: "K-014" })).toHaveAttribute("href", "/stations/3/cards/K-014");
  const row4 = screen.getByText("R-4").closest("tr")!;
  expect(within(row4).getByText("Closed")).toBeInTheDocument();
  expect(within(row4).getByText("3. Paper replaced 1/1")).toBeInTheDocument();
});

it("R1-09: empty list shows No requests.", async () => {
  routes({ "GET /api/requests": [] });
  renderAt("/requests", { role: "santa" });
  expect(await screen.findByText("No requests.")).toBeInTheDocument();
});

it("R1-55: after a board is chosen the card checkboxes list that board's cards", async () => {
  routes();
  const user = userEvent.setup();
  await openForm();
  expect(screen.queryByRole("group", { name: /Cards that changed/ })).toBeNull();
  await fillAll(user);
  const group = screen.getByRole("group", { name: "Cards that changed: a STOP card hangs in place of each" });
  expect(within(group).getByRole("checkbox", { name: "K-014 · a" })).toBeEnabled();
  expect(within(group).getByRole("checkbox", { name: "K-015 · b" })).toBeEnabled();
  expect(within(group).getAllByRole("checkbox")).toHaveLength(2);
});

it("R1-55: a needs_update card is disabled with (already under a STOP card)", async () => {
  const options: RequestOptions = JSON.parse(JSON.stringify(OPTIONS));
  options.halls[0].stations[0].boards[0].cards[0].status = "needs_update";
  routes({ "GET /api/requests/options": options });
  const user = userEvent.setup();
  await openForm();
  await fillAll(user);
  const locked = screen.getByRole("checkbox", { name: "K-014 · a (already under a STOP card)" });
  expect(locked).toBeDisabled();
  expect(screen.getByRole("checkbox", { name: "K-015 · b" })).toBeEnabled();
});

it("R1-55: changing the board clears the ticks", async () => {
  routes();
  const user = userEvent.setup();
  await openForm();
  await fillAll(user);
  await user.click(card(/K-014/));
  expect(card(/K-014/)).toBeChecked();
  await user.selectOptions(screen.getByLabelText("Board"), "2");
  expect(card(/K-021/)).not.toBeChecked();
  await user.selectOptions(screen.getByLabelText("Board"), "1");
  expect(card(/K-014/)).not.toBeChecked();
  expect(card(/K-015/)).not.toBeChecked();
});

it("R1-55: sending with no tick shows Tick the cards that changed: at least one.", async () => {
  const { calls } = routes();
  const user = userEvent.setup();
  await openForm();
  await fillAll(user);
  await user.click(tick());
  await user.click(screen.getByRole("button", { name: "Board replaced" }));
  expect(await screen.findByRole("alert")).toHaveTextContent("Tick the cards that changed: at least one.");
  expect(calls.some((c) => c.method === "POST")).toBe(false);
});

it("R1-55: the POST carries the ticked card_ids", async () => {
  const { calls } = routes({ "POST /api/requests": reply(201, REQ1) });
  const user = userEvent.setup();
  await openForm();
  await fillAll(user);
  await user.click(card(/K-015/));
  await user.type(screen.getByLabelText("What changed"), "Rev E.");
  await user.click(tick());
  await user.click(screen.getByRole("button", { name: "Board replaced" }));
  await waitFor(() => expect(calls.some((c) => c.method === "POST")).toBe(true));
  expect((calls.find((c) => c.method === "POST")!.body as { card_ids: number[] }).card_ids).toEqual([14]);
});

it("R1-08: the STOP tick reads STOP card hung in place of each selected card, at every position", async () => {
  routes();
  await openForm();
  expect(
    screen.getByLabelText("STOP card hung in place of each selected card, at every position"),
  ).toBeInTheDocument();
});

it("R1-55: after a filing the form shows the new card statuses without a reload", async () => {
  let filedOnce = false;
  const after: RequestOptions = JSON.parse(JSON.stringify(OPTIONS));
  after.halls[0].stations[0].boards[0].cards[0].status = "needs_update";
  const filed: RequestOut = { ...REQ1, id: 6, code: "R-6", cards: [{ code: "K-014", status: "needs_update" }] };
  const { calls } = routes({
    "POST /api/requests": () => {
      filedOnce = true;
      return reply(201, filed);
    },
    "GET /api/requests/options": () => (filedOnce ? after : OPTIONS),
  });
  const user = userEvent.setup();
  await openForm();
  await fillAll(user);
  await user.click(card(/K-014/));
  await user.type(screen.getByLabelText("What changed"), "Rev E.");
  await user.click(tick());
  await user.click(screen.getByRole("button", { name: "Board replaced" }));
  await screen.findByText("R-6");
  await waitFor(() => expect(calls.filter((c) => c.path === "/api/requests/options")).toHaveLength(2));
  await waitFor(() => expect(screen.getByLabelText("Hall")).toHaveValue(""));
  await user.selectOptions(screen.getByLabelText("Hall"), "1");
  await screen.findByRole("option", { name: "Soldering" });
  await user.selectOptions(screen.getByLabelText("Station"), "3");
  await screen.findByRole("option", { name: /EL-01/ });
  await user.selectOptions(screen.getByLabelText("Board"), "1");
  expect(screen.getByRole("checkbox", { name: "K-014 · a (already under a STOP card)" })).toBeDisabled();
});

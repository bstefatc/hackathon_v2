import { screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { reply, stubApi, type StubRequest } from "@/test/fetchStub";
import { meFor } from "@/test/fixtures";
import { renderAt } from "@/test/render";
import type { PositionsView } from "@/lib/types";

const EN = { code: "en", name: "English" };
const PL = { code: "pl", name: "Polski" };

const view = (over: Partial<PositionsView> = {}): PositionsView => ({
  station: { id: 3, name: "Soldering", hall: { id: 1, name: "Electronics" } },
  positions: [
    { id: 4, number: 1, elf: { id: 7, code: "ELF-1259", years: 1, language: EN } },
    { id: 5, number: 2, elf: null },
  ],
  can_place: true,
  can_remove: true,
  free_count: 2,
  free_groups: [
    {
      station_id: 3,
      label: "Most experience: Electronics › Soldering",
      elves: [
        { id: 1, code: "ELF-1001", years: 3, language: PL, prefers: null },
        { id: 2, code: "ELF-1038", years: 12, language: EN, prefers: null },
      ],
    },
  ],
  languages: [EN],
  current_cards: 2,
  ...over,
});

function stub(data: PositionsView, extra: Record<string, unknown> = {}, role = "santa") {
  return stubApi({
    "GET /api/session": meFor(role),
    "GET /api/nav": { waiting_cards: 0, open_requests: 0 },
    "GET /api/stations/3/positions": data,
    ...extra,
  });
}

const open = async (role = "santa") => {
  renderAt("/stations/3/positions", { role });
  await screen.findByRole("heading", { name: "Positions at Soldering" });
};

const choose = async (user: ReturnType<typeof userEvent.setup>, label: string) => {
  await user.selectOptions(screen.getByLabelText("Free elf for position 2"), label);
  await user.click(screen.getByRole("button", { name: "Select" }));
};

const posts = (calls: StubRequest[]) => calls.filter((c) => c.method === "POST");

it("R1-51: Select opens the one-way dialog naming the elf and the position", async () => {
  stub(view());
  const user = userEvent.setup();
  await open();
  await choose(user, "ELF-1038 · 12 years · English");
  const dialog = await screen.findByRole("dialog");
  expect(within(dialog).getByRole("heading", { name: "Select this elf?" })).toBeInTheDocument();
  expect(within(dialog).getByText("This is a one-way action.")).toBeInTheDocument();
  expect(dialog).toHaveTextContent("Are you sure you want to select this elf?");
  expect(within(dialog).getByText("ELF-1038 · 12 years · English → Position 2")).toBeInTheDocument();
  expect(within(dialog).getByRole("button", { name: "Cancel" })).toHaveFocus();
  expect(within(dialog).getByRole("button", { name: "Yes, select" })).toBeInTheDocument();
});

it("R1-51: Cancel and Esc leave the position free and call nothing", async () => {
  const { calls } = stub(view());
  const user = userEvent.setup();
  await open();
  await choose(user, "ELF-1038 · 12 years · English");
  await user.click(within(await screen.findByRole("dialog")).getByRole("button", { name: "Cancel" }));
  await waitFor(() => expect(screen.queryByRole("dialog")).toBeNull());
  await user.click(screen.getByRole("button", { name: "Select" }));
  await screen.findByRole("dialog");
  await user.keyboard("{Escape}");
  await waitFor(() => expect(screen.queryByRole("dialog")).toBeNull());
  expect(posts(calls)).toHaveLength(0);
  expect(screen.getByLabelText("Free elf for position 2")).toBeInTheDocument();
});

it("R1-51: Yes, select posts and reloads the table", async () => {
  let placed = false;
  const { calls } = stub(view(), {
    "GET /api/stations/3/positions": () =>
      placed
        ? view({ positions: [
            { id: 4, number: 1, elf: { id: 7, code: "ELF-1259", years: 1, language: EN } },
            { id: 5, number: 2, elf: { id: 2, code: "ELF-1038", years: 12, language: EN } },
          ] })
        : view(),
    "POST /api/positions/5/select": () => {
      placed = true;
      return { position: { id: 5, number: 2, elf: { id: 2, code: "ELF-1038", years: 12, language: EN } },
        new_language: null, cards_to_replace: 0 };
    },
  });
  const user = userEvent.setup();
  await open();
  await choose(user, "ELF-1038 · 12 years · English");
  await user.click(within(await screen.findByRole("dialog")).getByRole("button", { name: "Yes, select" }));
  expect(await screen.findByText("ELF-1038")).toBeInTheDocument();
  expect(posts(calls)[0].body).toEqual({ worker_id: 2 });
  expect(screen.queryByRole("dialog")).toBeNull();
});

it("R1-53: the dialog warns when the language is new, with the current card count", async () => {
  stub(view());
  const user = userEvent.setup();
  await open();
  await choose(user, "ELF-1001 · 3 years · Polski");
  const dialog = await screen.findByRole("dialog");
  expect(within(dialog).getByText("Polski is new at this station.")).toBeInTheDocument();
  expect(dialog).toHaveTextContent(
    'Its 2 current cards will need new paper in every language: they go to "Replace the paper card".',
  );
});

it("R1-53: the dialog says no card changes when none is current", async () => {
  stub(view({ current_cards: 0 }));
  const user = userEvent.setup();
  await open();
  await choose(user, "ELF-1001 · 3 years · Polski");
  expect(await screen.findByText("No card is current, so none changes now.")).toBeInTheDocument();
});

it("R1-53: no warning for English or a language the station already reads", async () => {
  stub(view({ languages: [EN, PL] }));
  const user = userEvent.setup();
  await open();
  await choose(user, "ELF-1001 · 3 years · Polski");
  await screen.findByRole("dialog");
  expect(screen.queryByText(/is new at this station/)).toBeNull();
});

it("R1-47: Select with no elf chosen shows Choose a free elf from the list first.", async () => {
  const { calls } = stub(view());
  const user = userEvent.setup();
  await open();
  await user.click(screen.getByRole("button", { name: "Select" }));
  expect(await screen.findByRole("alert")).toHaveTextContent("Choose a free elf from the list first.");
  expect(screen.queryByRole("dialog")).toBeNull();
  expect(posts(calls)).toHaveLength(0);
});

it("R1-48: a 409 shows That elf is no longer free. and reloads", async () => {
  const { calls } = stub(view(), {
    "POST /api/positions/5/select": reply(409, { detail: "That elf is no longer free.", code: "ELF_NOT_FREE" }),
  });
  const user = userEvent.setup();
  await open();
  await choose(user, "ELF-1038 · 12 years · English");
  await user.click(within(await screen.findByRole("dialog")).getByRole("button", { name: "Yes, select" }));
  expect(await screen.findByText("That elf is no longer free.")).toBeInTheDocument();
  await waitFor(() => expect(calls.filter((c) => c.path === "/api/stations/3/positions")).toHaveLength(2));
  expect(screen.queryByRole("dialog")).toBeNull();
});

it("R1-54: Remove opens the dialog naming elf, position and station; Yes, remove posts", async () => {
  const { calls } = stub(view(), {
    "POST /api/positions/4/remove": { position: { id: 4, number: 1, elf: null } },
  });
  const user = userEvent.setup();
  await open();
  await user.click(screen.getByRole("button", { name: "Remove" }));
  const dialog = await screen.findByRole("dialog");
  expect(within(dialog).getByRole("heading", { name: "Remove this elf from the station?" })).toBeInTheDocument();
  expect(dialog).toHaveTextContent("The elf becomes free again, and any station's responsible can select them.");
  expect(within(dialog).getByText("ELF-1259 · 1 year · English ← Position 1, Soldering")).toBeInTheDocument();
  expect(within(dialog).getByRole("button", { name: "Cancel" })).toHaveFocus();
  await user.click(within(dialog).getByRole("button", { name: "Yes, remove" }));
  await waitFor(() => expect(posts(calls)).toHaveLength(1));
  expect(posts(calls)[0].path).toBe("/api/positions/4/remove");
});

it("R1-54: no Remove button when can_remove is false", async () => {
  stub(view({ can_remove: false }), {}, "hall_responsible");
  await open("hall_responsible");
  expect(screen.queryByRole("button", { name: "Remove" })).toBeNull();
});

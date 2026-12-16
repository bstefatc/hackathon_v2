import { screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { card, STATION } from "@/test/cardFixtures";
import { reply, stubApi } from "@/test/fetchStub";
import { meFor } from "@/test/fixtures";
import { renderAt } from "@/test/render";
import type { StationDetail } from "@/lib/types";

function stub(extra: Record<string, unknown> = {}, station: StationDetail = STATION) {
  return stubApi({
    "GET /api/session": meFor("halls_administrator"),
    "GET /api/nav": { waiting_cards: 6, open_requests: 4 },
    "GET /api/stations/3": station,
    "GET /api/stations/3/cards/K-015": card({ can_edit: false, station: { ...card().station, responsible_role: station.responsible_role } }),
    ...extra,
  });
}

const open = async () => {
  renderAt("/stations/3/cards/K-015", { role: "halls_administrator" });
  return screen.findByLabelText("What happened, or nearly happened");
};

it("R1-32: note form copy names the station's role or nobody", async () => {
  stub();
  await open();
  expect(screen.getByRole("heading", { name: "A near miss with this card" })).toBeInTheDocument();
  expect(screen.getByText(/Only the setup technician reads it, to fix the card\./)).toBeInTheDocument();
});

it("R1-32: no-role station says nobody reads the note", async () => {
  stub({}, { ...STATION, responsible_role: null });
  await open();
  expect(screen.getByText("nobody: no responsible is assigned")).toBeInTheDocument();
});

it("R1-32: refusal keeps the text and shows the alert", async () => {
  const detail = "Do not give a time or a shift: the note must be anonymous.";
  stub({ "POST /api/stations/3/cards/K-015/notes": reply(422, { detail, code: "NOTE_NAMES_TIME_OR_SHIFT" }) });
  const box = await open();
  await userEvent.type(box, "It was at 14:30 today");
  await userEvent.click(screen.getByRole("button", { name: "Leave a note" }));
  expect(await screen.findByRole("alert")).toHaveTextContent(detail);
  expect(box).toHaveValue("It was at 14:30 today");
});

it("R1-32: success shows Note left. Thank you. and clears", async () => {
  const { calls } = stub({ "POST /api/stations/3/cards/K-015/notes": reply(201, { id: 9, month: "2026-12" }) });
  const box = await open();
  await userEvent.type(box, "The tip was the wrong one");
  await userEvent.click(screen.getByRole("button", { name: "Leave a note" }));
  expect(await screen.findByText("Note left. Thank you.")).toBeInTheDocument();
  await waitFor(() => expect(box).toHaveValue(""));
  expect(calls.some((c) => c.method === "POST" && c.path.endsWith("/notes"))).toBe(true);
});

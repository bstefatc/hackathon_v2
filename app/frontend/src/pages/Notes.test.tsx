import { screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { STATION } from "@/test/cardFixtures";
import { reply, stubApi } from "@/test/fetchStub";
import { meFor } from "@/test/fixtures";
import { renderAt } from "@/test/render";

const NOTES = {
  station: { id: 3, name: "Soldering", hall: { id: 1, name: "Electronics" } },
  notes: [
    { id: 1, month: "2026-11", card_code: "K-017", card_title: "Clean the tip", text: "Wrong sponge used.", handled: false },
    { id: 2, month: "2026-10", card_code: "K-018", card_title: "Check before switch-on", text: "Old blade.", handled: true },
  ],
};

function stub(extra: Record<string, unknown> = {}, role = "hall_responsible") {
  return stubApi({
    "GET /api/session": meFor(role),
    "GET /api/nav": { waiting_cards: 6, open_requests: 4 },
    "GET /api/stations/3": STATION,
    "GET /api/stations/3/notes": NOTES,
    ...extra,
  });
}

it("R1-32: notes page lists open notes first with Dealt with", async () => {
  stub();
  renderAt("/stations/3/notes", { role: "hall_responsible" });
  expect(await screen.findByText("Wrong sponge used.")).toBeInTheDocument();
  expect(screen.getByText("Only the setup technician sees this page")).toBeInTheDocument();
  expect(screen.getAllByRole("button", { name: "Dealt with" })).toHaveLength(1);
  expect(screen.getByRole("link", { name: "K-017 · Clean the tip" })).toHaveAttribute("href", "/stations/3/cards/K-017");
});

it("R1-32: marking announces and reloads", async () => {
  stub({ "POST /api/notes/1/handled": { ...NOTES.notes[0], handled: true } });
  renderAt("/stations/3/notes", { role: "hall_responsible" });
  await userEvent.click(await screen.findByRole("button", { name: "Dealt with" }));
  expect(await screen.findByText("Note marked as dealt with.")).toBeInTheDocument();
});

it("R1-32: handled notes greyed with dealt with", async () => {
  stub();
  renderAt("/stations/3/notes", { role: "hall_responsible" });
  const handled = (await screen.findByText(/Old blade\./)).closest("li")!;
  expect(handled).toHaveClass("opacity-60");
  expect(handled).toHaveTextContent("· dealt with");
  expect(handled.querySelector("button")).toBeNull();
});

it("R1-32: no-role station shows Nobody reads these notes without calling the API", async () => {
  const { calls } = stub({ "GET /api/stations/3": { ...STATION, responsible_role: null } });
  renderAt("/stations/3/notes", { role: "hall_responsible" });
  expect(await screen.findByText("Nobody reads these notes.")).toBeInTheDocument();
  expect(calls.some((c) => c.path.endsWith("/notes"))).toBe(false);
});

it("R1-32: a 403 from the notes API sends the role to its landing route", async () => {
  stub(
    {
      "GET /api/stations/3/notes": reply(403, { detail: "no", code: "FORBIDDEN_ROLE" }),
      "GET /api/halls/1": { id: 1, name: "Electronics", stations: [] },
    },
    "hall_responsible",
  );
  renderAt("/stations/3/notes", { role: "hall_responsible" });
  expect(await screen.findByRole("heading", { name: "Halls Electronics Stations" })).toBeInTheDocument();
});

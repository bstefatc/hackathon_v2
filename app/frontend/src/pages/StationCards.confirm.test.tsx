import { screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { reply, stubApi } from "@/test/fetchStub";
import { meFor } from "@/test/fixtures";
import { card, STATION } from "@/test/cardFixtures";
import { renderAt } from "@/test/render";
import type { CardDetail } from "@/lib/types";

function stub(c: CardDetail, extra: Record<string, unknown> = {}, role = "hall_responsible") {
  return stubApi({
    "GET /api/session": meFor(role),
    "GET /api/nav": { waiting_cards: 6, open_requests: 4 },
    "GET /api/stations/3": STATION,
    "GET /api/stations/3/cards/K-015": c,
    ...extra,
  });
}

const open = async (role = "hall_responsible") => {
  renderAt("/stations/3/cards/K-015", { role });
  await screen.findByText("K-015 · EL-01 Controller · Revision 2");
};

const TICK = "STOP card taken down at every position, the new card hangs";

it("R1-12: confirm form only for needs_replacement and roles that may confirm", async () => {
  stub(card());
  await open();
  expect(screen.getByLabelText(TICK)).toBeInTheDocument();
  expect(screen.getByRole("button", { name: "Confirm replacement" })).toBeInTheDocument();
  expect(screen.getByRole("link", { name: "Edit" })).toHaveAttribute("href", "/stations/3/cards/K-015/edit");
});

it("R1-12: no confirm form on a current card", async () => {
  stub(card({ status: "current" }));
  await open();
  expect(screen.queryByRole("button", { name: "Confirm replacement" })).not.toBeInTheDocument();
});

it("R1-12: confirm form hidden when the caller may not edit", async () => {
  stub(card({ can_edit: false }), {}, "halls_administrator");
  await open("halls_administrator");
  expect(screen.queryByRole("button", { name: "Confirm replacement" })).not.toBeInTheDocument();
  expect(screen.queryByRole("link", { name: "Edit" })).not.toBeInTheDocument();
});

it("R1-10: a needs-update card offers Update card", async () => {
  stub(card({ status: "needs_update" }));
  await open();
  expect(screen.getByRole("link", { name: "Update card" })).toBeInTheDocument();
});

it("R1-10: Edit hidden when can_edit is false", async () => {
  stub(card({ can_edit: false }), {}, "santa");
  await open("santa");
  expect(screen.queryByRole("link", { name: /^(Edit|Update card)$/ })).not.toBeInTheDocument();
});

it("R1-16: no role: Edit hidden and the not-assigned note shown", async () => {
  const c = card({ can_edit: false, status: "needs_update" });
  c.station = { ...c.station, responsible_role: null };
  stub(c);
  await open();
  expect(screen.queryByRole("link", { name: "Update card" })).not.toBeInTheDocument();
  expect(
    screen.getByText("No responsible is assigned to this station, so its cards cannot be updated."),
  ).toBeInTheDocument();
});

it("R1-12: confirm without tick shows the API alert", async () => {
  const { calls } = stub(card(), {
    "POST /api/stations/3/cards/K-015/confirm": reply(422, {
      detail: "Tick that the STOP card is taken down at every position and the new card hangs.",
      code: "STOP_CARD_REMOVAL_TICK_REQUIRED",
    }),
  });
  await open();
  await userEvent.click(screen.getByRole("button", { name: "Confirm replacement" }));
  expect(await screen.findByRole("alert")).toHaveTextContent(
    "Tick that the STOP card is taken down at every position and the new card hangs.",
  );
  expect(calls.find((c) => c.method === "POST")!.body).toEqual({ stop_card_removed: false });
});

it("R1-09: confirm success refreshes the card as current", async () => {
  const done = card({ status: "current" });
  const { calls } = stub(card(), {
    "POST /api/stations/3/cards/K-015/confirm": { card: done, closed_requests: ["R-1"] },
  });
  await open();
  await userEvent.click(screen.getByLabelText(TICK));
  await userEvent.click(screen.getByRole("button", { name: "Confirm replacement" }));
  expect(await screen.findByText("Current", { selector: "span.rounded-full" })).toBeInTheDocument();
  expect(calls.find((c) => c.method === "POST")!.body).toEqual({ stop_card_removed: true });
  expect(screen.queryByRole("button", { name: "Confirm replacement" })).not.toBeInTheDocument();
});

it("R1-53: a new-language card's tick reads The card in every language of the station hangs at every position", async () => {
  stub(card({ new_language: { code: "pl", name: "Polski" } }));
  await open();
  expect(screen.getByLabelText("The card in every language of the station hangs at every position")).toBeInTheDocument();
  expect(screen.queryByLabelText(TICK)).toBeNull();
});

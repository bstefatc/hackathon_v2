import { screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { reply, stubApi } from "@/test/fetchStub";
import { meFor } from "@/test/fixtures";
import { card, STATION } from "@/test/cardFixtures";
import { renderAt } from "@/test/render";

function stub(extra: Record<string, unknown> = {}, c = card()) {
  return stubApi({
    "GET /api/session": meFor("hall_responsible"),
    "GET /api/nav": { waiting_cards: 6, open_requests: 4 },
    "GET /api/stations/3": STATION,
    "GET /api/stations/3/cards/K-015": c,
    ...extra,
  });
}

const openEdit = async () => {
  renderAt("/stations/3/cards/K-015/edit", { role: "hall_responsible" });
  await screen.findByRole("form", { name: "Edit K-015" });
};

it("R1-10: edit form shows one textarea per station language prefilled and New revision n+1", async () => {
  stub();
  await openEdit();
  expect(screen.getByText("New revision: 3. One step per line.")).toBeInTheDocument();
  expect(screen.getByLabelText("English")).toHaveValue("Check the marking\nCall the responsible");
  expect(screen.getByLabelText("Polski")).toHaveValue("Sprawdź oznaczenie\nWezwij odpowiedzialnego");
  expect(screen.getAllByRole("textbox")).toHaveLength(2);
  expect(screen.getByRole("button", { name: "Save revision 3" })).toBeInTheDocument();
  expect(screen.getByRole("link", { name: "Cancel" })).toBeInTheDocument();
});

it("R1-21: edit form shows the content hint", async () => {
  stub();
  await openEdit();
  expect(
    screen.getByText(
      "Say how to check the marking. Do not say what a revision means or call a board a reject. Anything that can hurt someone: point to a person, not to paper.",
    ),
  ).toBeInTheDocument();
});

it("R1-10: save posts steps by language and returns to the card", async () => {
  const saved = card({ revision: 3 });
  const { calls } = stub({ "POST /api/stations/3/cards/K-015/revision": saved });
  await openEdit();
  const english = screen.getByLabelText("English");
  await userEvent.clear(english);
  await userEvent.type(english, "One{enter}Two");
  await userEvent.click(screen.getByRole("button", { name: "Save revision 3" }));
  const post = calls.find((c) => c.method === "POST")!;
  expect(post.body).toEqual({
    steps: { en: ["One", "Two"], pl: ["Sprawdź oznaczenie", "Wezwij odpowiedzialnego"] },
  });
  await screen.findByText("K-015 · EL-01 Controller · Revision 2");
  expect(screen.queryByRole("form")).not.toBeInTheDocument();
});

it("R1-10: API errors shown and typed text kept", async () => {
  stub({
    "POST /api/stations/3/cards/K-015/revision": reply(422, {
      detail: "Every language must have as many steps as the English (2).",
      code: "STEP_COUNT_MISMATCH",
    }),
  });
  await openEdit();
  const polish = screen.getByLabelText("Polski");
  await userEvent.clear(polish);
  await userEvent.type(polish, "Tylko jeden");
  await userEvent.click(screen.getByRole("button", { name: "Save revision 3" }));
  expect(await screen.findByRole("alert")).toHaveTextContent("Every language must have as many steps as the English (2).");
  expect(screen.getByLabelText("Polski")).toHaveValue("Tylko jeden");
  await waitFor(() => expect(screen.getByRole("button", { name: "Save revision 3" })).toBeEnabled());
});

it("R1-10: the edit route sends a role that cannot edit back to the card", async () => {
  stub({ "GET /api/stations/3/cards/K-015": card({ can_edit: false }) });
  renderAt("/stations/3/cards/K-015/edit", { role: "hall_responsible" });
  await screen.findByText("K-015 · EL-01 Controller · Revision 2");
  expect(screen.queryByRole("form")).not.toBeInTheDocument();
});

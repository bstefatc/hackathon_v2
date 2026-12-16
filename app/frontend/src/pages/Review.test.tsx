import { screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import type { GuideList, GuideQuestion } from "@/lib/types";
import { reply, stubApi } from "@/test/fetchStub";
import { meFor } from "@/test/fixtures";
import { renderAt } from "@/test/render";

function question(id: number, state: GuideQuestion["state"], q: string): GuideQuestion {
  const a = state === "open" ? null : "In the grey drawer.";
  return {
    id,
    station_id: 4,
    topic: "Places and materials",
    state,
    question: q,
    answer: a,
    checked_by_role: a === null ? null : { id: "setup_technician", label: "Setup technician" },
    checked_at: a === null ? null : "2026-10-06",
  };
}

const guide = (questions: GuideQuestion[]): GuideList => ({
  station: {
    id: 4,
    name: "Flashing",
    hall: { id: 1, name: "Electronics" },
    languages: [{ code: "en", name: "English" }],
    responsible_role: { id: "setup_technician", label: "Setup technician" },
  },
  can_write: true,
  total: questions.length,
  questions,
});

const TALK = { season: "2026", changed: "", missing: "", wrong: "" };

function stub(questions: GuideQuestion[], routes: Record<string, unknown> = {}) {
  return stubApi({
    "GET /api/session": meFor("hall_responsible"),
    "GET /api/nav": { waiting_cards: null, open_requests: null },
    "GET /api/stations/4/guide": guide(questions),
    "GET /api/stations/4/guide/talk": TALK,
    ...routes,
  });
}

const open = () => renderAt("/stations/4/guide/review", { role: "hall_responsible" });

it("SG-09: Remove asks Remove for good / No and No disarms", async () => {
  const { calls } = stub([question(1, "printed", "Where are the cables?"), question(2, "closed", "Where does a board go?")]);
  open();
  const rows = await screen.findAllByRole("row");
  const row = rows.find((r) => within(r).queryByText("Where are the cables?")) as HTMLElement;
  await userEvent.click(within(row).getByRole("button", { name: "Remove" }));
  expect(within(row).getByRole("button", { name: "Remove for good" })).toBeInTheDocument();
  await userEvent.click(within(row).getByRole("button", { name: "No" }));
  expect(within(row).getByRole("button", { name: "Remove" })).toBeInTheDocument();
  expect(calls.some((c) => c.method === "DELETE")).toBe(false);
});

it("SG-09: Remove for good deletes and shows the flash", async () => {
  const message = '"Where are the cables?" is removed from the binder. It will not be in the next print.';
  const { calls } = stub([question(1, "printed", "Where are the cables?")], {
    "DELETE /api/guide/questions/1": { message },
  });
  open();
  await userEvent.click(await screen.findByRole("button", { name: "Remove" }));
  await userEvent.click(screen.getByRole("button", { name: "Remove for good" }));
  expect(await screen.findByText(message)).toBeInTheDocument();
  expect(calls.filter((c) => c.method === "DELETE")).toHaveLength(1);
});

it("SG-09: Confirmed shows the new check date flash", async () => {
  const message = '"Where are the cables?": confirmed, new check date 2026-12-14.';
  stub([question(1, "printed", "Where are the cables?")], {
    "POST /api/guide/questions/1/confirm": { question: question(1, "printed", "Where are the cables?"), message },
  });
  open();
  await userEvent.click(await screen.findByRole("button", { name: "Confirmed" }));
  expect(await screen.findByText(message)).toBeInTheDocument();
  expect(screen.getByRole("link", { name: "Correct" })).toHaveAttribute("href", "/stations/4/guide/1");
});

it("SG-09: empty binder row", async () => {
  stub([question(1, "open", "Where is the tray kept?")]);
  open();
  expect(await screen.findByText("The binder is empty.")).toBeInTheDocument();
  expect(screen.getByRole("button", { name: "Print the whole binder" })).toBeDisabled();
});

it("SG-10: talk form saves and shows Talk saved.", async () => {
  const { calls } = stub([], { "PUT /api/stations/4/guide/talk": { talk: TALK, message: "Talk saved." } });
  open();
  expect(await screen.findByRole("heading", { name: "Talk with the veteran, season 2026" })).toBeInTheDocument();
  await userEvent.type(screen.getByLabelText("What was missing from the binder?"), "The cable page.");
  await userEvent.click(screen.getByRole("button", { name: "Save the talk" }));
  expect(await screen.findByText("Talk saved.")).toBeInTheDocument();
  expect(calls.find((c) => c.method === "PUT")?.body).toEqual({ changed: "", missing: "The cable page.", wrong: "" });
});

it("SG-10: talk refusal shows the alert and keeps the text", async () => {
  stub([], {
    "PUT /api/stations/4/guide/talk": reply(422, {
      detail: "Remove names, shifts and times: we record only the station.",
      code: "TEXT_NAMES_PERSON_TIME_OR_SHIFT",
    }),
  });
  open();
  await userEvent.type(await screen.findByLabelText("What changed at the station this season?"), "Elf Bob knew it");
  await userEvent.click(screen.getByRole("button", { name: "Save the talk" }));
  expect(await screen.findByRole("alert")).toHaveTextContent("Remove names, shifts and times");
  expect(screen.getByLabelText("What changed at the station this season?")).toHaveValue("Elf Bob knew it");
});

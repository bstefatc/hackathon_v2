import { screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import type { GuideList, GuideQuestion } from "@/lib/types";
import { reply, stubApi } from "@/test/fetchStub";
import { meFor } from "@/test/fixtures";
import { renderAt } from "@/test/render";

const LANGS = [
  { code: "en", name: "English" },
  { code: "pl", name: "Polski" },
];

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

const guide = (): GuideList => ({
  station: {
    id: 4,
    name: "Flashing",
    hall: { id: 1, name: "Electronics" },
    languages: LANGS,
    responsible_role: { id: "setup_technician", label: "Setup technician" },
  },
  can_write: true,
  total: 2,
  questions: [question(1, "printed", "Where are the cables?"), question(2, "closed", "Where does a board go?")],
});

function stub(routes: Record<string, unknown> = {}) {
  return stubApi({
    "GET /api/session": meFor("hall_responsible"),
    "GET /api/nav": { waiting_cards: null, open_requests: null },
    "GET /api/stations/4/guide": guide(),
    ...routes,
  });
}

const open = () => renderAt("/stations/4/guide", { role: "hall_responsible" });

it("SG-05: one question box with the English note; Record posts topic and question", async () => {
  const { calls } = stub({
    "POST /api/stations/4/guide/questions": reply(201, {
      question: question(3, "open", "Where is the tray?"),
      message: "Recorded. The question waits for the veteran.",
    }),
  });
  open();
  const button = await screen.findByRole("button", { name: "Record the question" });
  expect(button).toBeDisabled();
  expect(screen.getAllByLabelText(/^Question/)).toHaveLength(1);
  expect(screen.getByText(/Write it in English\. It is translated into the station's other languages/)).toBeInTheDocument();
  await userEvent.type(screen.getByLabelText("Question (no name, shift or time)"), "Where is the tray?");
  expect(button).toBeEnabled();
  await userEvent.click(button);
  await screen.findByText(/^Recorded\./);
  expect(calls.find((c) => c.method === "POST")?.body).toEqual({
    topic: "Places and materials",
    question: "Where is the tray?",
  });
});

it("SG-05: refusal keeps the typed text and shows the alert", async () => {
  const { calls } = stub({
    "POST /api/stations/4/guide/questions": reply(422, {
      detail: "Remove the name, shift or time: we record only the question itself.",
      code: "TEXT_NAMES_PERSON_TIME_OR_SHIFT",
    }),
  });
  open();
  await userEvent.type(await screen.findByLabelText("Question (no name, shift or time)"), "Elf Bob lost the tray");
  await userEvent.click(screen.getByRole("button", { name: "Record the question" }));
  expect(await screen.findByRole("alert")).toHaveTextContent("Remove the name, shift or time");
  expect(screen.getByLabelText("Question (no name, shift or time)")).toHaveValue("Elf Bob lost the tray");
  expect(calls.find((c) => c.method === "POST")?.body).toEqual({
    topic: "Places and materials",
    question: "Elf Bob lost the tray",
  });
});

it("SG-05: success shows the recorded flash", async () => {
  stub({
    "POST /api/stations/4/guide/questions": reply(201, {
      question: question(3, "open", "Where is the tray?"),
      message: "Recorded. The question waits for the veteran: take it in the batch at the end of the shift.",
    }),
  });
  open();
  await userEvent.type(await screen.findByLabelText("Question (no name, shift or time)"), "Where is the tray?");
  await userEvent.click(screen.getByRole("button", { name: "Record the question" }));
  expect(await screen.findByText(/^Recorded\. The question waits for the veteran/)).toBeInTheDocument();
  expect(screen.getByLabelText("Question (no name, shift or time)")).toHaveValue("");
  expect(screen.getByRole("button", { name: "Record the question" })).toBeDisabled();
});

it("SG-04: Already in the binder counts and shows the sheet message", async () => {
  const message = 'Counted as "already in the binder". Show the newcomer the sheet "Where are the cables?" under "Places and materials".';
  const { calls } = stub({ "POST /api/guide/questions/1/shown": { topic: "Places and materials", question: "Where are the cables?", message } });
  open();
  const buttons = await screen.findAllByRole("button", { name: "Already in the binder: show the sheet" });
  expect(buttons).toHaveLength(1);
  await userEvent.click(buttons[0]);
  expect(await screen.findByText(message)).toBeInTheDocument();
  expect(calls.filter((c) => c.method === "POST")).toHaveLength(1);
});

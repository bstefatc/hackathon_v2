import { screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import type { GuideDetail, StationDetail } from "@/lib/types";
import { reply, stubApi } from "@/test/fetchStub";
import { meFor } from "@/test/fixtures";
import { renderAt } from "@/test/render";

const HANDS = "A veteran shows this at the station. Call them.";
const STATION = {
  id: 4,
  name: "Flashing",
  hall: { id: 1, name: "Electronics" },
  responsible_role: { id: "setup_technician", label: "Setup technician" },
  languages: [
    { code: "en", name: "English" },
    { code: "pl", name: "Polski" },
  ],
  boards: [],
  is_owner: false,
} as StationDetail;

function detail(over: Partial<GuideDetail> = {}): GuideDetail {
  return {
    id: 6,
    station_id: 4,
    topic: "How the work goes",
    state: "open",
    question: "Where is the tray?",
    answer: null,
    checked_by_role: null,
    checked_at: null,
    default_checked_by: "setup_technician",
    ...over,
  };
}

function stub(d: GuideDetail = detail(), routes: Record<string, unknown> = {}) {
  return stubApi({
    "GET /api/session": meFor("hall_responsible"),
    "GET /api/nav": { waiting_cards: null, open_requests: null },
    "GET /api/guide/questions/6": d,
    "GET /api/stations/4": STATION,
    "GET /api/stations/4/guide": { station: STATION, can_write: true, total: 0, questions: [] },
    ...routes,
  });
}

const open = () => renderAt("/stations/4/guide/6", { role: "hall_responsible" });

it("SG-06: one question and one answer field in English, no language tabs", async () => {
  stub();
  open();
  const q = await screen.findByLabelText("Question in English");
  expect(q).toHaveValue("Where is the tray?");
  expect(screen.getByLabelText("Answer in English")).toBeInTheDocument();
  expect(screen.getByText(/English is the working language/)).toBeInTheDocument();
  expect(screen.queryByRole("tab")).not.toBeInTheDocument();
  expect(screen.queryByLabelText(/Polski/)).not.toBeInTheDocument();
});

it("SG-06: The veteran shows this fills the answer", async () => {
  stub();
  open();
  await userEvent.click(await screen.findByRole("button", { name: "The veteran shows this" }));
  expect(screen.getByLabelText("Answer in English")).toHaveValue(HANDS);
});

it("SG-06: save posts question, answer, role and tick only", async () => {
  const { calls } = stub(undefined, {
    "PUT /api/guide/questions/6/answer": { question: detail(), message: 'Answer saved. The question "x" is closed.' },
  });
  open();
  await userEvent.type(await screen.findByLabelText("Answer in English"), "On the shelf.");
  await userEvent.click(screen.getByRole("checkbox"));
  await userEvent.click(screen.getByRole("button", { name: "Save the answer" }));
  await screen.findByText(/Answer saved\./);
  expect(calls.find((c) => c.method === "PUT")?.body).toEqual({
    question: "Where is the tray?",
    answer: "On the shelf.",
    checked_by_role: "setup_technician",
    read_back_confirmed: true,
  });
});

it("SG-06: refusal keeps every field and the tick", async () => {
  stub(undefined, {
    "PUT /api/guide/questions/6/answer": reply(422, {
      detail: "Remove the name, shift or time from the answer.",
      code: "TEXT_NAMES_PERSON_TIME_OR_SHIFT",
    }),
  });
  open();
  await userEvent.type(await screen.findByLabelText("Answer in English"), "Ask elf Bob");
  await userEvent.selectOptions(screen.getByLabelText("Which veteran checked it (role, no name)"), "shift_lead");
  await userEvent.click(screen.getByRole("checkbox"));
  await userEvent.click(screen.getByRole("button", { name: "Save the answer" }));
  expect(await screen.findByRole("alert")).toHaveTextContent("Remove the name, shift or time from the answer.");
  expect(screen.getByLabelText("Answer in English")).toHaveValue("Ask elf Bob");
  expect(screen.getByLabelText("Which veteran checked it (role, no name)")).toHaveValue("shift_lead");
  expect(screen.getByRole("checkbox")).toBeChecked();
});

it("SG-06: printed question shows the reprint notice", async () => {
  stub(
    detail({
      state: "printed",
      checked_by_role: { id: "shift_lead", label: "Shift lead" },
      checked_at: "2026-10-06",
      answer: "On the shelf.",
    }),
  );
  open();
  expect(await screen.findByText("The sheet is already in the binder")).toBeInTheDocument();
  expect(screen.getByText(/Changing the answer returns the question to "Closed"/)).toBeInTheDocument();
  expect(screen.getByLabelText("Answer in English")).toHaveValue("On the shelf.");
  expect(screen.getByLabelText("Which veteran checked it (role, no name)")).toHaveValue("shift_lead");
});

it("SG-06: role select lists the five station roles in lower case", async () => {
  stub();
  open();
  const select = await screen.findByLabelText("Which veteran checked it (role, no name)");
  const labels = Array.from(select.querySelectorAll("option")).map((o) => o.textContent);
  expect(labels).toEqual(["setup technician", "shift lead", "quality technician", "repair technician", "intake technician"]);
  expect(select).toHaveValue("setup_technician");
});

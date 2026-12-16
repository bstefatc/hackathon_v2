import { screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import type { GuideList, GuideQuestion } from "@/lib/types";
import { stubApi } from "@/test/fetchStub";
import { meFor } from "@/test/fixtures";
import { renderAt } from "@/test/render";

const EN = { code: "en", name: "English" };
const PL = { code: "pl", name: "Polski" };
const UK = { code: "uk", name: "Українська" };

function question(id: number, state: GuideQuestion["state"], q: string, a: string | null): GuideQuestion {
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

const QUESTIONS = [
  question(1, "printed", "Where are the cables?", "In the grey drawer."),
  question(2, "closed", "Where does a failed board go?", "In the red tray."),
  question(3, "open", "Switch off in a break?", null),
];

const guide = (over: Partial<GuideList> = {}, langs = [EN, PL, UK]): GuideList => ({
  station: {
    id: 4,
    name: "Flashing",
    hall: { id: 1, name: "Electronics" },
    languages: langs,
    responsible_role: { id: "setup_technician", label: "Setup technician" },
  },
  can_write: true,
  total: 3,
  questions: QUESTIONS,
  ...over,
});

function stub(routes: Record<string, unknown> = {}) {
  return stubApi({
    "GET /api/session": meFor("hall_responsible"),
    "GET /api/nav": { waiting_cards: null, open_requests: null },
    "GET /api/stations/4/guide": guide(),
    ...routes,
  });
}

const open = (role = "hall_responsible") => renderAt("/stations/4/guide", { role });

it("SG-01: info note lists the station languages", async () => {
  stub();
  open();
  expect(await screen.findByText("The station guide: one binder per station")).toBeInTheDocument();
  expect(await screen.findByText(/Station languages: English, Polski, Українська\./)).toBeInTheDocument();
  expect(screen.getByText(/Who asked, when and on which shift is not recorded\./)).toBeInTheDocument();
});

it("SG-02: three groups with labels and None. when empty", async () => {
  stub({ "GET /api/stations/4/guide": guide({ questions: [QUESTIONS[0]] }) });
  open();
  expect(await screen.findByRole("heading", { name: "Printed: in the binder (1)" })).toBeInTheDocument();
  expect(screen.getByRole("heading", { name: "Open: waiting for the veteran (0)" })).toBeInTheDocument();
  expect(screen.getByRole("heading", { name: "Closed: answered, to be printed (0)" })).toBeInTheDocument();
  expect(screen.getAllByText("None.")).toHaveLength(2);
  expect(screen.getByText("Printed: in the binder", { selector: "span" })).toBeInTheDocument();
});

it("SG-02: all three state badges and checked-by line", async () => {
  stub();
  open();
  expect(await screen.findByText("Open: no answer")).toBeInTheDocument();
  expect(screen.getByText("Closed: answered")).toBeInTheDocument();
  expect(screen.getAllByText(/Places and materials · checked by the setup technician, 2026-10-06/)).toHaveLength(2);
});

it("SG-03: typing searches with q and shows matches", async () => {
  const { calls } = stub({
    "GET /api/stations/4/guide?q=cable": guide({ questions: [QUESTIONS[0]] }),
  });
  open();
  await screen.findByText("Where does a failed board go?");
  await userEvent.type(
    screen.getByLabelText("What the newcomer asks (words from the question or the answer)"),
    "cable",
  );
  await vi.waitFor(() => expect(screen.queryByText("Where does a failed board go?")).not.toBeInTheDocument());
  expect(calls.some((c) => c.path === "/api/stations/4/guide?q=cable")).toBe(true);
});

it("SG-03: no match shows Not in the binder and copies the text into the question box", async () => {
  stub({ "GET /api/stations/4/guide?q=zzz": guide({ questions: [] }), "GET /api/stations/4/guide?q=zzzz": guide({ questions: [] }) });
  open();
  const search = await screen.findByLabelText("What the newcomer asks (words from the question or the answer)");
  await userEvent.type(search, "zzz");
  expect(await screen.findByText("Not in the binder. Write the new question down below.")).toBeInTheDocument();
  const box = screen.getByLabelText("Question (no name, shift or time)");
  expect(box).toHaveValue("zzz");
  await userEvent.type(search, "z");
  await screen.findByText("Not in the binder. Write the new question down below.");
  await vi.waitFor(() => expect(box).toHaveValue("zzzz"));
  expect(screen.getByRole("button", { name: "Record the question" })).toBeEnabled();
});

it("SG-05: Record the question stays disabled while the question box is empty", async () => {
  stub();
  open();
  expect(await screen.findByRole("button", { name: "Record the question" })).toBeDisabled();
});

it("SG-12: the guide list has no language tabs and no translation labels", async () => {
  stub();
  open();
  await screen.findByText("Where are the cables?");
  expect(screen.queryByRole("tab")).not.toBeInTheDocument();
  expect(screen.queryByText(/translation\)/)).not.toBeInTheDocument();
  expect(screen.queryByText("Translation to come.")).not.toBeInTheDocument();
});

it("SG-13: a station with only English shows no language tabs", async () => {
  stub({ "GET /api/stations/4/guide": guide({}, [EN]) });
  open();
  await screen.findByText("Where are the cables?");
  expect(screen.queryByRole("tab")).not.toBeInTheDocument();
  expect(screen.getByText(/Station languages: English\./)).toBeInTheDocument();
});

it("SG-02: read-only roles see no action buttons", async () => {
  stub({
    "GET /api/session": meFor("santa"),
    "GET /api/stations/4/guide": guide({ can_write: false }),
  });
  open("santa");
  await screen.findByText("Where are the cables?");
  expect(screen.queryByRole("button", { name: "Record the question" })).not.toBeInTheDocument();
  expect(screen.queryByText("New question")).not.toBeInTheDocument();
  expect(screen.queryByRole("link", { name: /answer/i })).not.toBeInTheDocument();
});

it("SG-02: the writer sees answer links on open and answered questions", async () => {
  stub();
  open();
  await screen.findByText("Where are the cables?");
  expect(screen.getByRole("link", { name: "Enter the veteran's answer" })).toHaveAttribute("href", "/stations/4/guide/3");
  expect(screen.getAllByRole("link", { name: "Change the answer" })).toHaveLength(2);
});

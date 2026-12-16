import { screen, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { vi } from "vitest";
import type { GuideList, GuidePrintResult, GuideQuestion } from "@/lib/types";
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

const guide = (questions: GuideQuestion[]): GuideList => ({
  station: {
    id: 4,
    name: "Flashing",
    hall: { id: 1, name: "Electronics" },
    languages: LANGS,
    responsible_role: { id: "setup_technician", label: "Setup technician" },
  },
  can_write: true,
  total: questions.length,
  questions,
});

const printed: GuidePrintResult = {
  message: "The sheet and the new contents page are printed. Put them in the station's binder in place of the old ones.",
  sheets: [
    {
      question_id: 2,
      station_name: "Flashing",
      topic: "Places and materials",
      heading: "Where does a board go?",
      blocks: [
        { language: "en", language_name: "English", question: "Where does a board go?", answer: "In the grey drawer.", kind: "original" },
        { language: "pl", language_name: "Polski", question: "Gdzie idzie plytka?", answer: "W szarej szufladzie.", kind: "machine" },
      ],
      checked_by: "Setup technician",
      checked_at: "2026-12-12",
      printed_at: "2026-12-14T09:00:00Z",
    },
  ],
  contents: {
    station_name: "Flashing",
    groups: [{ topic: "Places and materials", items: [{ question: "Where does a board go?", translations: { pl: "Gdzie idzie plytka?" } }] }],
    printed_at: "2026-12-14T09:00:00Z",
  },
};

function stub(questions: GuideQuestion[], routes: Record<string, unknown> = {}) {
  return stubApi({
    "GET /api/session": meFor("hall_responsible"),
    "GET /api/nav": { waiting_cards: null, open_requests: null },
    "GET /api/stations/4/guide": guide(questions),
    ...routes,
  });
}

const open = () => renderAt("/stations/4/guide", { role: "hall_responsible" });

it("SG-07: Print the sheet renders sheet and contents in the print area and calls print", async () => {
  const print = vi.spyOn(window, "print").mockImplementation(() => {});
  const { calls } = stub([question(2, "closed", "Where does a board go?")], {
    "POST /api/guide/questions/2/print": printed,
  });
  open();
  await userEvent.click(await screen.findByRole("button", { name: "Print the sheet and contents" }));
  expect(await screen.findByText(printed.message)).toBeInTheDocument();
  expect(print).toHaveBeenCalledTimes(1);
  expect(calls.filter((c) => c.method === "POST")).toHaveLength(1);
  const area = document.getElementById("print-area") as HTMLElement;
  expect(within(area).getByRole("heading", { level: 1, name: "Where does a board go?" })).toBeInTheDocument();
  expect(within(area).getByText("(Polski, machine translation)")).toBeInTheDocument();
  expect(within(area).getByText(/Checked by: setup technician, 2026-12-12\. Printed 2026-12-14 09:00\./)).toBeInTheDocument();
  expect(within(area).getByRole("heading", { level: 1, name: "Station guide: Flashing" })).toBeInTheDocument();
  expect(within(area).getByText(/Contents printed 2026-12-14 09:00\. Replace the earlier contents page\./)).toBeInTheDocument();
  print.mockRestore();
});

it("SG-07: a refused print shows the alert and does not open the print dialog", async () => {
  const print = vi.spyOn(window, "print").mockImplementation(() => {});
  stub([question(2, "closed", "Where does a board go?")], {
    "POST /api/guide/questions/2/print": reply(409, { detail: "Only a closed question can be printed.", code: "QUESTION_NOT_CLOSED" }),
  });
  open();
  await userEvent.click(await screen.findByRole("button", { name: "Print the sheet and contents" }));
  expect(await screen.findByRole("alert")).toHaveTextContent("Only a closed question can be printed.");
  expect(print).not.toHaveBeenCalled();
  print.mockRestore();
});

it("SG-08: Print the whole binder disabled when nothing closed or printed", async () => {
  stub([question(1, "open", "Where is the tray kept?")]);
  open();
  expect(await screen.findByRole("button", { name: "Print the whole binder" })).toBeDisabled();
  expect(screen.getByRole("link", { name: "January binder review" })).toHaveAttribute("href", "/stations/4/guide/review");
});

it("SG-08: Print the whole binder prints and shows the message", async () => {
  const print = vi.spyOn(window, "print").mockImplementation(() => {});
  const message = "The whole binder is printed: the contents and every sheet. Replace the old binder.";
  stub([question(2, "closed", "Where does a board go?")], {
    "POST /api/stations/4/guide/print": { ...printed, message },
  });
  open();
  const button = await screen.findByRole("button", { name: "Print the whole binder" });
  expect(button).toBeEnabled();
  await userEvent.click(button);
  expect(await screen.findByText(message)).toBeInTheDocument();
  expect(print).toHaveBeenCalledTimes(1);
  print.mockRestore();
});

it("SG-12: a missing translation prints Translation to come. without the machine label", async () => {
  const print = vi.spyOn(window, "print").mockImplementation(() => {});
  const missing: GuidePrintResult = {
    ...printed,
    sheets: [
      {
        ...printed.sheets[0],
        blocks: [
          printed.sheets[0].blocks[0],
          { language: "pl", language_name: "Polski", question: "Translation to come.", answer: "Translation to come.", kind: "missing" },
        ],
      },
    ],
    contents: { ...printed.contents, groups: [{ topic: "Places and materials", items: [{ question: "Where does a board go?", translations: {} }] }] },
  };
  stub([question(2, "closed", "Where does a board go?")], { "POST /api/guide/questions/2/print": missing });
  open();
  await userEvent.click(await screen.findByRole("button", { name: "Print the sheet and contents" }));
  await screen.findByText(missing.message);
  const area = document.getElementById("print-area") as HTMLElement;
  expect(within(area).getAllByText("Translation to come.").length).toBeGreaterThan(0);
  expect(within(area).queryByText(/machine translation/)).not.toBeInTheDocument();
  print.mockRestore();
});

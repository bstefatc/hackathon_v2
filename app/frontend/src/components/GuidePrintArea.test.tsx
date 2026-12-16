import { act, render, screen, within } from "@testing-library/react";
import { GuidePrintArea, useGuidePrint } from "@/components/GuidePrintArea";
import type { GuidePrintResult } from "@/lib/types";

const JOB: GuidePrintResult = {
  message: "Printed.",
  contents: {
    station_name: "Soldering",
    printed_at: "2026-12-14T09:05:00Z",
    groups: [
      {
        topic: "Safety",
        items: [{ question: "Where is the fire blanket?", translations: { pl: "Gdzie jest koc gaśniczy?" } }],
      },
    ],
  },
  sheets: [
    {
      question_id: 7,
      station_name: "Soldering",
      topic: "Safety",
      heading: "Where is the fire blanket?",
      checked_by: "Hall Responsible",
      checked_at: "2026-12-10",
      printed_at: "2026-12-14T09:05:00Z",
      blocks: [
        { language: "en", language_name: "English", question: "Where is the fire blanket?", answer: "By the door.", kind: "original" },
        { language: "pl", language_name: "Polski", question: "Gdzie jest koc gaśniczy?", answer: "Przy drzwiach.", kind: "machine" },
        { language: "uk", language_name: "Українська", question: "Де ковдра?", answer: "By the door.", kind: "missing" },
      ],
    },
  ],
};

const pages = () => Array.from(document.querySelectorAll("#print-area > section.pb"));

it("SG-07: puts the contents page first or last", () => {
  const { rerender } = render(<GuidePrintArea job={JOB} contentsFirst />);
  expect(pages()).toHaveLength(2);
  expect(pages()[0]).toHaveTextContent("Station guide: Soldering");
  rerender(<GuidePrintArea job={JOB} contentsFirst={false} />);
  expect(pages()[1]).toHaveTextContent("Station guide: Soldering");
});

it("SG-07: the contents page lists questions with translations and its print time", () => {
  render(<GuidePrintArea job={JOB} contentsFirst />);
  const contents = pages()[0] as HTMLElement;
  expect(within(contents).getByRole("heading", { name: "Safety" })).toBeInTheDocument();
  expect(contents).toHaveTextContent("Gdzie jest koc gaśniczy?");
  expect(contents).toHaveTextContent("Contents printed 2026-12-14 09:05.");
});

it("SG-07: a sheet marks machine and missing translations and names who checked it", () => {
  render(<GuidePrintArea job={JOB} contentsFirst={false} />);
  const sheet = pages()[0] as HTMLElement;
  expect(sheet).toHaveTextContent("Soldering · Safety");
  expect(within(sheet).getByText("(Polski, machine translation)")).toBeInTheDocument();
  expect(within(sheet).getByText("(Українська)")).toBeInTheDocument();
  // The English question is the heading; only other languages repeat it.
  expect(within(sheet).getAllByText("Where is the fire blanket?")).toHaveLength(1);
  expect(within(sheet).getByText("Де ковдра?")).toBeInTheDocument();
  expect(sheet).toHaveTextContent("Checked by: hall responsible, 2026-12-10. Printed 2026-12-14 09:05.");
});

describe("useGuidePrint", () => {
  let hook: ReturnType<typeof useGuidePrint>;
  function Host() {
    hook = useGuidePrint();
    return <div data-testid="host">{hook.area}</div>;
  }

  it("renders nothing until a job runs", () => {
    render(<Host />);
    expect(document.getElementById("print-area")).toBeNull();
  });

  it("renders the area before opening the print dialog and returns the result", async () => {
    render(<Host />);
    let seenAtPrint: HTMLElement | null = null;
    vi.mocked(window.print).mockImplementation(() => {
      seenAtPrint = document.getElementById("print-area");
    });
    let result: GuidePrintResult | undefined;
    await act(async () => {
      result = await hook.run(() => Promise.resolve(JOB), true);
    });
    expect(result).toBe(JOB);
    expect(window.print).toHaveBeenCalledTimes(1);
    expect(seenAtPrint).not.toBeNull();
    expect(pages()[0]).toHaveTextContent("Station guide: Soldering");
    expect(screen.getByTestId("host")).toContainElement(document.getElementById("print-area"));
  });

  it("does not print when the call fails", async () => {
    render(<Host />);
    await act(async () => {
      await expect(hook.run(() => Promise.reject(new Error("no")))).rejects.toThrow("no");
    });
    expect(window.print).not.toHaveBeenCalled();
    expect(document.getElementById("print-area")).toBeNull();
  });
});

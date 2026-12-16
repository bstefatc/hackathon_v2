import { render, screen } from "@testing-library/react";
import PrintArea from "@/components/PrintArea";
import type { PrintPayload } from "@/lib/types";

const payload: PrintPayload = {
  code: "K-014",
  title: "Solder the connector",
  steps: ["Check the marking", "Solder it", "Call the responsible"],
  language: "en",
  language_name: "English",
  machine: false,
  board_code: "EL-01",
  station_name: "Soldering",
  revision: 2,
  printed_at: "2026-12-14T09:00:00Z",
};

it("R1-25: print area shows title, code line, steps and foot with print date", () => {
  const { container } = render(<PrintArea payload={payload} />);
  expect(container.querySelector("#print-area")).not.toBeNull();
  expect(screen.getByRole("heading", { level: 1, name: "Solder the connector" })).toBeInTheDocument();
  expect(screen.getByText("K-014 · EL-01 · Soldering · Revision 2")).toBeInTheDocument();
  expect(screen.getAllByRole("listitem").map((li) => li.textContent)).toEqual(payload.steps);
  expect(
    screen.getByText(
      "Printed 2026-12-14 09:00. It hangs until a new revision arrives. Take the old card down and throw it away.",
    ),
  ).toBeInTheDocument();
  expect(screen.queryByText(/Machine translation/)).toBeNull();
});

it("R1-24: machine-translated print adds the not-checked line", () => {
  render(<PrintArea payload={{ ...payload, language: "fr", machine: true }} />);
  expect(screen.getByText("Machine translation (not checked by a reader)")).toBeInTheDocument();
});

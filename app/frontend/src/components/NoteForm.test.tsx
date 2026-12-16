import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import NoteForm from "@/components/NoteForm";
import { reply, stubApi } from "@/test/fetchStub";

const ROUTE = "POST /api/stations/3/cards/K-015/notes";
const field = () => screen.getByLabelText("What happened, or nearly happened");

it("names the reading role in lower case", () => {
  render(<NoteForm stationId={3} code="K-015" role="Setup technician" />);
  expect(screen.getByText(/Only the setup technician reads it/)).toBeInTheDocument();
});

it("says nobody reads it when no responsible is assigned", () => {
  render(<NoteForm stationId={3} code="K-015" role={null} />);
  expect(screen.getByText("nobody: no responsible is assigned")).toBeInTheDocument();
});

it("R1-32: sends the text, clears it and thanks the writer", async () => {
  const { calls } = stubApi({ [ROUTE]: { id: 1, month: "2026-12" } });
  render(<NoteForm stationId={3} code="K-015" role="Setup technician" />);
  await userEvent.type(field(), "Iron left on");
  await userEvent.click(screen.getByRole("button", { name: "Leave a note" }));
  expect(await screen.findByText("Note left. Thank you.")).toBeInTheDocument();
  expect(field()).toHaveValue("");
  expect(calls[0].body).toEqual({ text: "Iron left on" });
});

it("R1-32: a refusal shows the API's reason and keeps the typed text", async () => {
  stubApi({ [ROUTE]: reply(422, { detail: "Write what happened.", code: "EMPTY_NOTE" }) });
  render(<NoteForm stationId={3} code="K-015" role="Setup technician" />);
  await userEvent.type(field(), "x");
  await userEvent.click(screen.getByRole("button", { name: "Leave a note" }));
  expect(await screen.findByText("Write what happened.")).toBeInTheDocument();
  expect(field()).toHaveValue("x");
  expect(screen.queryByText("Note left. Thank you.")).not.toBeInTheDocument();
});

it("shows the network message when the server cannot be reached", async () => {
  vi.stubGlobal("fetch", vi.fn().mockRejectedValue(new TypeError("offline")));
  render(<NoteForm stationId={3} code="K-015" role="Setup technician" />);
  await userEvent.type(field(), "x");
  await userEvent.click(screen.getByRole("button", { name: "Leave a note" }));
  expect(await screen.findByText("Could not reach the server.")).toBeInTheDocument();
  expect(field()).toHaveValue("x");
});

it("clears an earlier thank-you when the next note fails", async () => {
  let fail = false;
  stubApi({ [ROUTE]: () => (fail ? reply(500, { detail: "Down.", code: "ERR" }) : { id: 1, month: "2026-12" }) });
  render(<NoteForm stationId={3} code="K-015" role="Setup technician" />);
  await userEvent.type(field(), "a");
  await userEvent.click(screen.getByRole("button", { name: "Leave a note" }));
  await screen.findByText("Note left. Thank you.");
  fail = true;
  await userEvent.type(field(), "b");
  await userEvent.click(screen.getByRole("button", { name: "Leave a note" }));
  await screen.findByText("Down.");
  await waitFor(() => expect(screen.queryByText("Note left. Thank you.")).not.toBeInTheDocument());
});

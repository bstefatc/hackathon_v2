import { screen, waitFor, within } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { reply, stubApi } from "@/test/fetchStub";
import { meFor } from "@/test/fixtures";
import { renderAt } from "@/test/render";
import type { QuestionnaireView } from "@/lib/types";

const view = (answers: number | null): QuestionnaireView => ({
  halls: [
    { id: 1, name: "Electronics", stations: [{ id: 1, name: "Board intake" }, { id: 3, name: "Soldering" }] },
    { id: 2, name: "Woodcraft", stations: [{ id: 14, name: "Cutting" }] },
  ],
  languages: [
    { code: "en", name: "English" },
    { code: "pl", name: "Polski" },
    { code: "uk", name: "Українська" },
    { code: "fr", name: "Français" },
  ],
  answers,
});

function stub(role: string, answers: number | null, extra: Record<string, unknown> = {}) {
  return stubApi({
    "GET /api/session": meFor(role),
    "GET /api/nav": { waiting_cards: null, open_requests: null },
    "GET /api/questionnaire": view(answers),
    ...extra,
  });
}

const open = async (role = "seasonal_elf") => {
  renderAt("/questionnaire", { role });
  await screen.findByLabelText("Hall you have most experience in");
};

async function fillBasics(user: ReturnType<typeof userEvent.setup>) {
  await user.selectOptions(screen.getByLabelText("Hall you have most experience in"), "Electronics");
  await user.selectOptions(screen.getByLabelText("Station you have most experience with"), "Soldering");
  await user.type(screen.getByLabelText("Years of experience at that station"), "4");
  await user.selectOptions(screen.getByLabelText("Language you read best"), "Polski");
}

it("R1-41: the station list depends on the hall and resets when the hall changes", async () => {
  stub("seasonal_elf", null);
  const user = userEvent.setup();
  await open();
  const station = screen.getByLabelText("Station you have most experience with");
  expect(station).toBeDisabled();
  expect(within(station).getByText("choose a hall first")).toBeInTheDocument();
  await user.selectOptions(screen.getByLabelText("Hall you have most experience in"), "Electronics");
  expect(station).toBeEnabled();
  expect(within(station).getByRole("option", { name: "Soldering" })).toBeInTheDocument();
  await user.selectOptions(station, "Soldering");
  await user.selectOptions(screen.getByLabelText("Hall you have most experience in"), "Woodcraft");
  expect(station).toHaveValue("");
  expect(within(station).queryByRole("option", { name: "Soldering" })).toBeNull();
  expect(within(station).getByRole("option", { name: "Cutting" })).toBeInTheDocument();
});

it("R1-41: client check Choose the hall you have most experience in.", async () => {
  const { calls } = stub("seasonal_elf", null);
  const user = userEvent.setup();
  await open();
  await user.click(screen.getByRole("button", { name: "Send" }));
  expect(await screen.findByRole("alert")).toHaveTextContent("Choose the hall you have most experience in.");
  await user.selectOptions(screen.getByLabelText("Hall you have most experience in"), "Electronics");
  await user.click(screen.getByRole("button", { name: "Send" }));
  expect(await screen.findByRole("alert")).toHaveTextContent("Choose the station you have most experience with.");
  expect(calls.filter((c) => c.method === "POST")).toHaveLength(0);
});

it("R1-56: By email shows only the Email field and focuses it", async () => {
  stub("seasonal_elf", null);
  const user = userEvent.setup();
  await open();
  expect(screen.queryByLabelText("Email")).toBeNull();
  expect(screen.queryByLabelText("Postal address")).toBeNull();
  await user.click(screen.getByLabelText("By email"));
  const email = screen.getByLabelText("Email");
  expect(email).toHaveAttribute("placeholder", "elf@npe.example");
  await waitFor(() => expect(email).toHaveFocus());
  expect(screen.queryByLabelText("Postal address")).toBeNull();
});

it("R1-56: By post shows only the Postal address field", async () => {
  stub("seasonal_elf", null);
  const user = userEvent.setup();
  await open();
  await user.click(screen.getByLabelText("By post"));
  const address = screen.getByLabelText("Postal address");
  expect(address).toHaveAttribute("placeholder", "House, street, village, postcode");
  await waitFor(() => expect(address).toHaveFocus());
  expect(screen.queryByLabelText("Email")).toBeNull();
  expect(screen.getByRole("group", { name: "How should your working details reach you?" })).toBeInTheDocument();
});

it("R1-52: the contact note follows the choice and describes the field", async () => {
  stub("seasonal_elf", null);
  const user = userEvent.setup();
  await open();
  const note = () => document.getElementById("q-contact-why")!;
  expect(note()).toHaveTextContent("Your email or postal address is very important");
  expect(note()).toHaveTextContent("Choose email if you read one; choose post if you do not.");
  await user.click(screen.getByLabelText("By email"));
  expect(note()).toHaveTextContent("Your email is very important");
  expect(note()).toHaveTextContent("Write an email you read, and check it for mistakes.");
  expect(screen.getByLabelText("Email")).toHaveAttribute("aria-describedby", "q-contact-why");
  await user.click(screen.getByLabelText("By post"));
  expect(note()).toHaveTextContent("Your postal address is very important");
  expect(note()).toHaveTextContent("Write the full address where you will be before the season");
  expect(screen.getByLabelText("Postal address")).toHaveAttribute("aria-describedby", "q-contact-why");
});

it("R1-56: only the chosen contact field is sent", async () => {
  const { calls } = stub("seasonal_elf", null, { "POST /api/questionnaire": reply(201, { code: "ELF-3185", contact_by: "post" }) });
  const user = userEvent.setup();
  await open();
  await fillBasics(user);
  await user.click(screen.getByLabelText("By email"));
  await user.type(screen.getByLabelText("Email"), "elf@npe.example");
  await user.click(screen.getByLabelText("By post"));
  await user.type(screen.getByLabelText("Postal address"), "4 Main street, Elfvale 99");
  await user.selectOptions(screen.getByLabelText("Preferred station this season (optional)"), "Cutting");
  await user.click(screen.getByRole("button", { name: "Send" }));
  await screen.findByText(/Thank you/);
  const post = calls.find((c) => c.method === "POST")!;
  expect(post.body).toEqual({
    experience_station_id: 3,
    years: "4",
    language: "pl",
    contact_by: "post",
    postal_address: "4 Main street, Elfvale 99",
    preferred_station_id: 14,
  });
});

it("R1-41: an API refusal shows the alert and keeps the values", async () => {
  stub("seasonal_elf", null, {
    "POST /api/questionnaire": reply(422, { detail: "Write a valid email, like elf@npe.example.", code: "EMAIL_INVALID" }),
  });
  const user = userEvent.setup();
  await open();
  await fillBasics(user);
  await user.click(screen.getByLabelText("By email"));
  await user.type(screen.getByLabelText("Email"), "nope");
  await user.click(screen.getByRole("button", { name: "Send" }));
  expect(await screen.findByRole("alert")).toHaveTextContent("Write a valid email, like elf@npe.example.");
  expect(screen.getByLabelText("Email")).toHaveValue("nope");
  expect(screen.getByLabelText("Years of experience at that station")).toHaveValue("4");
  expect(screen.getByLabelText("Station you have most experience with")).toHaveValue("3");
  expect(screen.getByLabelText("Language you read best")).toHaveValue("pl");
});

it("R1-52: success shows the worker code and the way chosen, and empties the form", async () => {
  stub("seasonal_elf", null, { "POST /api/questionnaire": reply(201, { code: "ELF-3185", contact_by: "email" }) });
  const user = userEvent.setup();
  await open();
  await fillBasics(user);
  await user.click(screen.getByLabelText("By email"));
  await user.type(screen.getByLabelText("Email"), "elf@npe.example");
  await user.click(screen.getByRole("button", { name: "Send" }));
  const thanks = await screen.findByRole("status");
  expect(thanks).toHaveTextContent("Thank you. Your worker code is ELF-3185.");
  expect(thanks).toHaveTextContent("You will receive your working details by email a few days before the season starts.");
  expect(screen.getByLabelText("Hall you have most experience in")).toHaveValue("");
  expect(screen.getByLabelText("Years of experience at that station")).toHaveValue("");
  expect(screen.getByLabelText("By email")).not.toBeChecked();
  expect(screen.queryByLabelText("Email")).toBeNull();
});

it("R1-44: Santa sees Answers so far with 1 elf has / n elves have", async () => {
  stub("santa", 0);
  await open("santa");
  expect(screen.getByRole("heading", { name: "Answers so far" })).toBeInTheDocument();
  expect(screen.getByText(/^0 elves have filled in the questionnaire\./)).toBeInTheDocument();
  expect(screen.getByText(/Each answer is a free elf until a station's responsible selects them for a position\.$/)).toBeInTheDocument();
});

it("R1-44: Santa's count reads 1 elf has", async () => {
  stub("santa", 1);
  await open("santa");
  expect(screen.getByText(/^1 elf has filled in the questionnaire\./)).toBeInTheDocument();
});

it("R1-44: the seasonal elf sees no count", async () => {
  stub("seasonal_elf", null);
  await open();
  expect(screen.queryByText("Answers so far")).toBeNull();
  expect(screen.queryByText(/filled in the questionnaire/)).toBeNull();
});

it("R1-45: the email is never shown back after sending", async () => {
  stub("santa", 1, { "POST /api/questionnaire": reply(201, { code: "ELF-3185", contact_by: "email" }) });
  const user = userEvent.setup();
  await open("santa");
  await fillBasics(user);
  await user.click(screen.getByLabelText("By email"));
  await user.type(screen.getByLabelText("Email"), "secret.elf@npe.example");
  await user.click(screen.getByRole("button", { name: "Send" }));
  await screen.findByText(/Thank you/);
  expect(document.body.textContent).not.toContain("secret.elf@npe.example");
  expect(screen.queryByDisplayValue("secret.elf@npe.example")).toBeNull();
});

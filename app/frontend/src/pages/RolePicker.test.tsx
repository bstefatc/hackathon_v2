import { screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { getToken } from "@/lib/api";
import { reply, stubApi } from "@/test/fetchStub";
import { ROLES, meFor } from "@/test/fixtures";
import { renderAt } from "@/test/render";

it("R1-38: five roles in picker order with their can text", async () => {
  stubApi({ "GET /api/roles": ROLES });
  renderAt("/");
  expect(await screen.findByRole("button", { name: /Santa/ })).toBeInTheDocument();
  const buttons = screen.getAllByRole("button");
  expect(buttons).toHaveLength(5);
  ROLES.forEach((role, i) => {
    expect(buttons[i]).toHaveTextContent(role.label);
    expect(buttons[i]).toHaveTextContent(role.can);
  });
  expect(screen.getByRole("heading", { name: "Working as" })).toBeInTheDocument();
  expect(screen.queryByRole("textbox")).toBeNull();
  expect(screen.queryByLabelText(/name/i)).toBeNull();
});

it("R1-37: a route without a session shows the role picker", async () => {
  stubApi({ "GET /api/roles": ROLES });
  renderAt("/halls");
  expect(await screen.findByRole("heading", { name: "Working as" })).toBeInTheDocument();
  expect(await screen.findByRole("button", { name: /Seasonal elf/ })).toBeInTheDocument();
});

it("R1-18: picking a role posts only role_id and stores the token", async () => {
  const { calls } = stubApi({
    "GET /api/roles": ROLES,
    "POST /api/session": { token: "tok-santa", role: meFor("santa") },
    "GET /api/nav": { waiting_cards: 6, open_requests: 4 },
  });
  renderAt("/");
  await userEvent.click(await screen.findByRole("button", { name: /Santa/ }));
  await waitFor(() => expect(getToken()).toBe("tok-santa"));
  const post = calls.find((c) => c.method === "POST" && c.path === "/api/session");
  expect(post?.body).toEqual({ role_id: "santa" });
  expect(await screen.findByRole("navigation", { name: "Main" })).toBeInTheDocument();
});

it("R1-17: shows the roles error alert when loading fails", async () => {
  stubApi({ "GET /api/roles": reply(500, { detail: "Something went wrong.", code: "INTERNAL_ERROR" }) });
  renderAt("/");
  expect(await screen.findByRole("alert")).toHaveTextContent("Could not load the roles. Reload the page.");
});

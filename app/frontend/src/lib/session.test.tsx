import { act, render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { getToken, request, setToken } from "@/lib/api";
import { SessionProvider, useSession } from "@/lib/session";
import { meFor } from "@/test/fixtures";
import { reply, stubApi } from "@/test/fetchStub";

function Probe() {
  const { status, me, pick, logout } = useSession();
  return (
    <div>
      <p data-testid="status">{status}</p>
      <p data-testid="me">{me?.id ?? "none"}</p>
      <button onClick={() => pick("santa")}>pick</button>
      <button onClick={() => logout()}>logout</button>
    </div>
  );
}

const renderProbe = () =>
  render(
    <SessionProvider>
      <Probe />
    </SessionProvider>,
  );

it("starts anonymous without a token and makes no call", () => {
  const { calls } = stubApi({});
  renderProbe();
  expect(screen.getByTestId("status")).toHaveTextContent("anonymous");
  expect(calls).toHaveLength(0);
});

it("loads the role for a stored token", async () => {
  setToken("t");
  stubApi({ "GET /api/session": meFor("santa") });
  renderProbe();
  expect(screen.getByTestId("status")).toHaveTextContent("loading");
  await waitFor(() => expect(screen.getByTestId("status")).toHaveTextContent("ready"));
  expect(screen.getByTestId("me")).toHaveTextContent("santa");
});

it("forgets a stored token the API refuses", async () => {
  setToken("stale");
  stubApi({ "GET /api/session": reply(401, { detail: "Gone.", code: "UNAUTHORIZED" }) });
  renderProbe();
  await waitFor(() => expect(screen.getByTestId("status")).toHaveTextContent("anonymous"));
  expect(getToken()).toBeNull();
});

it("pick creates a session and stores its token", async () => {
  const { calls } = stubApi({ "POST /api/session": { token: "new", role: meFor("santa") } });
  renderProbe();
  await userEvent.click(screen.getByText("pick"));
  await waitFor(() => expect(screen.getByTestId("status")).toHaveTextContent("ready"));
  expect(getToken()).toBe("new");
  expect(calls[0].body).toEqual({ role_id: "santa" });
});

it("logout forgets the token even when the call fails", async () => {
  setToken("t");
  stubApi({
    "GET /api/session": meFor("santa"),
    "DELETE /api/session": reply(500, { detail: "Down.", code: "ERR" }),
  });
  renderProbe();
  await waitFor(() => expect(screen.getByTestId("status")).toHaveTextContent("ready"));
  await userEvent.click(screen.getByText("logout"));
  await waitFor(() => expect(screen.getByTestId("status")).toHaveTextContent("anonymous"));
  expect(screen.getByTestId("me")).toHaveTextContent("none");
  expect(getToken()).toBeNull();
});

it("any 401 from the API ends the session", async () => {
  setToken("t");
  stubApi({
    "GET /api/session": meFor("santa"),
    "GET /api/halls": reply(401, { detail: "Expired.", code: "UNAUTHORIZED" }),
  });
  renderProbe();
  await waitFor(() => expect(screen.getByTestId("status")).toHaveTextContent("ready"));
  await act(async () => {
    await request("GET", "/api/halls").catch(() => undefined);
  });
  expect(screen.getByTestId("status")).toHaveTextContent("anonymous");
  expect(getToken()).toBeNull();
});

it("useSession throws outside a provider", () => {
  const spy = vi.spyOn(console, "error").mockImplementation(() => undefined);
  expect(() => render(<Probe />)).toThrow("useSession needs a SessionProvider");
  spy.mockRestore();
});

import { render } from "@testing-library/react";
import { MemoryRouter } from "react-router-dom";
import { AppRoutes, ROUTER_FUTURE } from "@/App";
import { setToken } from "@/lib/api";
import { SessionProvider } from "@/lib/session";

/**
 * Renders the whole app at `path`. With `role` a token is already stored, so the test must stub
 * `GET /api/session` (use `meFor(role)`); without it the visitor has no session.
 */
export function renderAt(path: string, options: { role?: string | null } = {}) {
  if (options.role) setToken("test-token");
  return render(
    <MemoryRouter initialEntries={[path]} future={ROUTER_FUTURE}>
      <SessionProvider>
        <AppRoutes />
      </SessionProvider>
    </MemoryRouter>,
  );
}

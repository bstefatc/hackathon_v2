import { createContext, useCallback, useContext, useEffect, useMemo, useState, type ReactNode } from "react";
import { createSession, deleteSession, getMe, getToken, setToken, setUnauthorizedHandler } from "./api";
import type { Me } from "./types";

type Status = "loading" | "anonymous" | "ready";

interface SessionValue {
  status: Status;
  me: Me | null;
  /** Creates a session for the role, stores the token and returns the role (with its landing route). */
  pick: (roleId: string) => Promise<Me>;
  /** Ends the session (DELETE), forgets the token even when the call fails, and shows the picker (R1-39). */
  logout: () => Promise<void>;
}

const SessionContext = createContext<SessionValue | null>(null);

export function SessionProvider({ children }: { children: ReactNode }) {
  const [status, setStatus] = useState<Status>(() => (getToken() ? "loading" : "anonymous"));
  const [me, setMe] = useState<Me | null>(null);

  const clear = useCallback(() => {
    setToken(null);
    setMe(null);
    setStatus("anonymous");
  }, []);

  useEffect(() => {
    setUnauthorizedHandler(clear);
    let live = true;
    if (getToken()) {
      getMe()
        .then((role) => {
          if (!live) return;
          setMe(role);
          setStatus("ready");
        })
        .catch(() => {
          if (live) clear();
        });
    }
    return () => {
      live = false;
      setUnauthorizedHandler(null);
    };
  }, [clear]);

  const pick = useCallback(async (roleId: string) => {
    const created = await createSession(roleId);
    setToken(created.token);
    setMe(created.role);
    setStatus("ready");
    return created.role;
  }, []);

  const logout = useCallback(async () => {
    try {
      await deleteSession();
    } catch {
      // an unknown or already ended session is fine: the token is forgotten either way
    }
    clear();
  }, [clear]);

  const value = useMemo(() => ({ status, me, pick, logout }), [status, me, pick, logout]);
  return <SessionContext.Provider value={value}>{children}</SessionContext.Provider>;
}

export function useSession(): SessionValue {
  const value = useContext(SessionContext);
  if (!value) throw new Error("useSession needs a SessionProvider");
  return value;
}

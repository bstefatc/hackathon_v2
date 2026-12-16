import type { ReactNode } from "react";
import { Navigate, useParams } from "react-router-dom";
import { canOpen, type RouteKey } from "@/lib/roles";
import { useSession } from "@/lib/session";

/** Wraps a route: a role that may not open it is sent to its landing route. */
export default function RequireRole({ route, children }: { route: RouteKey; children: ReactNode }) {
  const { me } = useSession();
  const { hallId } = useParams();
  if (!me) return null;
  const params = { hallId: hallId === undefined ? undefined : Number(hallId) };
  if (!canOpen(me, route, params)) return <Navigate to={me.landing} replace />;
  return <>{children}</>;
}

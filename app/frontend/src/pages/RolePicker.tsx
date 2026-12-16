import { useEffect, useRef, useState } from "react";
import { Navigate } from "react-router-dom";
import ErrorAlert from "@/components/ErrorAlert";
import { Alert } from "@/components/ui/alert";
import { Button } from "@/components/ui/button";
import { Card } from "@/components/ui/card";
import { Skeleton } from "@/components/ui/skeleton";
import { getRoles } from "@/lib/api";
import { useSession } from "@/lib/session";
import type { Role } from "@/lib/types";
import { usePageTitle } from "@/lib/utils";

type Load = { kind: "loading" } | { kind: "error" } | { kind: "ready"; roles: Role[] };

/** The first screen: pick a role. No sign-in, no name. */
export default function RolePicker() {
  usePageTitle("Working as");
  const { status, me, pick } = useSession();
  const [load, setLoad] = useState<Load>({ kind: "loading" });
  const [pending, setPending] = useState(false);
  const [error, setError] = useState("");
  const heading = useRef<HTMLHeadingElement>(null);

  useEffect(() => {
    heading.current?.focus();
    getRoles()
      .then((roles) => setLoad({ kind: "ready", roles }))
      .catch(() => setLoad({ kind: "error" }));
  }, []);

  if (status === "ready" && me) return <Navigate to={me.landing} replace />;

  async function choose(roleId: string) {
    setPending(true);
    setError("");
    try {
      await pick(roleId);
    } catch (e) {
      setError(e instanceof Error ? e.message : "Could not start the session.");
      setPending(false);
    }
  }

  return (
    <div className="flex min-h-screen items-center justify-center p-4">
      <Card className="w-full max-w-[760px] bg-background p-6 shadow-lg sm:p-[30px]">
        <p className="font-serif text-2xl font-bold text-brand">Station cards</p>
        <p className="mb-4 text-sm text-coral">North Pole Enterprises · Workshops</p>
        <h1 ref={heading} tabIndex={-1} className="mb-2 font-serif text-3xl font-semibold text-brand outline-none">
          Working as
        </h1>
        <p className="mb-4 text-muted-foreground">
          Pick a role. There is no sign-in and no name: the role decides what you see and do.
        </p>
        {load.kind === "error" && <ErrorAlert message="Could not load the roles. Reload the page." />}
        {load.kind === "loading" && (
          <div className="grid gap-3 md:grid-cols-2">
            {Array.from({ length: 8 }, (_, i) => (
              <Skeleton key={i} className="h-[72px]" />
            ))}
          </div>
        )}
        {load.kind === "ready" && (
          <div className="grid gap-3 md:grid-cols-2">
            {load.roles.map((role) => (
              <Button
                key={role.id}
                variant="outline"
                disabled={pending}
                onClick={() => choose(role.id)}
                className="h-auto w-full flex-col items-start rounded-lg px-4 py-3 text-left"
              >
                <span className="font-bold">{role.label}</span>
                <span className="text-sm font-normal text-muted-foreground">{role.can}</span>
              </Button>
            ))}
          </div>
        )}
        {error && (
          <Alert variant="destructive" className="mt-4">
            {error}
          </Alert>
        )}
      </Card>
    </div>
  );
}

import { useEffect, useRef, useState } from "react";
import { Link, NavLink, Navigate, Outlet, useLocation } from "react-router-dom";
import { Skeleton } from "@/components/ui/skeleton";
import { Button } from "@/components/ui/button";
import { getNav } from "@/lib/api";
import { tabsFor } from "@/lib/roles";
import { useSession } from "@/lib/session";
import type { Nav } from "@/lib/types";
import { cn } from "@/lib/utils";

/** Header (brand, tabs by role, "Working as"), the routed screen, and the footer. */
export default function Shell() {
  const { status, me, logout } = useSession();
  const location = useLocation();
  const [nav, setNav] = useState<Nav | null>(null);
  const mainRef = useRef<HTMLElement>(null);
  const roleId = me?.id;

  useEffect(() => {
    if (!roleId) return;
    getNav().then(setNav).catch(() => setNav(null));
  }, [roleId, location.pathname]);

  useEffect(() => {
    mainRef.current?.focus();
  }, [location.pathname]);

  if (status === "loading") {
    return (
      <div className="min-h-screen p-6">
        <Skeleton className="mx-auto h-64 max-w-[1120px]" />
      </div>
    );
  }
  if (!me) return <Navigate to="/" replace />;

  return (
    <div className="min-h-screen text-on-night">
      <header className="mx-auto flex max-w-[1120px] flex-wrap items-end justify-between gap-4 px-4 py-5">
        <Link to={me.landing} className="block">
          <span className="block font-serif text-3xl font-bold text-on-night">Station cards</span>
          <span className="block text-sm text-coral">North Pole Enterprises · Workshops</span>
        </Link>
        <nav aria-label="Main" className="flex flex-wrap gap-2">
          {tabsFor(me).map((tab) => {
            const count = tab.count && nav ? nav[tab.count] : null;
            return (
              <NavLink
                key={tab.to}
                to={tab.to}
                className={({ isActive }) =>
                  cn(
                    "rounded-full px-4 py-2 text-base font-semibold",
                    isActive ? "bg-background text-foreground" : "text-on-night hover:bg-white/10",
                  )
                }
              >
                {tab.label}
                {count ? ` (${count})` : ""}
              </NavLink>
            );
          })}
        </nav>
        <div className="min-w-[220px]">
          <p className="text-sm text-on-night">
            Working as <b className="text-base">{me.label}</b>
          </p>
          <p className="mt-1 text-sm text-muted-on-night">{me.can}</p>
          <Button variant="outline" className="mt-2 border-on-night/60 text-on-night hover:bg-white/10" onClick={() => void logout()}>
            Log out
          </Button>
        </div>
      </header>
      <main
        ref={mainRef}
        tabIndex={-1}
        className="mx-auto max-w-[1120px] rounded-lg bg-background p-4 text-foreground shadow-lg sm:p-[30px]"
      >
        <Outlet />
      </main>
      <footer className="mx-auto max-w-[1120px] px-4 py-5 text-sm text-muted-on-night">
        Prototype. All data is invented for the demo.
      </footer>
    </div>
  );
}

import { useCallback, useEffect, useState } from "react";
import { Link, Navigate, useParams } from "react-router-dom";
import Bell from "@/components/Bell";
import Crumbs from "@/components/Crumbs";
import ErrorAlert from "@/components/ErrorAlert";
import { Card } from "@/components/ui/card";
import { Skeleton } from "@/components/ui/skeleton";
import { ApiError, getHall } from "@/lib/api";
import { canOpen } from "@/lib/roles";
import { useSession } from "@/lib/session";
import { plural } from "@/lib/text";
import type { HallDetail } from "@/lib/types";
import { usePageTitle } from "@/lib/utils";

export default function Hall() {
  const { me } = useSession();
  const hallId = Number(useParams().hallId);
  const [hall, setHall] = useState<HallDetail | null>(null);
  const [failed, setFailed] = useState(false);
  const [forbidden, setForbidden] = useState(false);
  usePageTitle(hall?.name ?? "Hall");

  const load = useCallback(() => {
    setFailed(false);
    getHall(hallId).then(setHall, (error) => {
      if (error instanceof ApiError && error.status === 403) setForbidden(true);
      else setFailed(true);
    });
  }, [hallId]);
  useEffect(load, [load]);

  if (forbidden && me) return <Navigate to={me.landing} replace />;
  const crumbs = [
    ...(me && canOpen(me, "halls") ? [{ label: "Halls", to: "/halls" }] : [{ label: "Halls" }]),
    { label: hall?.name ?? "…", to: `/halls/${hallId}` },
    { label: "Stations" },
  ];

  return (
    <div>
      <Crumbs items={crumbs} />
      {failed ? (
        <ErrorAlert message="Could not load the hall." onRetry={load} />
      ) : hall === null ? (
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3" aria-busy="true">
          {[1, 2, 3].map((n) => (
            <Skeleton key={n} className="h-36" />
          ))}
        </div>
      ) : hall.stations.length === 0 ? (
        <p>No stations.</p>
      ) : (
        <ul className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {hall.stations.map((s) => (
            <li key={s.id}>
              <Card className="relative h-full space-y-1 p-5">
                <div className="absolute right-3 top-3 flex gap-2">
                  <Bell kind="red" count={s.cards_not_current} />
                  <Bell kind="yellow" count={s.open_questions} />
                </div>
                <h2 className="mr-[84px] font-serif text-xl font-semibold">{s.name}</h2>
                <p className="flex flex-wrap gap-x-4">
                  <Link className="underline underline-offset-4" to={`/stations/${s.id}/positions`}>
                    Positions: {s.positions_filled} of {s.positions_total} filled
                  </Link>
                  <Link className="underline underline-offset-4" to={`/stations/${s.id}/cards`}>
                    Cards: {s.card_count}
                  </Link>
                </p>
                {s.responsible_role ? (
                  <p>Responsible: {s.responsible_role.label.toLowerCase()}</p>
                ) : (
                  <p className="font-bold text-destructive">No responsible assigned</p>
                )}
                <p>
                  <Link className="underline underline-offset-4" to={`/stations/${s.id}/guide`}>
                    Station guide: {plural("sheet", s.printed_sheets)}
                    {s.open_questions > 0 && ` · ${plural("open question", s.open_questions)}`}
                  </Link>
                </p>
                {s.can_read_notes && (
                  <p>
                    <Link className="underline underline-offset-4" to={`/stations/${s.id}/notes`}>
                      Near-miss notes
                    </Link>
                  </p>
                )}
              </Card>
            </li>
          ))}
        </ul>
      )}
      <p className="mt-6 text-sm text-muted-foreground">
        A red bell on a station: cards under a STOP card, or paper cards to replace · A yellow bell: open questions in
        the station guide
      </p>
    </div>
  );
}

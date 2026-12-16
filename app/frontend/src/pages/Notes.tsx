import { useCallback, useEffect, useState } from "react";
import { Link, Navigate, useParams } from "react-router-dom";
import Crumbs from "@/components/Crumbs";
import ErrorAlert from "@/components/ErrorAlert";
import { Alert } from "@/components/ui/alert";
import { Button } from "@/components/ui/button";
import { Skeleton } from "@/components/ui/skeleton";
import { ApiError, getNotes, getStation, markNoteHandled } from "@/lib/api";
import { canOpen } from "@/lib/roles";
import { useSession } from "@/lib/session";
import type { NotesList, StationDetail } from "@/lib/types";
import { usePageTitle } from "@/lib/utils";

/** R1-32, D-33: the station's role reads and closes notes; a station with no role shows a notice. */
export default function Notes() {
  const { me } = useSession();
  const stationId = Number(useParams().stationId);
  const [station, setStation] = useState<StationDetail | null>(null);
  const [data, setData] = useState<NotesList | null>(null);
  const [failed, setFailed] = useState(false);
  const [away, setAway] = useState(false);
  const [flash, setFlash] = useState<string | null>(null);
  usePageTitle("Near-miss notes");

  const fail = useCallback((error: unknown) => {
    if (error instanceof ApiError && error.status === 403) setAway(true);
    else setFailed(true);
  }, []);

  const load = useCallback(() => {
    setFailed(false);
    getStation(stationId).then((s) => {
      setStation(s);
      if (s.responsible_role === null) return;
      getNotes(stationId).then(setData, fail);
    }, fail);
  }, [stationId, me, fail]);
  useEffect(load, [load]);

  if (away && me) return <Navigate to={me.landing} replace />;

  const handle = async (id: number) => {
    try {
      await markNoteHandled(id);
      setFlash("Note marked as dealt with.");
      getNotes(stationId).then(setData, fail);
    } catch (error) {
      fail(error);
    }
  };

  const crumbs = [
    me && canOpen(me, "halls") ? { label: "Halls", to: "/halls" } : { label: "Halls" },
    ...(station ? [{ label: station.hall.name, to: `/halls/${station.hall.id}` }, { label: station.name }] : []),
    { label: "Notes" },
  ];

  return (
    <div>
      <Crumbs items={crumbs} />
      {failed ? (
        <ErrorAlert message="Could not load the notes." onRetry={load} />
      ) : station === null ? (
        <Skeleton className="h-32" aria-busy="true" />
      ) : station.responsible_role === null ? (
        <Alert variant="destructive">
          <p className="font-bold">No responsible assigned</p>
          <p>Nobody reads these notes.</p>
        </Alert>
      ) : (
        <div className="space-y-4">
          <Alert>
            <p className="font-bold">Only the {station.responsible_role.label.toLowerCase()} sees this page</p>
            <p>
              In a working version access goes by role. The prototype has no sign-in. Notes are only for fixing the card.
              They do not go into the incident log and are shown to nobody in the hall.
            </p>
          </Alert>
          {flash && <Alert>{flash}</Alert>}
          {data === null ? (
            <Skeleton className="h-32" aria-busy="true" />
          ) : data.notes.length === 0 ? (
            <p>No notes.</p>
          ) : (
            <ul className="space-y-3">
              {data.notes.map((n) => (
                <li key={n.id} className={`rounded-lg border p-4 ${n.handled ? "opacity-60" : ""}`}>
                  <p className="font-bold">
                    {n.month} ·{" "}
                    <Link className="underline underline-offset-4" to={`/stations/${station.id}/cards/${n.card_code}`}>
                      {n.card_code} · {n.card_title}
                    </Link>
                    {n.handled && " · dealt with"}
                  </p>
                  <p className="my-2">{n.text}</p>
                  {!n.handled && (
                    <Button variant="outline" onClick={() => handle(n.id)}>
                      Dealt with
                    </Button>
                  )}
                </li>
              ))}
            </ul>
          )}
        </div>
      )}
    </div>
  );
}

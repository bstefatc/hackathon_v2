import { useCallback, useEffect, useState } from "react";
import { Link } from "react-router-dom";
import Crumbs from "@/components/Crumbs";
import ErrorAlert from "@/components/ErrorAlert";
import { Card } from "@/components/ui/card";
import { Skeleton } from "@/components/ui/skeleton";
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table";
import { getWaiting } from "@/lib/api";
import type { WaitingLists, WaitingRow } from "@/lib/types";
import { usePageTitle } from "@/lib/utils";

function Panel({ title, rows, empty }: { title: string; rows: WaitingRow[]; empty: string }) {
  return (
    <Card className="mb-6 p-5">
      <h3 className="mb-3 font-serif text-xl font-semibold">
        {title} ({rows.length})
      </h3>
      {rows.length === 0 ? (
        <p>{empty}</p>
      ) : (
        <Table>
          <TableHeader>
            <TableRow>
              <TableHead>Card</TableHead>
              <TableHead>Board code</TableHead>
              <TableHead>Where</TableHead>
              <TableHead>Responsible</TableHead>
              <TableHead>Revision</TableHead>
            </TableRow>
          </TableHeader>
          <TableBody>
            {rows.map((r) => (
              <TableRow key={r.code}>
                <TableCell>
                  <Link className="font-bold underline underline-offset-4" to={`/stations/${r.station_id}/cards/${r.code}`}>
                    {r.code}
                  </Link>
                  <div className="text-sm text-muted-foreground">{r.title}</div>
                </TableCell>
                <TableCell>{r.board_code}</TableCell>
                <TableCell className="break-words">
                  {r.hall_name} › {r.station_name}
                </TableCell>
                <TableCell>
                  {r.responsible_role ? (
                    r.responsible_role.label
                  ) : (
                    <span className="font-bold text-destructive">not assigned</span>
                  )}
                </TableCell>
                <TableCell>{r.revision}</TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      )}
    </Card>
  );
}

export default function Waiting() {
  usePageTitle("Cards waiting for action");
  const [lists, setLists] = useState<WaitingLists | null>(null);
  const [failed, setFailed] = useState(false);

  const load = useCallback(() => {
    setFailed(false);
    getWaiting().then(setLists, () => setFailed(true));
  }, []);
  useEffect(load, [load]);

  return (
    <div>
      <Crumbs items={[{ label: "Cards waiting for action" }]} />
      {failed ? (
        <ErrorAlert message="Could not load the cards." onRetry={load} />
      ) : lists === null ? (
        <div aria-busy="true" className="space-y-2">
          {[1, 2, 3].map((n) => (
            <Skeleton key={n} className="h-12" />
          ))}
        </div>
      ) : (
        <>
          <Panel title="Update the card" rows={lists.needs_update} empty="Every digital card matches its board." />
          <Panel title="Replace the paper" rows={lists.needs_replacement} empty="No paper card is waiting to be replaced." />
        </>
      )}
    </div>
  );
}

import { useCallback, useEffect, useState } from "react";
import Crumbs from "@/components/Crumbs";
import ErrorAlert from "@/components/ErrorAlert";
import { Alert } from "@/components/ui/alert";
import { Card } from "@/components/ui/card";
import { Skeleton } from "@/components/ui/skeleton";
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table";
import { getReport } from "@/lib/api";
import { plural } from "@/lib/text";
import type { Report as ReportData } from "@/lib/types";
import { usePageTitle } from "@/lib/utils";

const NOTE =
  "Hall and month only. No figure per position, shift or elf. Who confirmed a card or left a note is not stored. No minimum group size is set yet: that is for the Elf Works Council to decide.";
const LIMIT =
  "Only questions put to the responsible are counted, not those put to a veteran directly. Fewer new questions is not yet success: newcomers may simply not dare to ask.";

export default function Report() {
  usePageTitle("Report by hall");
  const [data, setData] = useState<ReportData | null>(null);
  const [failed, setFailed] = useState(false);

  const load = useCallback(() => {
    setFailed(false);
    getReport().then(setData, () => setFailed(true));
  }, []);
  useEffect(load, [load]);

  return (
    <div>
      <Crumbs items={[{ label: "Report by hall" }]} />
      <Alert className="mb-6">
        <strong>Hall and month only.</strong> {NOTE}
      </Alert>
      {failed ? (
        <ErrorAlert message="Could not load the report." onRetry={load} />
      ) : data === null ? (
        <div aria-busy="true" className="space-y-2">
          {[1, 2, 3].map((n) => (
            <Skeleton key={n} className="h-12" />
          ))}
        </div>
      ) : (
        <>
          <Card className="mb-6 overflow-x-auto p-5">
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead>Hall</TableHead>
                  <TableHead>Stations with a role</TableHead>
                  <TableHead>Open requests with no role</TableHead>
                  {data.months.map((m) => (
                    <TableHead key={"d" + m}>Days from request to paper replaced, average {m}</TableHead>
                  ))}
                  {data.months.map((m) => (
                    <TableHead key={"n" + m}>Notes {m}</TableHead>
                  ))}
                </TableRow>
              </TableHeader>
              <TableBody>
                {data.halls.map((h) => (
                  <TableRow key={h.id}>
                    <TableCell className="font-bold">{h.name}</TableCell>
                    <TableCell>
                      {h.stations_with_role} of {h.stations_total}
                    </TableCell>
                    <TableCell>{h.open_requests_no_role}</TableCell>
                    {data.months.map((m) => {
                      const v = h.months[m];
                      return (
                        <TableCell key={"d" + m}>
                          {v.avg_days === null
                            ? "—"
                            : `${v.avg_days.toFixed(1)} (${plural("request", v.closed_requests)})`}
                        </TableCell>
                      );
                    })}
                    {data.months.map((m) => (
                      <TableCell key={"n" + m}>{h.months[m].notes}</TableCell>
                    ))}
                  </TableRow>
                ))}
              </TableBody>
            </Table>
          </Card>
          <Card className="mb-6 overflow-x-auto p-5">
            <h3 className="mb-2 font-serif text-xl font-semibold">Newcomers' questions to the hall's responsible</h3>
            <p className="mb-3 text-sm text-muted-foreground">
              "New": the question was not in the binder and was written down. "Already there": the answer was in the
              binder and the responsible showed the sheet. Hall and month only.
            </p>
            <Table>
              <TableHeader>
                <TableRow>
                  <TableHead>Hall</TableHead>
                  {data.months.map((m) => (
                    <TableHead key={"a" + m}>New {m}</TableHead>
                  ))}
                  {data.months.map((m) => (
                    <TableHead key={"b" + m}>Already there {m}</TableHead>
                  ))}
                  <TableHead>Sheets in binders</TableHead>
                  <TableHead>Open questions</TableHead>
                </TableRow>
              </TableHeader>
              <TableBody>
                {data.halls.map((h) => (
                  <TableRow key={h.id}>
                    <TableCell className="font-bold">{h.name}</TableCell>
                    {data.months.map((m) => (
                      <TableCell key={"a" + m}>{h.months[m].guide_new}</TableCell>
                    ))}
                    {data.months.map((m) => (
                      <TableCell key={"b" + m}>{h.months[m].guide_repeat}</TableCell>
                    ))}
                    <TableCell>{h.printed_sheets}</TableCell>
                    <TableCell>{h.open_questions}</TableCell>
                  </TableRow>
                ))}
              </TableBody>
            </Table>
            <p className="mt-3">
              <strong>Limit.</strong> {LIMIT}
            </p>
          </Card>
        </>
      )}
    </div>
  );
}

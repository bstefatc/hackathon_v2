import { useCallback, useEffect, useState } from "react";
import { Link, Navigate, useParams } from "react-router-dom";
import Crumbs from "@/components/Crumbs";
import ErrorAlert from "@/components/ErrorAlert";
import { useGuidePrint } from "@/components/GuidePrintArea";
import { Alert } from "@/components/ui/alert";
import { Button } from "@/components/ui/button";
import { Label } from "@/components/ui/label";
import { Skeleton } from "@/components/ui/skeleton";
import { Textarea } from "@/components/ui/textarea";
import { ApiError, confirmQuestion, getGuide, getTalk, printBinder, removeQuestion, saveTalk } from "@/lib/api";
import { useSession } from "@/lib/session";
import type { GuideList } from "@/lib/types";
import { usePageTitle } from "@/lib/utils";

const STATE_LABEL = { open: "open", closed: "closed: answered", printed: "printed: in the binder" } as const;

/** SG-09, SG-10: January review. The talk form, the sheets table (confirm, correct, remove) and the whole print. */
export default function Review() {
  const { me } = useSession();
  const stationId = Number(useParams().stationId);
  const [data, setData] = useState<GuideList | null>(null);
  const [season, setSeason] = useState("");
  const [fields, setFields] = useState({ changed: "", missing: "", wrong: "" });
  const [failed, setFailed] = useState(false);
  const [away, setAway] = useState(false);
  const [attempt, setAttempt] = useState(0);
  const [armed, setArmed] = useState<number | null>(null);
  const [flash, setFlash] = useState<string | null>(null);
  const [talkError, setTalkError] = useState<string | null>(null);
  const [actionError, setActionError] = useState<string | null>(null);
  const printing = useGuidePrint();
  usePageTitle("January binder review");

  const load = useCallback(() => {
    setFailed(false);
    let live = true;
    Promise.all([getGuide(stationId), getTalk(stationId)]).then(
      ([list, talk]) => {
        if (!live) return;
        setData(list);
        setSeason(talk.season);
        setFields({ changed: talk.changed, missing: talk.missing, wrong: talk.wrong });
      },
      (error: unknown) => {
        if (!live) return;
        if (error instanceof ApiError && error.status === 403) setAway(true);
        else setFailed(true);
      },
    );
    return () => {
      live = false;
    };
  }, [stationId, attempt]);
  useEffect(() => load(), [load]);

  const reload = () => setData((d) => d && { ...d, questions: [...d.questions] });
  const act = async (call: () => Promise<{ message: string }>, after?: () => void) => {
    setActionError(null);
    setFlash(null);
    setArmed(null);
    try {
      const result = await call();
      setFlash(result.message);
      after?.();
      const list = await getGuide(stationId);
      setData(list);
    } catch (e) {
      setActionError(e instanceof ApiError ? e.detail : "Could not complete the action.");
      reload();
    }
  };

  const save = async () => {
    setTalkError(null);
    setFlash(null);
    setArmed(null);
    try {
      const result = await saveTalk(stationId, fields);
      setFlash(result.message);
    } catch (e) {
      setTalkError(e instanceof ApiError ? e.detail : "Could not save the talk.");
    }
  };

  if (away && me) return <Navigate to={me.landing} replace />;

  const station = data?.station;
  const sheets = (data?.questions ?? []).filter((q) => q.state !== "open");
  const crumbs = [
    { label: "Halls", to: "/halls" },
    ...(station
      ? [
          { label: station.hall.name, to: `/halls/${station.hall.id}` },
          { label: station.name },
          { label: "Station guide", to: `/stations/${stationId}/guide` },
        ]
      : []),
    { label: "January binder review" },
  ];
  const canWrite = data?.can_write ?? false;
  const fieldsDef = [
    { key: "changed", label: "What changed at the station this season?" },
    { key: "missing", label: "What was missing from the binder?" },
    { key: "wrong", label: "What in the binder is no longer true?" },
  ] as const;

  return (
    <div className="space-y-4">
      <Crumbs items={crumbs} />
      <Alert>
        <p className="font-bold">January: two days at the station</p>
        <p>
          The responsible reads the binder aloud, and the veteran says what is true. The veteran writes nothing. Each
          sheet is confirmed, corrected or removed. Then the binder is printed again.
        </p>
      </Alert>
      {flash && <Alert>{flash}</Alert>}
      {actionError && <Alert variant="destructive">{actionError}</Alert>}
      {failed ? (
        <ErrorAlert message="Could not load the review." onRetry={() => setAttempt((n) => n + 1)} />
      ) : data === null ? (
        <Skeleton className="h-40" aria-busy="true" />
      ) : (
        <>
          <section className="space-y-3 rounded-lg border bg-card p-4">
            <h3 className="font-serif text-lg font-semibold">Talk with the veteran, season {season}</h3>
            <p className="text-sm text-muted-foreground">The responsible writes down what the veteran says. No names.</p>
            {fieldsDef.map((f) => (
              <div key={f.key}>
                <Label htmlFor={`talk-${f.key}`}>{f.label}</Label>
                <Textarea
                  id={`talk-${f.key}`}
                  value={fields[f.key]}
                  readOnly={!canWrite}
                  onChange={(e) => setFields({ ...fields, [f.key]: e.target.value })}
                />
              </div>
            ))}
            {talkError && <Alert variant="destructive">{talkError}</Alert>}
            {canWrite && (
              <Button type="button" onClick={save}>
                Save the talk
              </Button>
            )}
          </section>
          <section className="space-y-3 rounded-lg border bg-card p-4">
            <h3 className="font-serif text-lg font-semibold">Sheets in the binder</h3>
            <table className="w-full text-left">
              <thead>
                <tr>
                  <th scope="col">Question</th>
                  <th scope="col">Checked</th>
                  {canWrite && <th scope="col">Action</th>}
                </tr>
              </thead>
              <tbody>
                {sheets.length === 0 && (
                  <tr>
                    <td colSpan={canWrite ? 3 : 2}>The binder is empty.</td>
                  </tr>
                )}
                {sheets.map((q) => (
                  <tr key={q.id} className="border-t align-top">
                    <td className="py-2">
                      <span className="font-bold">{q.question}</span>
                      <span className="block text-sm text-muted-foreground">
                        {q.topic} · {STATE_LABEL[q.state]}
                      </span>
                    </td>
                    <td className="py-2">{q.checked_at ?? "—"}</td>
                    {canWrite && (
                      <td className="space-x-2 py-2">
                        {armed === q.id ? (
                          <>
                            <Button
                              type="button"
                              variant="warn"
                              onClick={() => act(() => removeQuestion(q.id))}
                            >
                              Remove for good
                            </Button>
                            <Button type="button" variant="outline" onClick={() => setArmed(null)}>
                              No
                            </Button>
                          </>
                        ) : (
                          <>
                            <Button
                              type="button"
                              variant="outline"
                              onClick={() => act(() => confirmQuestion(q.id))}
                            >
                              Confirmed
                            </Button>
                            <Link className="underline underline-offset-4" to={`/stations/${stationId}/guide/${q.id}`}>
                              Correct
                            </Link>
                            <Button type="button" variant="outline" onClick={() => { setFlash(null); setArmed(q.id); }}>
                              Remove
                            </Button>
                          </>
                        )}
                      </td>
                    )}
                  </tr>
                ))}
              </tbody>
            </table>
            {canWrite && (
              <Button
                type="button"
                disabled={sheets.length === 0}
                onClick={() =>
                  act(async () => {
                    const result = await printing.run(() => printBinder(stationId), true);
                    return result;
                  })
                }
              >
                Print the whole binder
              </Button>
            )}
          </section>
        </>
      )}
      {printing.area}
    </div>
  );
}

import { useCallback, useEffect, useRef, useState } from "react";
import { Link, Navigate, useLocation, useParams } from "react-router-dom";
import Crumbs from "@/components/Crumbs";
import ErrorAlert from "@/components/ErrorAlert";
import { useGuidePrint } from "@/components/GuidePrintArea";
import { Alert } from "@/components/ui/alert";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { NativeSelect } from "@/components/ui/native-select";
import { Skeleton } from "@/components/ui/skeleton";
import { Textarea } from "@/components/ui/textarea";
import { ApiError, getGuide, printBinder, printQuestion, recordQuestion, showSheet } from "@/lib/api";
import { useSession } from "@/lib/session";
import type { GuidePrintResult, GuideList, GuideQuestion, GuideState } from "@/lib/types";
import { usePageTitle } from "@/lib/utils";

const TOPICS = ["Places and materials", "How the work goes", "When something is wrong"];

const GROUPS: { state: GuideState; heading: string }[] = [
  { state: "open", heading: "Open: waiting for the veteran" },
  { state: "closed", heading: "Closed: answered, to be printed" },
  { state: "printed", heading: "Printed: in the binder" },
];

const BADGES: Record<GuideState, { label: string; variant: "destructive" | "warning" | "default" }> = {
  open: { label: "Open: no answer", variant: "destructive" },
  closed: { label: "Closed: answered", variant: "warning" },
  printed: { label: "Printed: in the binder", variant: "default" },
};

function QuestionCard({
  q,
  canWrite,
  stationId,
  onShow,
  onPrint,
}: {
  q: GuideQuestion;
  canWrite: boolean;
  stationId: number;
  onShow: (q: GuideQuestion) => void;
  onPrint: (q: GuideQuestion) => void;
}) {
  const checked = q.checked_by_role
    ? ` · checked by the ${q.checked_by_role.label.toLowerCase()}, ${q.checked_at}`
    : "";
  return (
    <li className="rounded-lg border bg-card p-4">
      <div className="flex flex-wrap items-center gap-2">
        <p className="font-bold">
          {q.question}
        </p>
        <Badge variant={BADGES[q.state].variant}>{BADGES[q.state].label}</Badge>
      </div>
      <p className="text-sm text-muted-foreground">
        {q.topic}
        {checked}
      </p>
      {q.answer !== null && <p className="mt-2">{q.answer}</p>}
      {canWrite && (
        <p className="mt-2 flex flex-wrap items-center gap-4">
          {q.state === "printed" && (
            <Button type="button" onClick={() => onShow(q)}>
              Already in the binder: show the sheet
            </Button>
          )}
          {q.state === "closed" && (
            <Button type="button" onClick={() => onPrint(q)}>
              Print the sheet and contents
            </Button>
          )}
          <Link className="underline underline-offset-4" to={`/stations/${stationId}/guide/${q.id}`}>
            {q.state === "open" ? "Enter the veteran's answer" : "Change the answer"}
          </Link>
        </p>
      )}
    </li>
  );
}

/** SG-01..SG-03, SG-12, SG-13: read and search the station's guide; writing is mirrored from `can_write`. */
export default function Guide() {
  const { me } = useSession();
  const stationId = Number(useParams().stationId);
  const [data, setData] = useState<GuideList | null>(null);
  const [loadedQuery, setLoadedQuery] = useState("");
  const [search, setSearch] = useState("");
  const [failed, setFailed] = useState(false);
  const [away, setAway] = useState(false);
  const [topic, setTopic] = useState(TOPICS[0]);
  const [draft, setDraft] = useState("");
  const [attempt, setAttempt] = useState(0);
  const copied = useRef("");
  const location = useLocation();
  const [flash, setFlash] = useState<string | null>((location.state as { flash?: string } | null)?.flash ?? null);
  const [formError, setFormError] = useState<string | null>(null);
  usePageTitle("Station guide");

  const query = search.trim();
  const load = useCallback(() => {
    setFailed(false);
    let live = true;
    const timer = setTimeout(
      () => {
        getGuide(stationId, query).then(
          (list) => {
            if (!live) return;
            setData(list);
            setLoadedQuery(query);
          },
          (error: unknown) => {
            if (!live) return;
            if (error instanceof ApiError && error.status === 403) setAway(true);
            else setFailed(true);
          },
        );
      },
      query === "" ? 0 : 250,
    );
    return () => {
      live = false;
      clearTimeout(timer);
    };
  }, [stationId, query, attempt]);
  useEffect(() => load(), [load]);

  // SG-03: no match copies the search into the question box when it is empty or holds the previous copy.
  const noMatch = data !== null && loadedQuery !== "" && data.questions.length === 0;
  useEffect(() => {
    if (!noMatch || !data?.can_write) return;
    setDraft((current) => {
      if (current !== "" && current !== copied.current) return current;
      copied.current = loadedQuery;
      return loadedQuery;
    });
  }, [noMatch, loadedQuery, data?.can_write]);

  const record = async () => {
    setFormError(null);
    setFlash(null);
    try {
      const result = await recordQuestion(stationId, topic, draft);
      setFlash(result.message);
      setDraft("");
      copied.current = "";
      setAttempt((n) => n + 1);
    } catch (e) {
      setFormError(e instanceof ApiError ? e.detail : "Could not record the question.");
    }
  };

  const printing = useGuidePrint();
  const print = async (call: () => Promise<GuidePrintResult>, contentsFirst: boolean) => {
    setFormError(null);
    setFlash(null);
    try {
      const result = await printing.run(call, contentsFirst);
      setFlash(result.message);
      setAttempt((n) => n + 1);
    } catch (e) {
      setFormError(e instanceof ApiError ? e.detail : "Could not print.");
    }
  };

  const show = async (q: GuideQuestion) => {
    setFormError(null);
    try {
      const result = await showSheet(q.id);
      setFlash(result.message);
    } catch (e) {
      setFlash(null);
      setFormError(e instanceof ApiError ? e.detail : "Could not count the question.");
    }
  };

  if (away && me) return <Navigate to={me.landing} replace />;

  const station = data?.station;
  const crumbs = [
    { label: "Halls", to: "/halls" },
    ...(station
      ? [{ label: station.hall.name, to: `/halls/${station.hall.id}` }, { label: station.name }]
      : []),
    { label: "Station guide" },
  ];
  const languages = station?.languages ?? [];
  const hasText = draft.trim() !== "";

  return (
    <div className="space-y-4">
      <Crumbs items={crumbs} />
      <Alert>
        <p className="font-bold">The station guide: one binder per station</p>
        <p>
          Kept by the hall&apos;s responsible (one person per shift). A newcomer looks in the binder first, then goes
          to the responsible. The responsible searches for the question here. If a question is not in the binder, the
          responsible writes it down and takes it to the veteran in a batch at the end of the shift, or at once if
          the newcomer is standing without work. Who asked, when and on which shift is not recorded.
          {station && <> Station languages: {languages.map((l) => l.name).join(", ")}.</>}
        </p>
      </Alert>
      {flash && <Alert>{flash}</Alert>}
      {failed ? (
        <ErrorAlert message="Could not load the guide." onRetry={() => setAttempt((n) => n + 1)} />
      ) : data === null ? (
        <Skeleton className="h-40" aria-busy="true" />
      ) : (
        <>
          <section className="space-y-3 rounded-lg border bg-card p-4">
            <h2 className="font-serif text-xl font-semibold">Find a question</h2>
            <div>
              <Label htmlFor="guide-search">What the newcomer asks (words from the question or the answer)</Label>
              <Input id="guide-search" value={search} onChange={(e) => setSearch(e.target.value)} />
            </div>
            {noMatch && <p className="font-bold">Not in the binder. Write the new question down below.</p>}
            <div className="space-y-4">
              {GROUPS.map((g) => {
                const items = data.questions.filter((q) => q.state === g.state);
                return (
                  <div key={g.state}>
                    <h4 className="font-bold">
                      {g.heading} ({items.length})
                    </h4>
                    {items.length === 0 ? (
                      <p className="text-muted-foreground">None.</p>
                    ) : (
                      <ul className="mt-2 space-y-3">
                        {items.map((q) => (
                          <QuestionCard
                            key={q.id}
                            q={q}
                            canWrite={data.can_write}
                            stationId={stationId}
                            onShow={show}
                            onPrint={(x) => print(() => printQuestion(x.id), false)}
                          />
                        ))}
                      </ul>
                    )}
                  </div>
                );
              })}
            </div>
          </section>
          {data.can_write && (
            <p className="flex flex-wrap items-center gap-4">
              <Link
                className="rounded-md border px-4 py-2 font-medium"
                to={`/stations/${stationId}/guide/review`}
              >
                January binder review
              </Link>
              <Button
                type="button"
                disabled={!data.questions.some((q) => q.state !== "open") && data.total === data.questions.length}
                onClick={() => print(() => printBinder(stationId), true)}
              >
                Print the whole binder
              </Button>
            </p>
          )}
          {data.can_write && (
            <section className="space-y-3 rounded-lg border bg-card p-4">
              <h3 className="font-serif text-lg font-semibold">New question</h3>
              <div>
                <Label htmlFor="guide-topic">Topic</Label>
                <NativeSelect id="guide-topic" value={topic} onChange={(e) => setTopic(e.target.value)}>
                  {TOPICS.map((t) => (
                    <option key={t}>{t}</option>
                  ))}
                </NativeSelect>
              </div>
              <div>
                <Label htmlFor="guide-question">Question (no name, shift or time)</Label>
                <Textarea id="guide-question" value={draft} onChange={(e) => setDraft(e.target.value)} />
              </div>
              <p className="text-sm text-muted-foreground">
                Write it in English. It is translated into the station&apos;s other languages when the sheet is
                printed, simulated in the prototype.
              </p>
              {formError && <Alert variant="destructive">{formError}</Alert>}
              <Button type="button" disabled={!hasText} onClick={record}>
                Record the question
              </Button>
            </section>
          )}
        </>
      )}
      {printing.area}
    </div>
  );
}

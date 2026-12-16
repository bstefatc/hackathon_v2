import { useEffect, useState } from "react";
import { Link, Navigate, useNavigate, useParams } from "react-router-dom";
import Crumbs from "@/components/Crumbs";
import ErrorAlert from "@/components/ErrorAlert";
import { Alert } from "@/components/ui/alert";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Checkbox } from "@/components/ui/checkbox";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { NativeSelect } from "@/components/ui/native-select";
import { Skeleton } from "@/components/ui/skeleton";
import { Textarea } from "@/components/ui/textarea";
import { ApiError, getGuideQuestion, getStation, saveAnswer } from "@/lib/api";
import { useSession } from "@/lib/session";
import type { GuideDetail, StationDetail } from "@/lib/types";
import { usePageTitle } from "@/lib/utils";

const VETERAN_ROLES = [
  { id: "setup_technician", label: "Setup technician" },
  { id: "shift_lead", label: "Shift lead" },
  { id: "quality_technician", label: "Quality technician" },
  { id: "repair_technician", label: "Repair technician" },
  { id: "intake_technician", label: "Intake technician" },
];

const BADGES = {
  open: { label: "Open: no answer", variant: "destructive" },
  closed: { label: "Closed: answered", variant: "warning" },
  printed: { label: "Printed: in the binder", variant: "default" },
} as const;

const HANDS = "A veteran shows this at the station. Call them.";

/** SG-05..SG-06, SG-12: enter the veteran's answer; English only (D-71). */
export default function Answer() {
  const { me } = useSession();
  const navigate = useNavigate();
  const params = useParams();
  const stationId = Number(params.stationId);
  const questionId = Number(params.questionId);
  const [detail, setDetail] = useState<GuideDetail | null>(null);
  const [station, setStation] = useState<StationDetail | null>(null);
  const [failed, setFailed] = useState(false);
  const [away, setAway] = useState(false);
  const [attempt, setAttempt] = useState(0);
  const [qEn, setQEn] = useState("");
  const [aEn, setAEn] = useState("");
  const [role, setRole] = useState("setup_technician");
  const [ticked, setTicked] = useState(false);
  const [error, setError] = useState<string | null>(null);
  usePageTitle("Answer");

  useEffect(() => {
    let live = true;
    setFailed(false);
    Promise.all([getGuideQuestion(questionId), getStation(stationId)]).then(
      ([d, s]) => {
        if (!live) return;
        setDetail(d);
        setStation(s);
        setQEn(d.question);
        setAEn(d.answer ?? "");
        setRole(d.checked_by_role?.id ?? d.default_checked_by);
      },
      (e: unknown) => {
        if (!live) return;
        if (e instanceof ApiError && e.status === 403) setAway(true);
        else setFailed(true);
      },
    );
    return () => {
      live = false;
    };
  }, [questionId, stationId, attempt]);

  if (away && me) return <Navigate to={me.landing} replace />;

  const fillFixed = () => setAEn(HANDS);

  const submit = async (event: React.FormEvent) => {
    event.preventDefault();
    setError(null);
    try {
      const result = await saveAnswer(questionId, {
        question: qEn,
        answer: aEn,
        checked_by_role: role,
        read_back_confirmed: ticked,
      });
      navigate(`/stations/${stationId}/guide`, { state: { flash: result.message } });
    } catch (e) {
      setError(e instanceof ApiError ? e.detail : "Could not save the answer.");
    }
  };

  const crumbs = [
    { label: "Halls", to: "/halls" },
    ...(station
      ? [
          { label: station.hall.name, to: `/halls/${station.hall.id}` },
          { label: station.name, to: `/stations/${stationId}/guide` },
        ]
      : []),
    { label: "Answer" },
  ];

  return (
    <div className="space-y-4">
      <Crumbs items={crumbs} />
      {failed ? (
        <ErrorAlert message="Could not load the question." onRetry={() => setAttempt((n) => n + 1)} />
      ) : detail === null || station === null ? (
        <Skeleton className="h-40" aria-busy="true" />
      ) : (
        <form onSubmit={submit} className="space-y-4 rounded-lg border bg-card p-4">
          <div className="flex flex-wrap items-center gap-2">
            <h3 className="font-serif text-lg font-semibold">{detail.question}</h3>
            <Badge variant={BADGES[detail.state].variant}>{BADGES[detail.state].label}</Badge>
          </div>
          <p className="text-sm text-muted-foreground">{detail.topic}</p>
          {detail.state === "printed" && (
            <Alert variant="warning">
              <p className="font-bold">The sheet is already in the binder</p>
              <p>
                Changing the answer returns the question to &quot;Closed&quot;. The sheet must be reprinted and
                replaced in the binder.
              </p>
            </Alert>
          )}
          <div className="space-y-3">
            <div>
              <Label htmlFor="answer-q-en">Question in English</Label>
              <Input id="answer-q-en" value={qEn} onChange={(e) => setQEn(e.target.value)} />
            </div>
            <div>
              <Label htmlFor="answer-a-en">Answer in English</Label>
              <Textarea id="answer-a-en" value={aEn} onChange={(e) => setAEn(e.target.value)} />
            </div>
            <p className="text-sm text-muted-foreground">
              English is the working language: write the veteran&apos;s words here.
            </p>
          </div>
          <div className="space-y-1">
            <Button type="button" variant="outline" onClick={fillFixed}>
              The veteran shows this
            </Button>
            <p className="text-sm text-muted-foreground">
              For what must be shown by hand or judged, or what can hurt someone: the sheet will say only
              &quot;A veteran shows this at the station. Call them.&quot;
            </p>
          </div>
          <div>
            <Label htmlFor="answer-role">Which veteran checked it (role, no name)</Label>
            <NativeSelect id="answer-role" value={role} onChange={(e) => setRole(e.target.value)}>
              {VETERAN_ROLES.map((r) => (
                <option key={r.id} value={r.id}>
                  {r.label.toLowerCase()}
                </option>
              ))}
            </NativeSelect>
          </div>
          <div className="flex items-center gap-2">
            <Checkbox id="answer-tick" checked={ticked} onCheckedChange={(c) => setTicked(c === true)} />
            <Label htmlFor="answer-tick">
              I read the answer back to the veteran, and the veteran confirmed it
            </Label>
          </div>
          {error && <Alert variant="destructive">{error}</Alert>}
          <div className="flex gap-3">
            <Button type="submit">Save the answer</Button>
            <Button asChild variant="outline">
              <Link to={`/stations/${stationId}/guide`}>Cancel</Link>
            </Button>
          </div>
        </form>
      )}
    </div>
  );
}

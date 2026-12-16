import { useEffect, useState } from "react";
import { Link, Navigate, useNavigate, useParams } from "react-router-dom";
import Crumbs from "@/components/Crumbs";
import ErrorAlert from "@/components/ErrorAlert";
import { Alert } from "@/components/ui/alert";
import { Button } from "@/components/ui/button";
import { Label } from "@/components/ui/label";
import { Skeleton } from "@/components/ui/skeleton";
import { Textarea } from "@/components/ui/textarea";
import { ApiError, getCard, saveRevision } from "@/lib/api";
import { useSession } from "@/lib/session";
import type { CardDetail } from "@/lib/types";
import { usePageTitle } from "@/lib/utils";

export const CONTENT_HINT =
  "Say how to check the marking. Do not say what a revision means or call a board a reject. Anything that can hurt someone: point to a person, not to paper.";

/** Edit mode of a card (R1-10, R1-21): one textarea per station language, one step per line. */
export default function CardEdit() {
  const { me } = useSession();
  const stationId = Number(useParams().stationId);
  const code = useParams().code ?? "";
  const navigate = useNavigate();
  const [card, setCard] = useState<CardDetail | null>(null);
  const [values, setValues] = useState<Record<string, string>>({});
  const [loadError, setLoadError] = useState<string | null>(null);
  const [forbidden, setForbidden] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [saving, setSaving] = useState(false);
  usePageTitle(`Edit ${code}`);

  useEffect(() => {
    getCard(stationId, code).then(
      (data) => {
        setCard(data);
        setValues(Object.fromEntries(data.texts.map((t) => [t.language, t.steps.join("\n")])));
      },
      (e) => (e instanceof ApiError && e.status === 403 ? setForbidden(true) : setLoadError("Could not load the card.")),
    );
  }, [stationId, code]);

  const back = `/stations/${stationId}/cards/${encodeURIComponent(code)}`;
  if (forbidden && me) return <Navigate to={me.landing} replace />;
  if (card && !card.can_edit) return <Navigate to={back} replace />;

  const submit = async (event: React.FormEvent) => {
    event.preventDefault();
    if (!card) return;
    setError(null);
    setSaving(true);
    try {
      const steps = Object.fromEntries(Object.entries(values).map(([lang, text]) => [lang, text.split("\n")]));
      await saveRevision(stationId, code, steps);
      navigate(back);
    } catch (e) {
      setError(e instanceof ApiError ? e.detail : "Could not save the card.");
      setSaving(false);
    }
  };

  const crumbs = card
    ? [
        { label: "Halls", to: "/halls" },
        { label: card.station.hall.name, to: `/halls/${card.station.hall.id}` },
        { label: card.station.name, to: back },
        { label: `Edit ${card.code}` },
      ]
    : [{ label: "Edit card" }];

  return (
    <div>
      <Crumbs items={crumbs} />
      {loadError ? (
        <ErrorAlert message={loadError} />
      ) : card === null ? (
        <Skeleton className="h-64" aria-busy="true" />
      ) : (
        <form onSubmit={submit} className="max-w-3xl space-y-4" aria-label={`Edit ${card.code}`}>
          <p className="text-muted-foreground">New revision: {card.revision + 1}. One step per line.</p>
          <p className="rounded-lg bg-secondary p-3">{CONTENT_HINT}</p>
          {card.texts.map((t) => (
            <div key={t.language} className="space-y-1">
              <Label htmlFor={`steps-${t.language}`}>{t.language_name}</Label>
              <Textarea
                id={`steps-${t.language}`}
                rows={Math.max(4, values[t.language]?.split("\n").length ?? 4)}
                value={values[t.language] ?? ""}
                onChange={(e) => setValues({ ...values, [t.language]: e.target.value })}
              />
            </div>
          ))}
          {error && <Alert variant="destructive">{error}</Alert>}
          <div className="flex items-center gap-3">
            <Button type="submit" disabled={saving}>
              Save revision {card.revision + 1}
            </Button>
            <Link className="underline underline-offset-4" to={back}>
              Cancel
            </Link>
          </div>
        </form>
      )}
    </div>
  );
}

import { FormEvent, useCallback, useEffect, useRef, useState } from "react";
import Crumbs from "@/components/Crumbs";
import ErrorAlert from "@/components/ErrorAlert";
import { Alert } from "@/components/ui/alert";
import { Button } from "@/components/ui/button";
import { Card } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { NativeSelect } from "@/components/ui/native-select";
import { Skeleton } from "@/components/ui/skeleton";
import { Textarea } from "@/components/ui/textarea";
import { ApiError, getQuestionnaire, submitQuestionnaire } from "@/lib/api";
import type { QuestionnaireAnswer, QuestionnaireView } from "@/lib/types";
import { usePageTitle } from "@/lib/utils";

type Contact = "" | "email" | "post";

const WHY: Record<Contact, [string, string]> = {
  "": [
    "Your email or postal address is very important",
    "You will receive your working details for the season there, such as the station and position you are selected for. Choose email if you read one; choose post if you do not.",
  ],
  email: [
    "Your email is very important",
    "You will receive your working details for the season at this email, such as the station and position you are selected for. Write an email you read, and check it for mistakes.",
  ],
  post: [
    "Your postal address is very important",
    "You will receive your working details for the season at this address, such as the station and position you are selected for. Write the full address where you will be before the season, and check it for mistakes.",
  ],
};

/** R1-41, R1-42, R1-44 (Santa's count), R1-52 (the why note), R1-56 (one contact field). Never shows the email or address back. */
export default function Questionnaire() {
  const [view, setView] = useState<QuestionnaireView | null>(null);
  const [failed, setFailed] = useState(false);
  const [hallId, setHallId] = useState("");
  const [stationId, setStationId] = useState("");
  const [years, setYears] = useState("");
  const [language, setLanguage] = useState("");
  const [contact, setContact] = useState<Contact>("");
  const [email, setEmail] = useState("");
  const [address, setAddress] = useState("");
  const [preferred, setPreferred] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [thanks, setThanks] = useState<{ code: string; by: "email" | "post" } | null>(null);
  const [busy, setBusy] = useState(false);
  const stationRef = useRef<HTMLSelectElement>(null);
  const emailRef = useRef<HTMLInputElement>(null);
  const addressRef = useRef<HTMLTextAreaElement>(null);
  usePageTitle("Questionnaire");

  const load = useCallback(() => {
    setFailed(false);
    getQuestionnaire().then(setView, () => setFailed(true));
  }, []);
  useEffect(load, [load]);

  const stations = view?.halls.find((h) => String(h.id) === hallId)?.stations ?? [];

  const chooseHall = (value: string) => {
    setHallId(value);
    setStationId("");
    if (value) setTimeout(() => stationRef.current?.focus(), 0);
  };
  const chooseContact = (value: "email" | "post") => {
    setContact(value);
    setTimeout(() => (value === "email" ? emailRef.current : addressRef.current)?.focus(), 0);
  };

  async function submit(event: FormEvent) {
    event.preventDefault();
    if (!hallId) return setError("Choose the hall you have most experience in.");
    if (!stationId) return setError("Choose the station you have most experience with.");
    const body: QuestionnaireAnswer = { experience_station_id: Number(stationId), years };
    if (language) body.language = language;
    if (contact) body.contact_by = contact;
    if (contact === "email") body.email = email;
    if (contact === "post") body.postal_address = address;
    if (preferred) body.preferred_station_id = Number(preferred);
    setError(null);
    setBusy(true);
    try {
      const done = await submitQuestionnaire(body);
      setThanks({ code: done.code, by: done.contact_by });
      setHallId("");
      setStationId("");
      setYears("");
      setLanguage("");
      setContact("");
      setEmail("");
      setAddress("");
      setPreferred("");
      load();
    } catch (e) {
      setThanks(null);
      setError(e instanceof ApiError ? e.detail : "Something went wrong.");
    } finally {
      setBusy(false);
    }
  }

  if (failed) return <ErrorAlert message="Could not load the questionnaire." onRetry={load} />;
  const [whyBold, whyText] = WHY[contact];
  const n = view?.answers ?? 0;

  return (
    <div>
      <Crumbs items={[{ label: "Pre-season questionnaire" }]} />
      {thanks && (
        <Alert className="mb-4">
          <b>Thank you. Your worker code is {thanks.code}.</b> You will receive your working details by{" "}
          {thanks.by} a few days before the season starts.
        </Alert>
      )}
      {!view ? (
        <Skeleton className="h-64 w-full" />
      ) : (
        <>
          <Card className="mb-6 p-5">
            <h3 className="mb-1 font-serif text-xl font-semibold">Before the season</h3>
            <p className="mb-4 text-muted-foreground">
              Every elf fills this in once before the season. No name: your answers are kept under a worker code.
            </p>
            <form onSubmit={submit} className="grid gap-4" noValidate>
              <div className="grid gap-4 md:grid-cols-2">
                <div>
                  <Label htmlFor="q-hall">Hall you have most experience in</Label>
                  <NativeSelect id="q-hall" value={hallId} onChange={(e) => chooseHall(e.target.value)}>
                    <option value="">— choose a hall —</option>
                    {view.halls.map((h) => (
                      <option key={h.id} value={h.id}>
                        {h.name}
                      </option>
                    ))}
                  </NativeSelect>
                </div>
                <div>
                  <Label htmlFor="q-station">Station you have most experience with</Label>
                  <NativeSelect
                    id="q-station"
                    ref={stationRef}
                    value={stationId}
                    disabled={!hallId}
                    onChange={(e) => setStationId(e.target.value)}
                  >
                    <option value="">{hallId ? "— choose a station —" : "choose a hall first"}</option>
                    {stations.map((s) => (
                      <option key={s.id} value={s.id}>
                        {s.name}
                      </option>
                    ))}
                  </NativeSelect>
                </div>
                <div>
                  <Label htmlFor="q-years">Years of experience at that station</Label>
                  <Input
                    id="q-years"
                    inputMode="numeric"
                    placeholder="E.g.: 3"
                    value={years}
                    onChange={(e) => setYears(e.target.value)}
                  />
                </div>
                <div>
                  <Label htmlFor="q-language">Language you read best</Label>
                  <NativeSelect id="q-language" value={language} onChange={(e) => setLanguage(e.target.value)}>
                    <option value="">— choose a language —</option>
                    {view.languages.map((l) => (
                      <option key={l.code} value={l.code}>
                        {l.name}
                      </option>
                    ))}
                  </NativeSelect>
                </div>
              </div>
              <fieldset className="grid gap-3">
                <legend className="mb-1 text-sm font-semibold">How should your working details reach you?</legend>
                <div className="flex gap-6">
                  <label className="flex items-center gap-2">
                    <input
                      type="radio"
                      name="q-contact"
                      checked={contact === "email"}
                      onChange={() => chooseContact("email")}
                    />
                    By email
                  </label>
                  <label className="flex items-center gap-2">
                    <input
                      type="radio"
                      name="q-contact"
                      checked={contact === "post"}
                      onChange={() => chooseContact("post")}
                    />
                    By post
                  </label>
                </div>
                {contact === "email" && (
                  <div>
                    <Label htmlFor="q-email">Email</Label>
                    <Input
                      id="q-email"
                      ref={emailRef}
                      type="text"
                      autoComplete="off"
                      placeholder="elf@npe.example"
                      aria-describedby="q-contact-why"
                      value={email}
                      onChange={(e) => setEmail(e.target.value)}
                    />
                  </div>
                )}
                {contact === "post" && (
                  <div>
                    <Label htmlFor="q-address">Postal address</Label>
                    <Textarea
                      id="q-address"
                      ref={addressRef}
                      placeholder="House, street, village, postcode"
                      aria-describedby="q-contact-why"
                      value={address}
                      onChange={(e) => setAddress(e.target.value)}
                    />
                  </div>
                )}
                <div
                  id="q-contact-why"
                  className="rounded-lg border border-destructive/40 bg-destructive-soft px-3 py-2 text-sm"
                >
                  <b>{whyBold}</b>. {whyText}
                </div>
              </fieldset>
              <div>
                <Label htmlFor="q-preferred">Preferred station this season (optional)</Label>
                <NativeSelect id="q-preferred" value={preferred} onChange={(e) => setPreferred(e.target.value)}>
                  <option value="">— no preference —</option>
                  {view.halls.map((h) => (
                    <optgroup key={h.id} label={h.name}>
                      {h.stations.map((s) => (
                        <option key={s.id} value={s.id}>
                          {s.name}
                        </option>
                      ))}
                    </optgroup>
                  ))}
                </NativeSelect>
              </div>
              {error && <Alert variant="destructive">{error}</Alert>}
              <div>
                <Button type="submit" disabled={busy}>
                  Send
                </Button>
              </div>
            </form>
          </Card>
          {view.answers !== null && (
            <Card className="p-5">
              <h3 className="mb-2 font-serif text-xl font-semibold">Answers so far</h3>
              <p>
                {`${n} ${n === 1 ? "elf has" : "elves have"} filled in the questionnaire. Each answer is a free elf until a station's responsible selects them for a position.`}
              </p>
            </Card>
          )}
        </>
      )}
    </div>
  );
}

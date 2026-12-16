import { useCallback, useEffect, useState } from "react";
import { flushSync } from "react-dom";
import { Link, Navigate, useParams } from "react-router-dom";
import Crumbs from "@/components/Crumbs";
import ErrorAlert from "@/components/ErrorAlert";
import NoteForm from "@/components/NoteForm";
import PrintArea from "@/components/PrintArea";
import { Alert } from "@/components/ui/alert";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Checkbox } from "@/components/ui/checkbox";
import { Label } from "@/components/ui/label";
import { Skeleton } from "@/components/ui/skeleton";
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table";
import { Tabs, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { ApiError, confirmReplacement, getCard, getCardHistory, getCardPrint, getStation } from "@/lib/api";
import { canOpen } from "@/lib/roles";
import { useSession } from "@/lib/session";
import { eventLabel, plural, stamp, statusLabel } from "@/lib/text";
import type { CardDetail, CardStatus, HistoryRow, PrintPayload, StationDetail } from "@/lib/types";
import { usePageTitle } from "@/lib/utils";

const BADGE: Record<CardStatus, "default" | "destructive" | "warning"> = {
  current: "default",
  needs_update: "destructive",
  needs_replacement: "warning",
};

export default function StationCards({ history = false }: { history?: boolean }) {
  const { me } = useSession();
  const stationId = Number(useParams().stationId);
  const [station, setStation] = useState<StationDetail | null>(null);
  const [card, setCard] = useState<CardDetail | null>(null);
  const [rows, setRows] = useState<HistoryRow[] | null>(null);
  const [failed, setFailed] = useState(false);
  const [forbidden, setForbidden] = useState(false);
  const [lang, setLang] = useState("en");
  const [payload, setPayload] = useState<PrintPayload | null>(null);
  const [printError, setPrintError] = useState<string | null>(null);
  const [tick, setTick] = useState(false);
  const [confirmError, setConfirmError] = useState<string | null>(null);
  usePageTitle(station ? `Cards at ${station.name}` : "Cards");

  const paramCode = useParams().code;
  const firstCode = station?.boards[0]?.cards[0]?.code;
  const code = paramCode ?? firstCode;

  const fail = useCallback((error: unknown) => {
    if (error instanceof ApiError && error.status === 403) setForbidden(true);
    else setFailed(true);
  }, []);

  const loadStation = useCallback(() => {
    setFailed(false);
    getStation(stationId).then(setStation, fail);
  }, [stationId, fail]);
  useEffect(loadStation, [loadStation]);

  const loadCard = useCallback(() => {
    if (!code) return;
    setCard(null);
    setPayload(null);
    setPrintError(null);
    setTick(false);
    setConfirmError(null);
    getCard(stationId, code).then(setCard, fail);
  }, [stationId, code, fail]);
  useEffect(loadCard, [loadCard]);

  useEffect(() => {
    setRows(null);
    if (history && code) getCardHistory(stationId, code).then(setRows, fail);
  }, [history, stationId, code, fail]);

  useEffect(() => {
    if (card && !card.texts.some((t) => t.language === lang)) setLang("en");
  }, [card, lang]);

  if (forbidden && me) return <Navigate to={me.landing} replace />;

  const crumbs = [
    ...(me && canOpen(me, "halls") ? [{ label: "Halls", to: "/halls" }] : [{ label: "Halls" }]),
    ...(station ? [{ label: station.hall.name, to: `/halls/${station.hall.id}` }, { label: station.name }] : []),
    { label: "Cards" },
  ];

  const print = async () => {
    if (!card) return;
    setPrintError(null);
    try {
      const data = await getCardPrint(stationId, card.code, lang);
      flushSync(() => setPayload(data));
      window.print();
    } catch (error) {
      setPayload(null);
      setPrintError(error instanceof ApiError ? error.detail : "Could not print the card.");
    }
  };

  const confirm = async () => {
    if (!card) return;
    setConfirmError(null);
    try {
      const result = await confirmReplacement(stationId, card.code, tick);
      setCard(result.card);
      setTick(false);
      loadStation();
    } catch (error) {
      setConfirmError(error instanceof ApiError ? error.detail : "Could not confirm the replacement.");
    }
  };

  const text = card?.texts.find((t) => t.language === lang) ?? card?.texts[0];
  const blocked = card?.status === "needs_update";

  return (
    <div>
      <Crumbs items={crumbs} />
      {failed ? (
        <ErrorAlert message="Could not load the cards." onRetry={loadStation} />
      ) : station === null ? (
        <div className="grid gap-4 md:grid-cols-[300px_1fr]" aria-busy="true">
          <Skeleton className="h-64" />
          <Skeleton className="h-64" />
        </div>
      ) : (
        <div className="grid gap-6 md:grid-cols-[300px_1fr]">
          <nav aria-label="Boards and cards">
            <h2 className="sr-only">Boards and cards</h2>
            {station.boards.length === 0 && <p>No cards.</p>}
            {station.boards.map((board) => (
              <div key={board.id} className="mb-4">
                <h3 className="mb-1 font-bold">
                  {board.code} · {board.name}
                </h3>
                <ul className="space-y-1">
                  {board.cards.map((c) => {
                    const current = c.code === code;
                    return (
                      <li key={c.id}>
                        <Link
                          to={`/stations/${station.id}/cards/${c.code}`}
                          aria-current={current ? "true" : undefined}
                          className={`flex items-center justify-between gap-2 rounded-lg px-3 py-2 ${current ? "bg-secondary" : ""}`}
                        >
                          <span>
                            {c.code} · {c.title}
                          </span>
                          {c.status !== "current" && (
                            <span role="img" aria-label={statusLabel(c.status)} className="text-destructive">
                              🔔
                            </span>
                          )}
                        </Link>
                      </li>
                    );
                  })}
                </ul>
              </div>
            ))}
          </nav>

          <section aria-label="Card">
            {card === null || text === undefined ? (
              <Skeleton className="h-64" aria-busy="true" />
            ) : (
              <div className="space-y-4">
                <div className="flex flex-wrap items-center gap-3">
                  <h2 className="font-serif text-2xl font-semibold">{card.texts[0].title}</h2>
                  <Badge variant={BADGE[card.status]}>{statusLabel(card.status)}</Badge>
                </div>
                <p className="text-muted-foreground">
                  {card.code} · {card.board.code} {card.board.name} · Revision {card.revision}
                </p>

                {card.status === "needs_update" && (
                  <Alert variant="destructive" role="status">
                    <p className="font-bold">The board changed: a STOP card hangs at the positions</p>
                    {card.open_request && (
                      <p>
                        Board {card.board.code}, request {card.open_request.code}: {card.open_request.reason}
                      </p>
                    )}
                    <p>Update the card so the STOP card can be replaced with the new one.</p>
                  </Alert>
                )}
                {card.status === "needs_replacement" && card.new_language && (
                  <Alert variant="warning">
                    <p className="font-bold">A new language at the station: {card.new_language.name}</p>
                    <p>
                      An elf who reads {card.new_language.name} joined the station, so the paper card is missing a
                      language. Print revision {card.revision} in every language of the station and replace the paper
                      card at all {plural("position", card.station.position_count)}, then confirm below.
                    </p>
                  </Alert>
                )}
                {card.status === "needs_replacement" && !card.new_language && (
                  <Alert variant="warning">
                    <p className="font-bold">Print revision {card.revision} and replace the paper card</p>
                    <p>
                      The station has {plural("position", card.station.position_count)}. When the new card hangs in
                      place of the STOP card at every position, confirm the replacement below.
                    </p>
                  </Alert>
                )}

                {card.status === "needs_replacement" && card.can_edit && (
                  <div className="space-y-3 rounded-lg border-2 p-3">
                    <div className="flex items-center gap-3">
                      <Checkbox
                        id="confirm-stop"
                        checked={tick}
                        onCheckedChange={(value) => setTick(value === true)}
                        className="h-[22px] w-[22px]"
                      />
                      <Label htmlFor="confirm-stop">
                        {card.new_language
                          ? "The card in every language of the station hangs at every position"
                          : "STOP card taken down at every position, the new card hangs"}
                      </Label>
                    </div>
                    {confirmError && <Alert variant="destructive">{confirmError}</Alert>}
                    <Button variant="warn" onClick={confirm}>
                      Confirm replacement
                    </Button>
                  </div>
                )}

                <Tabs value={lang} onValueChange={setLang}>
                  <TabsList aria-label="Language">
                    {card.texts.map((t) => (
                      <TabsTrigger key={t.language} value={t.language}>
                        {t.language_name}
                      </TabsTrigger>
                    ))}
                  </TabsList>
                </Tabs>
                {text.machine && <p className="text-sm italic text-muted-foreground">Machine translation</p>}

                <div className="flex flex-wrap items-start gap-6">
                  <div className="min-w-[240px] flex-1">
                    <h3 className="mb-2 text-lg font-bold">Instruction</h3>
                    {lang !== "en" && <p className="mb-2 font-semibold">{text.title}</p>}
                    <ol className="list-decimal space-y-2 pl-6 text-lg">
                      {text.steps.map((step, index) => (
                        <li key={index}>{step}</li>
                      ))}
                    </ol>
                  </div>
                  <div
                    className="flex h-32 w-40 items-center justify-center rounded-lg border-2 border-dashed text-muted-foreground"
                    aria-hidden="true"
                  >
                    Sample
                  </div>
                </div>

                <div className="flex flex-wrap items-center gap-3">
                  <Button onClick={print} disabled={blocked} aria-describedby={blocked ? "print-blocked" : undefined}>
                    Print card
                  </Button>
                  {card.can_edit && (
                    <Button variant="outline" asChild>
                      <Link to={`/stations/${station.id}/cards/${card.code}/edit`}>
                        {card.status === "needs_update" ? "Update card" : "Edit"}
                      </Link>
                    </Button>
                  )}
                  {history ? (
                    <Link className="underline underline-offset-4" to={`/stations/${station.id}/cards/${card.code}`}>
                      Close history
                    </Link>
                  ) : (
                    <Link
                      className="underline underline-offset-4"
                      to={`/stations/${station.id}/cards/${card.code}/history`}
                    >
                      Change history
                    </Link>
                  )}
                </div>
                {card.station.responsible_role === null && (
                  <p className="text-muted-foreground">
                    No responsible is assigned to this station, so its cards cannot be updated.
                  </p>
                )}
                {blocked && (
                  <p id="print-blocked" className="font-bold text-destructive">
                    Printing is not available: first update the card for the new board.
                  </p>
                )}
                {printError && <ErrorAlert message={printError} />}

                <NoteForm
                  key={card.code}
                  stationId={station.id}
                  code={card.code}
                  role={card.station.responsible_role?.label ?? null}
                />

                {history && (
                  <section aria-label="Change history">
                    <h3 className="mb-2 text-lg font-bold">Change history of {card.code}</h3>
                    {rows === null ? (
                      <Skeleton className="h-24" />
                    ) : (
                      <Table>
                        <TableHeader>
                          <TableRow>
                            <TableHead>When</TableHead>
                            <TableHead>Revision</TableHead>
                            <TableHead>Event</TableHead>
                            <TableHead>Request</TableHead>
                          </TableRow>
                        </TableHeader>
                        <TableBody>
                          {rows.map((row, index) => (
                            <TableRow key={index}>
                              <TableCell>{stamp(row.at)}</TableCell>
                              <TableCell>{row.revision}</TableCell>
                              <TableCell>{eventLabel(row.status, row.language)}</TableCell>
                              <TableCell>{row.request_code ?? "—"}</TableCell>
                            </TableRow>
                          ))}
                        </TableBody>
                      </Table>
                    )}
                  </section>
                )}
              </div>
            )}
          </section>
        </div>
      )}
      {payload && <PrintArea payload={payload} />}
    </div>
  );
}

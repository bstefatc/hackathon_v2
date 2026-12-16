import { useCallback, useEffect, useRef, useState } from "react";
import type { FormEvent } from "react";
import { Link } from "react-router-dom";
import Crumbs from "@/components/Crumbs";
import ErrorAlert from "@/components/ErrorAlert";
import { Alert } from "@/components/ui/alert";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card } from "@/components/ui/card";
import { Checkbox } from "@/components/ui/checkbox";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { NativeSelect } from "@/components/ui/native-select";
import { Skeleton } from "@/components/ui/skeleton";
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table";
import { ApiError, fileRequest, getRequestOptions, getRequests } from "@/lib/api";
import { useSession } from "@/lib/session";
import { plural, stamp } from "@/lib/text";
import type { RequestOptions, RequestOut } from "@/lib/types";
import { cn, usePageTitle } from "@/lib/utils";

function Pill({ done, children }: { done: boolean; children: React.ReactNode }) {
  return (
    <span
      className={cn(
        "inline-block rounded-full px-3 py-0.5 text-sm font-bold",
        done ? "bg-secondary text-secondary-foreground" : "bg-warning-soft text-warning",
      )}
    >
      {children}
    </span>
  );
}

function RequestForm({ onFiled }: { onFiled: (request: RequestOut) => void }) {
  const [options, setOptions] = useState<RequestOptions["halls"]>([]);
  const [hallId, setHallId] = useState("");
  const [stationId, setStationId] = useState("");
  const [boardId, setBoardId] = useState("");
  const [reason, setReason] = useState("");
  const [ticked, setTicked] = useState<number[]>([]);
  const [tick, setTick] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const stationRef = useRef<HTMLSelectElement>(null);
  const boardRef = useRef<HTMLSelectElement>(null);

  const loadOptions = useCallback(() => {
    getRequestOptions().then((o) => setOptions(o.halls), () => setError("Could not load the halls."));
  }, []);
  useEffect(loadOptions, [loadOptions]);

  const stations = options.find((h) => String(h.id) === hallId)?.stations ?? [];
  const boards = stations.find((st) => String(st.id) === stationId)?.boards ?? [];
  const cards = boards.find((b) => String(b.id) === boardId)?.cards ?? [];

  function chooseHall(value: string) {
    setHallId(value);
    setStationId("");
    setBoardId("");
    setTicked([]);
    if (value) setTimeout(() => stationRef.current?.focus(), 0);
  }

  function chooseStation(value: string) {
    setStationId(value);
    setBoardId("");
    setTicked([]);
    if (value) setTimeout(() => boardRef.current?.focus(), 0);
  }

  function chooseBoard(value: string) {
    setBoardId(value);
    setTicked([]);
  }

  function toggleCard(id: number, on: boolean) {
    setTicked((current) => (on ? [...current, id] : current.filter((c) => c !== id)));
  }

  async function submit(event: FormEvent) {
    event.preventDefault();
    if (!hallId) return setError("Choose a hall.");
    if (!stationId) return setError("Choose a station.");
    if (!boardId) return setError("Choose a board.");
    if (ticked.length === 0) return setError("Tick the cards that changed: at least one.");
    setError(null);
    setBusy(true);
    try {
      const filed = await fileRequest({
        station_id: Number(stationId),
        board_id: Number(boardId),
        card_ids: ticked,
        reason,
        stop_card_hung: tick,
      });
      onFiled(filed);
      loadOptions();
      setHallId("");
      setStationId("");
      setBoardId("");
      setReason("");
      setTicked([]);
      setTick(false);
    } catch (e) {
      setError(e instanceof ApiError ? e.detail : "Something went wrong.");
    } finally {
      setBusy(false);
    }
  }

  return (
    <Card className="mb-6 p-5">
      <h3 className="mb-3 font-serif text-xl font-semibold">The mechanic changed a board</h3>
      <form onSubmit={submit} className="grid gap-4" noValidate>
        <div className="grid gap-4 md:grid-cols-3">
          <div>
            <Label htmlFor="req-hall">Hall</Label>
            <NativeSelect id="req-hall" value={hallId} onChange={(e) => chooseHall(e.target.value)}>
              <option value="">— choose a hall —</option>
              {options.map((h) => (
                <option key={h.id} value={h.id}>
                  {h.name}
                </option>
              ))}
            </NativeSelect>
          </div>
          <div>
            <Label htmlFor="req-station">Station</Label>
            <NativeSelect
              id="req-station"
              ref={stationRef}
              value={stationId}
              disabled={!hallId}
              onChange={(e) => chooseStation(e.target.value)}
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
            <Label htmlFor="req-board">Board</Label>
            <NativeSelect
              id="req-board"
              ref={boardRef}
              value={boardId}
              disabled={!stationId}
              onChange={(e) => chooseBoard(e.target.value)}
            >
              <option value="">{stationId ? "— choose a board —" : "choose a station first"}</option>
              {boards.map((b) => (
                <option key={b.id} value={b.id}>
                  {b.code} · {b.name} ({plural("card", b.cards.length)})
                </option>
              ))}
            </NativeSelect>
          </div>
        </div>
        {boardId && (
          <fieldset className="grid gap-2 rounded-lg border p-3">
            <legend className="px-1 font-bold">Cards that changed: a STOP card hangs in place of each</legend>
            {cards.map((c) => {
              const locked = c.status === "needs_update";
              return (
                <div key={c.id} className="flex items-center gap-3">
                  <Checkbox
                    id={"req-card-" + c.id}
                    checked={ticked.includes(c.id)}
                    disabled={locked}
                    onCheckedChange={(value) => toggleCard(c.id, value === true)}
                  />
                  <Label htmlFor={"req-card-" + c.id}>
                    {c.code} · {c.title}
                    {locked && <span className="text-muted-foreground"> (already under a STOP card)</span>}
                  </Label>
                </div>
              );
            })}
          </fieldset>
        )}
        <div>
          <Label htmlFor="req-reason">What changed</Label>
          <Input
            id="req-reason"
            value={reason}
            placeholder="E.g.: new board revision rev E, different connector"
            onChange={(e) => setReason(e.target.value)}
          />
        </div>
        <div className="flex items-center gap-3 rounded-lg border-[3px] border-destructive p-3">
          <Checkbox
            id="req-stop"
            checked={tick}
            onCheckedChange={(value) => setTick(value === true)}
            className="h-7 w-7 border-destructive"
          />
          <Label htmlFor="req-stop" className="text-lg font-bold text-destructive">
            STOP card hung in place of each selected card, at every position
          </Label>
        </div>
        {error && <Alert variant="destructive">{error}</Alert>}
        {tick && (
          <div>
            <Button type="submit" disabled={busy}>
              Board replaced
            </Button>
          </div>
        )}
        <p className="text-sm text-muted-foreground">
          The mechanic keeps a stack of STOP cards ready: after changing a board, they hang a STOP card in place of
          each card the change affects, at once. Not every card of a board changes, so tick only those. The "Board
          replaced" button appears after the STOP-card tick. The ticked cards become "Needs update"; the board's other
          cards stay current. A bell appears on the station and the hall.
        </p>
      </form>
    </Card>
  );
}

export default function Requests() {
  const { me } = useSession();
  usePageTitle("Board change requests");
  const [rows, setRows] = useState<RequestOut[] | null>(null);
  const [failed, setFailed] = useState(false);

  const load = useCallback(() => {
    setFailed(false);
    getRequests().then(setRows, () => setFailed(true));
  }, []);
  useEffect(load, [load]);

  const canFile = me?.id === "santa" || me?.id === "electronics_technician";

  return (
    <div>
      <Crumbs items={[{ label: "Board change requests" }]} />
      {canFile && <RequestForm onFiled={(filed) => setRows((current) => [filed, ...(current ?? [])])} />}
      <Card className="p-5">
        {failed ? (
          <ErrorAlert message="Could not load the requests." onRetry={load} />
        ) : rows === null ? (
          <div aria-busy="true" className="space-y-2">
            {[1, 2, 3].map((n) => (
              <Skeleton key={n} className="h-12" />
            ))}
          </div>
        ) : rows.length === 0 ? (
          <p>No requests.</p>
        ) : (
          <Table>
            <TableHeader>
              <TableRow>
                <TableHead>Request</TableHead>
                <TableHead>Where</TableHead>
                <TableHead>Board</TableHead>
                <TableHead>Replacement progress</TableHead>
                <TableHead>State</TableHead>
              </TableRow>
            </TableHeader>
            <TableBody>
              {rows.map((r) => (
                <TableRow key={r.id}>
                  <TableCell>
                    <strong>{r.code}</strong>
                    <div className="text-sm text-muted-foreground">{stamp(r.created_at)}</div>
                  </TableCell>
                  <TableCell>
                    {r.hall.name} › {r.station.name}
                  </TableCell>
                  <TableCell>
                    {r.board.code} · {r.board.name}
                    <div className="text-sm text-muted-foreground">{r.reason}</div>
                  </TableCell>
                  <TableCell>
                    <div className="flex flex-wrap gap-2">
                      <Pill done>1. Board changed, STOP cards up</Pill>
                      <Pill done={r.updated === r.total}>
                        2. Updated {r.updated}/{r.total}
                      </Pill>
                      <Pill done={r.replaced === r.total}>
                        3. Paper replaced {r.replaced}/{r.total}
                      </Pill>
                    </div>
                    <div className="mt-1 text-sm">
                      {r.cards.map((c, i) => (
                        <span key={c.code}>
                          {i > 0 && ", "}
                          <Link className="underline underline-offset-4" to={`/stations/${r.station.id}/cards/${c.code}`}>
                            {c.code}
                          </Link>
                        </span>
                      ))}
                    </div>
                  </TableCell>
                  <TableCell>
                    <Badge variant={r.state === "open" ? "warning" : "default"}>
                      {r.state === "open" ? "Open" : "Closed"}
                    </Badge>
                  </TableCell>
                </TableRow>
              ))}
            </TableBody>
          </Table>
        )}
      </Card>
    </div>
  );
}

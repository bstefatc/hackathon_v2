import { useCallback, useEffect, useRef, useState } from "react";
import { Link } from "react-router-dom";
import Crumbs from "@/components/Crumbs";
import ErrorAlert from "@/components/ErrorAlert";
import { Alert } from "@/components/ui/alert";
import { Button } from "@/components/ui/button";
import { Card } from "@/components/ui/card";
import { Dialog, DialogContent, DialogDescription, DialogTitle } from "@/components/ui/dialog";
import { NativeSelect } from "@/components/ui/native-select";
import { Skeleton } from "@/components/ui/skeleton";
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@/components/ui/table";
import { ApiError, getPositions, removeElf, selectElf } from "@/lib/api";
import { canOpen } from "@/lib/roles";
import { useSession } from "@/lib/session";
import { plural } from "@/lib/text";
import type { FreeElf, PositionElfOption, PositionsView } from "@/lib/types";
import { usePageTitle } from "@/lib/utils";
import { useParams } from "react-router-dom";

const years = (n: number) => plural("year", n);

export const optionText = (e: PositionElfOption) =>
  `${e.code} · ${years(e.years)} · ${e.language.name}${e.prefers ? ` · prefers ${e.prefers}` : ""}`;

type Pending = { kind: "select" | "remove"; positionId: number; number: number; elf: FreeElf };

/** R1-46, R1-47, R1-49, R1-43, R1-50, R1-51 (one-way select dialog), R1-53 (warning), R1-54 (remove dialog). */
export default function Positions() {
  const { me } = useSession();
  const stationId = Number(useParams().stationId);
  const [view, setView] = useState<PositionsView | null>(null);
  const [failed, setFailed] = useState(false);
  const [chosen, setChosen] = useState<Record<number, string>>({});
  const [pending, setPending] = useState<Pending | null>(null);
  const [alert, setAlert] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const cancelRef = useRef<HTMLButtonElement>(null);
  usePageTitle("Positions");

  const load = useCallback(() => {
    setFailed(false);
    getPositions(stationId).then(setView, () => setFailed(true));
  }, [stationId]);
  useEffect(load, [load]);

  const askSelect = (positionId: number, number: number) => {
    const elf = view?.free_groups.flatMap((g) => g.elves).find((e) => String(e.id) === chosen[positionId]);
    if (!elf) {
      setAlert("Choose a free elf from the list first.");
      return;
    }
    setAlert(null);
    setPending({ kind: "select", positionId, number, elf });
  };

  const confirmPending = async () => {
    if (!pending) return;
    setBusy(true);
    try {
      if (pending.kind === "select") await selectElf(pending.positionId, pending.elf.id);
      else await removeElf(pending.positionId);
      setAlert(null);
      setChosen({});
      setPending(null);
      load();
    } catch (error) {
      setPending(null);
      setAlert(error instanceof ApiError ? error.detail : "Could not save the change.");
      if (error instanceof ApiError && error.status === 409) {
        setChosen({});
        load();
      }
    } finally {
      setBusy(false);
    }
  };

  const crumbs = [
    me && canOpen(me, "halls") ? { label: "Halls", to: "/halls" } : { label: "Halls" },
    ...(view
      ? [{ label: view.station.hall.name, to: `/halls/${view.station.hall.id}` }, { label: view.station.name }]
      : []),
    { label: "Positions" },
  ];

  if (failed) {
    return (
      <div>
        <Crumbs items={crumbs} />
        <ErrorAlert message="Could not load the positions." onRetry={load} />
      </div>
    );
  }
  if (view === null) {
    return (
      <div>
        <Crumbs items={crumbs} />
        <Skeleton className="h-40" aria-busy="true" />
      </div>
    );
  }

  const electronics = view.station.hall.name === "Electronics";
  const waiting = electronics
    ? "Free: waiting for the Electronics hall responsible or the halls administrator"
    : "Free: waiting for the halls administrator";
  const names = view.languages.map((l) => l.name).join(", ");
  const newLanguage =
    pending?.kind === "select" &&
    pending.elf.language.code !== "en" &&
    !view.languages.some((l) => l.code === pending.elf.language.code)
      ? pending.elf.language
      : null;

  return (
    <div>
      <Crumbs items={crumbs} />
      <Card className="mb-6 space-y-3 p-5">
        <h3 className="font-serif text-xl font-semibold">Positions at {view.station.name}</h3>
        <p className="text-sm text-muted-foreground">
          {view.can_place
            ? "A few days before the season starts, fill each free position with an elf from the questionnaire. Each elf gets their working details by email or by post. The list shows elves whose most experience is at this station first. A selected elf is no longer free."
            : electronics
              ? "Only the Electronics hall responsible and the halls administrator fill these positions."
              : "Only the halls administrator fills these positions."}
        </p>
        {alert && <Alert variant="destructive">{alert}</Alert>}
        <Table>
          <TableHeader>
            <TableRow>
              <TableHead>Position</TableHead>
              <TableHead>Elf</TableHead>
              <TableHead>Years of experience</TableHead>
              <TableHead>Language</TableHead>
              <TableHead>
                <span className="sr-only">Actions</span>
              </TableHead>
            </TableRow>
          </TableHeader>
          <TableBody>
            {view.positions.map((p) =>
              p.elf ? (
                <TableRow key={p.id}>
                  <TableCell className="font-bold">Position {p.number}</TableCell>
                  <TableCell className="font-bold">{p.elf.code}</TableCell>
                  <TableCell>{years(p.elf.years)}</TableCell>
                  <TableCell>{p.elf.language.name}</TableCell>
                  <TableCell>
                    {view.can_remove && (
                      <Button
                        variant="outline"
                        onClick={() => p.elf && setPending({ kind: "remove", positionId: p.id, number: p.number, elf: p.elf })}
                      >
                        Remove
                      </Button>
                    )}
                  </TableCell>
                </TableRow>
              ) : (
                <TableRow key={p.id}>
                  <TableCell className="font-bold">Position {p.number}</TableCell>
                  {view.can_place && view.free_count > 0 ? (
                    <TableCell colSpan={4}>
                      <div className="flex flex-wrap items-center gap-2">
                        <NativeSelect
                          aria-label={`Free elf for position ${p.number}`}
                          className="max-w-xl flex-1"
                          value={chosen[p.id] ?? ""}
                          onChange={(e) => setChosen({ ...chosen, [p.id]: e.target.value })}
                        >
                          <option value="">— choose a free elf ({view.free_count}) —</option>
                          {view.free_groups.map((g) => (
                            <optgroup key={g.station_id} label={g.label}>
                              {g.elves.map((e) => (
                                <option key={e.id} value={e.id}>
                                  {optionText(e)}
                                </option>
                              ))}
                            </optgroup>
                          ))}
                        </NativeSelect>
                        <Button onClick={() => askSelect(p.id, p.number)}>Select</Button>
                      </div>
                    </TableCell>
                  ) : (
                    <TableCell colSpan={4} className="font-bold text-destructive">
                      {view.can_place ? "Free: no free elves left" : waiting}
                    </TableCell>
                  )}
                </TableRow>
              ),
            )}
          </TableBody>
        </Table>
        <p className="text-sm text-muted-foreground">
          Cards at this station come in {names}: every language the elves in its positions read, and English, the
          working language.
        </p>
        <Button asChild variant="link">
          <Link to={`/stations/${view.station.id}/cards`}>To the station's cards</Link>
        </Button>
      </Card>
      <Dialog open={pending !== null} onOpenChange={(open) => !open && !busy && setPending(null)}>
        {pending && (
          <DialogContent
            onOpenAutoFocus={(event) => {
              event.preventDefault();
              cancelRef.current?.focus();
            }}
          >
            {pending.kind === "select" ? (
              <>
                <DialogTitle>Select this elf?</DialogTitle>
                <DialogDescription>
                  <b>This is a one-way action.</b> Are you sure you want to select this elf?
                </DialogDescription>
                <p className="text-sm text-muted-foreground">
                  {pending.elf.code} · {years(pending.elf.years)} · {pending.elf.language.name} → Position{" "}
                  {pending.number}
                </p>
                {newLanguage && (
                  <Alert variant="warning">
                    <p className="font-bold">{newLanguage.name} is new at this station.</p>
                    <p>
                      {view.current_cards > 0
                        ? `Its ${plural("current card", view.current_cards)} will need new paper in every language: they go to "Replace the paper card".`
                        : "No card is current, so none changes now."}
                    </p>
                  </Alert>
                )}
              </>
            ) : (
              <>
                <DialogTitle>Remove this elf from the station?</DialogTitle>
                <DialogDescription>
                  The elf becomes free again, and any station's responsible can select them.
                </DialogDescription>
                <p className="text-sm text-muted-foreground">
                  {pending.elf.code} · {years(pending.elf.years)} · {pending.elf.language.name} ← Position{" "}
                  {pending.number}, {view.station.name}
                </p>
              </>
            )}
            <div className="flex flex-wrap justify-end gap-3">
              <Button ref={cancelRef} variant="outline" onClick={() => setPending(null)} disabled={busy}>
                Cancel
              </Button>
              <Button onClick={confirmPending} disabled={busy}>
                {pending.kind === "select" ? "Yes, select" : "Yes, remove"}
              </Button>
            </div>
          </DialogContent>
        )}
      </Dialog>
    </div>
  );
}

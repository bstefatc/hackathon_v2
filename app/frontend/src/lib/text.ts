import type { CardStatus } from "./types";

/** plural("station", 1) -> "1 station"; plural("station", 3) -> "3 stations". */
export function plural(noun: string, n: number): string {
  return `${n} ${noun}${n === 1 ? "" : "s"}`;
}

export function statusLabel(status: CardStatus): string {
  return { current: "Current", needs_update: "Needs update", needs_replacement: "Replace the paper card" }[status];
}

export function eventLabel(status: CardStatus, language?: { name: string } | null): string {
  if (language && status === "needs_replacement") {
    return `New language at the station (${language.name}), paper waiting to be replaced`;
  }
  return {
    current: "Current (paper in place)",
    needs_update: "Board changed, STOP card hangs",
    needs_replacement: "New revision, paper waiting to be replaced",
  }[status];
}

/** "2026-12-14T09:00:00Z" -> "2026-12-14 09:00" (UTC, as stored). */
export const stamp = (iso: string): string => `${iso.slice(0, 10)} ${iso.slice(11, 16)}`;

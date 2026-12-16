import type { Me } from "./types";

/** The screens a role may be sent away from. The API checks the same rules (domain.md, Roles); this only mirrors them. */
export type RouteKey =
  | "halls"
  | "hall"
  | "station"
  | "waiting"
  | "requests"
  | "notes"
  | "positions"
  | "report"
  | "guide"
  | "questionnaire";

export interface Tab {
  label: string;
  to: string;
  /** Which `/api/nav` count to show after the label, hidden at zero. */
  count?: "waiting_cards" | "open_requests";
}

export const landingFor = (me: Me): string => me.landing;

const ADMINS = ["santa", "halls_administrator"];

export function canOpen(me: Me, route: RouteKey, params: { hallId?: number } = {}): boolean {
  const admin = ADMINS.includes(me.id);
  const reader = admin || me.id === "hall_responsible";
  switch (route) {
    case "halls":
    case "waiting":
      return admin;
    case "hall":
      if (me.id === "hall_responsible" && params.hallId !== undefined) return me.hall_id === params.hallId;
      return reader;
    case "station":
    case "notes":
    case "positions":
    case "guide":
      return reader;
    case "requests":
      return me.id === "santa" || me.id === "electronics_technician";
    case "report":
      return me.id === "santa";
    case "questionnaire":
      return me.id === "santa" || me.id === "seasonal_elf";
  }
}

export function tabsFor(me: Me): Tab[] {
  switch (me.id) {
    case "hall_responsible":
      return [{ label: me.hall_name ?? "Electronics", to: `/halls/${me.hall_id ?? 1}` }];
    case "electronics_technician":
      return [{ label: "Requests", to: "/requests", count: "open_requests" }];
    case "seasonal_elf":
      return [{ label: "Questionnaire", to: "/questionnaire" }];
    case "halls_administrator":
      return [
        { label: "Halls", to: "/halls" },
        { label: "Cards", to: "/waiting", count: "waiting_cards" },
      ];
    default:
      return [
        { label: "Halls", to: "/halls" },
        { label: "Cards", to: "/waiting", count: "waiting_cards" },
        { label: "Requests", to: "/requests", count: "open_requests" },
        { label: "Report", to: "/report" },
        { label: "Questionnaire", to: "/questionnaire" },
      ];
  }
}

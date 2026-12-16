import { canOpen, tabsFor, type RouteKey } from "@/lib/roles";
import { meFor } from "@/test/fixtures";

const ROUTES: RouteKey[] = ["halls", "hall", "station", "waiting", "requests", "notes", "report", "guide", "questionnaire"];

const ALLOWED: Record<string, RouteKey[]> = {
  santa: ROUTES,
  halls_administrator: ["halls", "hall", "station", "waiting", "notes", "guide"],
  hall_responsible: ["hall", "station", "notes", "guide"],
  electronics_technician: ["requests"],
  seasonal_elf: ["questionnaire"],
};

it("R1-38: canOpen follows the five-role matrix", () => {
  for (const [role, allowed] of Object.entries(ALLOWED)) {
    for (const route of ROUTES) {
      expect(canOpen(meFor(role), route, { hallId: 1 }), `${role} ${route}`).toBe(allowed.includes(route));
    }
  }
  expect(canOpen(meFor("hall_responsible"), "hall", { hallId: 2 })).toBe(false);
  expect(canOpen(meFor("halls_administrator"), "hall", { hallId: 2 })).toBe(true);
});

it("R1-38: landing routes per role", () => {
  const landing = Object.fromEntries(Object.keys(ALLOWED).map((r) => [r, meFor(r).landing]));
  expect(landing).toEqual({
    santa: "/halls",
    halls_administrator: "/halls",
    hall_responsible: "/halls/1",
    electronics_technician: "/requests",
    seasonal_elf: "/questionnaire",
  });
  expect(tabsFor(meFor("seasonal_elf")).map((t) => t.to)).toEqual(["/questionnaire"]);
});

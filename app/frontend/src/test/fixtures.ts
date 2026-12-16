import type { Me, Role } from "@/lib/types";

export const ROLES: Role[] = [
  { id: "santa", label: "Santa", can: "Superadmin: sees everything" },
  {
    id: "halls_administrator",
    label: "Halls administrator",
    can: "Sees halls and cards; selects elves for positions and removes them",
  },
  {
    id: "hall_responsible",
    label: "Electronics hall responsible",
    can: "Sees only the Electronics hall; fills its positions and keeps its station guides",
  },
  {
    id: "electronics_technician",
    label: "Electronics technician",
    can: "Changes boards and files board requests: sees only requests",
  },
  { id: "seasonal_elf", label: "Seasonal elf", can: "Fills in the questionnaire before the season" },
];

const LANDING: Record<string, string> = {
  hall_responsible: "/halls/1",
  electronics_technician: "/requests",
  seasonal_elf: "/questionnaire",
};

/** What GET /api/session returns for a role. */
export function meFor(roleId: string): Me {
  const role = ROLES.find((r) => r.id === roleId)!;
  const responsible = roleId === "hall_responsible";
  return {
    ...role,
    hall_id: responsible ? 1 : null,
    hall_name: responsible ? "Electronics" : null,
    landing: LANDING[roleId] ?? "/halls",
  };
}

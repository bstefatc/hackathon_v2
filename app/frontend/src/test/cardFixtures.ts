import type { CardDetail, CardText, StationDetail } from "@/lib/types";

export const LANGS = [
  { code: "en", name: "English" },
  { code: "pl", name: "Polski" },
];

export const STATION: StationDetail = {
  id: 3,
  name: "Soldering",
  hall: { id: 1, name: "Electronics" },
  responsible_role: { id: "setup_technician", label: "Setup technician" },
  languages: LANGS,
  is_owner: true,
  position_count: 3,
  boards: [
    {
      id: 1,
      code: "EL-01",
      name: "Controller",
      cards: [{ id: 14, code: "K-015", title: "Inspect the joints", status: "needs_replacement", revision: 2 }],
    },
  ],
};

export const TEXTS: CardText[] = [
  { language: "en", language_name: "English", title: "Inspect the joints", steps: ["Check the marking", "Call the responsible"], machine: false },
  { language: "pl", language_name: "Polski", title: "Kontrola lutów", steps: ["Sprawdź oznaczenie", "Wezwij odpowiedzialnego"], machine: false },
];

export const card = (over: Partial<CardDetail> = {}): CardDetail => ({
  id: 14,
  code: "K-015",
  status: "needs_replacement",
  revision: 2,
  board: { id: 1, code: "EL-01", name: "Controller" },
  station: { id: 3, name: "Soldering", hall: STATION.hall, responsible_role: STATION.responsible_role, languages: LANGS, position_count: 3 },
  new_language: null,
  texts: TEXTS,
  open_request: null,
  can_edit: true,
  ...over,
});

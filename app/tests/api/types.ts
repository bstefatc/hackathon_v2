export interface RoleRef {
  id: string;
  label: string;
}

export interface StationTile {
  id: number;
  name: string;
  responsible_role: RoleRef | null;
  positions_total: number;
  positions_filled: number;
  card_count: number;
  cards_not_current: number;
  printed_sheets: number;
  open_questions: number;
  can_read_notes: boolean;
}

export interface HallTile {
  id: number;
  name: string;
  icon: string;
  station_count: number;
  open_requests: number;
  open_questions: number;
}

export interface HallDetail {
  id: number;
  name: string;
  stations: StationTile[];
}

export interface StationDetail {
  id: number;
  name: string;
  hall: { id: number; name: string };
  responsible_role: RoleRef | null;
  boards: { id: number; code: string; name: string; cards: { id: number; code: string; title: string }[] }[];
  position_count: number;
}

export interface PositionsView {
  positions: { id: number; number: number; elf: unknown | null }[];
  free_groups: { elves: { id: number; code: string; language: { code: string } }[] }[];
}

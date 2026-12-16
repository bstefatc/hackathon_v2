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

export type CardStatus = 'current' | 'needs_update' | 'needs_replacement';

export interface CardRef {
  id: number;
  code: string;
  title: string;
  status: CardStatus;
  revision: number;
}

export interface StationDetail {
  id: number;
  name: string;
  hall: { id: number; name: string };
  responsible_role: RoleRef | null;
  boards: { id: number; code: string; name: string; cards: CardRef[] }[];
  position_count: number;
}

export interface LanguageRef {
  code: string;
  name: string;
}

export interface PositionsView {
  station: { id: number; name: string; hall: { id: number; name: string } };
  positions: { id: number; number: number; elf: { id: number; code: string; language: LanguageRef } | null }[];
  free_groups: { elves: { id: number; code: string; language: LanguageRef }[] }[];
  free_count: number;
  languages: LanguageRef[];
  /** Cards of the station in status current: the number a language arrival would move to paper to replace. */
  current_cards: number;
}

/** Answer of POST /api/positions/{id}/select: the new language, if the elf brought one, and how many cards it moved. */
export interface SelectResult {
  position: { id: number; number: number; elf: { id: number; code: string; language: LanguageRef } };
  new_language: LanguageRef | null;
  cards_to_replace: number;
}

export interface CardDetail {
  code: string;
  status: CardStatus;
  revision: number;
  board: { code: string; name: string };
  station: { name: string; languages: LanguageRef[]; position_count: number };
  /** The language that arrived at the station, until a revision or a confirm writes a newer history row. */
  new_language: LanguageRef | null;
  can_edit: boolean;
  texts: { language: string; language_name: string; title: string; steps: string[]; machine: boolean }[];
}

export interface HistoryRow {
  at: string;
  revision: number;
  status: CardStatus;
  request_code: string | null;
  language: { code: string; name: string } | null;
}

export interface PrintPayload {
  code: string;
  title: string;
  steps: string[];
  language: string;
  language_name: string;
  machine: boolean;
  board_code: string;
  station_name: string;
  revision: number;
  printed_at: string;
}

export interface RequestOut {
  id: number;
  code: string;
  created_at: string;
  closed_at: string | null;
  state: 'open' | 'closed';
  hall: { id: number; name: string };
  station: { id: number; name: string };
  board: { id: number; code: string; name: string };
  reason: string;
  cards: { code: string; status: CardStatus }[];
  total: number;
  updated: number;
  replaced: number;
}

export interface RequestOptions {
  halls: {
    id: number;
    name: string;
    stations: {
      id: number;
      name: string;
      boards: { id: number; code: string; name: string; cards: { id: number; code: string; title: string; status: CardStatus }[] }[];
    }[];
  }[];
}

/** Body of POST /api/requests. Every field but the two ids may be left out to provoke a refusal. */
export interface RequestPayload {
  station_id: number;
  board_id?: number;
  card_ids?: number[];
  reason?: string;
  stop_card_hung?: boolean;
}

/** One board at one station, resolved from the request form options: the ids the endpoint wants. */
export interface BoardTarget {
  stationId: number;
  boardId: number;
  cards: { id: number; code: string; status: CardStatus }[];
}

export interface WaitingRow {
  code: string;
  title: string;
  station_id: number;
  station_name: string;
  hall_name: string;
  board_code: string;
  board_name: string;
  responsible_role: RoleRef | null;
  revision: number;
}

export interface WaitingLists {
  needs_update: WaitingRow[];
  needs_replacement: WaitingRow[];
}

export interface ConfirmResult {
  card: CardDetail;
  closed_requests: string[];
}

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
  /** A filled position names the elf by code, years and language only: never an email, an address or a preference. */
  positions: { id: number; number: number; elf: { id: number; code: string; years: number; language: LanguageRef } | null }[];
  can_place: boolean;
  can_remove: boolean;
  free_groups: {
    station_id: number;
    /** "Most experience: Electronics › Soldering": the station the elves in the group have most experience with. */
    label: string;
    elves: { id: number; code: string; years: number; language: LanguageRef; prefers: string | null }[];
  }[];
  free_count: number;
  languages: LanguageRef[];
  /** Cards of the station in status current: the number a language arrival would move to paper to replace. */
  current_cards: number;
}

/** An elf a test placed through the real API: the position it sits in and the elf. */
export interface Placement {
  positionId: number;
  elfId: number;
}

/** Body of every refusal of the positions endpoints. */
export interface ApiRefusal {
  detail: string;
  code: string;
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

/** Body of POST /api/questionnaire. Every field may be left out or wrong to provoke a refusal. */
export interface QuestionnairePayload {
  experience_station_id?: number;
  years?: string | number;
  language?: string;
  contact_by?: 'email' | 'post';
  email?: string;
  postal_address?: string;
  preferred_station_id?: number;
}

/** Answer of POST /api/questionnaire: the worker code and the way the elf chose. Never the email or the address. */
export interface QuestionnaireReceipt {
  code: string;
  contact_by: 'email' | 'post';
}

/** Answer of GET /api/questionnaire; `answers` is the count of answers, for Santa only. */
export interface QuestionnaireView {
  halls: { id: number; name: string; stations: { id: number; name: string }[] }[];
  languages: LanguageRef[];
  answers: number | null;
}

/** One read of the privacy sweep: the path, the status and the body text. */
export interface ReadResult {
  path: string;
  status: number;
  text: string;
}

/** Answer of POST /api/stations/{id}/cards/{code}/notes: the id and the UTC month, nothing else. */
export interface NoteReceipt {
  id: number;
  month: string;
}

/** One note as a reader of the station sees it. */
export interface NoteOut {
  id: number;
  month: string;
  card_code: string;
  card_title: string;
  text: string;
  handled: boolean;
}

/** Answer of GET /api/stations/{id}/notes. */
export interface StationNotes {
  station: { id: number; name: string; hall: { id: number; name: string } };
  notes: NoteOut[];
}

/** One hall in one month of GET /api/report. */
export interface ReportMonth {
  avg_days: number | null;
  closed_requests: number;
  notes: number;
  guide_new: number;
  guide_repeat: number;
}

/** Answer of GET /api/report: counts by hall and month. */
export interface ReportView {
  months: string[];
  halls: {
    id: number;
    name: string;
    stations_with_role: number;
    stations_total: number;
    open_requests_no_role: number;
    printed_sheets: number;
    open_questions: number;
    months: Record<string, ReportMonth>;
  }[];
}

export type GuideState = 'open' | 'closed' | 'printed';

/** One question of a station guide as the API lists it: flat, English only, no asker, time or shift. */
export interface GuideQuestionOut {
  id: number;
  station_id: number;
  topic: string;
  state: GuideState;
  question: string;
  answer: string | null;
  checked_by_role: RoleRef | null;
  checked_at: string | null;
}

/** Answer of GET /api/stations/{id}/guide. `total` counts every question of the station, `questions` only the matches. */
export interface GuideList {
  station: {
    id: number;
    name: string;
    hall: { id: number; name: string };
    languages: LanguageRef[];
    responsible_role: RoleRef | null;
  };
  can_write: boolean;
  total: number;
  questions: GuideQuestionOut[];
}

/** Answer of POST /api/stations/{id}/guide/questions. */
export interface RecordedQuestion {
  question: GuideQuestionOut;
  message: string;
}

/** Body of PUT /api/guide/questions/{id}/answer. Every field may be left out or wrong to provoke a refusal. */
export interface AnswerPayload {
  question?: string;
  answer?: string;
  checked_by_role?: string | null;
  read_back_confirmed?: boolean;
}

/** One printed sheet: a block per station language, in station language order. */
export interface GuideSheet {
  question_id: number;
  station_name: string;
  topic: string;
  heading: string;
  blocks: { language: string; language_name: string; question: string; answer: string; kind: 'original' | 'machine' | 'missing' }[];
  checked_by: string;
  checked_at: string | null;
  printed_at: string;
}

/** Answer of the two print endpoints: the sheets, the contents page and a message. */
export interface GuidePrintResult {
  sheets: GuideSheet[];
  contents: {
    station_name: string;
    groups: { topic: string; items: { question: string; translations: Record<string, string> }[] }[];
    printed_at: string;
  };
  message: string;
}

/** Body of PUT /api/stations/{id}/guide/talk. */
export interface TalkPayload {
  changed?: string;
  missing?: string;
  wrong?: string;
}

/** Answer of GET /api/stations/{id}/guide/talk. */
export interface TalkOut {
  season: string;
  changed: string;
  missing: string;
  wrong: string;
}

/** A page of the app, named by what it shows: one read of the access sweep. The controller owns the route of each. */
export type PageName =
  | 'session'
  | 'nav'
  | 'halls'
  | 'hall'
  | 'station'
  | 'positions'
  | 'card'
  | 'notes'
  | 'guide'
  | 'waiting'
  | 'requests'
  | 'requestOptions'
  | 'questionnaire';

/** Where the access sweep reads the pages that depend on a hall: one hall, one station of it and one card of the station. */
export interface PageTarget {
  hallId: number;
  stationId: number;
  cardCode: string;
}

/** One read of the access sweep: the page, the status, and the refusal's code and detail when it is one. */
export interface PageRead {
  page: PageName;
  status: number;
  code: string | null;
  detail: string | null;
}

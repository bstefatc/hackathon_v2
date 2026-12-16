/** Response types mirroring server/schemas.py. */

export interface Role {
  id: string;
  label: string;
  can: string;
}

export interface Me extends Role {
  hall_id: number | null;
  hall_name: string | null;
  landing: string;
}

export interface SessionCreated {
  token: string;
  role: Me;
}

export interface Nav {
  waiting_cards: number | null;
  open_requests: number | null;
}

export type CardStatus = "current" | "needs_update" | "needs_replacement";

export interface RoleRef {
  id: string;
  label: string;
}

export interface HallTile {
  id: number;
  name: string;
  icon: "chip" | "saw" | "sew" | "book" | "gift" | "gear";
  station_count: number;
  open_requests: number;
  open_questions: number;
}

export interface StationTile {
  id: number;
  name: string;
  responsible_role: RoleRef | null;
  card_count: number;
  cards_not_current: number;
  printed_sheets: number;
  open_questions: number;
  positions_total: number;
  positions_filled: number;
  /** A number only for the station's own role (D-6). */
  can_read_notes: boolean;
}

export interface HallDetail {
  id: number;
  name: string;
  stations: StationTile[];
}

export interface Language {
  code: string;
  name: string;
}

export interface CardSummary {
  id: number;
  code: string;
  title: string;
  status: CardStatus;
  revision: number;
}

export interface BoardGroup {
  id: number;
  code: string;
  name: string;
  cards: CardSummary[];
}

export interface RequestOptionCard {
  id: number;
  code: string;
  title: string;
  status: CardStatus;
}

export interface RequestOptions {
  halls: {
    id: number;
    name: string;
    stations: {
      id: number;
      name: string;
      boards: { id: number; code: string; name: string; cards: RequestOptionCard[] }[];
    }[];
  }[];
}

export interface StationDetail {
  id: number;
  name: string;
  hall: { id: number; name: string };
  responsible_role: RoleRef | null;
  languages: Language[];
  boards: BoardGroup[];
  is_owner: boolean;
  /** Optional until the C1.4 fixtures carry it. */
  position_count?: number;
}

export interface CardText {
  language: string;
  language_name: string;
  title: string;
  steps: string[];
  machine: boolean;
}

export interface CardDetail {
  id: number;
  code: string;
  status: CardStatus;
  revision: number;
  board: { id: number; code: string; name: string };
  station: {
    id: number;
    name: string;
    hall: { id: number; name: string };
    responsible_role: RoleRef | null;
    languages: Language[];
    position_count: number;
  };
  /** R1-53: the language that arrived and sent this card to paper replacement; null otherwise. */
  new_language: Language | null;
  texts: CardText[];
  open_request: { id: number; code: string; reason: string } | null;
  can_edit: boolean;
}

export interface HistoryRow {
  at: string;
  revision: number;
  status: CardStatus;
  request_code: string | null;
  language: Language | null;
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
  state: "open" | "closed";
  hall: { id: number; name: string };
  station: { id: number; name: string };
  board: { id: number; code: string; name: string };
  reason: string;
  cards: { code: string; status: CardStatus }[];
  total: number;
  updated: number;
  replaced: number;
}

export interface RequestInput {
  station_id: number;
  board_id: number;
  card_ids: number[];
  reason: string;
  stop_card_hung: boolean;
}

export interface ConfirmResult {
  card: CardDetail;
  closed_requests: string[];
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

export interface NoteRow {
  id: number;
  month: string;
  card_code: string;
  card_title: string;
  text: string;
  handled: boolean;
}

export interface NotesList {
  station: { id: number; name: string; hall: { id: number; name: string } };
  notes: NoteRow[];
}

export type GuideState = "open" | "closed" | "printed";

export interface GuideQuestion {
  id: number;
  station_id: number;
  topic: string;
  state: GuideState;
  question: string;
  answer: string | null;
  checked_by_role: RoleRef | null;
  checked_at: string | null;
}

export interface GuideList {
  station: {
    id: number;
    name: string;
    hall: { id: number; name: string };
    languages: Language[];
    responsible_role: RoleRef | null;
  };
  can_write: boolean;
  total: number;
  questions: GuideQuestion[];
}

export interface GuideDetail extends GuideQuestion {
  default_checked_by: string;
}

export interface GuideWriteResult {
  question: GuideQuestion;
  message: string;
}

export interface ShownResult {
  topic: string;
  question: string;
  message: string;
}

export interface AnswerInput {
  question: string;
  answer: string;
  checked_by_role: string;
  read_back_confirmed: boolean;
}

export interface SheetBlock {
  language: string;
  language_name: string;
  question: string;
  answer: string;
  kind: "original" | "machine" | "missing";
}

export interface Sheet {
  question_id: number;
  station_name: string;
  topic: string;
  heading: string;
  blocks: SheetBlock[];
  checked_by: string;
  checked_at: string | null;
  printed_at: string;
}

export interface Contents {
  station_name: string;
  groups: { topic: string; items: { question: string; translations: Record<string, string> }[] }[];
  printed_at: string;
}

export interface GuidePrintResult {
  sheets: Sheet[];
  contents: Contents;
  message: string;
}

export interface Talk {
  season: string;
  changed: string;
  missing: string;
  wrong: string;
}

export interface ReportMonth {
  avg_days: number | null;
  closed_requests: number;
  notes: number;
  guide_new: number;
  guide_repeat: number;
}

export interface ReportHall {
  id: number;
  name: string;
  stations_with_role: number;
  stations_total: number;
  open_requests_no_role: number;
  printed_sheets: number;
  open_questions: number;
  months: Record<string, ReportMonth>;
}

export interface Report {
  months: string[];
  halls: ReportHall[];
}

export interface FreeElf {
  id: number;
  code: string;
  years: number;
  language: Language;
}

export interface PositionElfOption extends FreeElf {
  /** "<Hall> › <Station>" when the elf asked for a station; it never sorts or places (R1-43). */
  prefers: string | null;
}

export interface FreeGroup {
  station_id: number;
  label: string;
  elves: PositionElfOption[];
}

export interface PositionRow {
  id: number;
  number: number;
  elf: FreeElf | null;
}

export interface PositionsView {
  station: { id: number; name: string; hall: { id: number; name: string } };
  positions: PositionRow[];
  can_place: boolean;
  can_remove: boolean;
  free_count: number;
  free_groups: FreeGroup[];
  languages: Language[];
  current_cards: number;
}

export interface SelectResult {
  position: { id: number; number: number; elf: FreeElf };
  new_language: Language | null;
  cards_to_replace: number;
}

export interface RemoveResult {
  position: { id: number; number: number; elf: null };
}

export interface QuestionnaireView {
  halls: { id: number; name: string; stations: { id: number; name: string }[] }[];
  languages: Language[];
  /** The number of answers so far; santa only, null for the seasonal elf (D-77). */
  answers: number | null;
}

/** The body of POST /api/questionnaire: only the chosen contact field is sent (R1-56). */
export interface QuestionnaireAnswer {
  experience_station_id?: number;
  years: string;
  language?: string;
  contact_by?: "email" | "post";
  email?: string;
  postal_address?: string;
  preferred_station_id?: number;
}

export interface QuestionnaireResult {
  code: string;
  contact_by: "email" | "post";
}

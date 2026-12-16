import type {
  RequestOptions,
  CardDetail,
  AnswerInput,
  GuideDetail,
  GuideList,
  GuideWriteResult,
  ShownResult,
  GuidePrintResult,
  Talk,
  ConfirmResult,
  HallDetail,
  HallTile,
  HistoryRow,
  Me,
  Nav,
  NoteRow,
  NotesList,
  PositionsView,
  QuestionnaireAnswer,
  QuestionnaireResult,
  QuestionnaireView,
  RemoveResult,
  SelectResult,
  PrintPayload,
  RequestInput,
  Report, RequestOut, WaitingLists,
  Role,
  SessionCreated,
  StationDetail,
} from "./types";

const TOKEN_KEY = "station-cards-token";

export class ApiError extends Error {
  constructor(
    public status: number,
    public code: string,
    public detail: string,
  ) {
    super(detail);
    this.name = "ApiError";
  }
}

export const getToken = (): string | null => localStorage.getItem(TOKEN_KEY);

export function setToken(token: string | null) {
  if (token) localStorage.setItem(TOKEN_KEY, token);
  else localStorage.removeItem(TOKEN_KEY);
}

let onUnauthorized: (() => void) | null = null;

/** The SessionProvider registers what happens on a 401 (clear the session, show the picker). */
export function setUnauthorizedHandler(handler: (() => void) | null) {
  onUnauthorized = handler;
}

/** One call to the API: relative `/api` URL, Bearer token, JSON in and out, errors as ApiError. */
export async function request<T>(method: string, path: string, body?: unknown): Promise<T> {
  const headers: Record<string, string> = {};
  const token = getToken();
  if (token) headers.Authorization = `Bearer ${token}`;
  if (body !== undefined) headers["Content-Type"] = "application/json";
  let response: Response;
  try {
    response = await fetch(path, {
      method,
      headers,
      body: body === undefined ? undefined : JSON.stringify(body),
    });
  } catch {
    throw new ApiError(0, "NETWORK", "Could not reach the server.");
  }
  if (response.status === 204) return undefined as T;
  let data: { detail?: string; code?: string } | null = null;
  try {
    data = await response.json();
  } catch {
    data = null;
  }
  if (!response.ok) {
    if (response.status === 401) onUnauthorized?.();
    throw new ApiError(response.status, data?.code ?? "HTTP_ERROR", data?.detail ?? "Something went wrong.");
  }
  return data as T;
}

export const getRoles = () => request<Role[]>("GET", "/api/roles");
export const createSession = (roleId: string) =>
  request<SessionCreated>("POST", "/api/session", { role_id: roleId });
export const getMe = () => request<Me>("GET", "/api/session");
export const deleteSession = () => request<void>("DELETE", "/api/session");
export const logout = deleteSession;
export const getRequestOptions = () => request<RequestOptions>("GET", "/api/requests/options");
export const getNav = () => request<Nav>("GET", "/api/nav");
export const getHalls = () => request<HallTile[]>("GET", "/api/halls");
export const getHall = (id: number) => request<HallDetail>("GET", `/api/halls/${id}`);
export const getQuestionnaire = () => request<QuestionnaireView>("GET", "/api/questionnaire");
export const submitQuestionnaire = (answer: QuestionnaireAnswer) =>
  request<QuestionnaireResult>("POST", "/api/questionnaire", answer);
export const getPositions = (stationId: number) =>
  request<PositionsView>("GET", `/api/stations/${stationId}/positions`);
export const selectElf = (positionId: number, workerId: number | null) =>
  request<SelectResult>("POST", `/api/positions/${positionId}/select`, { worker_id: workerId });
export const removeElf = (positionId: number) =>
  request<RemoveResult>("POST", `/api/positions/${positionId}/remove`);
export const getStation = (id: number) => request<StationDetail>("GET", `/api/stations/${id}`);
const cardPath = (stationId: number, code: string) => `/api/stations/${stationId}/cards/${encodeURIComponent(code)}`;
export const getCard = (stationId: number, code: string) => request<CardDetail>("GET", cardPath(stationId, code));
export const getCardHistory = (stationId: number, code: string) =>
  request<HistoryRow[]>("GET", `${cardPath(stationId, code)}/history`);
export const getCardPrint = (stationId: number, code: string, lang: string) =>
  request<PrintPayload>("GET", `${cardPath(stationId, code)}/print?lang=${encodeURIComponent(lang)}`);
export const getRequests = () => request<RequestOut[]>("GET", "/api/requests");
export const fileRequest = (input: RequestInput) => request<RequestOut>("POST", "/api/requests", input);
export const saveRevision = (stationId: number, code: string, steps: Record<string, string[]>) =>
  request<CardDetail>("POST", `${cardPath(stationId, code)}/revision`, { steps });
export const confirmReplacement = (stationId: number, code: string, stopCardRemoved: boolean) =>
  request<ConfirmResult>("POST", `${cardPath(stationId, code)}/confirm`, { stop_card_removed: stopCardRemoved });
export const getReport = () => request<Report>("GET", "/api/report");
export const getWaiting = () => request<WaitingLists>("GET", "/api/cards/waiting");
export const leaveNote = (stationId: number, code: string, text: string) =>
  request<{ id: number; month: string }>("POST", `${cardPath(stationId, code)}/notes`, { text });
export const getNotes = (stationId: number) => request<NotesList>("GET", `/api/stations/${stationId}/notes`);
export const markNoteHandled = (id: number) => request<NoteRow>("POST", `/api/notes/${id}/handled`);
export const getGuide = (stationId: number, q = "") =>
  request<GuideList>("GET", `/api/stations/${stationId}/guide${q.trim() ? `?q=${encodeURIComponent(q)}` : ""}`);
export const getGuideQuestion = (id: number) => request<GuideDetail>("GET", `/api/guide/questions/${id}`);
export const recordQuestion = (stationId: number, topic: string, question: string) =>
  request<GuideWriteResult>("POST", `/api/stations/${stationId}/guide/questions`, { topic, question });
export const saveAnswer = (id: number, input: AnswerInput) =>
  request<GuideWriteResult>("PUT", `/api/guide/questions/${id}/answer`, input);
export const showSheet = (id: number) => request<ShownResult>("POST", `/api/guide/questions/${id}/shown`);
export const printQuestion = (id: number) => request<GuidePrintResult>("POST", `/api/guide/questions/${id}/print`);
export const printBinder = (stationId: number) =>
  request<GuidePrintResult>("POST", `/api/stations/${stationId}/guide/print`);
export const confirmQuestion = (id: number) =>
  request<GuideWriteResult>("POST", `/api/guide/questions/${id}/confirm`);
export const removeQuestion = (id: number) => request<{ message: string }>("DELETE", `/api/guide/questions/${id}`);
export const getTalk = (stationId: number) => request<Talk>("GET", `/api/stations/${stationId}/guide/talk`);
export const saveTalk = (stationId: number, input: Omit<Talk, "season">) =>
  request<{ talk: Talk; message: string }>("PUT", `/api/stations/${stationId}/guide/talk`, input);

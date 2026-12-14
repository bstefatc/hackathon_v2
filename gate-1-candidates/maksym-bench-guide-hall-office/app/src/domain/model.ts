export const today = "14 Dec 2026"
export const roles = {
  setup_technician: "Setup technician", shift_lead: "Shift lead",
  quality: "Quality", hall_admin: "Hall admin",
}
export type Role = keyof typeof roles
export const rows = ["E1", "E2", "E3"] as const
export const statusNames = {
  VERIFIED: "Verified", STOP_CARD: "Stop Card", PULLED_OPEN: "Pulled · open",
  UNCLASSIFIED: "Unclassified", NO_CARD: "Nothing on hook",
}
export type Status = keyof typeof statusNames
export type Revision = {
  code: string
  steps: string[]
  checks: string[]
  safetyCopy: string
  callRole: Role
  hollowPageId?: string
  status: "live" | "draft" | "superseded"
  verifiedDate?: string
  verifiedByRole?: Role
}
export type Pull = { reason: string; date: string; byRole: Role; active: boolean }
export type Entry = { date: string; role: Role; text: string; state?: Status }
export type Station = {
  id: string
  name: string
  row: typeof rows[number]
  safetyClass: "safety" | "plain" | null
  classificationNote: string
  callRole: Role
  revisions: Revision[]
  draft?: Revision
  pulls: Pull[]
  prints: { revCode: string; hook: 1; spares: number }[]
  history: Entry[]
  answer?: "matches" | "stale" | "withdrawn"
}
export type Demo = {
  stations: Station[]
  role: Role
  october: boolean
  fail: boolean
  complete: boolean
}
export const proposal = "Who does what: the shift lead takes a card down; at safety stations only a setup technician puts a new one up. (A team proposal, not yet agreed.)"
export const stopCopy = "This station is not checked right now. Do not start it. Call the shift lead."
export const live = (s: Station) => s.revisions.find(r => r.status === "live")
export const activePull = (s: Station) => s.pulls.find(p => p.active)
export const spareCount = (s: Station) => s.prints.reduce((n, p) => n + (p.revCode === live(s)?.code ? p.spares : 0), 0)
export function status(s: Station): Status {
  if (!s.safetyClass) return "UNCLASSIFIED"
  if (!live(s)) return "NO_CARD"
  if (activePull(s)) return s.safetyClass === "safety" ? "STOP_CARD" : "PULLED_OPEN"
  return "VERIFIED"
}
export function revisionCode(n: number): string {
  let letters = ""
  do {
    letters = String.fromCharCode(65 + n % 26) + letters
    n = Math.floor(n / 26) - 1
  } while (n >= 0)
  return "Rev " + letters
}
export function newDraft(s: Station): Revision {
  const prior = live(s)
  return {
    code: revisionCode(s.revisions.length), status: "draft",
    steps: prior?.steps ?? [], checks: prior?.checks ?? [],
    safetyCopy: prior?.safetyCopy ?? "", callRole: prior?.callRole ?? s.callRole,
    hollowPageId: prior?.hollowPageId,
  }
}
export const lines = (values: string[]) => values.map(v => v.trim()).filter(Boolean)
export function printBlock(s: Station, role: Role) {
  switch (status(s)) {
    case "UNCLASSIFIED": return "Quality has not classified this station. Ask Quality to classify it."
    case "NO_CARD": return "Nothing on this hook yet. A setup technician writes the first revision."
    case "PULLED_OPEN":
    case "STOP_CARD": return "This card was pulled. A setup technician must verify a new revision."
  }
  if (role !== "setup_technician" && role !== "shift_lead")
    return "Ask a setup technician or shift lead to print this card."
}
export function draftErrors(s: Station) {
  const safety = s.safetyClass === "safety"
  return {
    steps: !s.draft || !lines(s.draft.steps).length ? "Write at least one step." : undefined,
    checks: safety && !lines(s.draft?.checks ?? []).length ? "Add at least one check before switching on." : undefined,
    copy: safety && !s.draft?.safetyCopy.trim() ? "Add a safety note." : undefined,
  }
}
export function verifyBlock(d: Demo, s: Station, ran: boolean) {
  if (d.role !== "setup_technician") return "Only a setup technician verifies a card (they run the station)."
  if (!s.safetyClass) return printBlock(s, d.role)
  if (d.october) return "No setup technician is free to run the station." +
    (status(s) === "STOP_CARD" ? " The Stop Card stays up." : s.safetyClass === "plain" ? " The station stays open." : "")
  if (!ran) return "Run the station first. Tick the box when you have."
  return Object.values(draftErrors(s)).find(Boolean)
}
export const changed = (s: Station) => s.history.some(e => e.date === today && e.state)
export const ready = (d: Demo) => d.stations.filter(changed).every(s => s.answer)
export function report(stations: Station[], week: 49 | 50 | 51) {
  const cutoff = week === 49 ? 6 : week === 50 ? 13 : 14
  const snapshots = stations.map(s => s.history.filter(e => e.state && parseInt(e.date) <= cutoff).map(e => e.state))
  const verified = snapshots.filter(h => h.at(-1) === "VERIFIED").length
  const stopped = snapshots.filter(h => h.at(-1) === "STOP_CARD").length
  const ever = snapshots.filter(h => h.includes("VERIFIED")).length
  return { verified, stopped, unchecked: stations.length - verified - stopped, ever }
}

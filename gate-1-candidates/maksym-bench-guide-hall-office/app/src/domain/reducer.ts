import { seed } from "@/fixtures/stations"
import { activePull, changed, lines, live, newDraft, printBlock, ready, spareCount, status, today, verifyBlock,
  type Demo, type Role, type Revision, type Station, type Status } from "./model"

export type Action =
  | { type: "reset" | "complete" }
  | { type: "role"; role: Role }
  | { type: "toggle"; key: "october" | "fail"; value: boolean }
  | { id: string } & (
    | { type: "edit"; patch: Partial<Pick<Revision, "steps" | "checks" | "callRole" | "safetyCopy" | "hollowPageId">> }
    | { type: "verify"; ran: boolean; hung: boolean; recovered: number }
    | { type: "pull"; reason: string }
    | { type: "classify"; kind: "safety" | "plain"; note: string }
    | { type: "print"; code: string; spares: number }
    | { type: "answer"; answer: "matches" | "stale" }
    | { type: "swap" }
  )

export function reducer(d: Demo, action: Action): Demo {
  if (action.type === "reset") return seed()
  if (action.type === "role") return { ...d, role: action.role }
  if (action.type === "toggle") return { ...d, [action.key]: action.value }
  const lead = d.role === "shift_lead"
  if (action.type === "complete") return lead && ready(d) ? { ...d, complete: true } : d
  if (!("id" in action)) return d
  const old = d.stations.find(s => s.id === action.id)
  if (!old) return d
  const s: Station = { ...old, history: [...old.history] }
  const prior = live(s)
  let complete = d.complete
  function log(text: string, state?: Status) {
    s.history.push({ date: today, role: d.role, text, state })
    if (state) {
      complete = false
      s.answer = undefined
    }
  }
  switch (action.type) {
    case "edit":
      if (d.role !== "setup_technician" || !s.safetyClass) return d
      s.draft = { ...(s.draft ?? newDraft(s)), ...action.patch }
      break
    case "verify": {
      const r = s.draft
      if (!r || verifyBlock(d, s, action.ran)) return d
      const replacing = !!activePull(s)
      if (replacing && !action.hung) return d
      const next: Revision = { ...r, status: "live", steps: lines(r.steps), checks: lines(r.checks),
        safetyCopy: r.safetyCopy.trim(), verifiedDate: today, verifiedByRole: d.role }
      s.revisions = s.revisions.map<Revision>(rev => rev === prior ? { ...rev, status: "superseded" } : rev).concat(next)
      s.pulls = s.pulls.map(p => ({ ...p, active: false }))
      s.draft = undefined
      s.callRole = r.callRole
      log("Verified " + next.code + (prior ? " · superseded " + prior.code : ""), "VERIFIED")
      if (replacing && prior) {
        const total = spareCount(old)
        const recovered = Math.min(total, Math.max(0, Math.floor(action.recovered) || 0))
        log("Hung " + next.code + " · old spare cards found: " + recovered + " of " + total)
        if (total > recovered) log((total - recovered) + " unrecovered spare(s) of " + prior.code)
      }
      break
    }
    case "pull":
      if (!lead || status(s) !== "VERIFIED" || action.reason.trim().length < 5) return d
      s.pulls = [...s.pulls, { date: today, byRole: d.role, active: true, reason: action.reason.trim() }]
      log("Pulled " + prior?.code + " · " + action.reason.trim(), status(s))
      s.answer = old.answer === "stale" ? "stale" : "withdrawn"
      break
    case "classify":
      if (d.role !== "quality" || s.safetyClass) return d
      s.safetyClass = action.kind
      s.classificationNote = action.note.trim()
      log("Classified as " + action.kind + (s.classificationNote ? " · " + s.classificationNote : ""), status(s))
      break
    case "print":
      if (printBlock(s, d.role) || action.code !== prior?.code || !Number.isInteger(action.spares) || action.spares < 0 || action.spares > 5) return d
      s.prints = [...s.prints, { revCode: action.code, hook: 1, spares: action.spares }]
      log("Printed " + action.code + ": 1 hook + " + action.spares + " spares")
      break
    case "answer":
      if (!lead || complete || !changed(s) || activePull(s)) return d
      s.answer = action.answer
      break
    case "swap":
      if (!lead || s.safetyClass !== "plain" || s.answer !== "stale" || status(s) !== "VERIFIED") return d
      s.answer = "matches"
      log("Swapped stale copy for " + prior?.code)
      break
  }
  return { ...d, complete, stations: d.stations.map(item => item === old ? s : item) }
}

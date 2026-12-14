import { useState } from "react"
import { ChevronDown, CircleOff, FilePenLine, History } from "lucide-react"
import { activePull, live, newDraft, proposal, roles, status, verifyBlock, type Station } from "@/domain/model"
import { useDemo } from "@/store"
import { Button } from "./ui/button"
import { Classify, OctoberHold, PullDialog } from "./Actions"
import { Preview, PrintCard, PrintSheet, StopCard } from "./Paper"
import { HollowLinkPanel } from "./Hollow"
import { BackLink, Notice, StatusTag } from "./common"

function StationHistory({ station }: { station: Station }) {
  return <section className="history">
    <h3><History size={17}/>History</h3>
    {!station.history.length && <p>No changes recorded yet.</p>}
    <ol>{station.history.slice().reverse().map((entry, index) => <li key={station.history.length - index}>
      <p>{entry.text.includes("unrecovered") && <svg aria-label="Unrecovered spare" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2"><circle cx="12" cy="5" r="3"/><path d="M12 8v8a5 5 0 0 1-10 0v-3l3 3"/></svg>}{entry.text}</p>
      <small>{entry.date} · {roles[entry.role]}</small>
    </li>)}</ol>
  </section>
}

function More({ station: s }: { station: Station }) {
  return <details className="more">
    <summary>More about this card<ChevronDown/></summary>
    <div className="more-body">
      <StationHistory station={s}/>
      <div className="stack">
        <h3>Station class</h3>
        <p>{s.safetyClass === "safety" ? "Safety station" : s.safetyClass ? "Plain station" : "Not sorted yet"} · Invented for demo (A-104)</p>
        {s.classificationNote && <p>Quality note · {s.classificationNote}</p>}
        <small>{proposal} (A-103)</small>
        <HollowLinkPanel id={live(s)?.hollowPageId}/>
      </div>
    </div>
  </details>
}

const explanation = {
  VERIFIED: "A setup technician ran this station and checked the steps.",
  STOP_CARD: "Keep the Stop Card up until a setup technician verifies the replacement.",
  PULLED_OPEN: "The station stays open while a setup technician fixes the card.",
  NO_CARD: "A setup technician writes the first revision.",
  UNCLASSIFIED: "Quality must sort this station before anyone can write or print its card.",
}

function NextStep({ station: s }: { station: Station }) {
  const { demo } = useDemo()
  const [pull, setPull] = useState(false)
  const [refused, setRefused] = useState(false)
  const state = status(s)
  const tech = demo.role === "setup_technician"
  const lead = demo.role === "shift_lead"
  const ready = state === "VERIFIED"
  const stop = state === "STOP_CARD"
  const pulled = activePull(s)
  const pending = demo.stations.find(item => !item.safetyClass)
  return <>
    <h2>What happens next</h2>
    <StatusTag state={state}/>
    <p>{explanation[state]}</p>
    {pulled && <p><b>Why it was taken down</b><br/>{pulled.reason}</p>}
    <OctoberHold station={s}/>
    {demo.role === "hall_admin" && <Button size="lg" onClick={() => location.hash = "#/report"}>See the hall report</Button>}
    {demo.role === "quality" && (!s.safetyClass ? <Classify station={s}/> :
      <Button size="lg" onClick={() => location.hash = pending ? "#/station/" + pending.id : "#/"}>
        {pending ? "Sort " + pending.id : "Back to the hall"}
      </Button>)}
    {lead && ready && <Button size="lg" onClick={() => setPull(true)}><CircleOff/>Pull card</Button>}
    {pull && <PullDialog station={s} close={() => setPull(false)}/>}
    {lead && !ready && !stop && <Button size="lg" onClick={() => location.hash = "#/handover"}>Do the handover</Button>}
    {tech && !s.safetyClass && <Button size="lg" onClick={() => location.hash = "#/"}>Back to the hall</Button>}
    {tech && ready && <PrintCard station={s}/>}
    {tech && s.safetyClass && <Button variant={ready ? "outline" : "default"} size={ready ? "default" : "lg"} onClick={() => location.hash = "#/task/" + (pulled ? "fix/" : "new/") + s.id}>
      <FilePenLine/>{s.draft ? "Resume " + s.draft.code : live(s) ? "Write " + newDraft(s).code : "Write the first revision"}
    </Button>}
    {stop && (lead || tech) && <PrintSheet label="Print Stop Card" secondary={tech}><StopCard station={s}/></PrintSheet>}
    {!(tech && ready) && <PrintCard station={s} secondary/>}
    {ready && !lead && <small>If something looks wrong, ask the shift lead to take the card down.</small>}
    {!tech && s.safetyClass && <>
      <Button variant="ghost" onClick={() => setRefused(true)}>Verify{s.draft ? " " + s.draft.code : " a revision"}</Button>
      {refused && <Notice>{verifyBlock(demo, s, false)}</Notice>}
    </>}
  </>
}

export function StationPage({ station: s }: { station: Station }) {
  const state = status(s)
  const revision = state === "VERIFIED" ? live(s) : undefined
  return <main className="station" tabIndex={-1}>
    <BackLink/>
    <div className="station-heading">
      <h1>{s.id} · {s.name}</h1>
      <span>Row {s.row} · {s.safetyClass === "safety" ? "Safety station" : s.safetyClass ? "Plain station" : "Awaiting Quality"}</span>
    </div>
    <div className="columns">
      <section className="stage" aria-label="Card preview">
        {revision || state === "STOP_CARD" ? <>
          <div className="caption"><h2>{revision ? "Bench Card" : "Stop Card"}</h2><small>A6 · 105 × 148 mm</small></div>
          {revision ? <Preview station={s} revision={revision}/> : <StopCard station={s}/>}
        </> : <div className="empty">
          <StatusTag state={state}/>
          <h2>{state === "PULLED_OPEN" ? "Card taken down" : "Nothing on this hook yet"}</h2>
          <p>{state === "PULLED_OPEN" ? "The station stays open." : !s.safetyClass ? "Ask Quality to classify this station." : "The first card will appear here."}</p>
        </div>}
      </section>
      <aside className="panel stack" aria-label="Card actions">
        <NextStep station={s}/>
      </aside>
    </div>
    <More station={s}/>
  </main>
}

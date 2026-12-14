import { useState } from "react"
import { Check, ClipboardCheck } from "lucide-react"
import { activePull, changed, live, proposal, ready, report, rows, status, today, type Station } from "@/domain/model"
import { useDemo } from "@/store"
import { PullDialog } from "./Actions"
import { Button } from "./ui/button"
import { Tabs, TabsList, TabsTrigger, TabsContent } from "./ui/tabs"
import { BackLink, Choice, labels, Notice, StatusTag, StopIcon } from "./common"
import { PrintSheet } from "./Paper"

function CheckRow({ station: s }: { station: Station }) {
  const { demo, dispatch } = useDemo()
  const lead = demo.role === "shift_lead"
  const [pull, setPull] = useState(false)
  const r = live(s)
  const prior = s.revisions.at(-2)
  const stale = s.answer === "stale" && !activePull(s)
  const safety = s.safetyClass === "safety"
  const state = stale ? (safety ? "STOP_CARD" : "PULLED_OPEN") : status(s)
  const answers = { matches: r ? "Hook matches " + r.code : "Hook empty", stale: "Stale copy found" }
  return <li className="check-row">
    <div>
      <a href={"#/station/" + s.id}>{s.id} · {s.name}</a>
      <p><StatusTag state={state}/> {r?.code}{prior && " · was " + prior.code}</p>
    </div>
    {!activePull(s) ? <fieldset disabled={!lead || demo.complete}>
      <legend className="sr-only">Check hook at {s.id}</legend>
      {(["matches", "stale"] as const).map(value => <label key={value}>
        <input type="radio" name={s.id} value={value} checked={s.answer === value}
          aria-label={s.id + " · " + answers[value]}
          onChange={() => dispatch({ type: "answer", id: s.id, answer: value })}/>
        {answers[value]}
      </label>)}
    </fieldset> : <strong>{s.safetyClass === "safety" ? "Stop Card up" : "Card pulled"}</strong>}
    {stale && safety && <div className="stale">
      <Notice>
        <strong><StopIcon/>Old card on the hook. Take it down now.</strong>
        <small>At a safety station this stops the trial (team proposal, not yet agreed).</small>
      </Notice>
      {lead && r && <Button size="lg" variant="destructive" onClick={() => setPull(true)}>Take the card down</Button>}
      {pull && <PullDialog station={s} close={() => setPull(false)}/>}
    </div>}
    {stale && !safety && r && lead &&
      <Button size="lg" onClick={() => dispatch({ type: "swap", id: s.id })}>Swap the card now</Button>}
  </li>
}

export function HandoverList() {
  const { demo, dispatch } = useDemo()
  const stations = demo.stations.filter(changed)
  const lead = demo.role === "shift_lead"
  return <main tabIndex={-1} className="view">
    <BackLink/>
    <h1>Handover</h1>
    <p>Week 51 · Monday {today}. Check each changed station against the Change strip.</p>
    {!lead && <p>Read only. The shift lead checks the hooks.</p>}
    <a className="back" href="#/prints/strip">Open Change strip</a>
    <ul>{stations.map(s => <CheckRow station={s} key={s.id}/>)}</ul>
    <div className="completion">
      <p role="status">{demo.complete ? "Handover complete" : stations.filter(s => s.answer).length + " of " + stations.length + " checked"}</p>
      {lead && !demo.complete && <Button size="lg" disabled={!ready(demo)} onClick={() => dispatch({ type: "complete" })}>
        <ClipboardCheck data-icon="inline-start"/>Complete handover
      </Button>}
    </div>
    <small>{proposal}</small>
  </main>
}

function cell(value: number, total?: number) {
  if (value > 0 && value < 5) return <span className="hidden-count">fewer than 5 · hidden</span>
  return total ? Math.round(value / total * 100) + "%" : value
}

export function HallReport() {
  const { demo } = useDemo()
  const columns = ["Ready to use", "Stop", "Not sorted yet / No card yet / Being fixed", "Stations with a checked card history"]
  return <main tabIndex={-1} className="view report">
    <BackLink/>
    <h1>Electronics hall report</h1>
    <p>Equipment counts for this hall only. No names, roles, shifts or durations.</p>
    <p>Small numbers (1–4) are hidden so nobody can be picked out. The limit of 5 is a proposal; the Works Council will set it.</p>
    <details className="source-note"><summary>Source</summary>EIR-05 · Works Council feedback</details>
    <table><caption>Weekly snapshots through {today}</caption>
      <thead><tr><th scope="col">Week</th>{columns.map(c => <th key={c} scope="col">{c}</th>)}</tr></thead>
      <tbody>{([49, 50, 51] as const).map(week => {
        const { verified, stopped, unchecked, ever } = report(demo.stations, week)
        return <tr key={week}><th scope="row">{week}</th>
          {[verified, stopped, unchecked, ever].map((n, i) =>
            <td key={columns[i]} data-label={columns[i]}>{cell(n, i === 3 ? demo.stations.length : undefined)}</td>)}
        </tr>
      })}</tbody>
    </table>
    <p>The percentage shows how many stations had at least one checked card by that week.</p>
    <h2>By shift</h2>
    <p>Shift counts are hidden because only one setup technician works nights.</p>
  </main>
}

const arrival = "For every arrival. Nothing about who reads this is recorded."
function ArrivalSheet({ walk }: { walk: boolean }) {
  const { demo } = useDemo()
  return <article className="paper arrival">
    <header><h2>{walk ? "First-Hour Walk" : "Change strip"}</h2><p>Electronics hall · {today}</p></header>
    {walk ? <ol>
      <li>Leave your things in the locker.</li>
      <li>Check your ESD strap at the tester.</li>
      {rows.map(row => <li key={row}><b>Row {row}</b> · {demo.stations.filter(s => s.row === row).map(s => s.name).join(", ")}.</li>)}
      <li>Find the card on the hook beside each station label. Check the revision.</li>
      <li>If it looks wrong, stop and call the shift lead. Ask the setup technician about checks.</li>
    </ol> : <section>
      <h3>Changes since last season</h3>
      {demo.stations.filter(s => s.history.length).map(s => <div key={s.id} className="strip-line">
        <span>{s.id} · {s.name}</span><b>{status(s) === "VERIFIED" ? live(s)?.code : labels[status(s)]}</b>
      </div>)}
    </section>}
    <footer>{arrival}</footer>
  </article>
}

export function Prints() {
  const [format, setFormat] = useState<"A5" | "A6">("A6")
  return <main tabIndex={-1} className="prints">
    <BackLink/>
    <Tabs defaultValue={location.hash.endsWith("/strip") ? "strip" : "walk"}>
      <TabsList aria-label="Print type">
        <TabsTrigger value="walk"><Check aria-hidden/>First-Hour Walk</TabsTrigger>
        <TabsTrigger value="strip"><Check aria-hidden/>Change strip</TabsTrigger>
      </TabsList>
      {["walk", "strip"].map(view => <TabsContent value={view} key={view}>
        <div className="paper-frame"><ArrivalSheet walk={view === "walk"}/></div>
        <div className="print-settings panel stack">
          <h1>Arrival prints</h1>
          <span>Paper size</span>
          <Choice label="Paper size" value={format} options={{ A6: "A6 · 105 × 148 mm", A5: "A5 · 148 × 210 mm" }} onChange={setFormat}/>
          <PrintSheet key={format} label={view === "walk" ? "Print First-Hour Walk" : "Print Change strip"} format={format}>
            <ArrivalSheet walk={view === "walk"}/>
          </PrintSheet>
        </div>
      </TabsContent>)}
    </Tabs>
  </main>
}

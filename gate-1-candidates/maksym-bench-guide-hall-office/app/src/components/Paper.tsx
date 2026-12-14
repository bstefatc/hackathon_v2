import { useEffect, useRef, useState, type ReactNode } from "react"
import { createPortal } from "react-dom"
import { CircleCheck, OctagonAlert, Phone, Printer, Square, RotateCw } from "lucide-react"
import { lines, live, printBlock, roles, stopCopy, type Revision, type Station } from "@/domain/model"
import { useDemo } from "@/store"
import { Button } from "./ui/button"
import { Choice, Notice } from "./common"

export function BenchCard({ station, revision }: { station: Station; revision: Revision }) {
  const r = revision
  const draft = r.status === "draft"
  const checks = lines(r.checks)
  const steps = lines(r.steps)
  return <article className="paper bench" aria-label="Bench Card">
    <header>
      <div className="stamp" aria-label={station.id + " · " + r.code}><span>{station.id}</span><span>{r.code}</span></div>
      <h2>{station.name}</h2>
    </header>
    {draft ? <div className="seal draft">Draft · not verified</div> :
      <div className="seal"><CircleCheck size={18}/><b>Verified</b> · {r.verifiedDate} · {roles[r.verifiedByRole!]}</div>}
    {(draft || checks.length > 0) && <section>
      <h3>Checks before switching on</h3>
      {checks.map((check, idx) => <p className="precheck" key={idx}><Square size={15} />{check}</p>)}
      {draft && !checks.length && <p className="draft-empty">No checks yet</p>}
    </section>}
    <section>
      <h3>Steps</h3>
      <ol>{steps.map((step, idx) => <li key={idx}>{step}</li>)}</ol>
      {draft && !steps.length && <p className="draft-empty">No steps yet</p>}
    </section>
    <footer>
      {r.safetyCopy.trim() ? <p className="safety-copy">{r.safetyCopy}</p> :
        draft && <p className="draft-empty">No safety note yet</p>}
      <strong>If it looks wrong, stop and call.</strong>
      <p className="call"><Phone size={16}/>Call: {roles[r.callRole]}</p>
    </footer>
  </article>
}

export function StopCard({ station }: { station: Station }) {
  return <article className="paper stop-paper">
    <header><div className="stamp">{station.id}</div><h2>{station.name}</h2></header>
    <div><OctagonAlert size={88} strokeWidth={2.25}/><h3>Stop Card</h3></div>
    <p>{stopCopy}</p>
  </article>
}

type PrintProps = {
  label: string; children: ReactNode; block?: string; copies?: number
  secondary?: boolean; onPrint?: () => void; format?: "A6" | "A5"
}
export function PrintSheet({ label, children, block, copies = 1, secondary, onPrint, format = "A6" }: PrintProps) {
  const { demo, dispatch } = useDemo()
  const [phase, setPhase] = useState<"idle" | "busy" | "error" | "blocked" | "done">("idle")
  const timer = useRef<number | undefined>(undefined)
  useEffect(() => () => clearTimeout(timer.current), [])
  const busy = phase === "busy"
  function print() {
    if (block) return setPhase("blocked")
    setPhase("busy")
    timer.current = window.setTimeout(() => {
      if (demo.fail) {
        dispatch({ type: "toggle", key: "fail", value: false })
        return setPhase("error")
      }
      try {
        window.print()
        onPrint?.()
        setPhase("done")
      } catch { setPhase("error") }
    }, 600)
  }
  return <div className="stack print-control">
    <Button className="print-button" variant={secondary ? "outline" : "default"} size={secondary ? "default" : "lg"}
      onClick={print} disabled={busy} aria-busy={busy}>
      {phase === "error" ? <RotateCw data-icon="inline-start"/> : <Printer data-icon="inline-start"/>}
      {busy ? "Preparing print…" : phase === "error" ? "Retry" : label}
    </Button>
    {phase === "blocked" && block && <Notice>{block}</Notice>}
    {phase === "error" && <Notice>Print failed. Check the printer and retry.</Notice>}
    {phase === "done" && <small role="status">Sent to the print dialog.</small>}
    {busy && createPortal(<div className="print-output" aria-hidden>
      {Array.from({ length: copies }, (_, i) => <div data-paper={format} key={i}>{children}</div>)}
    </div>, document.body)}
  </div>
}


export function Preview({ station, revision }: { station: Station; revision: Revision }) {
  const tooLong = lines(revision.steps).length > 10 || [...revision.steps, ...revision.checks, revision.safetyCopy].join("").length > 480
  return <div className="paper-frame">
    {tooLong && <Notice>Card too long for A6</Notice>}
    <BenchCard station={station} revision={revision}/>
  </div>
}

export function PrintCard({ station, secondary, done }: {
  station: Station; secondary?: boolean; done?: () => void
}) {
  const { demo, dispatch } = useDemo()
  const [spares, setSpares] = useState("0")
  const revision = live(station)
  const block = printBlock(station, demo.role)
  return <>
    {!block && <div className="spares">
      <span>Spare copies</span>
      <Choice label="Spare copies" options={{ 0: "0", 1: "1", 2: "2", 3: "3", 4: "4", 5: "5" }} value={spares} onChange={setSpares}/>
    </div>}
    <PrintSheet key={block + ":" + revision?.code + ":" + spares} label={block ? "Print Bench Card" : "Print " + revision?.code}
      block={block} secondary={secondary} copies={1 + Number(spares)}
      onPrint={() => {
        dispatch({ type: "print", id: station.id, code: revision!.code, spares: Number(spares) })
        done?.()
      }}>
      {revision && <BenchCard station={station} revision={revision}/>}
    </PrintSheet>
  </>
}

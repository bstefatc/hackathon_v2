import { useEffect, useRef, useState } from "react"
import { ArrowLeft, ChevronRight, Sparkles } from "lucide-react"
import { activePull, live, proposal, status, type Station } from "@/domain/model"
import { useDemo } from "@/store"
import { Classify, consequence, Editor, Hang, OctoberHold, PullReason, Verify } from "./Actions"
import { BackLink, StatusTag } from "./common"
import { roleTasks, tasks } from "./Home"
import { Preview, PrintCard, PrintSheet, StopCard } from "./Paper"
import { Button } from "./ui/button"

const lengths = { new: 4, fix: 4, pull: 3, sort: 2, print: 2 }
type Flow = keyof typeof lengths

function choices(task: Flow, stations: Station[]) {
  switch (task) {
    case "sort": return stations.filter(s => !s.safetyClass)
    case "print":
    case "pull": return stations.filter(s => status(s) === "VERIFIED")
    case "fix": return stations.filter(activePull)
    case "new": return stations.filter(s => s.safetyClass).sort((a, b) => Number(!!live(a)) - Number(!!live(b)))
  }
}

function StationPicker({ task, choose }: { task: Flow; choose: (station: Station) => void }) {
  const { demo } = useDemo()
  const stations = choices(task, demo.stations)
  return <>
    <h2>Choose a station</h2>
    {!stations.length && <p>{task === "sort" ? "All stations are sorted." : task === "fix" ?
      "No cards are waiting to be fixed." : "No stations have a card ready to use."}</p>}
    <div className="picker">{stations.map(s =>
      <button key={s.id} onClick={() => choose(s)}>
        <span><b>{s.id} · {s.name}</b><small>Row {s.row}{s.draft && " · Draft " + s.draft.code}</small></span>
        <StatusTag state={status(s)}/><ChevronRight size={20}/>
      </button>)}</div>
  </>
}

function Success({ station: s, task }: { station: Station; task: Flow }) {
  const state = status(s)
  const pulled = task === "pull"
  return <div className="stack success">
    {state !== "STOP_CARD" && <Sparkles className="sparkle" size={40} aria-hidden/>}
    <h1>{pulled ? "Card taken down" : task === "sort" ? "Station sorted" : "Sent to the print dialog."}</h1>
    <p>{s.id} · {s.name}</p>
    {pulled && <StatusTag state={state}/>}
    {state === "STOP_CARD" && <>
      <StopCard station={s}/>
      <PrintSheet label="Print Stop Card"><StopCard station={s}/></PrintSheet>
    </>}
    {task === "sort" && <p>This is a {s.safetyClass} station. A setup technician can write its first card.</p>}
    <a className="back" href="#/"><ArrowLeft/>Back to the hall</a>
  </div>
}

export function GuidedFlow({ task, stationId }: { task: string; stationId?: string }) {
  const { demo } = useDemo()
  if (!Object.hasOwn(lengths, task) || !roleTasks[demo.role].some(key => key === task)) {
    return <main className="flow stack" tabIndex={-1}><BackLink/><h1>Choose a task for your role</h1>
      <p>This task is unavailable for your current role. Return to the hall or change your role.</p></main>
  }
  const selected = stationId && (task === "new" || task === "fix")
    ? choices(task, demo.stations).find(s => s.id === stationId) : undefined
  return <Steps task={task as Flow} selected={selected}/>
}

function Steps({ task, selected }: { task: Flow; selected?: Station }) {
  const { demo, dispatch } = useDemo()
  const [id, setId] = useState(selected?.id ?? "")
  const [step, setStep] = useState(selected ? 2 : 1)
  const [reason, setReason] = useState("")
  const [invalid, setInvalid] = useState(false)
  const main = useRef<HTMLElement>(null)
  const s = demo.stations.find(item => item.id === id)
  const current = s && live(s)
  const writing = task === "new" || task === "fix"
  const replacing = writing && s && activePull(s)
  const total = lengths[task]
  const done = () => setStep(total + 1)
  const next = () => setStep(step + 1)
  useEffect(() => {
    if (writing && step === 2 && s && !s.draft) dispatch({ type: "edit", id: s.id, patch: {} })
  }, [writing, step, s, dispatch])
  useEffect(() => {
    main.current?.focus({ preventScroll: true })
    window.scrollTo(0, 0)
  }, [step])
  function choose(station: Station) {
    setId(station.id)
    setReason(station.answer === "stale" ? "Stale copy found at handover" : "")
    setInvalid(false)
    next()
  }
  function back() {
    if (step === 1) location.hash = "#/"
    else if ((selected && step === 2) || (writing && step === 4 && !replacing)) location.hash = "#/station/" + id
    else setStep(step - 1)
  }
  return <main className="flow stack" ref={main} tabIndex={-1}>
    {step > total && s ? <Success station={s} task={task}/> : <>
      <div className="progress-row">
        <button onClick={back}><ArrowLeft size={20}/>Back</button>
        <b>Step {step} of {total}</b><a href={selected ? "#/station/" + id : "#/"}>Cancel</a>
      </div>
      <h1>{tasks[task]}</h1>
      {step === 1 || !s ? <StationPicker task={task} choose={choose}/> : <>
        <p className="picked">{s.id} · {s.name} · {s.safetyClass ? s.safetyClass + " station" : "Not sorted yet"}</p>
        {task === "sort" && <Classify station={s} done={done}/>}
        {task === "pull" && (step === 2 ? <>
          <PullReason reason={reason} invalid={invalid} setReason={value => { setReason(value); setInvalid(false) }}/>
          <Button size="lg" onClick={() => reason.trim().length < 5 ? setInvalid(true) : next()}>Review reason</Button>
        </> : <>
          <h2>Pull {live(s)?.code}?</h2>
          <p>{reason}</p><p>{consequence(s)}</p><small>{proposal}</small>
          <Button size="lg" onClick={() => { dispatch({ type: "pull", id, reason }); done() }}>Pull card</Button>
        </>)}
        {writing && s.draft && <>
          {activePull(s) && <p><b>Why it was taken down</b><br/>{activePull(s)?.reason}</p>}
          <OctoberHold station={s}/>
          {step === 2 && <Editor station={s} review={next}/>}
          {step < 4 && <Preview station={s} revision={s.draft}/>}
          {step === 3 && <Verify station={s} done={next} fix={() => setStep(2)}/>}
          {step === 4 && replacing && <Hang station={s} done={() => location.hash = "#/station/" + id} fix={() => setStep(2)}/>}
        </>}
        {(task === "print" || (step === 4 && !replacing)) && current && <>
          <h2>{writing ? "Verified · " : "Print "}{current.code}</h2>
          <PrintCard station={s} done={done}/>
          <Preview station={s} revision={current}/>
        </>}
      </>}
    </>}
  </main>
}

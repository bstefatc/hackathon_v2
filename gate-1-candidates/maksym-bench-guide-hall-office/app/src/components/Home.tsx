import { useRef, useState } from "react"
import { CalendarDays, ChartColumn, ChevronRight, CircleAlert, ClipboardCheck, FilePlus2, ListChecks, Printer,
  Search, SearchCheck, Wrench, type LucideIcon } from "lucide-react"
import { changed, live, status, statusNames, type Role, type Station } from "@/domain/model"
import { useDemo } from "@/store"
import { Button } from "./ui/button"
import { labels, StatusTag } from "./common"

export const tasks = {
  new: "Put up a new card", check: "Check a card", fix: "Fix a card that was taken down",
  pull: "Something looks wrong", handover: "Do the handover", print: "Print a card",
  sort: "Sort a station (safety or plain)", report: "See the hall report",
}
type Task = keyof typeof tasks
const taskIcons: Record<Task, LucideIcon> = {
  new: FilePlus2, check: SearchCheck, fix: Wrench, pull: CircleAlert, handover: ClipboardCheck,
  print: Printer, sort: ListChecks, report: ChartColumn,
}
export const roleTasks: Record<Role, Task[]> = {
  setup_technician: ["new", "check", "fix"], shift_lead: ["pull", "handover", "print"],
  quality: ["sort", "check"], hall_admin: ["report", "check"],
}

function Greeting() {
  return <div className="greeting">
    <h1>Good morning! What do you need to do?</h1>
    <p><CalendarDays size={20}/>Monday 14 December · 10 days to Christmas Eve</p>
  </div>
}

function TaskButtons({ check }: { check: () => void }) {
  const { demo } = useDemo()
  function start(task: Task) {
    if (task === "check") return check()
    location.hash = task === "handover" || task === "report" ? "#/" + task : "#/task/" + task
  }
  return <div className="tasks">{roleTasks[demo.role].map(task => {
    const Icon = taskIcons[task]
    return <button key={task} className="task" onClick={() => start(task)}>
      <span className="well" data-task={task}><Icon size={26}/></span>
      {tasks[task]}<ChevronRight size={22}/>
    </button>
  })}</div>
}

function StationDoor({ station: s }: { station: Station }) {
  const { demo } = useDemo()
  const state = status(s)
  const needs = (demo.role === "setup_technician" && !!s.safetyClass && (state !== "VERIFIED" || !!s.draft))
    || (demo.role === "quality" && !s.safetyClass)
    || (demo.role === "shift_lead" && changed(s) && !s.answer && !demo.complete)
  const name = [s.id, s.name, "Row " + s.row, labels[state], needs && "Needs you"].filter(Boolean).join(" · ")
  return <a className="door" href={"#/station/" + s.id} data-state={state} aria-label={name}>
    <span className="door-top"><span className="number">{s.id.slice(3)}</span>
      {needs && <span className="needs">Needs you</span>}
    </span>
    <strong>{s.name}</strong>
    <small>Row {s.row}{state === "VERIFIED" && " · " + live(s)?.code}</small>
    <StatusTag state={state} door/>
  </a>
}

function AdventBoard({ checking }: { checking: boolean }) {
  const { demo } = useDemo()
  const [query, setQuery] = useState("")
  const matches = demo.stations.filter(s =>
    [s.id, s.name, s.row, statusNames[status(s)], labels[status(s)], live(s)?.code].join(" ").toLowerCase().includes(query.trim().toLowerCase()))
  return <section className="board" aria-labelledby="board-title">
    <div className="board-head">
      <h2 id="board-title">{checking ? "Choose a station to check" : "All stations"}</h2>
      <nav aria-label="Hall tools">
        <a href="#/handover"><ClipboardCheck/>Handover</a>
        <a href="#/prints"><Printer/>Arrival prints</a>
        <a href="#/report"><ChartColumn/>Hall report</a>
      </nav>
      <label className="filter"><Search size={18}/><input aria-label="Filter stations" type="search" placeholder="Filter stations"
        value={query} onChange={e => setQuery(e.target.value)}/></label>
    </div>
    {!matches.length ? <div className="stack"><p>No station matches “{query}”</p>
      <Button variant="outline" onClick={() => setQuery("")}>Clear filter</Button></div> :
      <div className="doors">{matches.map(s => <StationDoor station={s} key={s.id}/>)}</div>}
    <div className="legend" aria-label="Station status key">
      {(Object.keys(labels) as (keyof typeof labels)[]).map(state => <StatusTag key={state} state={state}/>)}
    </div>
  </section>
}

export function Home() {
  const [checking, setChecking] = useState(false)
  const board = useRef<HTMLDivElement>(null)
  function check() {
    setChecking(true)
    board.current?.querySelector("input")?.focus({ preventScroll: true })
    board.current?.scrollIntoView({ block: "start" })
  }
  return <main className="home" tabIndex={-1}>
    <Greeting/>
    <TaskButtons check={check}/>
    <div ref={board}><AdventBoard checking={checking}/></div>
  </main>
}

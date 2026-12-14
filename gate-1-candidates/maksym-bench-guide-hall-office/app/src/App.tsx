import { useEffect, useReducer, useState } from "react"
import { ChevronDown, Gift, Snowflake, RotateCcw, SlidersHorizontal } from "lucide-react"
import { roles } from "@/domain/model"
import { reducer } from "@/domain/reducer"
import { DemoContext, loadDemo, storageKey, useDemo } from "@/store"
import { Button } from "@/components/ui/button"
import { DropdownMenu, DropdownMenuCheckboxItem, DropdownMenuContent, DropdownMenuGroup, DropdownMenuItem, DropdownMenuSeparator, DropdownMenuTrigger } from "@/components/ui/dropdown-menu"
import { Choice, Confirm } from "@/components/common"
import { Home } from "@/components/Home"
import { GuidedFlow } from "@/components/GuidedFlow"
import { StationPage } from "@/components/Workbench"
import { HallReport, HandoverList, Prints } from "@/components/Views"

function Snow() {
  return <svg className="snow" aria-hidden width="100%" height="100%">
    <defs>
      <pattern id="flakes" width="172" height="96" patternUnits="userSpaceOnUse">
        <Snowflake x="12" y="12" size={28}/><Snowflake x="112" y="56" size={20}/>
        <circle cx="64" cy="72" r="2"/><circle cx="144" cy="18" r="1.5"/><circle cx="90" cy="34" r="2"/>
      </pattern>
    </defs>
    <rect width="100%" height="100%" fill="url(#flakes)"/>
  </svg>
}

function LargerTextToggle() {
  const key = "bench-guide-larger-text"
  const [large, setLarge] = useState(() => {
    try { return localStorage.getItem(key) === "true" } catch { return false }
  })
  useEffect(() => {
    document.documentElement.classList.toggle("large", large)
    try { localStorage.setItem(key, String(large)) } catch { /* Still works for this session. */ }
  }, [large])
  return <button className="text-toggle" role="switch" aria-checked={large} onClick={() => setLarge(!large)}>
    <span aria-hidden/>Larger text
  </button>
}

function Header({ reset }: { reset: () => void }) {
  const { demo, dispatch } = useDemo()
  const [confirm, setConfirm] = useState(false)
  return <header className="topbar">
    <Snow/>
    <div className="wrap header-inner">
      <a className="brand" href="#/"><Gift size={38}/><div>Bench Guide<small>Electronics hall</small></div></a>
      <div className="login">
        <div><span>I'm a…</span><Choice label="I'm a…" value={demo.role} options={roles} onChange={role => dispatch({ type: "role", role })}/></div>
        <small>Stands in for a personal IT login. Only the role is stored.</small>
      </div>
      <LargerTextToggle/>
      <small className="synthetic">Synthetic demo data</small>
      <div className="demo">
        <DropdownMenu>
          <DropdownMenuTrigger render={<Button variant="outline"/>}>
            <SlidersHorizontal data-icon="inline-start"/>Demo<ChevronDown data-icon="inline-end"/>
          </DropdownMenuTrigger>
          <DropdownMenuContent align="end">
            <DropdownMenuGroup>
              <DropdownMenuCheckboxItem checked={demo.october} onCheckedChange={value => dispatch({ type: "toggle", key: "october", value })}>
                October: no setup technician free
              </DropdownMenuCheckboxItem>
              <DropdownMenuCheckboxItem checked={demo.fail} onCheckedChange={value => dispatch({ type: "toggle", key: "fail", value })}>
                Next print fails
              </DropdownMenuCheckboxItem>
            </DropdownMenuGroup>
            <DropdownMenuSeparator/>
            <DropdownMenuGroup><DropdownMenuItem onClick={() => setConfirm(true)}><RotateCcw/>Reset demo</DropdownMenuItem></DropdownMenuGroup>
          </DropdownMenuContent>
        </DropdownMenu>
      </div>
    </div>
    {confirm && <Confirm title="Reset demo?" description="Restore all ten stations and the starting role. This clears your drafts, changes and handover checks." cancel={() => setConfirm(false)} accept={() => { setConfirm(false); reset() }} action="Reset demo"/>}
  </header>
}

export function App() {
  const [demo, dispatch] = useReducer(reducer, undefined, loadDemo)
  const [blocked, setBlocked] = useState(false)
  const [epoch, setEpoch] = useState(0)
  const [hash, setHash] = useState(location.hash)
  useEffect(() => {
    function route() {
      setHash(location.hash)
      window.scrollTo(0, 0)
    }
    window.addEventListener("hashchange", route)
    return () => window.removeEventListener("hashchange", route)
  }, [])
  useEffect(() => {
    try { localStorage.setItem(storageKey, JSON.stringify(demo)) }
    catch { setBlocked(true) }
  }, [demo])
  useEffect(() => {
    const main = document.querySelector("main")
    main?.focus({ preventScroll: true })
  }, [hash, epoch])
  const [, route, id, taskStation] = hash.split("/")
  const station = demo.stations.find(s => s.id === id)
  function reset() {
    dispatch({ type: "reset" })
    location.hash = "#/"
    setEpoch(n => n + 1)
  }
  return <DemoContext.Provider value={{ demo, dispatch }}>
    <div className="app">
      <Header reset={reset}/>
      {blocked && <small className="wrap" role="status">Storage blocked: changes last until reload</small>}
      <div className="wrap content" key={epoch + hash}>
        {route === "handover" ? <HandoverList/> : route === "report" ? <HallReport/> :
          route === "prints" ? <Prints/> : route === "task" ? <GuidedFlow key={demo.role} task={id} stationId={taskStation}/> :
          route === "station" && station ? <StationPage key={demo.role} station={station}/> : <Home/>}
      </div>
      <footer className="disclaimer">Prototype · synthetic data · no stakeholder has approved this design</footer>
    </div>
  </DemoContext.Provider>
}

import type { ReactNode } from "react"
import { ArrowLeft, Circle, CircleCheck, Diamond, TriangleAlert } from "lucide-react"
import type { Status } from "@/domain/model"
import { Button } from "./ui/button"
import { Dialog, DialogContent, DialogDescription, DialogFooter, DialogHeader, DialogTitle } from "./ui/dialog"
import { Select, SelectContent, SelectGroup, SelectItem, SelectTrigger, SelectValue } from "./ui/select"

export function StopIcon() {
  return <svg aria-hidden width="20" height="20" viewBox="0 0 20 20" fill="currentColor">
    <path fillRule="evenodd" d="M6 0H14L20 6V14L14 20H6L0 14V6ZM9 4V11H11V4ZM9 13V16H11V13Z"/>
  </svg>
}

const icons = { VERIFIED: CircleCheck, STOP_CARD: StopIcon, PULLED_OPEN: TriangleAlert, UNCLASSIFIED: Diamond, NO_CARD: Circle }
export const labels = {
  VERIFIED: "Ready to use", STOP_CARD: "Stop · ask the shift lead", PULLED_OPEN: "Being fixed · station open",
  UNCLASSIFIED: "Not sorted yet", NO_CARD: "No card yet",
}

export function StatusTag({ state, door }: { state: Status; door?: boolean }) {
  if (door && state === "STOP_CARD") return <span className="tag door-stop" data-state={state}>
    <b><StopIcon/>Stop</b>
    <span>Ask the shift lead</span>
  </span>
  const Icon = icons[state]
  return <span className="tag" data-state={state}>
    <Icon aria-hidden size={20} strokeWidth={2.25}/>
    <span>{labels[state]}</span>
  </span>
}

export function BackLink() {
  return <a className="back" href="#/"><ArrowLeft size={20}/>All stations</a>
}

export function Choice<T extends string>({ label, value, options, onChange }: {
  label: string; value: T; options: Record<T, string>; onChange: (value: T) => void
}) {
  return <Select items={options} value={value} onValueChange={v => { if (v !== null) onChange(v as T) }}>
    <SelectTrigger aria-label={label}><SelectValue /></SelectTrigger>
    <SelectContent align="start" alignItemWithTrigger={false}>
      <SelectGroup>{(Object.keys(options) as T[]).map(key =>
        <SelectItem key={key} value={key}>{options[key]}</SelectItem>)}</SelectGroup>
    </SelectContent>
  </Select>
}

export function Tick({ checked, onChange, children, invalid }: {
  checked: boolean; onChange: (checked: boolean) => void; children: ReactNode; invalid?: boolean
}) {
  return <label className="tick">
    <input type="checkbox" checked={checked} onChange={e => onChange(e.target.checked)} aria-invalid={invalid}/>
    {children}
  </label>
}

export function Notice({ children }: { children: ReactNode }) {
  return <div role="alert" className="notice">{children}</div>
}

export function Confirm({ title, description, children, cancel, accept, action }: {
  title: string; description: string; children?: ReactNode; cancel: () => void; accept: () => void; action: string
}) {
  return <Dialog open onOpenChange={open => { if (!open) cancel() }}>
    <DialogContent showCloseButton={false}>
      <DialogHeader><DialogTitle>{title}</DialogTitle><DialogDescription>{description}</DialogDescription></DialogHeader>
      {children}
      <DialogFooter>
        <Button variant="outline" onClick={cancel}>Cancel</Button>
        <Button size="lg" onClick={accept}>{action}</Button>
      </DialogFooter>
    </DialogContent>
  </Dialog>
}

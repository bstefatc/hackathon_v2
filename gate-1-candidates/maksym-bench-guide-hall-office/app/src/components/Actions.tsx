import { useState } from "react"
import { CheckCircle } from "lucide-react"
import { activePull, draftErrors, live, proposal, roles, spareCount, verifyBlock, type Station } from "@/domain/model"
import { useDemo } from "@/store"
import { Button } from "./ui/button"
import { Field, FieldError, FieldGroup, FieldLabel } from "./ui/field"
import { Input } from "./ui/input"
import { Textarea } from "./ui/textarea"
import { Choice, Confirm, Notice, Tick } from "./common"
import { HollowLinkPanel } from "./Hollow"

export function PullReason({ reason, setReason, invalid }: {
  reason: string; setReason: (value: string) => void; invalid: boolean
}) {
  return <Field data-invalid={invalid || undefined}>
    <FieldLabel htmlFor="reason">Reason for pulling the card</FieldLabel>
    <Textarea id="reason" rows={3} value={reason} onChange={e => setReason(e.target.value)} aria-invalid={invalid}/>
    {invalid && <Notice>Give a reason of at least 5 characters.</Notice>}
  </Field>
}

export function consequence(s: Station) {
  return s.safetyClass === "safety" ? "A Stop Card goes up until a setup technician verifies the replacement." :
    "The station stays open. This card cannot be reprinted."
}

export function PullDialog({ station: s, close }: { station: Station; close: () => void }) {
  const { dispatch } = useDemo()
  const [reason, setReason] = useState(s.answer === "stale" ? "Stale copy found at handover" : "")
  const [invalid, setInvalid] = useState(false)
  function pull() {
    if (reason.trim().length < 5) return setInvalid(true)
    dispatch({ type: "pull", id: s.id, reason })
    close()
  }
  return <Confirm title={"Pull " + s.id + " · " + live(s)?.code + "?"}
    description={consequence(s)}
    cancel={close} accept={pull} action="Pull card">
    <PullReason reason={reason} invalid={invalid} setReason={value => { setReason(value); setInvalid(false) }}/>
    <small>{proposal}</small>
  </Confirm>
}

type ReviewProps = { station: Station; done: () => void; fix: () => void }

export function Verify({ station: s, done, fix }: ReviewProps) {
  const { demo, dispatch } = useDemo()
  const [ran, setRan] = useState(false)
  const [error, setError] = useState("")
  const code = s.draft!.code
  function submit() {
    const blocked = verifyBlock(demo, s, ran)
    if (blocked) return setError(blocked)
    // Keep a pulled card withdrawn until the Hang step confirms the replacement.
    if (!activePull(s)) dispatch({ type: "verify", id: s.id, ran, hung: false, recovered: 0 })
    done()
  }
  return <div className="stack">
    <p>{activePull(s) ? "Next, put the new card on the hook. The old card stays withdrawn until you confirm." :
      "This makes " + code + " ready to use. Any correction will need another revision."}</p>
    <Tick checked={ran} invalid={!!error && !ran} onChange={v => { setRan(v); setError("") }}>I ran this station before trusting this card</Tick>
    {error && !demo.october && <Notice>{error}</Notice>}
    <Button size="lg" disabled={demo.october} onClick={submit}><CheckCircle/>Verify {code}</Button>
    {(error || demo.october) && <Button variant="outline" onClick={fix}>Go back and fix</Button>}
  </div>
}

export function Hang({ station: s, done, fix }: ReviewProps) {
  const { demo, dispatch } = useDemo()
  const [hung, setHung] = useState(false)
  const [recovered, setRecovered] = useState("0")
  const [error, setError] = useState("")
  const total = spareCount(s)
  const code = s.draft!.code
  function confirm() {
    const blocked = verifyBlock(demo, s, true)
    if (blocked) return setError(blocked)
    if (!hung) return setError("Confirm the new card is on the hook.")
    dispatch({ type: "verify", id: s.id, ran: true, hung, recovered: Number(recovered) })
    done()
  }
  return <>
    <h2>Hang {code} now</h2>
    <p>Missing spare cards will be recorded. You can still put up the new card.</p>
    <Tick checked={hung} invalid={!!error && !hung} onChange={v => { setHung(v); setError("") }}>Old card taken down, {code} on the hook</Tick>
    <Field>
      <FieldLabel htmlFor="recovered">Old spare cards found</FieldLabel>
      <Input type="number" id="recovered" value={recovered} min={0} max={total}
        onChange={e => setRecovered(e.target.value ? String(Math.min(total, Math.max(0, Math.floor(+e.target.value)))) : "")}/>
      <small>{recovered || 0} of {total} printed</small>
    </Field>
    {error && !demo.october && <Notice>{error}</Notice>}
    <Button size="lg" disabled={demo.october} onClick={confirm}>Confirm replacement</Button>
    {(error || demo.october) && <Button variant="outline" onClick={fix}>Go back and fix</Button>}
    <small>{proposal}</small>
  </>
}

export function OctoberHold({ station }: { station: Station }) {
  const { demo } = useDemo()
  return demo.october && station.safetyClass ?
    <Notice>{verifyBlock({ ...demo, role: "setup_technician" }, station, true)}</Notice> : null
}

export function Editor({ station: s, review }: { station: Station; review: () => void }) {
  const { dispatch } = useDemo()
  const [attempted, setAttempted] = useState(false)
  const r = s.draft!
  const errors = draftErrors(s)
  const edit = (patch: Partial<typeof r>) => dispatch({ type: "edit", id: s.id, patch })
  function checkDraft() {
    const invalid = Object.entries(errors).find(([, message]) => message)
    if (!invalid) return review()
    setAttempted(true)
    requestAnimationFrame(() => document.getElementById(invalid[0])?.focus())
  }
  function field(id: keyof typeof errors, label: string, rows: number, value: string, change: (value: string) => void) {
    const error = attempted && errors[id]
    return <Field data-invalid={!!error || undefined}>
      <FieldLabel htmlFor={id}>{label}</FieldLabel>
      <Textarea id={id} rows={rows} value={value} onChange={e => change(e.target.value)}
        aria-required={id === "steps" || s.safetyClass === "safety"}
        aria-invalid={!!error} aria-describedby={error ? id + "-error" : undefined}/>
      {error && <FieldError id={id + "-error"}>{error}</FieldError>}
    </Field>
  }
  return <div className="stack editor">
    <h2>Write {r.code}</h2>
    <small>Draft kept in this browser. Use one line per step or check.</small>
    <FieldGroup>
      {field("steps", "Steps", 4, r.steps.join("\n"), value => edit({ steps: value.split("\n") }))}
      {field("checks", "Checks before switching on (needed at safety stations)", 3, r.checks.join("\n"),
        value => edit({ checks: value.split("\n") }))}
      {field("copy", "Safety note (needed at safety stations)", 2, r.safetyCopy, safetyCopy => edit({ safetyCopy }))}
      <Field><span>Who to call</span><Choice label="Who to call" options={roles} value={r.callRole} onChange={callRole => edit({ callRole })}/></Field>
    </FieldGroup>
    <HollowLinkPanel id={r.hollowPageId} link={hollowPageId => edit({ hollowPageId })}/>
    <Button size="lg" onClick={checkDraft}>Review card</Button>
  </div>
}

export function Classify({ station: s, done }: { station: Station; done?: () => void }) {
  const { dispatch } = useDemo()
  const [kind, setKind] = useState<"safety" | "plain">("safety")
  const [note, setNote] = useState("")
  return <FieldGroup>
    <small>Station classes are made up for this demo.</small>
    <Field><span>Station class</span><Choice label="Station class" value={kind} options={{ safety: "Safety", plain: "Plain" }} onChange={setKind}/></Field>
    <Field><FieldLabel htmlFor="note">Classification note (optional)</FieldLabel>
      <Textarea id="note" value={note} onChange={e => setNote(e.target.value)}/>
    </Field>
    <Button size="lg" onClick={() => { dispatch({ type: "classify", id: s.id, kind, note }); done?.() }}>Classify station</Button>
  </FieldGroup>
}

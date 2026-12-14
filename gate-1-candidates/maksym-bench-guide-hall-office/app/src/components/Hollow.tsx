import { useState } from "react"
import { Link2, Unlink } from "lucide-react"
import { hollow } from "@/domain/hollow"
import { Button } from "./ui/button"
import { Badge } from "./ui/badge"
import { Input } from "./ui/input"
import { Field, FieldLabel } from "./ui/field"

function Page({ page }: { page: typeof hollow[number] }) {
  return <div className="source">
    <strong>{page.title}</strong>
    <small>{page.page_id}{page.last_edited && " · Edited " + new Date(page.last_edited).toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric", timeZone: "UTC" })}</small>
    <div className="flags">{page.labels.length ? page.labels.map(label => <Badge variant="secondary" key={label}>{label}</Badge>) : <small>No issues flagged</small>}</div>
    <p>{page.text ?? "No page text in the sample."}</p>
  </div>
}

export function HollowLinkPanel({ id, link }: { id?: string; link?: (id?: string) => void }) {
  const page = hollow.find(p => p.page_id === id)
  const [query, setQuery] = useState("")
  const [search, setSearch] = useState(false)
  const results = hollow.filter(p => [p.title, p.page_id, p.text].join(" ").toLowerCase().includes(query.trim().toLowerCase()))
  return <details className="hollow">
    <summary>Old wiki page (read-only)</summary>
    <small>Sample pages from The Hollow</small>
    {page ? <Page page={page}/> : <p>No page linked.</p>}
    {link && <>
      <div className="flex flex-wrap gap-2">
        <Button variant="outline" aria-expanded={search} onClick={() => setSearch(!search)}>
          <Link2 data-icon="inline-start"/>{search ? "Close search" : page ? "Change link" : "Link page"}
        </Button>
        {page && <Button variant="ghost" onClick={() => link()}><Unlink data-icon="inline-start"/>Unlink</Button>}
      </div>
      {search && <>
        <Field><FieldLabel htmlFor="find-page">Search by title, ID or text</FieldLabel>
          <Input type="search" id="find-page" value={query} onChange={e => setQuery(e.target.value)}/>
        </Field>
        <small role="status">{results.length} pages. Linking leaves your card text unchanged.</small>
        <div className="results">{results.map(p => <div key={p.page_id}>
          <Page page={p}/>
          <Button size="sm" variant="outline" onClick={() => { link(p.page_id); setSearch(false) }}>Link {p.page_id}</Button>
        </div>)}</div>
      </>}
    </>}
  </details>
}

import pages from "@/fixtures/hollow.json"

const starts = ["Step 1: log in", "Information correct as of", "Old page - do not use",
  "This page is being updated", "Contents moved to the team spreadsheet", "See the newer page",
  "Ask your team lead", "TODO", "See Halvard."]

function normalize(title: string) {
  return title.toLowerCase().replace(/^(?:(?:copy of|draft) )+/, "")
    .replace(/( \(old\)| v2)+$/, "").replace(/[^a-z0-9]/g, "")
}
export const hollow = pages.map(page => {
  const labels = []
  const text = page.text?.trim() ?? ""
  if (text.length < 40 || starts.some(s => text.startsWith(s))) labels.push("Placeholder text")
  if (page.owner === null) labels.push("Owner unknown")
  else if (!page.owner.trim() || page.owner === "(deactivated user)") labels.push("Nobody looks after this page")
  if (pages.some(p => p !== page && normalize(p.title) === normalize(page.title))) labels.push("Other versions exist")
  return { ...page, labels }
})

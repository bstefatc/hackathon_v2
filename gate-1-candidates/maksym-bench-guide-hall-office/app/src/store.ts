import { createContext, useContext, type Dispatch } from "react"
import type { Demo } from "./domain/model"
import type { Action } from "./domain/reducer"
import { seed } from "./fixtures/stations"

export const storageKey = "bench-guide-demo-v1"
export function loadDemo(): Demo {
  try {
    const raw = localStorage.getItem(storageKey)
    if (raw) {
      const saved = JSON.parse(raw)
      if (saved?.stations?.length === 10 && saved.stations.every((s: {history: unknown}) => Array.isArray(s.history))) return saved
    }
  } catch { /* Storage can be unavailable on a shared PC. */ }
  return seed()
}
export const DemoContext = createContext<{ demo: Demo; dispatch: Dispatch<Action> } | null>(null)
export function useDemo() {
  const value = useContext(DemoContext)
  if (!value) throw new Error("Missing demo provider")
  return value
}

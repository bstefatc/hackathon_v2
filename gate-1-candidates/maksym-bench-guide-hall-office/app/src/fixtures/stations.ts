import { revisionCode, type Demo, type Station, type Revision } from "@/domain/model"

// Invented demo stations and events. Dates are all in December 2026.
function station(id: number, name: string, safetyClass: Station["safetyClass"], days: number[],
  steps: string[], checks: string[] = [], safetyCopy = "", hollowPageId?: string,
  reason?: string): Station {
  const s: Station = {
    id: "ST-" + String(id).padStart(2, "0"), name, row: id < 4 ? "E1" : id < 8 ? "E2" : "E3",
    safetyClass, classificationNote: "", callRole: "shift_lead",
    revisions: [], pulls: [], prints: [], history: [],
  }
  if (safetyClass) s.history.push({ date: "1 Dec 2026", role: "quality", text: "Classified as " + safetyClass, state: "NO_CARD" })
  days.forEach((day, i) => {
    const date = day + " Dec 2026"
    const code = revisionCode(i)
    const r: Revision = { code, steps, checks, safetyCopy, hollowPageId, callRole: s.callRole,
      status: i === days.length - 1 ? "live" : "superseded", verifiedDate: date, verifiedByRole: "setup_technician" }
    s.revisions.push(r)
    s.history.push({ date, role: "setup_technician", text: "Verified " + code + (i ? " · superseded " + revisionCode(i - 1) : ""), state: "VERIFIED" })
    s.prints.push({ revCode: code, hook: 1, spares: 2 })
    s.history.push({ date, role: "setup_technician", text: "Printed " + code + ": 1 hook + 2 spares" })
  })
  if (reason) {
    const date = "11 Dec 2026"
    s.pulls.push({ reason, date, byRole: "shift_lead", active: true })
    s.history.push({ date, role: "shift_lead", text: "Pulled Rev A · " + reason, state: safetyClass === "safety" ? "STOP_CARD" : "PULLED_OPEN" })
  }
  return s
}

export function seed(): Demo {
  return {
    role: "setup_technician", october: false, fail: false, complete: false,
    stations: [
      station(1, "Solder bench 1", "safety", [1, 8, 14],
        ["Match the board code to the job sheet.", "Seat the board in the holder.", "Check the first joint under the lens."],
        ["Fume extractor on before the iron", "Iron tip set to the temperature on the station label"],
        "Return the iron to its stand between joints.", "HOL-02691"),
      station(2, "Solder bench 2", "safety", [2],
        ["Match the tip to the job sheet.", "Check the first joint under the lens."],
        ["Fume extractor on before the iron", "Check the new iron against its station label"],
        "Keep the iron in its stand when idle.", "HOL-03587", "Tip temperature on card does not match the new iron"),
      station(3, "Reflow oven", "safety", [3, 10],
        ["Match the profile code to the board.", "Check the tray direction against the arrow.", "Log the first board on the batch sheet."],
        ["Extraction running", "Exit tray clear"], "Leave hot boards on the cooling rack."),
      station(4, "Glowbot test jig B", "safety", [9],
        ["Match the board to the fixture label.", "Align the board with the locating pins.", "Read the result on the test screen."],
        ["Test leads intact", "Fixture clear of loose parts"], "Keep hands clear of the clamp.", "HOL-01575"),
      station(5, "Board revision check", "plain", [2, 5, 9, 14],
        ["Check the board revision stamp in the lower-right corner.", "Match it to the batch sheet.", "Set mismatches in the review tray."],
        [], "", "HOL-07675"),
      station(6, "Conformal coat booth", "safety", [], []),
      station(7, "Wire cutter", "safety", [4, 14],
        ["Match the wire gauge to the reel label.", "Read the batch length from the job sheet.", "Measure the first piece against the guide."],
        ["Guard closed", "Offcut bin in place"], "Keep hands clear of the feed slot."),
      station(8, "Spare tray shelf", "plain", [8],
        ["Match the tray to the shelf label.", "Return empty trays to the bottom shelf."],
        [], "", undefined, "Shelf labels changed after the tray move"),
      station(9, "Packing bench", "plain", [10],
        ["Match the order number to the carton.", "Count the boards against the packing slip.", "Place the slip on top before sealing."]),
      station(10, "Firmware flashing", null, [], []),
    ],
  }
}

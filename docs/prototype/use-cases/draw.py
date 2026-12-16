"""Draw UML use case diagrams as SVG for the station-cards prototype."""
import sys, textwrap
from xml.sax.saxutils import escape

OUT = sys.argv[1]
PINE, INK, MUTED, AMBER = "#1f4d3a", "#22262b", "#5d6770", "#b5641b"
UW, UH = 250, 58  # use case ellipse size


def wrap(t, n=30):
    return textwrap.wrap(t, n) or [""]


def actor(x, y, name, sub=None):
    s = [f'<g stroke="{INK}" stroke-width="2" fill="none">',
         f'<circle cx="{x}" cy="{y-38}" r="11" fill="#fff"/>',
         f'<line x1="{x}" y1="{y-27}" x2="{x}" y2="{y+5}"/>',
         f'<line x1="{x-18}" y1="{y-16}" x2="{x+18}" y2="{y-16}"/>',
         f'<line x1="{x}" y1="{y+5}" x2="{x-14}" y2="{y+28}"/>',
         f'<line x1="{x}" y1="{y+5}" x2="{x+14}" y2="{y+28}"/></g>']
    for i, l in enumerate(wrap(name, 16)):
        s.append(f'<text x="{x}" y="{y+48+i*17}" text-anchor="middle" font-weight="700" fill="{INK}">{escape(l)}</text>')
    if sub:
        k = len(wrap(name, 16))
        for i, l in enumerate(wrap(sub, 20)):
            s.append(f'<text x="{x}" y="{y+48+k*17+i*15}" text-anchor="middle" font-size="12" fill="{MUTED}">{escape(l)}</text>')
    return "\n".join(s)


def usecase(x, y, text, kind="app"):
    fill = {"app": "#eef5f0", "floor": "#fdf3e3", "open": "#fff4e6"}[kind]
    stroke = AMBER if kind == "open" else PINE
    dash = ' stroke-dasharray="6 4"' if kind == "floor" else ""
    s = [f'<ellipse cx="{x}" cy="{y}" rx="{UW/2}" ry="{UH/2}" fill="{fill}" stroke="{stroke}" stroke-width="1.8"{dash}/>']
    lines = wrap(text)
    for i, l in enumerate(lines):
        s.append(f'<text x="{x}" y="{y + 5 + (i - (len(lines)-1)/2)*16}" text-anchor="middle" fill="{INK}">{escape(l)}</text>')
    return "\n".join(s)


def edge_pt(cx, cy, tx, ty, rx=UW/2, ry=UH/2):
    """Point on an ellipse boundary toward (tx, ty)."""
    import math
    dx, dy = tx - cx, ty - cy
    if dx == 0 and dy == 0:
        return cx, cy
    t = 1 / math.sqrt((dx/rx)**2 + (dy/ry)**2)
    return cx + dx*t, cy + dy*t


def assoc(ax, ay, ux, uy):
    px, py = ux - UW/2, uy
    return f'<line x1="{ax}" y1="{ay}" x2="{px:.1f}" y2="{py:.1f}" stroke="{INK}" stroke-width="1.4"/>'


def dep(a, b, label):
    (x1, y1), (x2, y2) = a, b
    p1 = edge_pt(x1, y1, x2, y2); p2 = edge_pt(x2, y2, x1, y1)
    mx, my = (p1[0]+p2[0])/2, (p1[1]+p2[1])/2
    return (f'<line x1="{p1[0]:.1f}" y1="{p1[1]:.1f}" x2="{p2[0]:.1f}" y2="{p2[1]:.1f}" stroke="{MUTED}" stroke-width="1.3" stroke-dasharray="5 4" marker-end="url(#arr)"/>'
            f'<text x="{mx:.1f}" y="{my-5:.1f}" text-anchor="middle" font-size="11.5" fill="{MUTED}" paint-order="stroke" stroke="#fff" stroke-width="4">«{label}»</text>')


def box(x, y, w, h, title, floor=False):
    dash = ' stroke-dasharray="8 5"' if floor else ""
    fill = "#fffdf8" if floor else "#fbfdfb"
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{PINE}" stroke-width="2"{dash}/>'
            f'<text x="{x+14}" y="{y+24}" font-weight="700" font-size="14" fill="{PINE}">{escape(title)}</text>')


def note(x, y, w, lines):
    h = 14 + 16*len(lines)
    s = [f'<path d="M{x},{y} h{w-12} l12,12 v{h-12} h-{w} z" fill="#fffbea" stroke="{AMBER}" stroke-width="1.2"/>']
    for i, l in enumerate(lines):
        s.append(f'<text x="{x+10}" y="{y+20+i*16}" font-size="12" fill="{INK}">{escape(l)}</text>')
    return "\n".join(s)


def legend(y, open_note=True):
    s = [f'<g font-size="12" fill="{MUTED}">',
         f'<ellipse cx="60" cy="{y}" rx="26" ry="10" fill="#eef5f0" stroke="{PINE}"/><text x="94" y="{y+4}">done in the app</text>',
         f'<ellipse cx="250" cy="{y}" rx="26" ry="10" fill="#fdf3e3" stroke="{PINE}" stroke-dasharray="6 4"/><text x="284" y="{y+4}">done on paper, at the station</text>']
    if open_note:
        s.append(f'<ellipse cx="520" cy="{y}" rx="26" ry="10" fill="#fff4e6" stroke="{AMBER}"/><text x="554" y="{y+4}">built in the prototype, but who may do it is open</text>')
    s.append('</g>')
    return "\n".join(s)


def svg(w, h, title, status, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Inter, Helvetica, Arial, sans-serif" font-size="13.5">
<defs><marker id="arr" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10" fill="none" stroke="{MUTED}" stroke-width="1.5"/></marker></defs>
<rect width="{w}" height="{h}" fill="#fff"/>
<text x="30" y="38" font-size="22" font-weight="700" fill="{PINE}">{escape(title)}</text>
<text x="30" y="60" font-size="12" fill="{MUTED}">{escape(status)}</text>
{body}
</svg>'''


STATUS = "DRAFT by Claude Code, 16 December 2026, from docs/requirements.md §2 and §8 and the prototype. Not reviewed by the team."

# ---------------------------------------------------------------- 1. Seasonal elf
b = []
b.append(box(200, 90, 700, 250, "Station cards app  (before the season)"))
b.append(box(200, 370, 700, 380, "On the hall floor  (during the season, paper, no screen)", floor=True))
AX, AY = 90, 400
b.append(actor(AX, AY, "Seasonal elf", "ACT-06"))
ucs = {
    "login": (370, 160, "Log in as Seasonal elf (role, no name, no password)", "app"),
    "q": (370, 280, "Fill in the pre-season questionnaire", "app"),
    "read": (370, 440, "Read the paper card at my position", "floor"),
    "guide": (370, 530, "Look up the station guide sheet", "floor"),
    "ask": (370, 620, "Ask the hall responsible a new question", "floor"),
    "nm": (370, 705, "Leave an anonymous near-miss note", "floor"),
}
inc = {
    "q_fields": (720, 245, "Give hall, station known best, years, language", "app"),
    "q_contact": (720, 315, "Give an email or a postal address", "app"),
    "q_pref": (720, 175, "Name a preferred station", "app"),
    "stop": (720, 440, "Stop work if a STOP card hangs", "floor"),
    "nm_ref": (720, 705, "Note refused if it names a time or shift", "floor"),
}
for k, (x, y, t, kind) in {**ucs, **inc}.items():
    b.append(usecase(x, y, t, kind))
for k in ucs:
    b.append(assoc(AX+20, AY-10, ucs[k][0], ucs[k][1]))
P = lambda d, k: (d[k][0], d[k][1])
b.append(dep(P(ucs, "q"), P(inc, "q_fields"), "include"))
b.append(dep(P(ucs, "q"), P(inc, "q_contact"), "include"))
b.append(dep(P(inc, "q_pref"), P(ucs, "q"), "extend"))
b.append(dep(P(inc, "stop"), P(ucs, "read"), "extend"))
b.append(dep(P(ucs, "nm"), P(inc, "nm_ref"), "include"))
b.append(dep(P(ucs, "ask"), P(ucs, "guide"), "extend"))
# secondary actor
b.append(actor(1000, 600, "Hall responsible", "ACT-03, answers via the veteran"))
px, py = edge_pt(370, 620, 1000, 590)
b.append(f'<line x1="{px:.1f}" y1="{py:.1f}" x2="980" y2="590" stroke="{INK}" stroke-width="1.4"/>')
b.append(note(930, 160, 230, ["The answer becomes a free elf.", "A station's responsible picks", "free elves for positions.", "Contact details are shown", "nowhere (PERM-14)."]))
b.append(legend(790, open_note=False))
open(f"{OUT}/01-seasonal-elf.svg", "w").write(svg(1200, 820, "Use cases: Seasonal elf", STATUS, "\n".join(b)))

# ---------------------------------------------------------------- 2. Halls administrator
b = []
b.append(box(200, 90, 720, 800, "Station cards app"))
AX, AY = 90, 470
b.append(actor(AX, AY, "Halls administrator", "ACT-02, every hall"))
ucs = {
    "login": (360, 155, "Log in as Halls administrator", "app"),
    "browse": (360, 230, "Browse halls, stations, boards and cards", "app"),
    "todo": (360, 315, "See the Cards tab: what needs update or new paper", "app"),
    "rev": (360, 410, "Write a new revision of a card", "open"),
    "print": (360, 495, "Print the new card", "app"),
    "conf": (360, 580, "Confirm the paper card is replaced", "open"),
    "hist": (360, 665, "Read a card's change history", "app"),
    "sel": (360, 750, "Select a free elf into a position", "app"),
    "rem": (360, 835, "Remove an elf from a position", "app"),
}
inc = {
    "bells": (750, 230, "See bells: open requests, cards not current", "app"),
    "langs": (750, 390, "Write every language the station's elves read", "app"),
    "steps": (750, 460, "Same number of steps as the original", "app"),
    "tick": (750, 580, "Tick that the new card hangs at every position", "app"),
    "close": (750, 665, "Request closes when all its cards are current", "app"),
    "sort": (750, 750, "Free elves listed by experience at the station", "app"),
    "dlg": (750, 835, "Confirm in a dialog", "app"),
}
for k, (x, y, t, kind) in {**ucs, **inc}.items():
    b.append(usecase(x, y, t, kind))
for k in ucs:
    b.append(assoc(AX+20, AY-10, ucs[k][0], ucs[k][1]))
b.append(dep(P(ucs, "browse"), P(inc, "bells"), "include"))
b.append(dep(P(ucs, "rev"), P(inc, "langs"), "include"))
b.append(dep(P(ucs, "rev"), P(inc, "steps"), "include"))
b.append(dep(P(ucs, "conf"), P(inc, "tick"), "include"))
b.append(dep(P(inc, "close"), P(ucs, "conf"), "extend"))
b.append(dep(P(ucs, "sel"), P(inc, "sort"), "include"))
b.append(dep(P(ucs, "sel"), P(inc, "dlg"), "include"))
b.append(dep(P(ucs, "rem"), P(inc, "dlg"), "include"))
b.append(note(950, 380, 240, ["Amber: the prototype lets this", "role do it, but PERM-03/05", "give it to the station's", "responsible role, which nobody", "logs in as (DQ-02).", "", "Only Santa and this role", "remove elves (PERM-10)."]))
b.append(note(950, 140, 240, ["Not shown to this role:", "Requests, Report, station", "guides, the questionnaire."]))
b.append(legend(925))
open(f"{OUT}/02-halls-administrator.svg", "w").write(svg(1220, 950, "Use cases: Halls administrator", STATUS, "\n".join(b)))

# ---------------------------------------------------------------- 3. Technician
b = []
b.append(box(200, 90, 720, 200, "On the hall floor  (physical work)", floor=True))
b.append(box(200, 320, 720, 500, "Station cards app  (Requests tab only)"))
AX, AY = 90, 420
b.append(actor(AX, AY, "Technician", "ACT-04, Electronics in the demo"))
ucs = {
    "board": (360, 165, "Change a board", "floor"),
    "stop": (650, 230, "Hang a STOP card in place of each affected card", "floor"),
    "login": (360, 385, "Log in as Technician", "app"),
    "file": (360, 540, "File a board change request", "app"),
    "track": (360, 760, "Follow a request's progress", "app"),
}
inc = {
    "pick": (750, 390, "Pick hall, then station, then board", "app"),
    "cards": (750, 465, "Tick the board's cards that changed", "app"),
    "what": (750, 540, "Say what changed", "app"),
    "tickstop": (750, 615, "Tick \"STOP card hung at every position\"", "app"),
    "flag": (750, 700, "Ticked cards go to Needs update; bells rise", "app"),
}
for k, (x, y, t, kind) in {**ucs, **inc}.items():
    b.append(usecase(x, y, t, kind))
for k in ucs:
    b.append(assoc(AX+20, AY-10, ucs[k][0], ucs[k][1]))
b.append(dep(P(ucs, "board"), P(ucs, "stop"), "include"))
for k in ("pick", "cards", "what", "tickstop"):
    b.append(dep(P(ucs, "file"), P(inc, k), "include"))
b.append(dep(P(ucs, "file"), P(inc, "flag"), "include"))
# secondary actor: station responsible gets the bell
b.append(actor(1040, 700, "Station responsible", "ACT-05, stored role; writes the new revision"))
px, py = edge_pt(750, 700, 1020, 690)
b.append(f'<line x1="{px:.1f}" y1="{py:.1f}" x2="1018" y2="690" stroke="{INK}" stroke-width="1.4"/>')
b.append(note(950, 340, 250, ["\"Board replaced\" appears only", "after the STOP-card tick.", "A request covers one station;", "it closes by itself when every", "ticked card is current again.", "Who may file is open (DQ-03)."]))
b.append(legend(860, open_note=False))
open(f"{OUT}/03-technician.svg", "w").write(svg(1220, 890, "Use cases: Technician", STATUS, "\n".join(b)))


def line_to(ux, uy, ax, ay):
    px, py = edge_pt(ux, uy, ax, ay)
    return f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{ax}" y2="{ay}" stroke="{INK}" stroke-width="1.4"/>'


def draw(ucs, inc, deps, AX, AY):
    out = []
    for k, (x, y, t, kind) in {**ucs, **inc}.items():
        out.append(usecase(x, y, t, kind))
    for k in ucs:
        out.append(assoc(AX+20, AY-10, ucs[k][0], ucs[k][1]))
    for a, b2, lab in deps:
        d = {**ucs, **inc}
        out.append(dep((d[a][0], d[a][1]), (d[b2][0], d[b2][1]), lab))
    return out


# ---------------------------------------------------------------- 4. Santa
b = []
b.append(box(200, 90, 720, 910, "Station cards app  (every tab, every hall)"))
AX, AY = 90, 560
b.append(actor(AX, AY, "Santa", "ACT-01, superadmin"))
ys = [150 + i*82 for i in range(11)]
ucs = {
    "login": (360, ys[0], "Log in as Santa", "app"),
    "browse": (360, ys[1], "Browse halls, stations, boards and cards", "app"),
    "todo": (360, ys[2], "See the Cards tab: what needs update or new paper", "app"),
    "report": (360, ys[3], "Read the hall and month report", "app"),
    "count": (360, ys[4], "See how many elves answered the questionnaire", "app"),
    "sel": (360, ys[5], "Select a free elf into a position", "app"),
    "rem": (360, ys[6], "Remove an elf from a position", "app"),
    "rev": (360, ys[7], "Write a new revision, print it, confirm replacement", "open"),
    "file": (360, ys[8], "File a board change request", "open"),
    "notes": (360, ys[9], "Read near-miss notes", "open"),
    "guide": (360, ys[10], "Keep a station guide", "open"),
}
inc = {
    "bells": (750, ys[1], "See bells: open requests, cards not current", "app"),
    "byhall": (750, ys[3] - 20, "Counts by hall and month only", "app"),
    "limit": (750, ys[3] + 50, "Each figure carries its stated limit", "app"),
    "dlg": (750, (ys[5]+ys[6])/2, "Confirm in a dialog", "app"),
}
b += draw(ucs, inc, [("browse", "bells", "include"), ("report", "byhall", "include"), ("report", "limit", "include"),
                     ("sel", "dlg", "include"), ("rem", "dlg", "include")], AX, AY)
b.append(note(950, 140, 250, ["Only Santa sees the", "questionnaire answer count", "(PERM-13). Only Santa and the", "halls administrator remove", "elves (PERM-10)."]))
b.append(note(950, 690, 250, ["Amber: built for Santa in the", "prototype, but the requirements", "give it to another role:", "revision, confirm, notes: the", "station's responsible (DQ-02);", "filing: the technician (PERM-02);", "guides: the hall responsible", "(PERM-11)."]))
b.append(legend(1035))
open(f"{OUT}/04-santa.svg", "w").write(svg(1220, 1060, "Use cases: Santa", STATUS, "\n".join(b)))

# ---------------------------------------------------------------- 5. Hall responsible
b = []
b.append(box(200, 90, 720, 945, "Station cards app  (own hall only: Electronics in the demo)"))
b.append(box(200, 1060, 720, 120, "On the hall floor  (each shift)", floor=True))
AX, AY = 90, 640
b.append(actor(AX, AY, "Hall responsible", "ACT-03, one per shift"))
ys = [150 + i*84 for i in range(11)]
ucs = {
    "login": (360, ys[0], "Log in as hall responsible", "app"),
    "browse": (360, ys[1], "Browse own hall's stations and cards", "app"),
    "sel": (360, ys[2], "Select a free elf into a position", "app"),
    "rev": (360, ys[3], "Write a new revision of a card", "open"),
    "print": (360, ys[4], "Print the new card", "app"),
    "conf": (360, ys[5], "Confirm the paper card is replaced", "open"),
    "notes": (360, ys[6], "Read near-miss notes", "open"),
    "search": (360, ys[7], "Search the station guide for an elf's question", "app"),
    "answer": (360, ys[8], "Enter the veteran's answer", "app"),
    "sheet": (360, ys[9], "Print a guide sheet or the whole binder", "app"),
    "jan": (360, ys[10], "Run the January binder review", "app"),
    "carry": (360, 1125, "Carry open questions to the veteran", "floor"),
}
inc = {
    "sort": (750, ys[2], "Free elves listed by experience at the station", "app"),
    "langs": (750, ys[3], "Write every language, same number of steps", "app"),
    "tick": (750, ys[5], "Tick that the new card hangs at every position", "app"),
    "point": (750, ys[7] - 40, "Point to the sheet already in the binder", "app"),
    "record": (750, ys[7] + 40, "Record a new open question", "app"),
    "readback": (750, ys[8] + 30, "Tick that it was read back and confirmed", "app"),
    "shows": (750, ys[9] + 10, "\"A veteran shows this at the station\"", "app"),
    "talk": (750, ys[10] + 15, "Record the January talk", "app"),
}
b += draw(ucs, inc, [("sel", "sort", "include"), ("rev", "langs", "include"), ("conf", "tick", "include"),
                     ("point", "search", "extend"), ("record", "search", "extend"), ("answer", "readback", "include"),
                     ("shows", "answer", "extend"), ("jan", "talk", "include")], AX, AY)
# secondary actors
b.append(actor(1060, 760, "Seasonal elf", "ACT-06, asks at the station"))
b.append(line_to(360, ys[7], 1040, 750))
b.append(actor(1060, 1095, "Veteran", "ACT-07, answers out loud"))
b.append(line_to(360, 1125, 1040, 1085))
b.append(note(950, 140, 250, ["Sees one hall only. Fills", "positions but cannot remove", "an elf (PERM-10).", "Who asked, when and on which", "shift is never recorded.", "No NPE role is named for this", "job yet (DQ-04)."]))
b.append(note(950, 400, 250, ["Amber: the prototype lets this", "role do it, but the requirements", "give it to the station's", "responsible role (DQ-02)."]))
b.append(legend(1215))
open(f"{OUT}/05-hall-responsible.svg", "w").write(svg(1240, 1240, "Use cases: Hall responsible", STATUS, "\n".join(b)))
print("ok")

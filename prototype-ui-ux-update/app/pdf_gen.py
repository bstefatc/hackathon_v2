"""Draft prototype by Codex, 15 December 2026. Not reviewed by the team.

One-page workshop printouts. Coordinates below are points from the top left.
Only WinAnsi Type 1 text and uncompressed vector content are emitted.
"""
from __future__ import annotations

import re
from datetime import date

from .contracts import BLAME_FREE_FOOTER, ROLES, STOP_CARD_COPY, STOP_CARD_TITLE


_PINE = "0.106 0.302 0.180"
_RED = "0.725 0.110 0.110"
_INK = "0.080 0.145 0.122"
_MUTED = "0.247 0.337 0.294"
_WHITE = "1 1 1"
_SAGE = "0.898 0.945 0.910"
_BLUSH = "1 0.949 0.937"
_ROLES = {r[key]: r["label"] for r in ROLES for key in ("id", "label", "short")}
_DISCLOSURE = "SYNTHETIC DEMO · INVENTED SAFETY CLASS"
_FLOOR_LABELS = {
    "READY": "Current",
    "STOP_CARD": "STOP CARD",
    "STOP_PENDING": "Hang Stop Card",
    "SWAP_NEEDED": "Swap Paper",
    "NEEDS_VERIFY": "Needs Check",
    "UNCLASSIFIED": "Needs Safety Class",
}


def _role(value: str) -> str:
    if value not in _ROLES:
        raise ValueError("Printing blocked: select a known role.")
    return _ROLES[value]


def _printable(value: str, *, exact: bool = False) -> str:
    # The same lossless encoding is required even outside the safety block.
    try:
        value.encode("cp1252")
    except UnicodeEncodeError:
        raise ValueError("Unsupported symbol in print text. Use plain characters such as <= or Ohm.") from None
    text = " ".join(value.split())
    if any(ord(c) < 32 or ord(c) == 127 for c in text):
        raise ValueError("Printing blocked: control character in print text.")
    return text


# Standard Helvetica and Helvetica-Bold advances, ASCII 32..126 in 1/1000 em.
_WIDTHS = {
    "F1": (
        278,278,355,556,556,889,667,191,333,333,389,584,278,333,278,278,
        *([556] * 10),278,278,584,584,584,556,1015,
        667,667,722,722,667,611,778,722,278,500,667,556,833,722,778,667,
        778,722,667,611,722,667,944,667,667,611,278,278,278,469,556,333,
        556,556,500,556,556,278,556,556,222,222,500,222,833,556,556,556,
        556,333,500,278,556,500,722,500,500,500,334,260,334,584,
    ),
    "F2": (
        278,333,474,556,556,889,722,238,333,333,389,584,278,333,278,278,
        *([556] * 10),333,333,584,584,584,611,975,
        722,722,722,722,667,611,778,722,278,556,722,611,833,722,778,667,
        778,722,667,611,722,667,944,667,667,611,333,278,333,584,556,333,
        556,611,556,611,556,333,611,611,278,278,556,278,889,611,611,611,
        611,389,556,333,611,556,778,556,556,500,389,280,389,584,
    ),
}


def _width(text: str, size: float, font: str) -> float:
    if font == "F3":
        return len(text) * size * .6
    widths = _WIDTHS[font]
    return sum(widths[ord(c) - 32] if " " <= c <= "~" else 1000 for c in text) * size / 1000


class _Overflow(Exception):
    """Retry at a smaller readable body size, never silently clip."""


def _wrap(text: str, width: float, size: float, font: str) -> list[str]:
    lines = []
    line = ""
    for word in _printable(text).split():
        candidate = f"{line} {word}" if line else word
        if line and _width(candidate, size, font) > width:
            lines.append(line)
            line = word
        else:
            line = candidate
        if _width(line, size, font) > width:
            raise _Overflow
    return lines + [line]


class _Page:
    def __init__(self, width: int, height: int):
        self.width, self.height = width, height
        self.commands = []

    def box(self, x, y, w, h, color, stroke=0, dashed=False):
        style = f"{color} RG {stroke} w" if stroke else f"{color} rg"
        if dashed:
            style += " [8 5] 0 d"
        rect = f"{x:g} {self.height-y-h:g} {w:g} {h:g} re"
        self.commands.append(f"q {style} {rect} {'S' if stroke else 'f'} Q")

    def text(self, x, top, value, size, font="F1", color=_INK, *, width=None, center=False):
        value = _printable(value)
        advance = _width(value, size, font)
        if advance > (width if width is not None else self.width - x - 10):
            raise _Overflow
        if center:
            x += (width - advance) / 2
        literal = re.sub(r"([\\()])", r"\\\1", value)
        y = self.height - top - size
        self.commands.append(
            f"BT /{font} {size:g} Tf {color} rg 1 0 0 1 {x:g} {y:g} Tm ({literal}) Tj ET"
        )

    def paragraph(self, x, top, width, value, size, font="F1", color=_INK, *, center=False):
        for line in _wrap(value, width, size, font):
            self.text(x, top, line, size, font, color, width=width, center=center)
            top += size * 1.27
        return top

    def pdf(self) -> bytes:
        content = ("\n".join(self.commands) + "\n").encode("cp1252")
        objects = [
            b"<< /Type /Catalog /Pages 2 0 R >>",
            b"<< /Type /Pages /Count 1 /Kids [3 0 R] >>",
            (f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {self.width} {self.height}] "
             "/Resources << /Font << /F1 4 0 R /F2 5 0 R /F3 6 0 R >> >> "
             "/Contents 7 0 R >>").encode(),
        ]
        for font in ("Helvetica", "Helvetica-Bold", "Courier-Bold"):
            objects.append(
                f"<< /Type /Font /Subtype /Type1 /BaseFont /{font} /Encoding /WinAnsiEncoding >>".encode()
            )
        objects.append(f"<< /Length {len(content)} >>\nstream\n".encode() + content + b"endstream")
        out = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
        offsets = []
        for index, obj in enumerate(objects, 1):
            offsets.append(len(out))
            out.extend(f"{index} 0 obj\n".encode() + obj + b"\nendobj\n")
        start = len(out)
        count = len(objects) + 1
        out.extend(f"xref\n0 {count}\n0000000000 65535 f \n".encode())
        for offset in offsets:
            out.extend(f"{offset:010d} 00000 n \n".encode())
        out.extend(f"trailer\n<< /Size {count} /Root 1 0 R >>\nstartxref\n{start}\n%%EOF\n".encode())
        return bytes(out)


_TOKEN = re.compile(rb"%[^\r\n]*|\((?:\\(?:\r\n|.)|[^()\\])*\)|\[|\]|[^\s%()[\]]+", re.S)
_ESCAPES = {b"n": b"\n", b"r": b"\r", b"t": b"\t", b"b": b"\b", b"f": b"\f",
            b"\r\n": b"", b"\n": b"", b"\r": b""}


def _unescape(match: re.Match) -> bytes:
    arg = match[1]
    if arg[:1] in b"01234567":
        return bytes([int(arg, 8) % 256])
    return _ESCAPES.get(arg, arg)


def extract_pdf_text(pdf_bytes: bytes) -> str:
    """Read literal Tj/TJ operands in our uncompressed streams, never metadata."""
    lines = []
    for stream in re.finditer(rb"(?m)^stream\r?\n(.*?)\r?\nendstream\b", pdf_bytes, re.S):
        parts = []
        in_array = False
        for token in _TOKEN.findall(stream[1]):
            if token.startswith(b"%"):
                continue
            if token == b"[":
                in_array = True
                parts.clear()
            elif token == b"]":
                in_array = False
            elif token.startswith(b"("):
                if not in_array:
                    parts.clear()
                parts.append(re.sub(rb"\\([0-7]{1,3}|\r\n|.)", _unescape, token[1:-1], flags=re.S))
            elif token in (b"Tj", b"TJ") and parts:
                lines.append(b"".join(parts).decode("cp1252", "replace"))
                parts.clear()
            elif not in_array:
                parts.clear()
    return " ".join(lines)


def _fit(draw, data, sizes, error="Printing blocked: content exceeds one readable page. Review the layout."):
    for size in sizes:
        try:
            return draw(data, size).pdf()
        except _Overflow:
            continue
    raise ValueError(error)


def render_bench_card_pdf(station_detail: dict) -> bytes:
    if not station_detail.get("issuable"):
        raise ValueError("Printing blocked: station is not verified and issuable.")
    if not (station_detail.get("safety_copy") or "").strip():
        raise ValueError("Printing blocked: safety wording is missing.")
    return _fit(_bench, station_detail, (11, 10.5, 10, 9.5, 9),
                "Card text is too long for one readable A6 card. Shorten steps or checks.")


def _bench(data, size):
    page = _Page(298, 420)
    page.box(8, 8, 282, 404, _PINE, 2)
    page.box(8, 8, 282, 39, _PINE)
    rev = data.get("active_rev_code") or data.get("rev_code")
    code = f"{data['station_id']} · {rev}"
    page.text(18, 16, code, 18, "F3", _WHITE, width=162)
    safety = data.get("safety_class") == "SAFETY"
    page.box(181, 17, 100, 21, _RED if safety else _SAGE)
    page.text(181, 22, "SAFETY STATION" if safety else "STANDARD", 9, "F2",
              _WHITE if safety else _PINE, width=100, center=True)
    y = page.paragraph(19, 51, 260, data["name"], size + 4, "F2")
    y = page.paragraph(19, y + 1, 260, data.get("area", ""), 9, "F1", _MUTED)
    role = _role(data.get("verifier_role", "setup_technician"))
    page.text(19, y + 2, f"Verified: {data['verified_date']} | By: {role}", 9, "F2", _PINE)
    y += 21
    copy = _printable(data["safety_copy"], exact=True)
    height = 23 + len(_wrap(copy, 238, size, "F2")) * size * 1.27
    page.box(18, y, 262, height, _BLUSH)
    page.box(18, y, 4, height, _RED)
    page.text(30, y + 4, "SAFETY RULE", 9, "F2", _RED)
    page.paragraph(30, y + 16, 238, copy, size, "F2")
    y += height + 7
    for heading, field in (("BEFORE SWITCH-ON", "pre_checks"), ("STEPS", "steps")):
        page.text(19, y, heading, 10, "F2", _PINE)
        y += 15
        for index, item in enumerate(data.get(field, ()), 1):
            if field == "pre_checks":
                page.box(20, y, 10.5, 10.5, _PINE, 1.2)
            else:
                page.box(18, y, 16, size + 3, _PINE)
                page.text(18, y, f"{index}.", max(9, size - 1), "F2", _WHITE, width=16, center=True)
            y = page.paragraph(40, y, 239, item, size) + size * .32
        y += 4
    if y > 362:
        raise _Overflow
    page.box(18, 362, 262, 1.5, _PINE)
    page.text(19, 366, "CALL: " + _role(data.get("call_role", "shift_lead")), 12, "F2", _PINE)
    page.text(19, 382, BLAME_FREE_FOOTER, 10, "F2", width=261)
    page.text(18, 397, _DISCLOSURE, 9, "F1", _MUTED, width=262, center=True)
    return page


def render_stop_card_pdf(station_detail: dict) -> bytes:
    return _fit(_stop, station_detail, (18, 16, 14, 12))


def _stop(data, size):
    page = _Page(298, 420)
    page.box(10, 10, 278, 400, _RED, 4, dashed=True)
    page.box(20, 21, 258, 76, _RED)
    page.text(20, 37, STOP_CARD_TITLE, 36, "F2", _WHITE, width=258, center=True)
    page.text(21, 111, data["station_id"], 24, "F3", width=256, center=True)
    y = page.paragraph(22, 142, 254, data["name"], size, "F2", center=True)
    if y > 205:
        raise _Overflow
    page.box(22, 208, 254, 113, _BLUSH)
    # Keep both actions on separate lines without maintaining a second copy.
    y = 219
    for sentence in re.split(r"(?<=\.) ", STOP_CARD_COPY):
        y = page.paragraph(54, y, 190, sentence, 15, "F2", _RED, center=True) + 5
    if y > 321:
        raise _Overflow
    call = _role(data.get("call_role", "shift_lead"))
    page.text(20, 341, f"Call: {call}", 15, "F2", width=258, center=True)
    printed = data.get("print_date") or date.today().isoformat()
    page.text(20, 373, f"Printed: {printed}", 10, "F1", _MUTED, width=258, center=True)
    page.text(20, 392, _DISCLOSURE, 9, "F1", _MUTED, width=258, center=True)
    return page


def _sheet(data, title, subtitle):
    hall = data.get("hall_name") or data.get("hall") or "Electronics Hall"
    if isinstance(hall, dict):
        hall = hall["name"]
    page = _Page(595, 842)
    page.box(32, 30, 531, 79, _PINE)
    page.text(48, 42, f"{title} — {hall}", 21, "F2", _WHITE, width=500)
    page.text(48, 77, subtitle, 12, "F1", _WHITE, width=500)
    return page


def _finish_sheet(page):
    page.box(32, 784, 531, 2, _PINE)
    page.text(32, 795, BLAME_FREE_FOOTER, 11, "F2", _PINE)
    page.text(32, 813, _DISCLOSURE, 9, "F1", _MUTED)
    return page


def _entry(item):
    """Only use public hall fields, never serialize a whole input record."""
    if isinstance(item, str):
        return item
    label = item.get("label") or item.get("role") or item.get("station_id") or item.get("name")
    detail = (item.get("location") or item.get("where") or item.get("spot")
              or item.get("description") or item.get("summary") or item.get("change_note"))
    if not label and not detail:
        raise ValueError("Printing blocked: empty hall entry.")
    return " — ".join(str(part) for part in (_ROLES.get(label, label), detail) if part)


def _bullets(page, y, items, size):
    if isinstance(items, dict):
        items = ({"label": k, "location": v} for k, v in items.items())
    for item in items:
        page.box(50, y + size * .45, 5, 5, _PINE)
        y = page.paragraph(65, y, 478, _entry(item), size) + size * .55
    return y


def render_first_hour_walk_pdf(walk_data: dict) -> bytes:
    return _fit(_walk, walk_data, (14, 13, 12, 11, 10))


def _walk(data, size):
    page = _sheet(data, "First-Hour Walk",
                  "Same paper sheet for every arrival. Optional. Nothing logged.")
    sections = (
        ("1. Safety First", (
            "Anyone can stop work. If something looks wrong, stop and call the shift lead.",
            f"A Stop Card means: {STOP_CARD_COPY}",
        )),
        ("2. Where Things Live", data.get("spots", ())),
        ("3. Who to Call (By Role)", data.get("contacts", ())),
        ("4. Reading Your Bench Card", (
            "Match the station code and revision code to the hall change strip. Check the verified date.",
            "Read the safety rule and complete every check before switch-on. Follow the numbered steps.",
        )),
    )
    y = 129
    for heading, items in sections:
        page.box(32, y, 531, size + 18, _SAGE)
        page.text(47, y + 6, heading, size + 2, "F2", _PINE)
        y = _bullets(page, y + size + 27, items, size) + 10
    if y > 784:
        raise _Overflow
    return _finish_sheet(page)


def render_change_strip_pdf(strip_data: dict) -> bytes:
    return _fit(_strip, strip_data, (12, 11, 10, 9))


def _strip(data, size):
    page = _sheet(data, "Hall Change Strip", "Hall Change Strip & Handover Check")
    page.text(48, 139, "What Changed Since Last Season", 15, "F2", _PINE)
    changes = data.get("changes") or ["No changes listed."]
    y = _bullets(page, 168, changes, size) + 7
    page.box(32, 127, 531, y - 127, _PINE, 1.5)
    page.text(32, y + 20, "Current Station Revisions (Compare Against Floor Hooks at Handover)",
              14, "F2", _PINE, width=531)
    y += 47
    widths = (70, 152, 105, 87, 117)
    page.box(32, y, 531, 29, _PINE)
    x = 32
    for title, width in zip(("Station", "Name", "Class", "Current Rev", "Floor Status"), widths):
        page.text(x + 7, y + 7, title, 11, "F2", _WHITE, width=width - 14)
        x += width
    y += 29
    for index, row in enumerate(data["stations"]):
        status = row["floor_status"]
        if status not in _FLOOR_LABELS:
            raise ValueError("Printing blocked: unknown floor status.")
        cells = (row["station_id"], row["name"], row["safety_class"].capitalize(),
                 row.get("active_rev_code") or row.get("rev_code") or "—", _FLOOR_LABELS[status])
        fonts = ("F3", "F1", "F1", "F3", "F2")
        lines = [_wrap(value, w - 14, size, font)
                 for value, w, font in zip(cells, widths, fonts)]
        height = max(map(len, lines)) * size * 1.27 + size * 1.45
        if y + height > 770:
            raise _Overflow
        if index % 2 == 0:
            page.box(32, y, 531, height, _SAGE)
        x = 32
        for col, (values, width, font) in enumerate(zip(lines, widths, fonts)):
            color = _RED if col == 4 and status in ("STOP_CARD", "STOP_PENDING") else _INK
            for n, line in enumerate(values):
                page.text(x + 7, y + size * (.6 + n * 1.27), line, size, font, color)
            x += width
        y += height
        page.box(32, y, 531, .5, _MUTED)
    return _finish_sheet(page)

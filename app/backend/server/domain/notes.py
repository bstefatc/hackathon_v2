"""Near-miss notes (R1-32, D-6, D-20, D-37). A note keeps the card, the UTC month and the text only."""
import re
from datetime import datetime

from sqlmodel import Session, select

from ..clock import month_of
from ..errors import invalid, not_found
from ..models import Card, CardText, NearMissNote, Station
from .roles import Policy

MIN_LENGTH = 10
TOO_SHORT = "Describe briefly what happened (a few words at least)."
NAMES_TIME = "Do not give a time or a shift: the note must be anonymous."

# D-20: clock times, named shifts, "yesterday", "tonight", "this morning".
TIME_OR_SHIFT = re.compile(
    r"\b\d{1,2}[:.][0-5]\d\b"
    r"|\b(night|evening|morning|day|early|late)\s+shift\b"
    r"|\bon\s+(the|my|this|that)\s+shift\b"
    r"|\byesterday\b|\btonight\b|\bthis\s+morning\b",
    re.IGNORECASE,
)


def validate_text(text: str) -> str:
    text = text.strip()
    if len(text) < MIN_LENGTH:
        raise invalid("NOTE_TOO_SHORT", TOO_SHORT)
    if TIME_OR_SHIFT.search(text):
        raise invalid("NOTE_NAMES_TIME_OR_SHIFT", NAMES_TIME)
    return text


def leave_note(db: Session, card: Card, text: str, now: datetime) -> dict:
    clean = validate_text(text)
    note = NearMissNote(card_id=card.id, month=month_of(now), text=clean)
    db.add(note)
    db.flush()
    return {"id": note.id, "month": note.month}


def require_reader(role, station: Station) -> None:
    """Santa, halls administrator, Electronics hall responsible; nobody at a station with no role (D-68)."""
    Policy(role).require_note_reader(station)


def list_notes(db: Session, station: Station, hall_name: str) -> dict:
    rows = db.exec(select(NearMissNote, Card).join(Card, Card.id == NearMissNote.card_id)
                   .where(Card.station_id == station.id)).all()
    notes = []
    for note, card in rows:
        notes.append({"id": note.id, "month": note.month, "card_code": card.code,
                      "card_title": db.get(CardText, (card.id, "en")).title, "text": note.text,
                      "handled": note.handled})
    notes.sort(key=lambda n: (n["handled"], _neg(n["month"]), -n["id"]))
    return {"station": {"id": station.id, "name": station.name, "hall": {"id": station.hall_id, "name": hall_name}},
            "notes": notes}


def _neg(month: str) -> tuple:
    return tuple(-ord(c) for c in month)


def get_note_or_404(db: Session, note_id: int) -> NearMissNote:
    note = db.get(NearMissNote, note_id)
    if note is None:
        raise not_found("NOTE_NOT_FOUND", "note")
    return note


def mark_handled(db: Session, role, note: NearMissNote) -> dict:
    card = db.get(Card, note.card_id)
    station = db.get(Station, card.station_id)
    require_reader(role, station)
    note.handled = True
    db.add(note)
    db.flush()
    return {"id": note.id, "month": note.month, "card_code": card.code, "text": note.text, "handled": True}

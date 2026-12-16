"""Card read models (R1-02, R1-04, R1-07, R1-23..25) and the two status changes of a card:
`save_revision` (R1-10, R1-11) and `confirm_replacement` (R1-12)."""
from datetime import datetime

from sqlmodel import Session, func, select

from ..clock import iso_z
from ..errors import AppError, conflict, invalid, not_found
from ..models import (Board, Card, CardHistory, CardText, ChangeRequest, ChangeRequestCard, Hall, Language, Position,
                      Role, Station)
from .halls import role_ref, station_languages
from .roles import Policy
from . import requests as change_requests  # not `from .requests import`: tests/test_infra.py scans names

NEEDS_UPDATE_MESSAGE = "Printing is not available: first update the card for the new board."


def get_card_or_404(db: Session, station: Station, code: str) -> Card:
    card = db.exec(select(Card).where(Card.code == code, Card.station_id == station.id)).first()
    if card is None:
        raise not_found("CARD_NOT_FOUND", "card")
    return card


def card_text(db: Session, card: Card, language: str) -> dict:
    """One language of a card. A missing text, or steps equal to the English, is a machine
    translation: the English steps are shown and marked (R1-23, D-11). The title is the stored one
    when there is a stored text, else the English one."""
    lang = db.get(Language, language)
    english = db.get(CardText, (card.id, "en"))
    stored = db.get(CardText, (card.id, language))
    if language == "en":
        machine = False
        title, steps = english.title, list(english.steps)
    elif stored is None or list(stored.steps) == list(english.steps):
        machine = True
        title, steps = (stored.title if stored else english.title), list(english.steps)
    else:
        machine = False
        title, steps = stored.title, list(stored.steps)
    return {"language": language, "language_name": lang.name if lang else language, "title": title,
            "steps": steps, "machine": machine}


def open_request_for(db: Session, card: Card):
    """The latest open request that flagged the card, or None."""
    return db.exec(select(ChangeRequest).join(ChangeRequestCard, ChangeRequestCard.request_id == ChangeRequest.id)
                   .where(ChangeRequestCard.card_id == card.id, ChangeRequest.closed_at.is_(None))
                   .order_by(ChangeRequest.id.desc())).first()


def new_language_of(db: Session, card: Card):
    """R1-53, D-75: the language of the latest history row when that row is a needs_replacement event with a
    language; null once a revision or confirm wrote a newer row."""
    row = db.exec(select(CardHistory).where(CardHistory.card_id == card.id)
                  .order_by(CardHistory.at.desc(), CardHistory.id.desc())).first()
    if row is None or row.status != "needs_replacement" or row.language is None:
        return None
    return _language_ref(db, row.language)


def _language_ref(db: Session, code):
    if code is None:
        return None
    lang = db.get(Language, code)
    return {"code": code, "name": lang.name if lang else code}


def card_view(db: Session, card: Card, station: Station, role: Role) -> dict:
    board = db.get(Board, card.board_id)
    hall = station.hall_id
    request = open_request_for(db, card)
    languages = station_languages(db, station)
    return {
        "id": card.id, "code": card.code, "status": card.status, "revision": card.revision,
        "board": {"id": board.id, "code": board.code, "name": board.name},
        "station": {"id": station.id, "name": station.name,
                    "hall": {"id": hall, "name": db.get(Hall, hall).name},
                    "responsible_role": role_ref(db, station.responsible_role_id),
                    "languages": [{"code": l.code, "name": l.name} for l in languages],
                    "position_count": db.exec(select(func.count()).select_from(Position)
                                              .where(Position.station_id == station.id)).one()},
        "new_language": new_language_of(db, card),
        "texts": [card_text(db, card, l.code) for l in languages],
        "open_request": {"id": request.id, "code": "R-%d" % request.id, "reason": request.reason}
        if request else None,
        "can_edit": Policy(role).can_act_at(station),
    }


def history(db: Session, card: Card) -> list[dict]:
    rows = db.exec(select(CardHistory).where(CardHistory.card_id == card.id)
                   .order_by(CardHistory.at.desc(), CardHistory.id.desc())).all()
    return [{"at": iso_z(r.at), "revision": r.revision, "status": r.status,
             "request_code": "R-%d" % r.change_request_id if r.change_request_id else None,
             "language": _language_ref(db, r.language)} for r in rows]


def print_payload(db: Session, card: Card, station: Station, lang: str, now: datetime) -> dict:
    """A read: validates, never writes (R1-07, R1-18). Language first (D-40), then the status."""
    codes = [l.code for l in station_languages(db, station)]
    if lang not in codes:
        raise invalid("LANGUAGE_MISMATCH", "This station does not read that language.")
    if card.status == "needs_update":
        raise conflict("CARD_NEEDS_UPDATE", NEEDS_UPDATE_MESSAGE)
    text = card_text(db, card, lang)
    board = db.get(Board, card.board_id)
    return {"code": card.code, "title": text["title"], "steps": text["steps"], "language": lang,
            "language_name": text["language_name"], "machine": text["machine"], "board_code": board.code,
            "station_name": station.name, "revision": card.revision, "printed_at": iso_z(now)}



def save_revision(db: Session, card: Card, station: Station, steps: dict, now: datetime) -> None:
    """Caller has passed the role checks. Order: English empty, language set, step counts (R1-10)."""
    clean = {lang: [line.strip() for line in lines if line.strip()] for lang, lines in steps.items()}
    if not clean.get("en"):
        raise invalid("ENGLISH_STEPS_EMPTY", "The English instruction cannot be empty.")
    codes = [l.code for l in station_languages(db, station)]
    if set(clean) != set(codes):
        raise invalid("LANGUAGE_MISMATCH", "Give the instruction in every language of this station, and no other.")
    n = len(clean["en"])
    if any(len(v) != n for v in clean.values()):
        raise invalid("STEP_COUNT_MISMATCH", "Every language must have as many steps as the English (%d)." % n)
    english = db.get(CardText, (card.id, "en"))
    for stale in db.exec(select(CardText).where(CardText.card_id == card.id, CardText.language.not_in(codes))).all():
        db.delete(stale)  # D-73: no stored text of a language the station does not read
    for code in codes:
        row = db.get(CardText, (card.id, code))
        if row is None:
            row = CardText(card_id=card.id, language=code, title=english.title, steps=clean[code])
        else:
            row.steps = clean[code]
        db.add(row)
    card.revision += 1
    request = open_request_for(db, card)
    change_requests._set_status(db, card, "needs_replacement", request.id if request else None, now)
    db.flush()


def confirm_replacement(db: Session, card: Card, stop_card_removed: bool, now: datetime) -> list[str]:
    """State before tick (R1-12). Sets current and closes finished requests in the same transaction."""
    if card.status == "needs_update":
        raise conflict("CARD_NOT_UPDATED", "Update the digital card before confirming the paper replacement.")
    if card.status == "current":
        raise conflict("CARD_NOT_AWAITING_PAPER", "This card is not waiting for new paper.")
    if stop_card_removed is not True:
        if new_language_of(db, card) is not None:  # D-76: same code, other text
            raise AppError(422, "STOP_CARD_REMOVAL_TICK_REQUIRED",
                           "Tick that the card in every language of the station hangs at every position.")
        raise AppError(422, "STOP_CARD_REMOVAL_TICK_REQUIRED",
                       "Tick that the STOP card is taken down at every position and the new card hangs.")
    request = open_request_for(db, card)
    change_requests._set_status(db, card, "current", request.id if request else None, now)
    db.flush()
    return change_requests.close_finished_requests(db, card, now)

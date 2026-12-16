"""Read-time counts. Nothing here is stored or cached."""
from typing import Optional

from sqlmodel import Session, func, select

from ..models import Board, Card, CardText, ChangeRequest, Hall, Station
from .halls import role_ref
from .roles import Policy


def waiting_cards(db: Session) -> int:
    return db.exec(select(func.count()).select_from(Card).where(Card.status != "current")).one()


def open_requests(db: Session) -> int:
    return db.exec(select(func.count()).select_from(ChangeRequest).where(ChangeRequest.closed_at.is_(None))).one()


def nav_counts(db: Session, role) -> dict:
    """Tab counts; null when the role cannot see that tab (D-43)."""
    policy = Policy(role)
    waiting: Optional[int] = waiting_cards(db) if policy.sees_waiting() else None
    requests: Optional[int] = open_requests(db) if policy.sees_requests() else None
    return {"waiting_cards": waiting, "open_requests": requests}


def waiting_lists(db: Session) -> dict:
    """R1-15: every card not current, split by status, ordered by hall, station, code."""
    rows = db.exec(
        select(Card, Board, Station, Hall)
        .join(Board, Board.id == Card.board_id)
        .join(Station, Station.id == Card.station_id)
        .join(Hall, Hall.id == Station.hall_id)
        .where(Card.status != "current")
        .order_by(Hall.id, Station.id, Card.code)
    ).all()
    out = {"needs_update": [], "needs_replacement": []}
    for card, board, station, hall in rows:
        out[card.status].append({
            "code": card.code, "title": _title(db, card), "station_id": station.id,
            "station_name": station.name, "hall_name": hall.name, "board_code": board.code,
            "board_name": board.name, "responsible_role": role_ref(db, station.responsible_role_id),
            "revision": card.revision,
        })
    return out


def _title(db: Session, card: Card) -> str:
    text = db.exec(select(CardText).where(CardText.card_id == card.id, CardText.language == "en")).first()
    return text.title if text else card.code

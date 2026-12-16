"""Change requests: filing one flags a board's cards at one station (R1-05, R1-06, R1-08, D-1, D-19)
and the list shows each request's progress (R1-09). Closing a request is `close_finished_requests`, called by the confirm (R1-09)."""
from datetime import datetime

from sqlmodel import Session, select

from ..clock import iso_z
from ..errors import AppError, conflict, invalid, not_found
from ..models import Board, Card, CardHistory, CardText, ChangeRequest, ChangeRequestCard, Hall, Station

REASON_MIN = 5
REASON_TOO_SHORT = "Describe what changed (a few words at least)."
NO_CARDS = "This station has no cards for this board."
TICK_REQUIRED = "Tick that a STOP card hangs in place of each selected card at every position."
NO_CARDS_TICKED = "Tick the cards that changed: at least one."
CARD_NOT_OF_REQUEST = "A ticked card does not belong to this board at this station."
ALREADY_UNDER_STOP = "A ticked card already has a STOP card: it cannot be ticked again."


def request_out(db: Session, request: ChangeRequest) -> dict:
    station = db.get(Station, request.station_id)
    hall = db.get(Hall, station.hall_id)
    board = db.get(Board, request.board_id)
    cards = db.exec(select(Card).join(ChangeRequestCard, ChangeRequestCard.card_id == Card.id)
                    .where(ChangeRequestCard.request_id == request.id).order_by(Card.id)).all()
    return {
        "id": request.id, "code": "R-%d" % request.id, "created_at": iso_z(request.created_at),
        "closed_at": iso_z(request.closed_at) if request.closed_at else None,
        "state": "closed" if request.closed_at else "open",
        "hall": {"id": hall.id, "name": hall.name}, "station": {"id": station.id, "name": station.name},
        "board": {"id": board.id, "code": board.code, "name": board.name}, "reason": request.reason,
        "cards": [{"code": c.code, "status": c.status} for c in cards], "total": len(cards),
        "updated": sum(1 for c in cards if c.status != "needs_update"),
        "replaced": sum(1 for c in cards if c.status == "current"),
    }


def request_options(db: Session) -> dict:
    """The request form's choices (D-69, D-86): every hall, each station's boards that have cards there."""
    titles = {c_id: title for c_id, title in db.exec(
        select(CardText.card_id, CardText.title).where(CardText.language == "en")).all()}
    boards = {b.id: b for b in db.exec(select(Board).order_by(Board.id)).all()}
    cards: dict = {}
    for card in db.exec(select(Card).order_by(Card.id)).all():
        cards.setdefault((card.station_id, card.board_id), []).append(card)
    halls = []
    for hall in db.exec(select(Hall).order_by(Hall.id)).all():
        stations = []
        for station in db.exec(select(Station).where(Station.hall_id == hall.id).order_by(Station.id)).all():
            station_boards = [
                {"id": b.id, "code": b.code, "name": b.name,
                 "cards": [{"id": c.id, "code": c.code, "title": titles.get(c.id, c.code), "status": c.status}
                           for c in cards[(station.id, b.id)]]}
                for b in boards.values() if (station.id, b.id) in cards]
            stations.append({"id": station.id, "name": station.name, "boards": station_boards})
        halls.append({"id": hall.id, "name": hall.name, "stations": stations})
    return {"halls": halls}


def list_requests(db: Session) -> list[dict]:
    rows = db.exec(select(ChangeRequest).order_by(ChangeRequest.created_at.desc(), ChangeRequest.id.desc())).all()
    return [request_out(db, r) for r in rows]


def file_request(db: Session, station_id: int, board_id: int, card_ids: list[int], reason: str,
                 stop_card_hung: bool, now: datetime) -> dict:
    """Order (D-69): 404 station, 404 board, reason, no cards for the board, none ticked, 404 unknown card,
    card not of the board at the station, STOP tick, card already under a STOP card. Only the ticked cards
    are flagged (R1-55). Writes nothing on a refusal."""
    station = db.get(Station, station_id)
    if station is None:
        raise not_found("STATION_NOT_FOUND", "station")
    board = db.get(Board, board_id)
    if board is None:
        raise not_found("BOARD_NOT_FOUND", "board")
    reason = reason.strip()
    if len(reason) < REASON_MIN:
        raise invalid("REASON_TOO_SHORT", REASON_TOO_SHORT)
    cards = db.exec(select(Card).where(Card.station_id == station.id, Card.board_id == board.id)
                    .order_by(Card.id)).all()
    if not cards:
        raise conflict("NO_CARDS_FOR_BOARD", NO_CARDS)
    ids = sorted(set(card_ids))
    if not ids:
        raise invalid("NO_CARDS_TICKED", NO_CARDS_TICKED)
    for card_id in ids:
        if db.get(Card, card_id) is None:
            raise not_found("CARD_NOT_FOUND", "card")
    by_id = {c.id: c for c in cards}
    if any(i not in by_id for i in ids):
        raise invalid("CARD_NOT_OF_REQUEST", CARD_NOT_OF_REQUEST)
    if stop_card_hung is not True:
        raise AppError(422, "STOP_CARD_TICK_REQUIRED", TICK_REQUIRED)
    ticked = [by_id[i] for i in ids]
    if any(c.status == "needs_update" for c in ticked):
        raise conflict("CARD_ALREADY_UNDER_STOP_CARD", ALREADY_UNDER_STOP)
    request = ChangeRequest(station_id=station.id, board_id=board.id, reason=reason, created_at=now)
    db.add(request)
    db.flush()
    for card in ticked:
        db.add(ChangeRequestCard(request_id=request.id, card_id=card.id))
        _set_status(db, card, "needs_update", request.id, now)
    db.flush()
    return request_out(db, request)


def _set_status(db: Session, card: Card, status: str, request_id, now: datetime, language=None) -> None:
    """The one place a card's status changes; always with a history row (R1-04). `language` is set only by
    the new-language event (R1-53)."""
    card.status = status
    db.add(card)
    db.add(CardHistory(card_id=card.id, revision=card.revision, status=status, change_request_id=request_id,
                       language=language, at=now))


def close_finished_requests(db: Session, card: Card, now: datetime) -> list[str]:
    """Close every open request that flagged the card once all its cards are current (R1-09).
    Called only from the confirm, in its transaction. Returns the codes closed."""
    closed = []
    open_requests = db.exec(select(ChangeRequest).join(ChangeRequestCard, ChangeRequestCard.request_id == ChangeRequest.id)
                            .where(ChangeRequestCard.card_id == card.id, ChangeRequest.closed_at.is_(None))
                            .order_by(ChangeRequest.id)).all()
    for request in open_requests:
        cards = db.exec(select(Card).join(ChangeRequestCard, ChangeRequestCard.card_id == Card.id)
                        .where(ChangeRequestCard.request_id == request.id)).all()
        if all(c.status == "current" for c in cards):
            request.closed_at = now
            db.add(request)
            closed.append("R-%d" % request.id)
    return closed

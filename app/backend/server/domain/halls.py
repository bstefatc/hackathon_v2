"""Halls and stations as read models: tiles, bells and the station overview. Everything is computed
at read time (R1-14, SG-14); nothing here writes."""
from typing import Optional

from sqlmodel import Session, func, select

from ..errors import not_found
from ..models import Board, Card, CardText, ChangeRequest, GuideQuestion, Hall, Position, Station, StationRole
from .positions import station_languages
from .roles import Policy


def get_hall_or_404(db: Session, hall_id: int) -> Hall:
    hall = db.get(Hall, hall_id)
    if hall is None:
        raise not_found("HALL_NOT_FOUND", "hall")
    return hall


def get_station_or_404(db: Session, station_id: int) -> Station:
    station = db.get(Station, station_id)
    if station is None:
        raise not_found("STATION_NOT_FOUND", "station")
    return station


def _counts(db: Session, stmt) -> dict:
    return {key: n for key, n in db.exec(stmt).all()}


def list_halls(db: Session) -> list[dict]:
    stations = _counts(db, select(Station.hall_id, func.count()).group_by(Station.hall_id))
    open_requests = _counts(
        db, select(Station.hall_id, func.count(ChangeRequest.id)).join(ChangeRequest, ChangeRequest.station_id == Station.id)
        .where(ChangeRequest.closed_at.is_(None)).group_by(Station.hall_id))
    open_questions = _counts(
        db, select(Station.hall_id, func.count(GuideQuestion.id)).join(GuideQuestion, GuideQuestion.station_id == Station.id)
        .where(GuideQuestion.state == "open").group_by(Station.hall_id))
    return [{"id": h.id, "name": h.name, "icon": h.icon, "station_count": stations.get(h.id, 0),
             "open_requests": open_requests.get(h.id, 0), "open_questions": open_questions.get(h.id, 0)}
            for h in db.exec(select(Hall).order_by(Hall.id)).all()]


def role_ref(db: Session, role_id: Optional[str]) -> Optional[dict]:
    if role_id is None:
        return None
    role = db.get(StationRole, role_id)
    return {"id": role.id, "label": role.label} if role else None


def hall_detail(db: Session, hall: Hall, role) -> dict:
    """Station tiles. `can_read_notes`: the caller may read notes and the station has a role (D-68); no note count (D-63)."""
    stations = db.exec(select(Station).where(Station.hall_id == hall.id).order_by(Station.id)).all()
    ids = [s.id for s in stations]
    cards = _counts(db, select(Card.station_id, func.count()).where(Card.station_id.in_(ids)).group_by(Card.station_id))
    not_current = _counts(db, select(Card.station_id, func.count()).where(
        Card.station_id.in_(ids), Card.status != "current").group_by(Card.station_id))
    printed = _counts(db, select(GuideQuestion.station_id, func.count()).where(
        GuideQuestion.station_id.in_(ids), GuideQuestion.state == "printed").group_by(GuideQuestion.station_id))
    open_q = _counts(db, select(GuideQuestion.station_id, func.count()).where(
        GuideQuestion.station_id.in_(ids), GuideQuestion.state == "open").group_by(GuideQuestion.station_id))
    total = _counts(db, select(Position.station_id, func.count()).where(Position.station_id.in_(ids))
                    .group_by(Position.station_id))
    filled = _counts(db, select(Position.station_id, func.count()).where(
        Position.station_id.in_(ids), Position.worker_id.is_not(None)).group_by(Position.station_id))
    policy = Policy(role)
    tiles = []
    for s in stations:
        own = s.responsible_role_id is not None and policy.may_read_notes(s)
        tiles.append({
            "id": s.id, "name": s.name, "responsible_role": role_ref(db, s.responsible_role_id),
            "positions_total": total.get(s.id, 0), "positions_filled": filled.get(s.id, 0),
            "card_count": cards.get(s.id, 0), "cards_not_current": not_current.get(s.id, 0),
            "printed_sheets": printed.get(s.id, 0), "open_questions": open_q.get(s.id, 0),
            "can_read_notes": own})
    return {"id": hall.id, "name": hall.name, "stations": tiles}


def station_detail(db: Session, station: Station, role) -> dict:
    hall = db.get(Hall, station.hall_id)
    en_first = station_languages(db, station)
    titles = {c_id: title for c_id, title in db.exec(
        select(CardText.card_id, CardText.title).where(CardText.language == "en")).all()}
    boards = []
    for board in db.exec(select(Board).order_by(Board.id)).all():
        cards = db.exec(select(Card).where(Card.station_id == station.id, Card.board_id == board.id)
                        .order_by(Card.id)).all()
        if cards:
            boards.append({"id": board.id, "code": board.code, "name": board.name, "cards": [
                {"id": c.id, "code": c.code, "title": titles.get(c.id, c.code), "status": c.status,
                 "revision": c.revision} for c in cards]})
    return {"id": station.id, "name": station.name, "hall": {"id": hall.id, "name": hall.name},
            "responsible_role": role_ref(db, station.responsible_role_id),
            "languages": [{"code": l.code, "name": l.name} for l in en_first], "boards": boards,
            "is_owner": Policy(role).can_act_at(station),
            "position_count": db.exec(select(func.count()).select_from(Position)
                                      .where(Position.station_id == station.id)).one()}


def check_hall_scope(role, hall_id: int) -> None:
    Policy(role).require_hall(hall_id)

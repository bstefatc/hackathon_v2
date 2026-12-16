"""Report by hall and month (R1-34, SG-11). Computed at read time; nothing per station, shift or person."""
from datetime import datetime
from typing import Optional

from sqlmodel import Session, select

from ..clock import month_of
from ..models import (Card, ChangeRequest, GuideAskCount, GuideQuestion, Hall, NearMissNote, Station)


def _month_key(dt: datetime) -> str:
    return month_of(dt)


def build_report(db: Session, now: datetime) -> dict:
    halls = list(db.exec(select(Hall).order_by(Hall.id)))
    stations = list(db.exec(select(Station)))
    station_hall = {s.id: s.hall_id for s in stations}
    card_hall = {c.id: station_hall[c.station_id] for c in db.exec(select(Card))}

    closed: dict = {}  # (hall, month) -> list of days
    open_no_role: dict = {}
    for req in db.exec(select(ChangeRequest)):
        hall_id = station_hall[req.station_id]
        if req.closed_at is None:
            station = next(s for s in stations if s.id == req.station_id)
            if station.responsible_role_id is None:
                open_no_role[hall_id] = open_no_role.get(hall_id, 0) + 1
        else:
            days = (req.closed_at - req.created_at).total_seconds() / 86400
            closed.setdefault((hall_id, _month_key(req.closed_at)), []).append(days)

    notes: dict = {}
    for note in db.exec(select(NearMissNote)):
        key = (card_hall[note.card_id], note.month)
        notes[key] = notes.get(key, 0) + 1

    asks = {(a.hall_id, a.month): a for a in db.exec(select(GuideAskCount))}
    questions = list(db.exec(select(GuideQuestion)))

    months = {month_of(now)}
    months.update(m for _, m in closed)
    months.update(m for _, m in notes)
    months.update(m for _, m in asks)
    ordered = sorted(months)

    out = []
    for hall in halls:
        hall_stations = [s for s in stations if s.hall_id == hall.id]
        per_month = {}
        for month in ordered:
            days = closed.get((hall.id, month), [])
            ask: Optional[GuideAskCount] = asks.get((hall.id, month))
            per_month[month] = {
                "avg_days": round(sum(days) / len(days), 1) if days else None,
                "closed_requests": len(days),
                "notes": notes.get((hall.id, month), 0),
                "guide_new": ask.new if ask else 0,
                "guide_repeat": ask.repeat if ask else 0,
            }
        hall_questions = [q for q in questions if station_hall[q.station_id] == hall.id]
        out.append({
            "id": hall.id,
            "name": hall.name,
            "stations_with_role": sum(1 for s in hall_stations if s.responsible_role_id),
            "stations_total": len(hall_stations),
            "open_requests_no_role": open_no_role.get(hall.id, 0),
            "printed_sheets": sum(1 for q in hall_questions if q.state == "printed"),
            "open_questions": sum(1 for q in hall_questions if q.state == "open"),
            "months": per_month,
        })
    return {"months": ordered, "halls": out}

"""Positions, free elves and the languages derived from them (R1-46, R1-49, R1-50, D-73, D-84), and the two
writes: `select_elf` with the new-language event (R1-47, R1-53) and `remove_elf` (R1-54)."""
from sqlmodel import Session, func, select

from datetime import datetime

from ..errors import AppError, conflict, invalid, not_found
from ..models import Card, Hall, Language, Position, Station, Worker
from . import requests as change_requests  # not `from .requests import`: tests/test_infra.py scans names
from .roles import ADMINS, Policy


def station_languages(db: Session, station: Station) -> list:
    """`en` plus the language of every elf placed at the station, ordered en, pl, uk, fr (R1-50)."""
    placed = db.exec(select(Worker.language).join(Position, Position.worker_id == Worker.id)
                     .where(Position.station_id == station.id)).all()
    codes = set(placed) | {"en"}
    return list(db.exec(select(Language).where(Language.code.in_(codes)).order_by(Language.sort)).all())


def _lang(db: Session, code: str) -> dict:
    lang = db.get(Language, code)
    return {"code": code, "name": lang.name if lang else code}


def elf_out(db: Session, worker: Worker) -> dict:
    return {"id": worker.id, "code": worker.code, "years": worker.years_experience,
            "language": _lang(db, worker.language)}


def _place_name(db: Session, station_id: int) -> str:
    station = db.get(Station, station_id)
    return "%s › %s" % (db.get(Hall, station.hall_id).name, station.name)


def free_elves(db: Session) -> list[Worker]:
    """Workers in no position, by code."""
    held = select(Position.worker_id).where(Position.worker_id.is_not(None))
    return list(db.exec(select(Worker).where(Worker.id.not_in(held)).order_by(Worker.code)).all())


def free_groups(db: Session, station: Station) -> list[dict]:
    """R1-49: this station's experience group first, then by (hall, station); elves by code. The
    years, language and preferred station never sort anything (R1-43)."""
    by_station: dict[int, list[Worker]] = {}
    for worker in free_elves(db):
        by_station.setdefault(worker.experience_station_id, []).append(worker)
    order = {s.id: (s.hall_id, s.id) for s in db.exec(select(Station)).all()}
    keys = sorted(by_station, key=lambda sid: (sid != station.id, order[sid]))
    groups = []
    for sid in keys:
        groups.append({"station_id": sid, "label": "Most experience: " + _place_name(db, sid), "elves": [
            {**elf_out(db, w), "prefers": _place_name(db, w.preferred_station_id) if w.preferred_station_id else None}
            for w in by_station[sid]]})
    return groups


def can_place(role, station: Station) -> bool:
    return Policy(role).is_reader() and Policy(role).can_see_hall(station.hall_id)


def positions_view(db: Session, station: Station, role) -> dict:
    hall = db.get(Hall, station.hall_id)
    rows = db.exec(select(Position).where(Position.station_id == station.id).order_by(Position.number)).all()
    workers = {w.id: w for w in db.exec(select(Worker).where(Worker.id.in_([r.worker_id for r in rows
                                                                            if r.worker_id]))).all()}
    placing = can_place(role, station)
    current = db.exec(select(func.count()).select_from(Card).where(Card.station_id == station.id,
                                                                   Card.status == "current")).one()
    return {
        "station": {"id": station.id, "name": station.name, "hall": {"id": hall.id, "name": hall.name}},
        "positions": [{"id": p.id, "number": p.number,
                       "elf": elf_out(db, workers[p.worker_id]) if p.worker_id else None} for p in rows],
        "can_place": placing, "can_remove": role.id in ADMINS,
        "free_count": len(free_elves(db)),
        "free_groups": free_groups(db, station) if placing else [],
        "languages": [{"code": l.code, "name": l.name} for l in station_languages(db, station)],
        "current_cards": current,
    }


def get_position_or_404(db: Session, position_id: int) -> Position:
    position = db.get(Position, position_id)
    if position is None:
        raise not_found("POSITION_NOT_FOUND", "position")
    return position


def select_elf(db: Session, position: Position, worker_id, role, now: datetime) -> dict:
    """R1-47 order: 422 ELF_REQUIRED, 404 ELF_NOT_FOUND, 409 POSITION_TAKEN, 409 ELF_NOT_FREE. Caller has passed
    the role and hall checks and runs this inside one serialized write. A language nobody at the station read
    sends every current card to paper replacement in the same transaction (R1-53, D-85)."""
    if worker_id is None:
        raise invalid("ELF_REQUIRED", "Choose a free elf from the list first.")
    worker = db.get(Worker, worker_id)
    if worker is None:
        raise not_found("ELF_NOT_FOUND", "elf")
    if position.worker_id is not None:
        raise conflict("POSITION_TAKEN", "This position is already filled.")
    if db.exec(select(Position.id).where(Position.worker_id == worker.id)).first() is not None:
        raise conflict("ELF_NOT_FREE", "That elf is no longer free.")
    station = db.get(Station, position.station_id)
    known = {l.code for l in station_languages(db, station)}
    position.worker_id = worker.id
    db.add(position)
    db.flush()
    new_language, moved = None, 0
    if worker.language not in known:
        new_language = _lang(db, worker.language)
        for card in db.exec(select(Card).where(Card.station_id == station.id, Card.status == "current")
                            .order_by(Card.id)).all():
            change_requests._set_status(db, card, "needs_replacement", None, now, language=worker.language)
            moved += 1
    db.flush()
    return {"position": {"id": position.id, "number": position.number, "elf": elf_out(db, worker)},
            "new_language": new_language, "cards_to_replace": moved}


def remove_elf(db: Session, position: Position, role) -> dict:
    """R1-54: frees the elf; no card, history row or request changes."""
    if position.worker_id is None:
        raise conflict("POSITION_FREE", "This position has no elf to remove.")
    position.worker_id = None
    db.add(position)
    db.flush()
    return {"position": {"id": position.id, "number": position.number, "elf": None}}

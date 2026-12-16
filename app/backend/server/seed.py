"""Deterministic seed. Every time is the prototype's time shifted by `now - DEMO_NOW`.

    uv run python -m server.seed        # drop, create and seed APP_DB_PATH (or the default file)
"""
from datetime import date, datetime, timezone

from sqlmodel import Session, SQLModel

from . import seed_data as d
from .clock import SystemClock
from .config import db_path
from .db import make_engine
from .domain.roles import ROLE_DEFS, STATION_ROLE_DEFS
from .models import (Board, Card, CardHistory, CardText, ChangeRequest, ChangeRequestCard, GuideAskCount,
                     GuideQuestion, Hall, Language, NearMissNote, Position, Role, Station, StationRole, Worker)


def shift_dt(now: datetime, stamp: str) -> datetime:
    proto = datetime.strptime(stamp, "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc)
    return now + (proto - d.DEMO_NOW)


def shift_date(now: datetime, stamp: str) -> date:
    return now.date() + (date.fromisoformat(stamp) - d.DEMO_DATE)


def month_back(now: datetime, k: int) -> str:
    index = now.year * 12 + (now.month - 1) - k
    return "%04d-%02d" % (index // 12, index % 12 + 1)


def steps_for(board_code: str, board_name: str, titles: tuple) -> dict:
    en, pl, uk = titles
    return {
        "en": ["Check the %s (%s) marking" % (board_code, board_name), "%s: follow the sample" % en,
               "Compare the result with the sample. If it differs, call the station's responsible"],
        "pl": ["Sprawdź oznaczenie %s" % board_code, "%s: zgodnie ze wzorem" % pl,
               "Porównaj wynik ze wzorem. Jeśli się różni, wezwij odpowiedzialnego"],
        "uk": ["Звір маркування плати %s" % board_code, "%s: дій як на зразку" % uk,
               "Звір результат зі зразком. Не збігається — клич відповідального"],
    }


def seed_people(db: Session) -> None:
    """58 empty positions and 60 free elves (D-79, D-88). Position ids follow station order."""
    seats = []  # (station id) per position, in position order
    for station_id, count in enumerate(d.POSITION_COUNTS, start=1):
        for number in range(1, count + 1):
            db.add(Position(id=len(seats) + 1, station_id=station_id, number=number))
            seats.append(station_id)
    db.flush()
    electronics = seats[:d.ELECTRONICS_POSITIONS]
    experience = electronics + [1, 1] + seats[d.ELECTRONICS_POSITIONS:]
    for i, station_id in enumerate(experience):
        language = d.WORKER_LANGUAGES[(3 * i + 10 * station_id) % 11]
        if i in (23, 24):
            language = d.EXTRA_WORKERS[i - 23][0]
        db.add(Worker(id=i + 1, code="ELF-%d" % (1001 + 37 * i), experience_station_id=station_id,
                      years_experience=1 + ((29 * i + 7 * station_id) % 58), language=language))
    db.flush()


def seed(db: Session, now: datetime) -> None:
    """Fill an empty schema. The caller commits."""
    for hall_id, name, icon in d.HALLS:
        db.add(Hall(id=hall_id, name=name, icon=icon))
    db.flush()
    for code, name, sort in d.LANGUAGES:
        db.add(Language(code=code, name=name, sort=sort))
    for sort, role in enumerate(ROLE_DEFS, start=1):
        db.add(Role(id=role["id"], label=role["label"], can=role["can"], hall_id=role["hall_id"], sort=sort))
    for sort, role in enumerate(STATION_ROLE_DEFS, start=1):
        db.add(StationRole(id=role["id"], label=role["label"], sort=sort))
    boards = {}
    for index, (code, name) in enumerate(d.BOARDS, start=1):
        boards[code] = Board(id=index, code=code, name=name)
        db.add(boards[code])
    db.flush()

    stations, cards, titles_en = {}, {}, {}
    next_code = d.FIRST_FREE_CODE
    card_id = 0
    for station_id, (hall_id, name, responsible, groups) in enumerate(d.STATIONS, start=1):
        stations[name] = Station(id=station_id, hall_id=hall_id, name=name, responsible_role_id=responsible)
        db.add(stations[name])
        db.flush()
        for board_code, entries in groups:
            board = boards[board_code]
            for titles in entries:
                card_id += 1
                code = d.NAMED_CODES.get(titles[0])
                if code is None:
                    code = "K-%d" % next_code
                    next_code += 1
                card = Card(id=card_id, code=code, station_id=station_id, board_id=board.id)
                cards[code] = card
                titles_en[titles[0]] = card
                db.add(card)
                db.flush()
                steps = steps_for(board.code, board.name, titles)
                for language, title in zip(("en", "pl", "uk"), titles):
                    db.add(CardText(card_id=card_id, language=language, title=title, steps=steps[language]))
    db.flush()

    def log(card: Card, revision: int, status: str, request_id, stamp: str) -> None:
        db.add(CardHistory(card_id=card.id, revision=revision, status=status, change_request_id=request_id,
                           at=shift_dt(now, stamp)))

    for card in cards.values():
        log(card, 1, "current", None, d.CREATED_AT)
    db.flush()

    def add_request(spec) -> list:
        request_id, board_code, station_name, reason, created = spec
        station, board = stations[station_name], boards[board_code]
        db.add(ChangeRequest(id=request_id, station_id=station.id, board_id=board.id, reason=reason,
                             created_at=shift_dt(now, created)))
        db.flush()
        affected = [c for c in cards.values() if c.station_id == station.id and c.board_id == board.id]
        for card in affected:
            db.add(ChangeRequestCard(request_id=request_id, card_id=card.id))
        db.flush()
        return affected

    for spec in d.REQUESTS_OPEN:
        for card in add_request(spec):
            card.status = "needs_update"
            log(card, 1, "needs_update", spec[0], spec[4])
    db.flush()

    # R-1: K-014 updated and replaced, K-015 updated with the paper still to replace.
    k14, k15 = cards["K-014"], cards["K-015"]
    k14.revision = 2
    log(k14, 2, "needs_replacement", 1, "2026-12-11 09:15")
    k14.status = "current"
    log(k14, 2, "current", 1, "2026-12-11 13:40")
    k15.revision = 2
    k15.status = "needs_replacement"
    log(k15, 2, "needs_replacement", 1, "2026-12-12 10:05")
    for language, steps in d.K014_REV2_STEPS.items():
        text = db.get(CardText, (k14.id, language))
        text.steps = steps
        db.add(text)

    # R-4: an older request, closed 2.1 days after it was filed.
    closed = d.REQUEST_CLOSED
    for card in add_request(closed):
        log(card, 1, "needs_update", closed[0], closed[4])
        card.revision = 2
        log(card, 2, "needs_replacement", closed[0], "2026-11-18 15:00")
        log(card, 2, "current", closed[0], "2026-11-19 10:30")
    request = db.get(ChangeRequest, closed[0])
    request.closed_at = shift_dt(now, "2026-11-19 10:30")
    db.add(request)
    db.flush()

    for title, back, text, handled in d.NOTES:
        db.add(NearMissNote(card_id=titles_en[title].id, month=month_back(now, back), text=text, handled=handled))

    for station_name, topic, question, answer, state, checked in d.GUIDE:
        station = stations[station_name]
        db.add(GuideQuestion(station_id=station.id, topic=topic, question=question, answer=answer, state=state,
                             checked_by_role_id=station.responsible_role_id if answer is not None else None,
                             checked_at=shift_date(now, checked) if checked else None))
    seed_people(db)
    for back, new, repeat in d.ASK_COUNTS:
        db.add(GuideAskCount(hall_id=1, month=month_back(now, back), new=new, repeat=repeat))
    db.flush()


def seed_database(path: str, now: datetime) -> None:
    """Drop, create and seed the SQLite file at `path`."""
    engine = make_engine(path)
    SQLModel.metadata.drop_all(engine)
    SQLModel.metadata.create_all(engine)
    with Session(engine) as db:
        seed(db, now)
        db.commit()
    engine.dispose()


if __name__ == "__main__":
    seed_database(db_path(), SystemClock().now().replace(second=0, microsecond=0))
    print("seeded", db_path())

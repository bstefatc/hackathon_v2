from datetime import datetime, timedelta, timezone

import pytest
from sqlalchemy import text
from sqlmodel import Session, SQLModel, func, select

from server.db import make_engine
from server.models import (Board, Card, CardHistory, ChangeRequest, GuideAskCount, GuideQuestion, Hall,
                           NearMissNote, Position, Station, Worker)
from server.seed import seed_database

from .conftest import FROZEN_NOW


@pytest.fixture
def session(db_path):
    engine = make_engine(str(db_path))
    with Session(engine) as s:
        yield s
    engine.dispose()


@pytest.mark.req("R1-01")
def test_seed_counts(session):
    assert session.exec(select(func.count()).select_from(Hall)).one() == 6
    per_hall = [session.exec(select(func.count()).select_from(Station).where(Station.hall_id == h)).one()
                for h in range(1, 7)]
    assert per_hall == [9, 3, 3, 3, 3, 3]
    assert session.exec(select(func.count()).select_from(Board)).one() == 14
    assert session.exec(select(func.count()).select_from(Card)).one() == 65
    el03 = session.exec(select(Board).where(Board.code == "EL-03")).one()
    stations = {c.station_id for c in session.exec(select(Card).where(Card.board_id == el03.id))}
    assert stations == {2, 3, 4, 5, 6, 8}
    requests = session.exec(select(ChangeRequest)).all()
    assert sorted(r.id for r in requests) == [1, 2, 3, 4, 5]
    assert sorted(r.id for r in requests if r.closed_at is None) == [1, 2, 3, 5]
    assert session.exec(select(func.count()).select_from(NearMissNote)).one() == 4
    questions = session.exec(select(GuideQuestion)).all()
    assert len(questions) == 26
    assert {q.state for q in questions} == {"open", "closed", "printed"}
    assert sum(1 for q in questions if q.state == "printed") == 17
    assert len(session.exec(select(GuideAskCount)).all()) == 3
    assert session.exec(select(func.count()).select_from(Position)).one() == 58
    assert session.exec(select(func.count()).select_from(Worker)).one() == 60


def _dump(path):
    engine = make_engine(path)
    out = {}
    with engine.connect() as conn:
        for table in SQLModel.metadata.sorted_tables:
            out[table.name] = [tuple(r) for r in conn.execute(text("select * from %s order by rowid" % table.name))]
    engine.dispose()
    return out


def test_seed_is_deterministic(tmp_path):
    seed_database(str(tmp_path / "a.db"), FROZEN_NOW)
    seed_database(str(tmp_path / "b.db"), FROZEN_NOW)
    assert _dump(str(tmp_path / "a.db")) == _dump(str(tmp_path / "b.db"))


def test_seed_times_relative_to_now(session, tmp_path):
    request = session.get(ChangeRequest, 1)
    assert request.created_at == datetime(2026, 12, 10, 8, 30, tzinfo=timezone.utc)
    closed = session.get(ChangeRequest, 4)
    assert closed.closed_at - closed.created_at == timedelta(days=2, hours=2, minutes=30)
    later = FROZEN_NOW + timedelta(days=3)
    seed_database(str(tmp_path / "later.db"), later)
    engine = make_engine(str(tmp_path / "later.db"))
    with Session(engine) as other:
        assert other.get(ChangeRequest, 1).created_at == datetime(2026, 12, 13, 8, 30, tzinfo=timezone.utc)
        months = sorted(n.month for n in other.exec(select(NearMissNote)))
        assert months == ["2026-10", "2026-11", "2026-11", "2026-12"]
    engine.dispose()
    months = sorted(n.month for n in session.exec(select(NearMissNote)))
    assert months == ["2026-10", "2026-11", "2026-11", "2026-12"]


@pytest.mark.req("R1-03")
def test_seed_statuses_all_present(session):
    by_status = {}
    for card in session.exec(select(Card)):
        by_status.setdefault(card.status, []).append(card.code)
    assert sorted(by_status["needs_update"]) == ["K-021", "K-116", "K-137", "K-138", "K-139"]
    assert by_status["needs_replacement"] == ["K-015"]
    assert len(by_status["current"]) == 59
    k14 = session.exec(select(Card).where(Card.code == "K-014")).one()
    assert k14.revision == 2 and k14.status == "current"
    history = session.exec(select(CardHistory).where(CardHistory.card_id == k14.id).order_by(CardHistory.id)).all()
    assert [(h.revision, h.status) for h in history] == [
        (1, "current"), (1, "needs_update"), (2, "needs_replacement"), (2, "current")]

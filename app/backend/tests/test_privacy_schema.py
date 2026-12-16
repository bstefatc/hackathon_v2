import pytest
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, SQLModel

from server.db import make_engine
from server.models import Station

FORBIDDEN = {"user", "author", "shift", "asker", "bench", "ip", "user_agent", "read_count", "print_count"}
NAME_TABLES = {"hall", "station", "board", "language"}
# R1-18, D-72: the only tables that hold people data, with exactly these columns.
WORKER_COLUMNS = {"id", "code", "experience_station_id", "years_experience", "language", "contact_by", "email",
                  "postal_address", "preferred_station_id"}
POSITION_COLUMNS = {"id", "station_id", "number", "worker_id"}


def _tables():
    return SQLModel.metadata.tables


@pytest.mark.req("R1-18")
def test_no_forbidden_columns():
    assert {c.name for c in _tables()["worker"].columns} == WORKER_COLUMNS
    assert {c.name for c in _tables()["position"].columns} == POSITION_COLUMNS
    assert {c.name for c in _tables()["session"].columns} == {"token", "role_id"}
    for table in _tables().values():
        for column in table.columns:
            tokens = set(column.name.split("_")) | {column.name}
            assert not (tokens & FORBIDDEN), "%s.%s" % (table.name, column.name)
            if table.name != "position":
                assert "worker" not in tokens or table.name == "worker", "%s.%s" % (table.name, column.name)
            assert column.name not in ("login_at", "created_at") or table.name != "session"
            if column.name == "name":
                assert table.name in NAME_TABLES, "%s.name" % table.name


@pytest.mark.req("R1-17")
def test_station_responsible_is_role_fk_nullable(db_path):
    column = _tables()["station"].columns["responsible_role_id"]
    assert column.nullable is True
    assert [fk.target_fullname for fk in column.foreign_keys] == ["station_role.id"]
    engine = make_engine(str(db_path))
    with Session(engine) as session:
        lathe = session.get(Station, 11)
        assert lathe.name == "Lathe" and lathe.responsible_role_id is None
        session.add(Station(hall_id=1, name="Ghost", responsible_role_id="not_a_role"))
        with pytest.raises(IntegrityError):
            session.flush()
    engine.dispose()


@pytest.mark.req("R1-31")
def test_no_review_date_column():
    for table in _tables().values():
        for column in table.columns:
            assert "review" not in column.name and "overdue" not in column.name, "%s.%s" % (table.name, column.name)


@pytest.mark.req("R1-13")
def test_no_night_view_route(client, login):
    assert client.get("/api/cards/changed-today").status_code == 404
    response = client.get("/api/cards/changed-today", headers=login("santa"))
    assert response.status_code == 404
    assert response.json()["code"] == "NOT_FOUND"


@pytest.mark.req("R1-20")
def test_no_rostered_hours_field():
    for table in _tables().values():
        for column in table.columns:
            assert "hours" not in column.name and "roster" not in column.name, "%s.%s" % (table.name, column.name)


def _keys(value):
    if isinstance(value, dict):
        for key, inner in value.items():
            yield str(key)
            yield from _keys(inner)
    elif isinstance(value, list):
        for inner in value:
            yield from _keys(inner)


@pytest.mark.req("R1-57")
def test_no_returner_measure_anywhere(client, login):
    banned = ("returner", "slip", "first_weeks")
    for table in _tables().values():
        assert not any(word in table.name for word in banned), table.name
        for column in table.columns:
            assert not any(word in column.name for word in banned), "%s.%s" % (table.name, column.name)
    response = client.get("/api/report", headers=login("santa"))
    assert response.status_code == 200
    for key in _keys(response.json()):
        assert not any(word in key for word in banned), key

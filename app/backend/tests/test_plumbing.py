import threading
import time
from datetime import timedelta

import pytest
from sqlmodel import Session, select

from server.clock import FrozenClock, SystemClock, iso_z, month_of
from server.db import make_engine, serialized_write
from server.models import SessionRow

from .conftest import FROZEN_NOW


@pytest.mark.req("R1-27")
def test_health_ok(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.req("R1-19")
def test_error_body_shape_for_unknown_route(client):
    response = client.get("/api/workers")
    assert response.status_code == 404
    assert response.json() == {"detail": "No such page.", "code": "NOT_FOUND"}


def test_wrong_method_is_405_in_error_shape(client):
    response = client.put("/api/health")
    assert response.status_code == 405
    assert response.json()["code"] == "METHOD_NOT_ALLOWED"
    assert set(response.json()) == {"detail", "code"}


def test_validation_error_code(client):
    response = client.post("/api/session", json={})
    assert response.status_code == 422
    body = response.json()
    assert body["code"] == "VALIDATION_ERROR"
    assert set(body) == {"detail", "code"}
    assert isinstance(body["detail"], str) and body["detail"]


def test_serialized_write_rolls_back_on_error(db_path):
    engine = make_engine(str(db_path))
    with pytest.raises(RuntimeError):
        with serialized_write(engine) as session:
            session.add(SessionRow(token="rolled-back", role_id="santa"))
            session.flush()
            raise RuntimeError("stop")
    with Session(engine) as session:
        assert session.get(SessionRow, "rolled-back") is None
    with serialized_write(engine) as session:
        session.add(SessionRow(token="kept", role_id="santa"))
    with Session(engine) as session:
        assert session.get(SessionRow, "kept") is not None
    engine.dispose()


def test_serialized_write_serializes_threads(db_path):
    engine = make_engine(str(db_path))
    events = []

    def worker(i):
        with serialized_write(engine) as session:
            events.append(("in", i))
            time.sleep(0.05)
            session.add(SessionRow(token="t%d" % i, role_id="santa"))
            events.append(("out", i))

    threads = [threading.Thread(target=worker, args=(i,)) for i in range(4)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert len(events) == 8
    for k in range(0, 8, 2):
        assert events[k][0] == "in" and events[k + 1] == ("out", events[k][1])
    with Session(engine) as session:
        assert len(session.exec(select(SessionRow)).all()) == 4
    engine.dispose()


def test_frozen_clock_drives_now(app, client):
    headers = {"Authorization": "Bearer " + client.post("/api/session", json={"role_id": "hall_responsible"}).json()["token"]}
    text = "Something slipped near the soldering bench."
    assert client.post("/api/stations/3/cards/K-014/notes", headers=headers, json={"text": text}).json()["month"] == "2026-12"
    app.state.clock.advance(timedelta(days=31))
    assert client.post("/api/stations/3/cards/K-014/notes", headers=headers, json={"text": text}).json()["month"] == "2027-01"


def test_clock_helpers():
    assert iso_z(FROZEN_NOW) == "2026-12-14T09:00:00Z"
    assert month_of(FROZEN_NOW) == "2026-12"
    assert FrozenClock(FROZEN_NOW).now() == FROZEN_NOW
    assert SystemClock().now().tzinfo is not None

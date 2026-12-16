"""Shared fixtures: a seeded template database, an app on a copy of it, a frozen clock, role login."""
import shutil
from datetime import datetime, timezone

import pytest
from sqlmodel import Session, select
from fastapi.testclient import TestClient

from server.clock import FrozenClock
from server.main import create_app
from server.models import Position, Worker
from server.seed import seed_database

FROZEN_NOW = datetime(2026, 12, 14, 9, 0, tzinfo=timezone.utc)


@pytest.fixture(scope="session")
def template_db(tmp_path_factory):
    """One seeded SQLite file per test session; each test works on a copy."""
    path = tmp_path_factory.mktemp("template") / "template.db"
    seed_database(str(path), FROZEN_NOW)
    return path


@pytest.fixture
def db_path(tmp_path, template_db):
    target = tmp_path / "app.db"
    shutil.copy(template_db, target)
    return target


@pytest.fixture
def app(db_path):
    application = create_app(str(db_path), clock=FrozenClock(FROZEN_NOW))
    yield application
    application.state.engine.dispose()


@pytest.fixture
def client(app):
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def login(client):
    """login(role_id) -> {"Authorization": "Bearer <token>"} for a fresh session of that role."""

    def _login(role_id: str) -> dict:
        response = client.post("/api/session", json={"role_id": role_id})
        assert response.status_code == 200, response.text
        return {"Authorization": "Bearer " + response.json()["token"]}

    return _login


@pytest.fixture
def as_role(login):
    """Alias of `login`, for tests that read better as `headers = as_role("santa")`."""
    return login


def seat_elf(app, station_id: int, language: str) -> int:
    """The lowest-id free seed worker of `language` goes into the lowest-numbered free position of the
    station, directly in the database, with no card change (D-89). Returns the worker id."""
    with Session(app.state.engine) as db:
        held = select(Position.worker_id).where(Position.worker_id.is_not(None))
        worker = db.exec(select(Worker).where(Worker.language == language, Worker.id.not_in(held))
                         .order_by(Worker.id)).first()
        position = db.exec(select(Position).where(Position.station_id == station_id, Position.worker_id.is_(None))
                           .order_by(Position.number)).first()
        assert worker is not None and position is not None
        position.worker_id = worker.id
        db.add(position)
        db.commit()
        return worker.id

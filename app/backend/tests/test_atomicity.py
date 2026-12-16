"""A state change is all or nothing: a failure part-way through leaves status, revision, texts, history rows and
the request's closed state exactly as they were (R1-04, R1-09, R1-10, R1-12)."""
import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from server.domain import requests as change_requests
from server.models import Card, CardHistory, CardText, ChangeRequest, ChangeRequestCard

STEPS = {"steps": {"en": ["Check the marking", "Call the responsible"]}}


def snapshot(app):
    with Session(app.state.engine) as db:
        return {
            "cards": [(c.id, c.status, c.revision) for c in db.exec(select(Card).order_by(Card.id))],
            "history": [(h.id, h.card_id, h.revision, h.status, h.change_request_id)
                        for h in db.exec(select(CardHistory).order_by(CardHistory.id))],
            "requests": [(r.id, r.closed_at) for r in db.exec(select(ChangeRequest).order_by(ChangeRequest.id))],
            "links": len(db.exec(select(ChangeRequestCard)).all()),
            "texts": [(t.card_id, t.language, tuple(t.steps)) for t in db.exec(select(CardText).order_by(
                CardText.card_id, CardText.language))],
        }


@pytest.fixture
def failing_client(app):
    with TestClient(app, raise_server_exceptions=False) as c:
        yield c


def headers_for(client, role):
    return {"Authorization": "Bearer " + client.post("/api/session", json={"role_id": role}).json()["token"]}


class Boom(Exception):
    pass


def fail_after_status_change(monkeypatch, on_call=1):
    """Let the real status writer run (card changed, history row added), then fail on its `on_call`-th call."""
    original = change_requests._set_status
    calls = []

    def wrapper(*args, **kwargs):
        original(*args, **kwargs)
        calls.append(1)
        if len(calls) >= on_call:
            raise Boom()

    monkeypatch.setattr(change_requests, "_set_status", wrapper)


@pytest.mark.req("R1-09")
@pytest.mark.req("R1-12")
def test_confirm_failure_after_close_leaves_everything_unchanged(app, failing_client, monkeypatch):
    headers = headers_for(failing_client, "hall_responsible")
    original = change_requests.close_finished_requests

    def close_then_fail(*args, **kwargs):
        original(*args, **kwargs)
        raise Boom()

    monkeypatch.setattr(change_requests, "close_finished_requests", close_then_fail)
    before = snapshot(app)
    response = failing_client.post("/api/stations/3/cards/K-015/confirm", json={"stop_card_removed": True},
                                   headers=headers)
    assert response.status_code == 500 and response.json()["code"] == "INTERNAL_ERROR"
    assert snapshot(app) == before
    monkeypatch.undo()
    ok = failing_client.post("/api/stations/3/cards/K-015/confirm", json={"stop_card_removed": True}, headers=headers)
    assert ok.status_code == 200 and snapshot(app) != before


@pytest.mark.req("R1-04")
@pytest.mark.req("R1-12")
def test_confirm_failure_after_status_change_leaves_card_and_history(app, failing_client, monkeypatch):
    headers = headers_for(failing_client, "hall_responsible")
    fail_after_status_change(monkeypatch)
    before = snapshot(app)
    response = failing_client.post("/api/stations/3/cards/K-015/confirm", json={"stop_card_removed": True},
                                   headers=headers)
    assert response.status_code == 500
    assert snapshot(app) == before


@pytest.mark.req("R1-04")
@pytest.mark.req("R1-10")
def test_revision_failure_after_status_change_changes_nothing(app, failing_client, monkeypatch):
    headers = headers_for(failing_client, "hall_responsible")
    fail_after_status_change(monkeypatch)
    before = snapshot(app)
    response = failing_client.post("/api/stations/3/cards/K-015/revision", json=STEPS, headers=headers)
    assert response.status_code == 500
    assert snapshot(app) == before


@pytest.mark.req("R1-04")
@pytest.mark.req("R1-05")
def test_filing_failure_on_last_card_files_nothing(app, failing_client, monkeypatch):
    headers = headers_for(failing_client, "electronics_technician")
    with Session(app.state.engine) as db:
        ids = [c.id for c in db.exec(select(Card).where(Card.station_id == 3, Card.board_id == 1)).all()]
    n_cards = len(ids)
    assert n_cards >= 2
    fail_after_status_change(monkeypatch, on_call=n_cards)  # the request, its links and all but one card are written
    before = snapshot(app)
    body = {"station_id": 3, "board_id": 1, "card_ids": ids, "reason": "New controller revision.", "stop_card_hung": True}
    response = failing_client.post("/api/requests", json=body, headers=headers)
    assert response.status_code == 500
    assert snapshot(app) == before

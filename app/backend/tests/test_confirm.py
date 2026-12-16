import pytest
from sqlmodel import Session, func, select

from server.models import CardHistory, ChangeRequest

STEPS = {"steps": {"en": ["Check the marking", "Call the responsible"]}}


def revise(client, headers, code):
    response = client.post("/api/stations/3/cards/%s/revision" % code, json=STEPS, headers=headers)
    assert response.status_code == 200, response.text


def confirm(client, headers, code, tick=True, station=3):
    return client.post("/api/stations/%d/cards/%s/confirm" % (station, code), json={"stop_card_removed": tick},
                       headers=headers)


def _as(client, role_id):
    token = client.post("/api/session", json={"role_id": role_id}).json()["token"]
    return {"Authorization": "Bearer " + token}


def refile(client, headers):
    options = client.get("/api/requests/options", headers=_as(client, "santa")).json()
    soldering = next(st for h in options["halls"] for st in h["stations"] if st["id"] == 3)
    ids = [c["id"] for b in soldering["boards"] if b["id"] == 1 for c in b["cards"]]
    response = client.post("/api/requests", json={"station_id": 3, "board_id": 1, "card_ids": ids,
                                                  "reason": "Rev E arrives.", "stop_card_hung": True}, headers=_as(client, "electronics_technician"))
    assert response.status_code == 201, response.text


def requests_by_code(client, headers):
    return {r["code"]: r for r in client.get("/api/requests", headers=_as(client, "santa")).json()}


def history_count(app):
    with Session(app.state.engine) as db:
        return db.exec(select(func.count()).select_from(CardHistory)).one()


@pytest.mark.req("R1-12")
def test_confirm_needs_replacement_makes_current(client, as_role):
    headers = as_role("hall_responsible")
    response = confirm(client, headers, "K-015")
    assert response.status_code == 200, response.text
    data = response.json()
    assert data["card"]["status"] == "current" and data["card"]["revision"] == 2
    assert data["closed_requests"] == ["R-1"]
    history = client.get("/api/stations/3/cards/K-015/history", headers=headers).json()
    assert history[0]["status"] == "current" and history[0]["request_code"] == "R-1"
    assert requests_by_code(client, headers)["R-1"]["state"] == "closed"


@pytest.mark.req("R1-09")
def test_confirm_closes_request_in_same_transaction(client, as_role, app):
    headers = as_role("hall_responsible")
    confirm(client, headers, "K-015")
    closed = requests_by_code(client, headers)["R-1"]["closed_at"]
    history = client.get("/api/stations/3/cards/K-015/history", headers=headers).json()
    assert closed == history[0]["at"] == "2026-12-14T09:00:00Z"


@pytest.mark.req("R1-09")
@pytest.mark.req("R1-12")
def test_confirm_closes_two_requests(client, as_role):
    headers = as_role("hall_responsible")
    refile(client, headers)
    for code in ("K-014", "K-015"):
        revise(client, headers, code)
    first = confirm(client, headers, "K-014")
    assert first.json()["closed_requests"] == []
    second = confirm(client, headers, "K-015")
    assert second.json()["closed_requests"] == ["R-1", "R-6"]
    by_code = requests_by_code(client, headers)
    assert by_code["R-1"]["state"] == by_code["R-6"]["state"] == "closed"


@pytest.mark.req("R1-09")
def test_request_stays_open_until_last_card(client, as_role):
    headers = as_role("hall_responsible")
    refile(client, headers)
    revise(client, headers, "K-014")
    confirm(client, headers, "K-014")
    by_code = requests_by_code(client, headers)
    assert by_code["R-1"]["state"] == "open" and by_code["R-6"]["state"] == "open"
    assert by_code["R-6"]["replaced"] == 1 and by_code["R-6"]["total"] == 2


@pytest.mark.req("R1-09")
def test_closed_request_stays_closed_when_reflagged(client, as_role):
    headers = as_role("hall_responsible")
    confirm(client, headers, "K-015")
    refile(client, headers)
    by_code = requests_by_code(client, headers)
    assert by_code["R-1"]["state"] == "closed" and by_code["R-1"]["closed_at"] == "2026-12-14T09:00:00Z"


@pytest.mark.req("R1-12")
def test_confirm_needs_update_409(client, as_role):
    response = confirm(client, as_role("hall_responsible"), "K-021")
    assert response.status_code == 409
    assert response.json() == {"detail": "Update the digital card before confirming the paper replacement.",
                               "code": "CARD_NOT_UPDATED"}


@pytest.mark.req("R1-12")
def test_confirm_current_409(client, as_role):
    response = confirm(client, as_role("hall_responsible"), "K-014")
    assert response.status_code == 409 and response.json()["code"] == "CARD_NOT_AWAITING_PAPER"


@pytest.mark.req("R1-12")
def test_confirm_state_before_tick(client, as_role):
    headers = as_role("hall_responsible")
    assert confirm(client, headers, "K-021", tick=False).json()["code"] == "CARD_NOT_UPDATED"
    assert confirm(client, headers, "K-014", tick=False).json()["code"] == "CARD_NOT_AWAITING_PAPER"


@pytest.mark.req("R1-12")
def test_confirm_without_tick_422(client, as_role):
    headers = as_role("hall_responsible")
    response = confirm(client, headers, "K-015", tick=False)
    assert response.status_code == 422
    assert response.json() == {"detail": "Tick that the STOP card is taken down at every position and the new "
                                         "card hangs.", "code": "STOP_CARD_REMOVAL_TICK_REQUIRED"}
    missing = client.post("/api/stations/3/cards/K-015/confirm", json={}, headers=headers)
    assert missing.json()["code"] == "STOP_CARD_REMOVAL_TICK_REQUIRED"
    assert client.get("/api/stations/3/cards/K-015", headers=headers).json()["status"] == "needs_replacement"


@pytest.mark.req("R1-12")
def test_second_confirm_409(client, as_role):
    headers = as_role("hall_responsible")
    assert confirm(client, headers, "K-015").status_code == 200
    assert confirm(client, headers, "K-015").json()["code"] == "CARD_NOT_AWAITING_PAPER"


@pytest.mark.req("R1-12")
@pytest.mark.req("R1-16")
def test_confirm_role_rules_after_cut(client, as_role):
    for role in ("electronics_technician", "seasonal_elf"):
        assert confirm(client, as_role(role), "K-015").status_code == 403
    assert confirm(client, as_role("hall_responsible"), "K-145", station=10).status_code == 403  # Cutting
    assert client.post("/api/stations/3/cards/K-015/confirm", json={"stop_card_removed": True}).status_code == 401
    # Lathe (station 11) has no responsible: 409 for an acting role, 404 for an unknown card.
    response = confirm(client, as_role("santa"), "K-999", station=11)
    assert response.status_code == 404 and response.json()["code"] == "CARD_NOT_FOUND"
    response = confirm(client, as_role("santa"), "K-146", station=11)
    assert response.status_code == 409 and response.json()["code"] == "STATION_NOT_ASSIGNED"


@pytest.mark.req("R1-16")
def test_confirm_at_station_without_role_409(client, as_role, app):
    from server.models import Card
    with Session(app.state.engine) as db:
        code = db.exec(select(Card).where(Card.station_id == 11)).first().code
    response = confirm(client, as_role("santa"), code, station=11)
    assert response.status_code == 409 and response.json()["code"] == "STATION_NOT_ASSIGNED"


@pytest.mark.req("R1-04")
@pytest.mark.req("R1-12")
def test_refused_confirm_writes_no_history(client, as_role, app):
    headers = as_role("hall_responsible")
    before = history_count(app)
    confirm(client, headers, "K-021")
    confirm(client, headers, "K-014")
    confirm(client, headers, "K-015", tick=False)
    confirm(client, as_role("electronics_technician"), "K-015")
    assert history_count(app) == before
    with Session(app.state.engine) as db:
        assert all(r.closed_at is None for r in db.exec(select(ChangeRequest).where(ChangeRequest.id == 1)).all())


@pytest.mark.req("R1-09")
@pytest.mark.req("R1-55")
def test_request_closes_on_partial_tick_while_other_card_stays_flagged(client, as_role):
    headers = as_role("hall_responsible")
    santa = _as(client, "santa")
    options = client.get("/api/requests/options", headers=santa).json()
    soldering = next(st for h in options["halls"] for st in h["stations"] if st["id"] == 3)
    cards = {c["code"]: c for b in soldering["boards"] if b["id"] == 1 for c in b["cards"]}
    assert cards["K-015"]["status"] == "needs_replacement" and cards["K-014"]["status"] == "current"
    response = client.post("/api/requests", json={"station_id": 3, "board_id": 1, "card_ids": [cards["K-014"]["id"]],
                                                  "reason": "Only one card changed.", "stop_card_hung": True},
                           headers=_as(client, "electronics_technician"))
    assert response.status_code == 201, response.text
    new_code = response.json()["code"]
    revise(client, headers, "K-014")
    result = confirm(client, headers, "K-014")
    assert result.status_code == 200, result.text
    assert result.json()["closed_requests"] == [new_code]
    by_code = requests_by_code(client, headers)
    assert by_code[new_code]["state"] == "closed" and by_code[new_code]["closed_at"] == "2026-12-14T09:00:00Z"
    assert by_code["R-1"]["state"] == "open"
    assert client.get("/api/stations/3/cards/K-015", headers=headers).json()["status"] == "needs_replacement"

"""C1.4: select and remove elves, and the new-language event (R1-47, R1-48, R1-53, R1-54)."""
import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select

from server.domain import requests as change_requests
from server.models import Card, CardHistory, ChangeRequest, Position, Worker

from .conftest import seat_elf

INTAKE, SOLDERING, CUTTING = 1, 3, 10
STEPS_EN = {"steps": {"en": ["Check the marking", "Call the responsible"]}}


def first_position(app, station_id, number=1):
    with Session(app.state.engine) as db:
        return db.exec(select(Position).where(Position.station_id == station_id,
                                              Position.number == number)).one().id


def worker_of(app, language, skip=0):
    with Session(app.state.engine) as db:
        held = select(Position.worker_id).where(Position.worker_id.is_not(None))
        rows = db.exec(select(Worker).where(Worker.language == language, Worker.id.not_in(held))
                       .order_by(Worker.id)).all()
        return rows[skip].id


def select_elf(client, headers, position_id, worker_id):
    return client.post("/api/positions/%d/select" % position_id, json={"worker_id": worker_id}, headers=headers)


def statuses(app, station_id):
    with Session(app.state.engine) as db:
        return {c.code: (c.status, c.revision) for c in db.exec(select(Card).where(Card.station_id == station_id))}


def history_count(app):
    with Session(app.state.engine) as db:
        return len(db.exec(select(CardHistory)).all())


def card_get(client, headers, station, code):
    return client.get("/api/stations/%d/cards/%s" % (station, code), headers=headers).json()


@pytest.mark.req("R1-47")
def test_select_places_elf(app, client, as_role):
    pid, wid = first_position(app, SOLDERING), worker_of(app, "en")
    response = select_elf(client, as_role("halls_administrator"), pid, wid)
    assert response.status_code == 200, response.text
    body = response.json()
    assert body["position"]["id"] == pid and body["position"]["number"] == 1
    assert body["position"]["elf"]["id"] == wid and body["position"]["elf"]["language"]["code"] == "en"
    assert body["new_language"] is None and body["cards_to_replace"] == 0
    view = client.get("/api/stations/3/positions", headers=as_role("santa")).json()
    assert view["positions"][0]["elf"]["id"] == wid


@pytest.mark.req("R1-47")
def test_select_roles(app, client, as_role):
    pid, wid = first_position(app, SOLDERING), worker_of(app, "en")
    for role in ("electronics_technician", "seasonal_elf"):
        assert select_elf(client, as_role(role), pid, wid).status_code == 403
    cut = first_position(app, CUTTING)
    refused = select_elf(client, as_role("hall_responsible"), cut, wid)
    assert refused.status_code == 403 and refused.json()["code"] == "FORBIDDEN_ROLE"
    assert select_elf(client, as_role("hall_responsible"), pid, wid).status_code == 200
    assert select_elf(client, as_role("santa"), cut, worker_of(app, "en")).status_code == 200
    assert select_elf(client, as_role("halls_administrator"), first_position(app, CUTTING, 2),
                      worker_of(app, "en")).status_code == 200


@pytest.mark.req("R1-47")
def test_select_error_order(app, client, as_role):
    h = as_role("santa")
    pid, wid = first_position(app, SOLDERING), worker_of(app, "en")
    unknown = select_elf(client, h, 9999, wid)
    assert unknown.status_code == 404 and unknown.json()["code"] == "POSITION_NOT_FOUND"
    none = client.post("/api/positions/%d/select" % pid, json={}, headers=h)
    assert none.status_code == 422 and none.json() == {"detail": "Choose a free elf from the list first.",
                                                       "code": "ELF_REQUIRED"}
    assert select_elf(client, h, pid, None).json()["code"] == "ELF_REQUIRED"
    missing = select_elf(client, h, pid, 99999)
    assert missing.status_code == 404 and missing.json()["code"] == "ELF_NOT_FOUND"
    assert select_elf(client, h, pid, wid).status_code == 200
    other = worker_of(app, "en")
    taken = select_elf(client, h, pid, other)
    assert taken.status_code == 409 and taken.json() == {"detail": "This position is already filled.",
                                                         "code": "POSITION_TAKEN"}
    # a taken position wins over a placed elf, and ELF_NOT_FOUND wins over a taken position
    assert select_elf(client, h, pid, wid).json()["code"] == "POSITION_TAKEN"
    assert select_elf(client, h, pid, 99999).json()["code"] == "ELF_NOT_FOUND"
    free = first_position(app, SOLDERING, 2)
    not_free = select_elf(client, h, free, wid)
    assert not_free.status_code == 409 and not_free.json() == {"detail": "That elf is no longer free.",
                                                               "code": "ELF_NOT_FREE"}


@pytest.mark.req("R1-48")
def test_selected_elf_leaves_every_dropdown(app, client, as_role):
    h = as_role("santa")
    wid = worker_of(app, "en")
    select_elf(client, h, first_position(app, SOLDERING), wid)
    for station in (SOLDERING, CUTTING, INTAKE):
        view = client.get("/api/stations/%d/positions" % station, headers=h).json()
        ids = [e["id"] for g in view["free_groups"] for e in g["elves"]]
        assert wid not in ids and view["free_count"] == 59


@pytest.mark.req("R1-48")
def test_select_same_elf_twice_409(app, client, as_role):
    h = as_role("santa")
    wid = worker_of(app, "en")
    assert select_elf(client, h, first_position(app, SOLDERING), wid).status_code == 200
    again = select_elf(client, h, first_position(app, SOLDERING, 2), wid)
    assert again.status_code == 409 and again.json()["code"] == "ELF_NOT_FREE"


@pytest.mark.req("R1-53")
def test_new_language_sends_current_cards_to_replacement(app, client, as_role):
    before = statuses(app, SOLDERING)
    current = [c for c, (s, _) in before.items() if s == "current"]
    assert current and before["K-021"][0] == "needs_update" and before["K-015"][0] == "needs_replacement"
    other = statuses(app, CUTTING)
    response = select_elf(client, as_role("santa"), first_position(app, SOLDERING), worker_of(app, "pl"))
    body = response.json()
    assert body["new_language"] == {"code": "pl", "name": "Polski"}
    assert body["cards_to_replace"] == len(current)
    after = statuses(app, SOLDERING)
    for code in current:
        assert after[code] == ("needs_replacement", before[code][1])  # revision unchanged
    assert after["K-021"] == before["K-021"] and after["K-015"] == before["K-015"]
    assert statuses(app, CUTTING) == other


@pytest.mark.req("R1-04")
@pytest.mark.req("R1-53")
def test_language_event_history_row_has_language_no_request(app, client, as_role):
    h = as_role("santa")
    select_elf(client, h, first_position(app, SOLDERING), worker_of(app, "pl"))
    rows = client.get("/api/stations/3/cards/K-014/history", headers=h).json()
    assert rows[0]["status"] == "needs_replacement" and rows[0]["request_code"] is None
    assert rows[0]["language"] == {"code": "pl", "name": "Polski"}
    assert all(r["language"] is None for r in rows[1:])
    skipped = client.get("/api/stations/3/cards/K-015/history", headers=h).json()
    assert all(r["language"] is None for r in skipped)
    assert card_get(client, h, 3, "K-014")["new_language"] == {"code": "pl", "name": "Polski"}
    assert card_get(client, h, 3, "K-014")["station"]["position_count"] == 3
    assert card_get(client, h, 3, "K-015")["new_language"] is None


@pytest.mark.req("R1-50")
@pytest.mark.req("R1-53")
def test_english_or_known_language_changes_nothing(app, client, as_role):
    h = as_role("santa")
    before, rows = statuses(app, SOLDERING), history_count(app)
    assert select_elf(client, h, first_position(app, SOLDERING), worker_of(app, "en")).json()["new_language"] is None
    assert statuses(app, SOLDERING) == before and history_count(app) == rows
    seat_elf(app, SOLDERING, "uk")
    again = select_elf(client, h, first_position(app, SOLDERING, 3), worker_of(app, "uk"))
    assert again.json()["new_language"] is None and again.json()["cards_to_replace"] == 0
    assert statuses(app, SOLDERING) == before and history_count(app) == rows


@pytest.mark.req("R1-53")
@pytest.mark.req("R1-10")
@pytest.mark.req("R1-12")
def test_new_language_marker_cleared_by_revision_and_confirm(app, client, as_role):
    h = as_role("santa")
    select_elf(client, h, first_position(app, SOLDERING), worker_of(app, "pl"))
    assert card_get(client, h, 3, "K-014")["new_language"]["code"] == "pl"
    steps = {"steps": {"en": ["Check the marking", "Call the responsible"], "pl": ["Sprawdź", "Wezwij"]}}
    saved = client.post("/api/stations/3/cards/K-014/revision", json=steps, headers=h)
    assert saved.status_code == 200 and saved.json()["new_language"] is None
    select_elf(client, h, first_position(app, CUTTING), worker_of(app, "uk"))
    assert card_get(client, h, 10, "K-145")["new_language"]["code"] == "uk"
    confirmed = client.post("/api/stations/10/cards/K-145/confirm", json={"stop_card_removed": True}, headers=h)
    assert confirmed.status_code == 200, confirmed.text
    assert confirmed.json()["card"]["new_language"] is None
    assert card_get(client, h, 10, "K-145")["new_language"] is None


@pytest.mark.req("R1-12")
@pytest.mark.req("R1-53")
def test_confirm_tick_detail_for_new_language(app, client, as_role):
    h = as_role("santa")
    select_elf(client, h, first_position(app, SOLDERING), worker_of(app, "pl"))
    response = client.post("/api/stations/3/cards/K-014/confirm", json={"stop_card_removed": False}, headers=h)
    assert response.status_code == 422 and response.json() == {
        "detail": "Tick that the card in every language of the station hangs at every position.",
        "code": "STOP_CARD_REMOVAL_TICK_REQUIRED"}
    plain = client.post("/api/stations/3/cards/K-015/confirm", json={"stop_card_removed": False}, headers=h)
    assert plain.json()["detail"] == "Tick that the STOP card is taken down at every position and the new card hangs."
    ok = client.post("/api/stations/3/cards/K-014/confirm", json={"stop_card_removed": True}, headers=h)
    assert ok.status_code == 200 and ok.json()["card"]["status"] == "current"
    assert ok.json()["card"]["new_language"] is None


@pytest.mark.req("R1-14")
def test_language_event_keeps_closed_request_closed(app, client, as_role):
    h = as_role("santa")
    with Session(app.state.engine) as db:
        closed_before = db.get(ChangeRequest, 4).closed_at
        assert closed_before is not None
    halls = lambda: {x["name"]: x for x in client.get("/api/halls", headers=h).json()}
    assert halls()["Woodcraft"]["open_requests"] == 0
    cutting = lambda: {s["name"]: s for s in client.get("/api/halls/2", headers=h).json()["stations"]}["Cutting"]
    assert cutting()["cards_not_current"] == 0
    response = select_elf(client, h, first_position(app, CUTTING), worker_of(app, "pl"))
    assert response.status_code == 200 and response.json()["cards_to_replace"] >= 1
    assert card_get(client, h, 10, "K-145")["status"] == "needs_replacement"
    with Session(app.state.engine) as db:
        assert db.get(ChangeRequest, 4).closed_at == closed_before
    assert halls()["Woodcraft"]["open_requests"] == 0
    assert cutting()["cards_not_current"] == 1


@pytest.mark.req("R1-15")
def test_language_event_card_listed_under_replace_paper(app, client, as_role):
    h = as_role("santa")
    before = [r["code"] for r in client.get("/api/cards/waiting", headers=h).json()["needs_replacement"]]
    assert "K-014" not in before
    select_elf(client, h, first_position(app, SOLDERING), worker_of(app, "pl"))
    after = [r["code"] for r in client.get("/api/cards/waiting", headers=h).json()["needs_replacement"]]
    assert "K-014" in after and "K-015" in after and len(after) > len(before)


@pytest.mark.req("R1-47")
@pytest.mark.req("R1-53")
def test_select_is_one_write(app, monkeypatch):
    original = change_requests._set_status
    calls = []

    def wrapper(*args, **kwargs):
        original(*args, **kwargs)
        calls.append(1)
        raise RuntimeError("boom")

    monkeypatch.setattr(change_requests, "_set_status", wrapper)
    with TestClient(app, raise_server_exceptions=False) as client:
        token = client.post("/api/session", json={"role_id": "santa"}).json()["token"]
        h = {"Authorization": "Bearer " + token}
        cards, rows = statuses(app, SOLDERING), history_count(app)
        pid, wid = first_position(app, SOLDERING), worker_of(app, "pl")
        response = select_elf(client, h, pid, wid)
        assert response.status_code == 500 and calls
        assert statuses(app, SOLDERING) == cards and history_count(app) == rows
        with Session(app.state.engine) as db:
            assert db.get(Position, pid).worker_id is None


@pytest.mark.req("R1-54")
@pytest.mark.req("R1-48")
def test_remove_frees_elf_changes_no_card(app, client, as_role):
    h = as_role("halls_administrator")
    wid = worker_of(app, "en")
    pid = first_position(app, SOLDERING)
    select_elf(client, h, pid, wid)
    cards, rows = statuses(app, SOLDERING), history_count(app)
    response = client.post("/api/positions/%d/remove" % pid, headers=h)
    assert response.status_code == 200
    assert response.json() == {"position": {"id": pid, "number": 1, "elf": None}}
    assert statuses(app, SOLDERING) == cards and history_count(app) == rows
    view = client.get("/api/stations/10/positions", headers=h).json()
    assert wid in [e["id"] for g in view["free_groups"] for e in g["elves"]]
    assert select_elf(client, h, first_position(app, CUTTING), wid).status_code == 200


@pytest.mark.req("R1-54")
def test_remove_roles(app, client, as_role):
    pid = first_position(app, SOLDERING)
    select_elf(client, as_role("santa"), pid, worker_of(app, "en"))
    for role in ("hall_responsible", "electronics_technician", "seasonal_elf"):
        response = client.post("/api/positions/%d/remove" % pid, headers=as_role(role))
        assert response.status_code == 403 and response.json()["code"] == "FORBIDDEN_ROLE"
    assert client.post("/api/positions/%d/remove" % pid, headers=as_role("santa")).status_code == 200


@pytest.mark.req("R1-54")
def test_remove_free_position_409(app, client, as_role):
    h = as_role("santa")
    free = client.post("/api/positions/%d/remove" % first_position(app, SOLDERING), headers=h)
    assert free.status_code == 409 and free.json() == {"detail": "This position has no elf to remove.",
                                                      "code": "POSITION_FREE"}
    unknown = client.post("/api/positions/9999/remove", headers=h)
    assert unknown.status_code == 404 and unknown.json()["code"] == "POSITION_NOT_FOUND"


@pytest.mark.req("R1-50")
@pytest.mark.req("R1-54")
def test_remove_drops_language_keeps_status(app, client, as_role):
    h = as_role("santa")
    pid = first_position(app, SOLDERING)
    select_elf(client, h, pid, worker_of(app, "pl"))
    langs = lambda: [l["code"] for l in client.get("/api/stations/3/positions", headers=h).json()["languages"]]
    assert langs() == ["en", "pl"]
    cards = statuses(app, SOLDERING)
    client.post("/api/positions/%d/remove" % pid, headers=h)
    assert langs() == ["en"] and statuses(app, SOLDERING) == cards


@pytest.mark.req("R1-53")
def test_same_language_again_after_removal_triggers_again(app, client, as_role):
    h = as_role("santa")
    pid = first_position(app, SOLDERING)
    first = select_elf(client, h, pid, worker_of(app, "pl")).json()
    assert first["new_language"]["code"] == "pl"
    for code in ("K-014",):
        client.post("/api/stations/3/cards/%s/confirm" % code, json={"stop_card_removed": True}, headers=h)
    client.post("/api/positions/%d/remove" % pid, headers=h)
    again = select_elf(client, h, pid, worker_of(app, "pl")).json()
    assert again["new_language"]["code"] == "pl" and again["cards_to_replace"] >= 1
    assert card_get(client, h, 3, "K-014")["status"] == "needs_replacement"

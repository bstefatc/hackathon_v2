import tempfile
from functools import lru_cache
from pathlib import Path

import pytest
from sqlmodel import Session, func, select

from server.models import Card, CardHistory, ChangeRequest, ChangeRequestCard
from server.seed import seed_database
from .conftest import FROZEN_NOW

SOLDERING, CALIBRATION, LATHE = 3, 6, 11
EL01, EL02, EL03, WC01, WC02 = 1, 2, 3, 7, 8
REASON = "New controller revision: rev E."


@lru_cache(maxsize=None)
def _seed_cards() -> dict:
    """(station id, board id) -> card ids, read from a freshly seeded database (R1-55 helper)."""
    from server.db import make_engine
    path = str(Path(tempfile.mkdtemp()) / "cards.db")
    seed_database(path, FROZEN_NOW)
    engine = make_engine(path)
    with Session(engine) as db:
        out: dict = {}
        for card in db.exec(select(Card).order_by(Card.id)).all():
            out.setdefault((card.station_id, card.board_id), []).append(card.id)
    engine.dispose()
    return out


def body(station=SOLDERING, board=EL01, reason=REASON, tick=True, card_ids=None):
    """card_ids defaults to every card of that board at that station."""
    if card_ids is None:
        card_ids = _seed_cards().get((station, board), [])
    return {"station_id": station, "board_id": board, "card_ids": card_ids, "reason": reason,
            "stop_card_hung": tick}


def file(client, headers, **kw):
    return client.post("/api/requests", json=body(**kw), headers=headers)


def _santa(client):
    """Cards are read as santa: the technician who files cannot read them (R1-38)."""
    return {"Authorization": "Bearer " + client.post("/api/session", json={"role_id": "santa"}).json()["token"]}


def card_status(client, headers, station, code):
    return client.get("/api/stations/%d/cards/%s" % (station, code), headers=_santa(client)).json()["status"]


def history_rows(client, headers, station, code):
    return client.get("/api/stations/%d/cards/%s/history" % (station, code), headers=_santa(client)).json()


def counts(app):
    with Session(app.state.engine) as db:
        return tuple(db.exec(select(func.count()).select_from(t)).one()
                     for t in (ChangeRequest, ChangeRequestCard, CardHistory))


@pytest.mark.req("R1-05")
def test_electronics_technician_files_request(client, as_role):
    response = file(client, as_role("electronics_technician"))
    assert response.status_code == 201, response.text
    data = response.json()
    assert data["code"] == "R-6" and data["state"] == "open" and data["closed_at"] is None
    assert data["created_at"] == "2026-12-14T09:00:00Z"
    assert data["station"]["name"] == "Soldering" and data["hall"]["name"] == "Electronics"
    assert data["board"]["code"] == "EL-01"
    assert [c["code"] for c in data["cards"]] == ["K-014", "K-015"]
    assert all(c["status"] == "needs_update" for c in data["cards"])
    assert (data["total"], data["updated"], data["replaced"]) == (2, 0, 0)


@pytest.mark.req("R1-05")
def test_request_options_shape_and_readers(client, as_role):
    for role in ("santa", "electronics_technician"):
        data = client.get("/api/requests/options", headers=as_role(role)).json()
        assert [h["name"] for h in data["halls"]][:2] == ["Electronics", "Woodcraft"] and len(data["halls"]) == 6
        soldering = next(s for s in data["halls"][0]["stations"] if s["name"] == "Soldering")
        assert soldering["id"] == SOLDERING
        el01 = next(b for b in soldering["boards"] if b["code"] == "EL-01")
        assert [(c["code"], c["status"]) for c in el01["cards"]] == [
            ("K-014", "current"), ("K-015", "needs_replacement")]
        assert set(el01["cards"][0]) == {"id", "code", "title", "status"}
    for role in ("halls_administrator", "hall_responsible", "seasonal_elf"):
        assert client.get("/api/requests/options", headers=as_role(role)).status_code == 403, role
    assert client.get("/api/requests/options").status_code == 401


@pytest.mark.req("R1-05")
def test_santa_files_request(client, as_role):
    assert file(client, as_role("santa")).status_code == 201


@pytest.mark.req("R1-05")
def test_other_roles_cannot_file(client, as_role, app):
    before = counts(app)
    for role in ("halls_administrator", "hall_responsible", "seasonal_elf"):
        response = file(client, as_role(role))
        assert response.status_code == 403 and response.json()["code"] == "FORBIDDEN_ROLE"
    assert client.post("/api/requests", json=body()).status_code == 401
    assert counts(app) == before


@pytest.mark.req("R1-05")
def test_reason_too_short(client, as_role):
    for reason in ("     ", "abcd", "  ab  "):
        response = file(client, as_role("electronics_technician"), reason=reason)
        assert response.status_code == 422
        assert response.json() == {"detail": "Describe what changed (a few words at least).",
                                   "code": "REASON_TOO_SHORT"}


@pytest.mark.req("R1-05", "R1-06")
def test_no_cards_for_board_409(client, as_role, app):
    before = counts(app)
    response = file(client, as_role("electronics_technician"), board=WC01)
    assert response.status_code == 409
    assert response.json() == {"detail": "This station has no cards for this board.", "code": "NO_CARDS_FOR_BOARD"}
    assert counts(app) == before


@pytest.mark.req("R1-05", "R1-08")
def test_stop_tick_required(client, as_role, app):
    before = counts(app)
    for tick in (False, None):
        payload = body()
        if tick is None:
            del payload["stop_card_hung"]
        else:
            payload["stop_card_hung"] = tick
        response = client.post("/api/requests", json=payload, headers=as_role("electronics_technician"))
        assert response.status_code == 422
        assert response.json()["code"] == "STOP_CARD_TICK_REQUIRED"
        assert response.json()["detail"] == ("Tick that a STOP card hangs in place of each selected card "
                                             "at every position.")
    assert counts(app) == before


@pytest.mark.req("R1-05")
def test_validation_order(client, as_role):
    h = as_role("electronics_technician")
    assert file(client, h, board=999, reason="x", tick=False).json()["code"] == "BOARD_NOT_FOUND"
    assert file(client, h, station=999, board=999, reason="x").json()["code"] == "STATION_NOT_FOUND"
    assert file(client, h, reason="x", tick=False).json()["code"] == "REASON_TOO_SHORT"
    assert file(client, h, board=WC01, tick=False).json()["code"] == "NO_CARDS_FOR_BOARD"
    assert file(client, h, card_ids=[], tick=False).json()["code"] == "NO_CARDS_TICKED"
    assert file(client, h, tick=False).json()["code"] == "STOP_CARD_TICK_REQUIRED"
    assert client.post("/api/requests", json={"station_id": "x"}, headers=h).json()["code"] == "VALIDATION_ERROR"


@pytest.mark.req("R1-06")
def test_request_flags_only_named_station(client, as_role):
    h = as_role("electronics_technician")
    response = file(client, h, station=CALIBRATION, board=EL03)
    assert response.status_code == 201
    assert [c["code"] for c in response.json()["cards"]] == ["K-127", "K-128"]
    assert card_status(client, h, CALIBRATION, "K-127") == "needs_update"
    assert card_status(client, h, CALIBRATION, "K-128") == "needs_update"
    for code in ("K-112",):  # Soldering EL-03 card stays current
        assert card_status(client, h, SOLDERING, code) == "current"
    assert card_status(client, h, 2, "K-104") == "current"  # Component fitting EL-03


@pytest.mark.req("R1-04", "R1-06")
def test_flag_writes_history_with_request(client, as_role):
    h = as_role("electronics_technician")
    before = history_rows(client, h, SOLDERING, "K-014")
    file(client, h)
    rows = history_rows(client, h, SOLDERING, "K-014")
    assert len(rows) == len(before) + 1
    assert rows[0] == {"at": "2026-12-14T09:00:00Z", "revision": 2, "status": "needs_update", "request_code": "R-6",
                       "language": None}


@pytest.mark.req("R1-06")
def test_refiling_flagged_cards_allowed(client, as_role):
    h = as_role("electronics_technician")
    before = {c: len(history_rows(client, h, SOLDERING, c)) for c in ("K-014", "K-015")}
    response = file(client, h)  # R-1 is still open on the same cards
    assert response.status_code == 201
    for code in ("K-014", "K-015"):
        assert card_status(client, h, SOLDERING, code) == "needs_update"
        assert len(history_rows(client, h, SOLDERING, code)) == before[code] + 1


@pytest.mark.req("R1-16")
def test_request_at_station_without_role_allowed(client, as_role):
    response = file(client, as_role("electronics_technician"), station=LATHE, board=WC02)
    assert response.status_code == 201
    assert response.json()["station"]["name"] == "Lathe"


@pytest.mark.req("R1-09")
def test_requests_list_newest_first_with_progress(client, as_role):
    response = client.get("/api/requests", headers=as_role("santa"))
    assert response.status_code == 200
    rows = response.json()
    assert [r["code"] for r in rows] == ["R-3", "R-2", "R-5", "R-1", "R-4"]
    by = {r["code"]: r for r in rows}
    r1 = by["R-1"]
    assert r1["state"] == "open"
    assert [(c["code"], c["status"]) for c in r1["cards"]] == [("K-014", "current"), ("K-015", "needs_replacement")]
    assert (r1["total"], r1["updated"], r1["replaced"]) == (2, 2, 1)
    r4 = by["R-4"]
    assert r4["state"] == "closed" and r4["closed_at"] == "2026-11-19T10:30:00Z"
    assert (r4["total"], r4["updated"], r4["replaced"]) == (1, 1, 1)
    r3 = by["R-3"]
    assert (r3["total"], r3["updated"], r3["replaced"]) == (3, 0, 0)
    assert r3["hall"]["name"] == "Electronics" and r3["station"]["name"] == "Board repair"
    assert r3["board"]["code"] == "EL-04" and r3["reason"].startswith("New radio module")


@pytest.mark.req("R1-09")
def test_new_request_listed_first(client, as_role):
    h = as_role("electronics_technician")
    file(client, h)
    rows = client.get("/api/requests", headers=h).json()
    assert rows[0]["code"] == "R-6" and len(rows) == 6


@pytest.mark.req("R1-05")
def test_requests_readers(client, as_role):
    for role in ("santa", "electronics_technician"):
        assert client.get("/api/requests", headers=as_role(role)).status_code == 200, role
    for role in ("halls_administrator", "hall_responsible", "seasonal_elf"):
        response = client.get("/api/requests", headers=as_role(role))
        assert response.status_code == 403 and response.json()["code"] == "FORBIDDEN_ROLE"
    assert client.get("/api/requests").status_code == 401


@pytest.mark.req("R1-05")
def test_refused_request_changes_nothing(client, as_role, app):
    h = as_role("electronics_technician")
    before = counts(app)
    file(client, h, reason="no")
    file(client, h, board=WC01)
    file(client, h, tick=False)
    assert counts(app) == before
    assert card_status(client, h, SOLDERING, "K-021") == "needs_update"
    assert len(history_rows(client, h, SOLDERING, "K-014")) == 4


def _id(code):
    return card_id_cache()[code]


@lru_cache(maxsize=None)
def card_id_cache() -> dict:
    out = {}
    from server.db import make_engine
    path = str(Path(tempfile.mkdtemp()) / "codes.db")
    seed_database(path, FROZEN_NOW)
    engine = make_engine(path)
    with Session(engine) as db:
        for card in db.exec(select(Card)).all():
            out[card.code] = card.id
    engine.dispose()
    return out


@pytest.mark.req("R1-55", "R1-06")
def test_request_flags_only_ticked_cards(client, as_role):
    h = as_role("electronics_technician")
    response = file(client, h, station=CALIBRATION, board=EL03, card_ids=[_id("K-127")])
    assert response.status_code == 201, response.text
    assert [c["code"] for c in response.json()["cards"]] == ["K-127"]
    assert card_status(client, h, CALIBRATION, "K-127") == "needs_update"
    assert card_status(client, h, CALIBRATION, "K-128") == "current"
    sheet = client.get("/api/stations/%d/cards/K-128/print?lang=en" % CALIBRATION, headers=_santa(client))
    assert sheet.status_code == 200


@pytest.mark.req("R1-55")
def test_no_cards_ticked_422(client, as_role, app):
    before = counts(app)
    response = file(client, as_role("electronics_technician"), card_ids=[])
    assert response.status_code == 422
    assert response.json() == {"detail": "Tick the cards that changed: at least one.", "code": "NO_CARDS_TICKED"}
    payload = body()
    del payload["card_ids"]
    response = client.post("/api/requests", json=payload, headers=as_role("electronics_technician"))
    assert response.json()["code"] == "NO_CARDS_TICKED"
    assert counts(app) == before


@pytest.mark.req("R1-55")
def test_card_not_of_request_422(client, as_role, app):
    before = counts(app)
    response = file(client, as_role("electronics_technician"), station=CALIBRATION, board=EL03,
                    card_ids=[_id("K-127"), _id("K-112")])
    assert response.status_code == 422
    assert response.json() == {"detail": "A ticked card does not belong to this board at this station.",
                               "code": "CARD_NOT_OF_REQUEST"}
    assert counts(app) == before


@pytest.mark.req("R1-55")
def test_unknown_card_id_404(client, as_role, app):
    before = counts(app)
    response = file(client, as_role("electronics_technician"), card_ids=[_id("K-014"), 99999])
    assert response.status_code == 404 and response.json()["code"] == "CARD_NOT_FOUND"
    assert counts(app) == before


@pytest.mark.req("R1-55", "R1-06")
def test_card_already_under_stop_card_409(client, as_role, app):
    before = counts(app)
    response = file(client, as_role("electronics_technician"), board=EL02, card_ids=[_id("K-021")])
    assert response.status_code == 409
    assert response.json() == {"detail": "A ticked card already has a STOP card: it cannot be ticked again.",
                               "code": "CARD_ALREADY_UNDER_STOP_CARD"}
    assert counts(app) == before


@pytest.mark.req("R1-06", "R1-55")
def test_needs_replacement_card_can_be_ticked(client, as_role):
    h = as_role("electronics_technician")
    assert card_status(client, h, SOLDERING, "K-015") == "needs_replacement"
    response = file(client, h, card_ids=[_id("K-015")])
    assert response.status_code == 201, response.text
    assert card_status(client, h, SOLDERING, "K-015") == "needs_update"
    assert card_status(client, h, SOLDERING, "K-014") == "current"


@pytest.mark.req("R1-55", "R1-05")
def test_ticks_error_order(client, as_role):
    h = as_role("electronics_technician")
    k127 = _id("K-127")
    assert file(client, h, station=CALIBRATION, board=EL03, reason="x", card_ids=[]).json()["code"] == "REASON_TOO_SHORT"
    assert file(client, h, board=WC01, card_ids=[]).json()["code"] == "NO_CARDS_FOR_BOARD"
    assert file(client, h, card_ids=[], tick=False).json()["code"] == "NO_CARDS_TICKED"
    assert file(client, h, station=CALIBRATION, board=EL03, card_ids=[k127, _id("K-112")],
                tick=False).json()["code"] == "CARD_NOT_OF_REQUEST"
    assert file(client, h, station=CALIBRATION, board=EL03, card_ids=[k127],
                tick=False).json()["code"] == "STOP_CARD_TICK_REQUIRED"
    assert file(client, h, board=EL02, card_ids=[_id("K-021")], tick=False).json()["code"] == (
        "STOP_CARD_TICK_REQUIRED")
    assert file(client, h, board=EL02, card_ids=[_id("K-021")]).json()["code"] == "CARD_ALREADY_UNDER_STOP_CARD"


@pytest.mark.req("R1-09", "R1-55")
def test_request_stores_ticked_cards_progress(client, as_role):
    h = as_role("electronics_technician")
    data = file(client, h, station=CALIBRATION, board=EL03, card_ids=[_id("K-127")]).json()
    assert (data["total"], data["updated"], data["replaced"]) == (1, 0, 0)
    row = client.get("/api/requests", headers=h).json()[0]
    assert row["code"] == data["code"] and row["total"] == 1 and [c["code"] for c in row["cards"]] == ["K-127"]


@pytest.mark.req("R1-08")
def test_stop_tick_detail_names_selected_cards(client, as_role):
    response = file(client, as_role("electronics_technician"), tick=False)
    assert response.status_code == 422
    assert response.json() == {
        "detail": "Tick that a STOP card hangs in place of each selected card at every position.",
        "code": "STOP_CARD_TICK_REQUIRED"}

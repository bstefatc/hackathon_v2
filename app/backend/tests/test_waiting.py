import pytest

LATHE = 11


def waiting(client, headers):
    return client.get("/api/cards/waiting", headers=headers)


@pytest.mark.req("R1-15")
def test_waiting_two_lists(client, as_role):
    data = waiting(client, as_role("santa")).json()
    assert len(data["needs_update"]) == 5
    assert len(data["needs_replacement"]) == 1
    assert data["needs_replacement"][0]["code"] == "K-015"


@pytest.mark.req("R1-15")
def test_waiting_rows_fields(client, as_role):
    data = waiting(client, as_role("santa")).json()
    row = data["needs_replacement"][0]
    assert set(row) == {"code", "title", "station_id", "station_name", "hall_name", "board_code",
                        "board_name", "responsible_role", "revision"}
    assert row["station_name"] == "Soldering" and row["hall_name"] == "Electronics"
    assert row["board_code"] == "EL-01" and row["revision"] >= 1
    assert row["responsible_role"] is None or "label" in row["responsible_role"]
    codes = [r["code"] for r in data["needs_update"]]
    assert "K-021" in codes


@pytest.mark.req("R1-15", "R1-16")
def test_waiting_not_assigned_station(client, as_role):
    options = client.get("/api/requests/options", headers=as_role("santa")).json()
    lathe = next(s for h in options["halls"] for s in h["stations"] if s["id"] == LATHE)
    board = next(b for b in lathe["boards"] if b["id"] in (7, 8))
    body = {"station_id": LATHE, "board_id": board["id"], "card_ids": [c["id"] for c in board["cards"]],
            "reason": "New fixture.", "stop_card_hung": True}
    filed = client.post("/api/requests", json=body, headers=as_role("santa"))
    assert filed.status_code == 201, filed.text
    data = waiting(client, as_role("santa")).json()
    rows = [r for r in data["needs_update"] if r["station_id"] == LATHE]
    assert rows and all(r["responsible_role"] is None for r in rows)


@pytest.mark.req("R1-15")
def test_waiting_readers(client, as_role):
    assert waiting(client, as_role("hall_responsible")).status_code == 403
    assert waiting(client, as_role("halls_administrator")).status_code == 200
    assert waiting(client, as_role("santa")).status_code == 200
    assert waiting(client, as_role("electronics_technician")).status_code == 403
    assert waiting(client, as_role("seasonal_elf")).status_code == 403
    assert client.get("/api/cards/waiting").status_code == 401


@pytest.mark.req("R1-15")
def test_waiting_empty_lists(client, as_role):
    santa = as_role("santa")
    from sqlmodel import Session, update
    from server.models import Card
    with Session(client.app.state.engine) as db:
        db.exec(update(Card).values(status="current"))
        db.commit()
    assert waiting(client, santa).json() == {"needs_update": [], "needs_replacement": []}


@pytest.mark.req("R1-14", "R1-15")
def test_nav_counts_by_role(client, as_role):
    assert client.get("/api/nav", headers=as_role("santa")).json() == {"waiting_cards": 6, "open_requests": 4}
    assert client.get("/api/nav", headers=as_role("halls_administrator")).json() == {
        "waiting_cards": 6, "open_requests": None}
    assert client.get("/api/nav", headers=as_role("hall_responsible")).json() == {
        "waiting_cards": None, "open_requests": None}

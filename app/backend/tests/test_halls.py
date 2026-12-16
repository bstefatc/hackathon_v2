import pytest
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, select

from server.models import Station

from .conftest import seat_elf

SOLDERING, FLASHING, REPAIR, LATHE, INTAKE = 3, 4, 8, 11, 1


def tiles(client, headers, hall_id=1):
    response = client.get("/api/halls/%d" % hall_id, headers=headers)
    assert response.status_code == 200, response.text
    return {s["name"]: s for s in response.json()["stations"]}


@pytest.mark.req("R1-01")
def test_halls_list_six_with_station_counts(client, as_role):
    response = client.get("/api/halls", headers=as_role("santa"))
    assert response.status_code == 200
    halls = response.json()
    assert [h["name"] for h in halls] == ["Electronics", "Woodcraft", "Textiles", "Books & Games",
                                          "Assembly & Wrapping", "Repair & Refurbish"]
    assert [h["station_count"] for h in halls] == [9, 3, 3, 3, 3, 3]
    assert halls[0]["icon"] == "chip"


@pytest.mark.req("R1-14")
def test_hall_bell_counts_open_requests(client, as_role):
    halls = {h["name"]: h for h in client.get("/api/halls", headers=as_role("santa")).json()}
    assert halls["Electronics"]["open_requests"] == 4
    assert halls["Woodcraft"]["open_requests"] == 0


@pytest.mark.req("R1-14")
def test_hall_bell_counts_request_once(client, as_role):
    # R-1 flags two cards (K-014, K-015) but counts once: R-1, R-2, R-3, R-5 = 4, not 7.
    halls = client.get("/api/halls", headers=as_role("santa")).json()
    assert halls[0]["open_requests"] == 4


@pytest.mark.req("R1-14")
def test_closed_request_not_counted(client, as_role):
    # R-4 (Woodcraft Cutting) is closed.
    halls = client.get("/api/halls", headers=as_role("santa")).json()
    assert halls[1]["open_requests"] == 0
    assert sum(h["open_requests"] for h in halls) == 4


@pytest.mark.req("R1-14")
def test_station_bells_cards_not_current(client, as_role):
    stations = tiles(client, as_role("santa"))
    assert stations["Soldering"]["cards_not_current"] == 2
    assert stations["Flashing"]["cards_not_current"] == 1
    assert stations["Board repair"]["cards_not_current"] == 3
    others = [s for n, s in stations.items() if n not in ("Soldering", "Flashing", "Board repair")]
    assert all(s["cards_not_current"] == 0 for s in others)
    assert stations["Soldering"]["card_count"] == 7


@pytest.mark.req("SG-14")
def test_hall_open_questions_sum(client, as_role):
    halls = client.get("/api/halls", headers=as_role("santa")).json()
    assert halls[0]["open_questions"] == 4
    assert sum(h["open_questions"] for h in halls) == 4
    stations = tiles(client, as_role("santa"))
    assert sum(s["open_questions"] for s in stations.values()) == halls[0]["open_questions"]


@pytest.mark.req("SG-14")
def test_station_tile_guide_counts(client, as_role):
    stations = tiles(client, as_role("santa"))
    assert (stations["Flashing"]["printed_sheets"], stations["Flashing"]["open_questions"]) == (4, 1)
    assert (stations["Board intake"]["printed_sheets"], stations["Board intake"]["open_questions"]) == (2, 0)


@pytest.mark.req("R1-16")
@pytest.mark.req("R1-17")
def test_station_without_role_shows_null(client, as_role):
    stations = tiles(client, as_role("santa"), hall_id=2)
    assert stations["Lathe"]["responsible_role"] is None
    detail = client.get("/api/stations/%d" % LATHE, headers=as_role("santa")).json()
    assert detail["responsible_role"] is None


@pytest.mark.req("R1-17")
def test_responsible_is_role_ref(client, as_role):
    stations = tiles(client, as_role("santa"))
    assert stations["Flashing"]["responsible_role"] == {"id": "setup_technician", "label": "Setup technician"}
    assert stations["Board intake"]["responsible_role"]["id"] == "intake_technician"
    assert set(stations["Flashing"]["responsible_role"]) == {"id", "label"}


@pytest.mark.req("R1-01")
def test_station_names_unique_in_hall(app):
    with Session(app.state.engine) as db:
        db.add(Station(hall_id=1, name="Soldering"))
        with pytest.raises(IntegrityError):
            db.commit()


@pytest.mark.req("R1-01")
@pytest.mark.req("R1-33")
def test_board_has_cards_at_six_stations(client, as_role):
    headers = as_role("santa")
    holding = []
    for sid in range(1, 10):
        detail = client.get("/api/stations/%d" % sid, headers=headers).json()
        if any(b["code"] == "EL-03" for b in detail["boards"]):
            holding.append(detail["name"])
    assert holding == ["Component fitting", "Soldering", "Flashing", "Module assembly", "Calibration", "Board repair"]
    detail = client.get("/api/stations/%d" % SOLDERING, headers=headers).json()
    boards = {b["code"]: [c["code"] for c in b["cards"]] for b in detail["boards"]}
    assert boards["EL-01"] == ["K-014", "K-015"]
    assert detail["boards"][0]["cards"][0]["title"] == "Solder the connector"


@pytest.mark.req("R1-01")
def test_unknown_hall_404(client, as_role):
    response = client.get("/api/halls/99", headers=as_role("santa"))
    assert response.status_code == 404
    assert response.json()["code"] == "HALL_NOT_FOUND"
    unknown = client.get("/api/stations/999", headers=as_role("santa"))
    assert (unknown.status_code, unknown.json()["code"]) == (404, "STATION_NOT_FOUND")
    # 404 comes before the hall scope check (D-25)
    assert client.get("/api/halls/99", headers=as_role("hall_responsible")).status_code == 404


@pytest.mark.req("R1-01")
def test_hall_responsible_only_own_hall(client, as_role):
    headers = as_role("hall_responsible")
    assert client.get("/api/halls/1", headers=headers).status_code == 200
    other = client.get("/api/halls/2", headers=headers)
    assert (other.status_code, other.json()["code"]) == (403, "FORBIDDEN_ROLE")
    assert client.get("/api/halls", headers=headers).status_code == 403
    assert client.get("/api/stations/%d" % LATHE, headers=headers).status_code == 403
    assert client.get("/api/stations/%d" % SOLDERING, headers=headers).status_code == 200


@pytest.mark.req("R1-01")
def test_halls_need_a_session(client):
    assert client.get("/api/halls").status_code == 401
    assert client.get("/api/halls/1").status_code == 401
    assert client.get("/api/stations/1").status_code == 401


@pytest.mark.req("SG-13")
def test_station_languages_english_first(app, client, as_role):
    headers = as_role("santa")
    intake = client.get("/api/stations/%d" % INTAKE, headers=headers).json()
    assert [l["code"] for l in intake["languages"]] == ["en"]  # the seed places nobody (D-70)
    seat_elf(app, INTAKE, "fr")
    seat_elf(app, INTAKE, "uk")  # Board intake has two positions
    seat_elf(app, SOLDERING, "uk")
    seat_elf(app, SOLDERING, "pl")
    intake = client.get("/api/stations/%d" % INTAKE, headers=headers).json()
    assert [l["code"] for l in intake["languages"]] == ["en", "uk", "fr"]
    assert intake["languages"][0] == {"code": "en", "name": "English"}
    other = client.get("/api/stations/%d" % SOLDERING, headers=headers).json()
    assert [l["code"] for l in other["languages"]] == ["en", "pl", "uk"]


@pytest.mark.req("R1-32")
def test_tile_has_no_note_count_only_reader_flag(client, as_role):
    for role in ("santa", "halls_administrator", "hall_responsible"):
        for tile in tiles(client, as_role(role)).values():
            assert "open_notes" not in tile
        own = tiles(client, as_role(role))
        assert own["Soldering"]["can_read_notes"] is True and own["Testing"]["can_read_notes"] is True, role
    assert tiles(client, as_role("santa"), hall_id=2)["Lathe"]["can_read_notes"] is False
    assert tiles(client, as_role("santa"), hall_id=2)["Cutting"]["can_read_notes"] is True


@pytest.mark.req("R1-01")
def test_no_mutation_routes_for_halls(client, as_role):
    headers = as_role("santa")
    assert client.post("/api/halls", headers=headers, json={"name": "X"}).status_code == 405
    assert client.put("/api/halls/1", headers=headers, json={"name": "X"}).status_code == 405
    assert client.delete("/api/halls/1", headers=headers).status_code == 405
    assert client.delete("/api/stations/1", headers=headers).status_code == 405


@pytest.mark.req("R1-01")
def test_station_is_owner_flag(client, as_role):
    for role in ("santa", "halls_administrator", "hall_responsible"):
        assert client.get("/api/stations/%d" % SOLDERING, headers=as_role(role)).json()["is_owner"] is True, role
    assert client.get("/api/stations/%d" % LATHE, headers=as_role("santa")).json()["is_owner"] is False

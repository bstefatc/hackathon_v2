import pytest
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, SQLModel, func, select

from server.models import Card, CardText, Position, Station, Worker

from .conftest import seat_elf

INTAKE, SOLDERING, FLASHING, CUTTING = 1, 3, 4, 10
COUNTS = [2, 4, 3, 2, 3, 2, 3, 2, 2, 2, 2, 2, 2, 3, 2, 2, 2, 2, 3, 4, 2, 2, 3, 2]


def positions(client, headers, station=SOLDERING):
    return client.get("/api/stations/%d/positions" % station, headers=headers)


@pytest.mark.req("R1-01")
@pytest.mark.req("R1-46")
def test_seed_positions_and_free_elves(app):
    with Session(app.state.engine) as db:
        rows = db.exec(select(Position).order_by(Position.id)).all()
        assert len(rows) == 58 and [r.id for r in rows] == list(range(1, 59))
        for station_id, count in enumerate(COUNTS, start=1):
            mine = [r for r in rows if r.station_id == station_id]
            assert [r.number for r in mine] == list(range(1, count + 1))
        assert all(r.worker_id is None for r in rows)
        workers = db.exec(select(Worker).order_by(Worker.id)).all()
        assert len(workers) == 60
        assert workers[0].code == "ELF-1001" and workers[-1].code == "ELF-3184"
        assert all(w.contact_by is None and w.email is None and w.postal_address is None
                   and w.preferred_station_id is None for w in workers)
        assert [workers[23].language, workers[24].language] == ["pl", "fr"]
        assert workers[23].experience_station_id == workers[24].experience_station_id == INTAKE


@pytest.mark.req("R1-01")
def test_position_number_unique_per_station(app):
    with Session(app.state.engine) as db:
        db.add(Position(station_id=INTAKE, number=1))
        with pytest.raises(IntegrityError):
            db.flush()


@pytest.mark.req("R1-48")
def test_worker_in_at_most_one_position(app):
    seat_elf(app, SOLDERING, "pl")
    with Session(app.state.engine) as db:
        held = db.exec(select(Position).where(Position.worker_id.is_not(None))).one()
        other = db.exec(select(Position).where(Position.id != held.id).order_by(Position.id)).first()
        other.worker_id = held.worker_id
        db.add(other)
        with pytest.raises(IntegrityError):
            db.flush()


@pytest.mark.req("R1-46")
def test_positions_read_shape(client, as_role):
    data = positions(client, as_role("santa")).json()
    assert data["station"] == {"id": SOLDERING, "name": "Soldering", "hall": {"id": 1, "name": "Electronics"}}
    assert [(p["number"], p["elf"]) for p in data["positions"]] == [(1, None), (2, None), (3, None)]
    assert data["languages"] == [{"code": "en", "name": "English"}]
    assert data["free_count"] == 60 and isinstance(data["current_cards"], int)
    cards = client.get("/api/stations/%d" % SOLDERING, headers=as_role("santa")).json()["boards"]
    assert data["current_cards"] == sum(c["status"] == "current" for b in cards for c in b["cards"])


@pytest.mark.req("R1-46")
def test_positions_read_roles(client, as_role):
    for role in ("electronics_technician", "seasonal_elf"):
        assert positions(client, as_role(role)).status_code == 403
    assert positions(client, as_role("hall_responsible"), CUTTING).status_code == 403
    assert positions(client, as_role("hall_responsible")).status_code == 200
    assert positions(client, as_role("halls_administrator"), CUTTING).status_code == 200
    response = positions(client, as_role("santa"), 999)
    assert response.status_code == 404 and response.json()["code"] == "STATION_NOT_FOUND"
    assert client.get("/api/stations/3/positions").status_code == 401


@pytest.mark.req("R1-47")
@pytest.mark.req("R1-54")
def test_can_place_and_can_remove_per_role(client, as_role):
    for role in ("santa", "halls_administrator"):
        data = positions(client, as_role(role)).json()
        assert data["can_place"] is True and data["can_remove"] is True
    data = positions(client, as_role("hall_responsible")).json()
    assert data["can_place"] is True and data["can_remove"] is False


@pytest.mark.req("R1-49")
def test_free_elves_order_station_first_then_hall_station(client, as_role):
    data = positions(client, as_role("santa")).json()
    groups = data["free_groups"]
    assert groups[0]["station_id"] == SOLDERING and groups[0]["label"] == "Most experience: Electronics › Soldering"
    assert [g["station_id"] for g in groups[1:]] == sorted(g["station_id"] for g in groups[1:])
    assert groups[1]["label"] == "Most experience: Electronics › Board intake"
    assert sum(len(g["elves"]) for g in groups) == 60
    for g in groups:
        codes = [e["code"] for e in g["elves"]]
        assert codes == sorted(codes)
    assert groups[0]["elves"][0]["code"] == "ELF-1223"  # first Soldering elf (i = 6)
    other = positions(client, as_role("santa"), FLASHING).json()["free_groups"]
    assert other[0]["station_id"] == FLASHING


@pytest.mark.req("R1-43")
@pytest.mark.req("R1-49")
def test_free_elves_order_ignores_years_language_preference(app, client, as_role):
    before = positions(client, as_role("santa")).json()["free_groups"]
    with Session(app.state.engine) as db:
        for w in db.exec(select(Worker)).all():
            w.preferred_station_id = SOLDERING if w.id % 2 else CUTTING
            db.add(w)
        db.commit()
    after = positions(client, as_role("santa")).json()["free_groups"]
    strip = lambda groups: [(g["station_id"], [(e["id"], e["code"]) for e in g["elves"]]) for g in groups]
    assert strip(before) == strip(after)


@pytest.mark.req("R1-43")
def test_preferred_station_shown_as_prefers(app, client, as_role):
    with Session(app.state.engine) as db:
        worker = db.exec(select(Worker).where(Worker.code == "ELF-1001")).one()
        worker.preferred_station_id = FLASHING
        db.add(worker)
        db.commit()
    elves = [e for g in positions(client, as_role("santa")).json()["free_groups"] for e in g["elves"]]
    prefers = {e["code"]: e["prefers"] for e in elves}
    assert prefers["ELF-1001"] == "Electronics › Flashing"
    assert [c for c, v in prefers.items() if v is not None] == ["ELF-1001"]


@pytest.mark.req("R1-46")
def test_station_tile_positions_filled(app, client, as_role):
    def tile():
        tiles = client.get("/api/halls/1", headers=as_role("santa")).json()["stations"]
        return {t["name"]: t for t in tiles}["Soldering"]
    assert (tile()["positions_total"], tile()["positions_filled"]) == (3, 0)
    seat_elf(app, SOLDERING, "pl")
    assert (tile()["positions_total"], tile()["positions_filled"]) == (3, 1)
    station = client.get("/api/stations/%d" % SOLDERING, headers=as_role("santa")).json()
    assert station["position_count"] == 3


@pytest.mark.req("R1-50")
@pytest.mark.req("SG-13")
def test_station_languages_derived_from_placed_elves(app, client, as_role):
    headers = as_role("santa")
    codes = lambda: [l["code"] for l in client.get("/api/stations/%d" % SOLDERING, headers=headers).json()["languages"]]
    assert codes() == ["en"]
    seat_elf(app, SOLDERING, "pl")
    seat_elf(app, SOLDERING, "uk")
    assert codes() == ["en", "pl", "uk"]
    seat_elf(app, SOLDERING, "pl")
    assert codes() == ["en", "pl", "uk"]
    assert [l["code"] for l in positions(client, headers).json()["languages"]] == ["en", "pl", "uk"]


@pytest.mark.req("R1-23")
@pytest.mark.req("R1-50")
def test_card_texts_follow_placed_elves(app, client, as_role):
    headers = as_role("santa")
    url = "/api/stations/%d/cards/K-014" % SOLDERING
    assert [t["language"] for t in client.get(url, headers=headers).json()["texts"]] == ["en"]
    seat_elf(app, SOLDERING, "pl")
    texts = client.get(url, headers=headers).json()["texts"]
    assert [t["language"] for t in texts] == ["en", "pl"]
    assert texts[1]["machine"] is False and texts[1]["steps"][0].startswith("Sprawd")


@pytest.mark.req("R1-23")
@pytest.mark.req("R1-10")
def test_revision_deletes_texts_of_unread_languages(app, client, as_role):
    with Session(app.state.engine) as db:
        card = db.exec(select(Card).where(Card.code == "K-021")).one()
        assert {t.language for t in db.exec(select(CardText).where(CardText.card_id == card.id))} == {"en", "pl", "uk"}
        card_id = card.id
    seat_elf(app, SOLDERING, "pl")
    response = client.post("/api/stations/%d/cards/K-021/revision" % SOLDERING, headers=as_role("hall_responsible"),
                           json={"steps": {"en": ["One", "Two"], "pl": ["Jeden", "Dwa"]}})
    assert response.status_code == 200, response.text
    with Session(app.state.engine) as db:
        rows = {t.language: t.steps for t in db.exec(select(CardText).where(CardText.card_id == card_id))}
    assert set(rows) == {"en", "pl"} and rows["pl"] == ["Jeden", "Dwa"]


@pytest.mark.req("R1-19")
def test_no_workers_api_route_and_worker_has_no_name(client, login):
    headers = login("santa")
    for path in ("/api/workers", "/api/stations/1/workers", "/api/halls/1/workers"):
        response = client.get(path, headers=headers)
        assert response.status_code == 404 and response.json()["code"] == "NOT_FOUND"
    columns = {c.name for c in SQLModel.metadata.tables["worker"].columns}
    assert not ({"name", "hall_id", "position", "position_id", "shift"} & columns)


@pytest.mark.req("SG-13")
@pytest.mark.req("SG-07")
def test_guide_languages_follow_placed_elves(app, client, as_role):
    headers = as_role("hall_responsible")
    guide = lambda: client.get("/api/stations/%d/guide" % FLASHING, headers=headers).json()
    assert [l["code"] for l in guide()["station"]["languages"]] == ["en"]
    seat_elf(app, FLASHING, "uk")
    seat_elf(app, FLASHING, "pl")
    assert [l["code"] for l in guide()["station"]["languages"]] == ["en", "pl", "uk"]
    response = client.post("/api/guide/questions/5/print", headers=headers)
    assert response.status_code == 200, response.text
    assert [b["language"] for b in response.json()["sheets"][0]["blocks"]] == ["en", "pl", "uk"]

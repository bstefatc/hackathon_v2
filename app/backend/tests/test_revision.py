import pytest
from sqlmodel import Session, func, select

from server.models import Card, CardHistory, CardText, Station

from .conftest import seat_elf

SOLDERING, LATHE = 3, 11
EN = ["Check the EL-02 marking", "Fit the terminal from the top", "Call the responsible"]
PL = ["Sprawdź oznaczenie", "Zamontuj zacisk od góry", "Wezwij odpowiedzialnego"]
UK = ["Звір маркування", "Встанови клему зверху", "Клич відповідального"]


def steps(en=EN, pl=None, uk=None):
    """English only by default: a station reads only the languages of its placed elves (R1-50, D-73)."""
    return {"steps": {k: v for k, v in (("en", en), ("pl", pl), ("uk", uk)) if v is not None}}


def revise(client, headers, code="K-021", station=SOLDERING, body=None):
    return client.post("/api/stations/%d/cards/%s/revision" % (station, code), json=body or steps(), headers=headers)


def snapshot(app):
    with Session(app.state.engine) as db:
        return ([(c.code, c.revision, c.status) for c in db.exec(select(Card).order_by(Card.id)).all()],
                db.exec(select(func.count()).select_from(CardHistory)).one(),
                [(t.card_id, t.language, t.steps) for t in db.exec(select(CardText)).all()])


@pytest.mark.req("R1-10")
@pytest.mark.req("R1-11")
def test_save_revision_raises_revision_and_status(app, client, as_role):
    seat_elf(app, SOLDERING, "pl")
    headers = as_role("hall_responsible")
    response = revise(client, headers, body=steps(pl=PL))
    assert response.status_code == 200, response.text
    data = response.json()
    assert data["revision"] == 2 and data["status"] == "needs_replacement"
    assert data["texts"][0]["steps"] == EN and data["texts"][1]["steps"] == PL
    history = client.get("/api/stations/3/cards/K-021/history", headers=headers).json()
    assert history[0] == {"at": "2026-12-14T09:00:00Z", "revision": 2, "status": "needs_replacement",
                          "request_code": "R-2", "language": None}


@pytest.mark.req("R1-10")
@pytest.mark.req("R1-11")
def test_save_from_current_and_needs_replacement(client, as_role):
    headers = as_role("hall_responsible")
    response = revise(client, headers, code="K-014")
    assert response.status_code == 200 and response.json()["revision"] == 3
    assert response.json()["status"] == "needs_replacement"
    assert response.json()["open_request"]["code"] == "R-1"
    response = revise(client, headers, code="K-015")
    assert response.status_code == 200 and response.json()["revision"] == 3
    history = client.get("/api/stations/3/cards/K-015/history", headers=headers).json()
    assert history[0]["request_code"] == "R-1"


@pytest.mark.req("R1-10")
def test_two_saves_raise_twice(client, as_role):
    headers = as_role("hall_responsible")
    revise(client, headers)
    assert revise(client, headers).json()["revision"] == 3


@pytest.mark.req("R1-11")
def test_print_after_save_succeeds(app, client, as_role):
    seat_elf(app, SOLDERING, "pl")
    headers = as_role("hall_responsible")
    assert client.get("/api/stations/3/cards/K-021/print", headers=headers).status_code == 409
    revise(client, headers, body=steps(pl=PL))
    response = client.get("/api/stations/3/cards/K-021/print?lang=pl", headers=headers)
    assert response.status_code == 200 and response.json()["revision"] == 2
    assert response.json()["steps"] == PL


@pytest.mark.req("R1-10")
def test_revision_allowed_for_acting_roles(client, as_role):
    for role in ("santa", "halls_administrator", "hall_responsible"):
        response = revise(client, as_role(role))
        assert response.status_code == 200, role


@pytest.mark.req("R1-10")
def test_revision_refused_for_technician_and_elf_403(client, as_role, app):
    before = snapshot(app)
    for role in ("electronics_technician", "seasonal_elf"):
        response = revise(client, as_role(role))
        assert response.status_code == 403 and response.json()["code"] == "FORBIDDEN_ROLE"
    assert client.post("/api/stations/3/cards/K-021/revision", json=steps()).status_code == 401
    assert snapshot(app) == before


@pytest.mark.req("R1-10")
def test_revision_hall_responsible_outside_electronics_403(client, as_role, app):
    before = snapshot(app)
    response = revise(client, as_role("hall_responsible"), code="K-145", station=10, body={"steps": {}})
    assert response.status_code == 403 and response.json()["code"] == "FORBIDDEN_ROLE"
    assert snapshot(app) == before


@pytest.mark.req("R1-16")
def test_station_without_role_409(client, as_role, app):
    with Session(app.state.engine) as db:
        assert db.get(Station, LATHE).responsible_role_id is None
        code = db.exec(select(Card).where(Card.station_id == LATHE)).first().code
    before = snapshot(app)
    response = revise(client, as_role("santa"), code=code, station=LATHE)
    assert response.status_code == 409
    assert response.json() == {"detail": "No responsible is assigned to this station, so its cards cannot be updated.",
                               "code": "STATION_NOT_ASSIGNED"}
    assert snapshot(app) == before


@pytest.mark.req("R1-10")
def test_unknown_station_and_card_404(client, as_role):
    headers = as_role("hall_responsible")
    assert revise(client, headers, station=999).json()["code"] == "STATION_NOT_FOUND"
    assert revise(client, headers, code="K-999").json()["code"] == "CARD_NOT_FOUND"


@pytest.mark.req("R1-10")
def test_english_empty_422(client, as_role):
    response = revise(client, as_role("hall_responsible"), body=steps(en=["  ", ""]))
    assert response.status_code == 422
    assert response.json() == {"detail": "The English instruction cannot be empty.", "code": "ENGLISH_STEPS_EMPTY"}


@pytest.mark.req("R1-10")
@pytest.mark.req("R1-23")
def test_language_mismatch_422(app, client, as_role):
    seat_elf(app, SOLDERING, "pl")
    seat_elf(app, SOLDERING, "uk")
    headers = as_role("hall_responsible")
    missing = revise(client, headers, body={"steps": {"en": EN, "pl": PL}})
    assert missing.status_code == 422 and missing.json()["code"] == "LANGUAGE_MISMATCH"
    extra = revise(client, headers, body={"steps": {"en": EN, "pl": PL, "uk": UK, "fr": EN}})
    assert extra.status_code == 422 and extra.json()["code"] == "LANGUAGE_MISMATCH"


@pytest.mark.req("R1-23")
def test_step_count_mismatch_422(app, client, as_role):
    seat_elf(app, SOLDERING, "pl")
    response = revise(client, as_role("hall_responsible"), body=steps(pl=PL[:2]))
    assert response.status_code == 422
    assert response.json() == {"detail": "Every language must have as many steps as the English (3).",
                               "code": "STEP_COUNT_MISMATCH"}


@pytest.mark.req("R1-10")
def test_lines_trimmed_empty_dropped(app, client, as_role):
    seat_elf(app, SOLDERING, "pl")
    seat_elf(app, SOLDERING, "uk")
    body = steps(en=["  Check it  ", "", "Do it", "   "], pl=["Sprawdź", "Zrób"], uk=["", "Звір", " Зроби "])
    response = revise(client, as_role("hall_responsible"), body=body)
    assert response.status_code == 200, response.text
    texts = {t["language"]: t["steps"] for t in response.json()["texts"]}
    assert texts == {"en": ["Check it", "Do it"], "pl": ["Sprawdź", "Zrób"], "uk": ["Звір", "Зроби"]}


@pytest.mark.req("R1-11")
def test_refused_save_changes_nothing(client, as_role, app):
    before = snapshot(app)
    headers = as_role("hall_responsible")
    assert revise(client, headers, body=steps(pl=PL[:1])).status_code == 422
    assert revise(client, headers, body=steps(en=[])).status_code == 422
    assert snapshot(app) == before
    assert client.get("/api/stations/3/cards/K-021", headers=headers).json()["status"] == "needs_update"


@pytest.mark.req("R1-21")
@pytest.mark.req("R1-22")
def test_rule_breaking_text_saved_unchanged(client, as_role):
    """D-12: the backend does not check what the steps say."""
    bad = ["This revision is a reject board", "Hot iron: see the paper", "Whatever"]
    response = revise(client, as_role("hall_responsible"), body=steps(en=bad))
    assert response.status_code == 200
    assert response.json()["texts"][0]["steps"] == bad


@pytest.mark.req("R1-21")
@pytest.mark.req("R1-22")
def test_seeded_steps_follow_hint(app):
    with Session(app.state.engine) as db:
        texts = db.exec(select(CardText).where(CardText.language == "en")).all()
        cards = {c.id: c for c in db.exec(select(Card)).all()}
    assert len(texts) > 50
    for text in texts:
        code = cards[text.card_id].code
        assert text.steps[0].startswith("Check the") and "marking" in text.steps[0], code
        if code != "K-014":  # K-014 keeps the prototype's revision 2 text
            assert "responsible" in text.steps[-1], code

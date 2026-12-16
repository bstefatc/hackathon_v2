import pytest
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, select

from sqlalchemy import inspect

from server.domain.translate import HANDS, TO_COME, lookup, print_text
from server.models import GuideQuestion

FLASHING, INTAKE, SOLDERING, LATHE = 4, 1, 3, 11


def guide(client, headers, station=FLASHING, q=None):
    params = {} if q is None else {"q": q}
    return client.get("/api/stations/%d/guide" % station, params=params, headers=headers)


@pytest.mark.req("SG-01")
def test_guide_lists_station_questions(client, as_role):
    body = guide(client, as_role("hall_responsible")).json()
    assert body["total"] == 6 and len(body["questions"]) == 6
    assert body["station"]["name"] == "Flashing" and body["station"]["hall"] == {"id": 1, "name": "Electronics"}
    assert [q["state"] for q in body["questions"]] == ["printed"] * 4 + ["closed", "open"]
    first = body["questions"][0]
    assert first["topic"] == "Places and materials"
    assert first["question"] == "Where are the spare programmer cables?"
    assert first["checked_by_role"] == {"id": "setup_technician", "label": "Setup technician"}
    assert first["checked_at"] == "2026-10-06"
    assert body["questions"][5]["checked_by_role"] is None and body["questions"][5]["checked_at"] is None


@pytest.mark.req("SG-01")
@pytest.mark.req("R1-18")
def test_question_fields_no_asker():
    forbidden = ("asker", "author", "user", "worker", "shift", "bench", "time", "name")
    for field in GuideQuestion.model_fields:
        assert not any(word in field for word in forbidden), field
    assert set(GuideQuestion.model_fields) == {
        "id", "station_id", "topic", "question", "answer", "state", "checked_by_role_id", "checked_at"}


@pytest.mark.req("SG-01")
def test_empty_guide_outside_electronics(client, as_role):
    body = guide(client, as_role("santa"), station=LATHE).json()
    assert body["total"] == 0 and body["questions"] == []


@pytest.mark.req("SG-02")
def test_state_answer_constraint(app):
    with Session(app.state.engine) as db:
        db.add(GuideQuestion(station_id=4, topic="How the work goes", question="Is this fine?", answer="Yes.",
                             state="open"))
        with pytest.raises(IntegrityError):
            db.commit()
        db.rollback()
        db.add(GuideQuestion(station_id=4, topic="How the work goes", question="Is this fine?", answer=None,
                             state="closed"))
        with pytest.raises(IntegrityError):
            db.commit()
        db.rollback()
        db.add(GuideQuestion(station_id=4, topic="How the work goes", question="Is this fine?", answer="Yes.",
                             state="done"))
        with pytest.raises(IntegrityError):
            db.commit()


@pytest.mark.req("SG-02")
def test_three_states_present(app):
    with Session(app.state.engine) as db:
        states = [q.state for q in db.exec(select(GuideQuestion)).all()]
    assert (states.count("printed"), states.count("closed"), states.count("open")) == (17, 5, 4)


@pytest.mark.req("SG-03")
def test_search_every_word_must_match(client, as_role):
    headers = as_role("hall_responsible")
    body = guide(client, headers, q="cable").json()
    assert [q["id"] for q in body["questions"]] == [1, 2] and body["total"] == 6
    assert guide(client, headers, q="after flashing").json()["questions"] == []
    assert [q["id"] for q in guide(client, headers, q="five seconds cable").json()["questions"]] == [2]


@pytest.mark.req("SG-03")
def test_search_case_insensitive_and_blank_q(client, as_role):
    headers = as_role("hall_responsible")
    assert [q["id"] for q in guide(client, headers, q="CABLE").json()["questions"]] == [1, 2]
    assert len(guide(client, headers, q="   ").json()["questions"]) == 6
    assert len(guide(client, headers, q="").json()["questions"]) == 6


@pytest.mark.req("SG-02")
def test_open_question_has_no_answer_text(client, as_role):
    assert guide(client, as_role("santa")).json()["questions"][5]["answer"] is None


@pytest.mark.req("SG-01")
def test_guide_read_scope(client, as_role):
    assert guide(client, as_role("hall_responsible"), station=LATHE).status_code == 403
    assert guide(client, as_role("hall_responsible"), station=999).status_code == 404
    assert client.get("/api/stations/%d/guide" % FLASHING).status_code == 401
    for role in ("santa", "halls_administrator", "hall_responsible"):
        response = guide(client, as_role(role))
        assert response.status_code == 200, role
        assert response.json()["can_write"] is (role == "hall_responsible")
    for role in ("electronics_technician", "seasonal_elf"):
        assert guide(client, as_role(role)).status_code == 403, role
        assert guide(client, as_role(role), station=999).status_code == 403, role
        assert client.get("/api/guide/questions/1", headers=as_role(role)).status_code == 403, role
    assert client.get("/api/guide/questions/1", headers=as_role("hall_responsible")).status_code == 200
    assert client.get("/api/guide/questions/999", headers=as_role("santa")).json()["code"] == "QUESTION_NOT_FOUND"


@pytest.mark.req("SG-01")
def test_question_detail_default_checked_by(client, as_role):
    detail = client.get("/api/guide/questions/6", headers=as_role("santa")).json()
    assert detail["default_checked_by"] == "setup_technician"
    detail = client.get("/api/guide/questions/7", headers=as_role("santa")).json()
    assert detail["default_checked_by"] == "intake_technician"


@pytest.mark.req("SG-01")
def test_question_out_is_english_only(client, as_role):
    body = guide(client, as_role("santa")).json()
    assert set(body["questions"][0]) == {"id", "station_id", "topic", "state", "question", "answer",
                                         "checked_by_role", "checked_at"}
    detail = client.get("/api/guide/questions/1", headers=as_role("santa")).json()
    assert set(detail) == set(body["questions"][0]) | {"default_checked_by"}


@pytest.mark.req("SG-01")
@pytest.mark.req("SG-12")
def test_no_question_text_table(app):
    names = inspect(app.state.engine).get_table_names()
    assert "guide_question_text" not in names
    assert "translation" not in " ".join(c["name"] for c in inspect(app.state.engine).get_columns("guide_question"))


@pytest.mark.req("SG-03")
def test_search_is_english_only(client, as_role):
    for word in ("kabel", "кабелі"):
        assert guide(client, as_role("hall_responsible"), q=word).json()["questions"] == []


@pytest.mark.req("SG-12")
def test_machine_translation_route_removed(client, as_role):
    r = client.get("/api/guide/machine-translations", headers=as_role("santa"))
    assert r.status_code == 404 and r.json()["code"] == "NOT_FOUND"


@pytest.mark.req("SG-12")
def test_table_lookup_trailing_stop_and_question_mark():
    text = "In the grey drawer under the programmer table, left section"
    expected = "W szarej szufladzie pod stołem programatora, lewa przegroda."
    assert print_text(text, "pl") == (expected, True)
    assert print_text(text + ".", "pl") == (expected, True)
    assert print_text(text + "?", "pl") == (TO_COME, False)
    assert print_text("Where are the spare programmer cables?", "fr") == (TO_COME, False)
    assert print_text("Not in the table at all.", "uk") == (TO_COME, False)
    assert lookup(HANDS, "uk") is not None

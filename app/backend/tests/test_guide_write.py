from datetime import timedelta

import pytest
from sqlmodel import Session, select

from server.domain.translate import HANDS
from server.models import GuideAskCount, GuideQuestion

FLASHING, INTAKE, SOLDERING = 4, 1, 3
TOPIC = "How the work goes"


def counts(app, month="2026-12"):
    with Session(app.state.engine) as db:
        row = db.get(GuideAskCount, (1, month))
        return (row.new, row.repeat) if row else (0, 0)


def record(client, headers, question, station=FLASHING, topic=TOPIC):
    return client.post("/api/stations/%d/guide/questions" % station, json={"topic": topic, "question": question},
                       headers=headers)


def answer_body(**over):
    body = {"question": "Where is the spare tray kept?", "answer": "On the left shelf.",
            "checked_by_role": "setup_technician", "read_back_confirmed": True}
    body.update(over)
    return body


def put_answer(client, headers, qid, **over):
    return client.put("/api/guide/questions/%d/answer" % qid, json=answer_body(**over), headers=headers)


@pytest.mark.req("SG-05")
def test_record_question_open_and_counts_new(client, as_role, app):
    before = counts(app)
    r = record(client, as_role("hall_responsible"), "Where is the spare tray kept?")
    assert r.status_code == 201
    body = r.json()
    assert body["question"]["state"] == "open" and body["question"]["checked_by_role"] is None
    assert body["question"]["question"] == "Where is the spare tray kept?"
    assert body["message"].startswith("Recorded. The question waits for the veteran: take it in the batch")
    assert counts(app) == (before[0] + 1, before[1])


@pytest.mark.req("SG-05")
def test_record_question_empty_422(client, as_role):
    for text in ("", "   "):
        r = record(client, as_role("hall_responsible"), text)
        assert r.status_code == 422 and r.json()["code"] == "QUESTION_EMPTY"
    assert r.json()["detail"] == "Write the question."


@pytest.mark.req("SG-05")
def test_record_too_short_7_vs_8(client, as_role):
    h = as_role("hall_responsible")
    r = record(client, h, "Why now")  # 7
    assert r.status_code == 422 and r.json()["code"] == "QUESTION_TOO_SHORT"
    assert record(client, h, "Why now?").status_code == 201  # 8


@pytest.mark.req("SG-05")
def test_record_refuses_time_shift_person(client, as_role):
    h = as_role("hall_responsible")
    for text in ("Elf Bob could not find the tray", "The veteran Anna was away on the night shift",
                 "Nobody came at 14:30 to the bench", "What happened on the shift before?"):
        r = record(client, h, text)
        assert r.status_code == 422 and r.json()["code"] == "TEXT_NAMES_PERSON_TIME_OR_SHIFT", text
    assert r.json()["detail"] == "Remove the name, shift or time: we record only the question itself."


@pytest.mark.req("SG-05")
def test_record_duplicate_409_case_insensitive(client, as_role):
    h = as_role("hall_responsible")
    r = record(client, h, "  WHERE ARE THE SPARE PROGRAMMER CABLES?  ")
    assert r.status_code == 409 and r.json()["code"] == "DUPLICATE_QUESTION"
    assert r.json()["detail"] == "This question is already in the binder. Find it with the search."


@pytest.mark.req("SG-05")
def test_duplicate_in_other_station_allowed(client, as_role):
    r = record(client, as_role("hall_responsible"), "Where are the spare programmer cables?", station=INTAKE)
    assert r.status_code == 201


@pytest.mark.req("SG-05")
def test_record_invalid_topic(client, as_role):
    r = record(client, as_role("hall_responsible"), "Where is the spare tray kept?", topic="Other")
    assert r.status_code == 422 and r.json()["code"] == "INVALID_TOPIC"
    # INVALID_TOPIC comes last: an empty question wins
    r = record(client, as_role("hall_responsible"), "", topic="Other")
    assert r.json()["code"] == "QUESTION_EMPTY"


@pytest.mark.req("SG-05")
@pytest.mark.req("SG-11")
def test_refusals_count_nothing(client, as_role, app):
    h = as_role("hall_responsible")
    before = counts(app)
    for text in ("", "short", "Elf Bob lost it somewhere", "Where are the spare programmer cables?"):
        assert record(client, h, text).status_code in (409, 422)
    assert record(client, h, "Where is the spare tray kept?", topic="x").status_code == 422
    assert counts(app) == before
    with Session(app.state.engine) as db:
        assert len(db.exec(select(GuideQuestion).where(GuideQuestion.station_id == FLASHING)).all()) == 6


@pytest.mark.req("SG-05")
def test_record_role_scope(client, as_role):
    body = {"topic": TOPIC, "question": "Where is the spare tray kept?"}
    for role in ("santa", "halls_administrator", "electronics_technician", "seasonal_elf"):
        r = client.post("/api/stations/4/guide/questions", json=body, headers=as_role(role))
        assert r.status_code == 403 and r.json()["code"] == "FORBIDDEN_ROLE"
    h = as_role("hall_responsible")
    assert client.post("/api/stations/999/guide/questions", json=body, headers=h).status_code == 404
    assert client.post("/api/stations/4/guide/questions", json=body).status_code == 401
    # the hall responsible of another hall is refused (Electronics only, hall 1)
    assert client.post("/api/stations/10/guide/questions", json=body, headers=h).status_code == 403


@pytest.mark.req("SG-06")
def test_answer_closes_question(client, as_role, app):
    h = as_role("hall_responsible")
    r = put_answer(client, h, 6)  # the open question at Flashing
    assert r.status_code == 200, r.text
    q = r.json()["question"]
    assert q["state"] == "closed" and q["checked_at"] == "2026-12-14"
    assert q["checked_by_role"] == {"id": "setup_technician", "label": "Setup technician"}
    assert q["answer"] == "On the left shelf."
    assert r.json()["message"] == ('Answer saved. The question "Where is the spare tray kept?" is closed: '
                                   "print the sheet and the new contents page.")
    detail = client.get("/api/guide/questions/6", headers=h).json()
    assert detail["state"] == "closed" and detail["question"] == "Where is the spare tray kept?"


@pytest.mark.req("SG-06")
def test_answer_requires_read_back(client, as_role):
    r = put_answer(client, as_role("hall_responsible"), 6, read_back_confirmed=False)
    assert r.status_code == 422 and r.json()["code"] == "READ_BACK_REQUIRED"
    assert r.json()["detail"] == "Tick that the answer was read back to the veteran and the veteran confirmed it."
    state = client.get("/api/guide/questions/6", headers=as_role("hall_responsible")).json()["state"]
    assert state == "open"


@pytest.mark.req("SG-06")
def test_answer_error_order(client, as_role):
    h = as_role("hall_responsible")
    bad = {"question": "short", "answer": "no", "read_back_confirmed": False, "checked_by_role": "santa"}
    assert put_answer(client, h, 6, **bad).json()["code"] == "QUESTION_TOO_SHORT"
    bad["question"] = "Elf Bob asks something"
    assert put_answer(client, h, 6, **bad).json()["code"] == "TEXT_NAMES_PERSON_TIME_OR_SHIFT"
    bad["question"] = "Where are the spare programmer cables?"
    r = put_answer(client, h, 6, **bad)
    assert r.status_code == 409 and r.json()["code"] == "DUPLICATE_QUESTION"
    bad["question"] = "Where is the spare tray kept?"
    assert put_answer(client, h, 6, **bad).json()["code"] == "ANSWER_TOO_SHORT"
    bad["answer"] = "Elf Bob knows where."
    r = put_answer(client, h, 6, **bad)
    assert r.json()["code"] == "TEXT_NAMES_PERSON_TIME_OR_SHIFT"
    assert r.json()["detail"] == "Remove the name, shift or time from the answer."
    bad["answer"] = "On the left shelf."
    assert put_answer(client, h, 6, **bad).json()["code"] == "READ_BACK_REQUIRED"
    bad["read_back_confirmed"] = True
    r = put_answer(client, h, 6, **bad)
    assert r.status_code == 422 and r.json()["code"] == "INVALID_ROLE"


@pytest.mark.req("SG-06")
def test_answer_5_chars_ok(client, as_role):
    assert put_answer(client, as_role("hall_responsible"), 6, answer="Left.").status_code == 200


@pytest.mark.req("SG-06")
def test_answer_own_text_not_duplicate(client, as_role):
    r = put_answer(client, as_role("hall_responsible"), 5, question="Where do I put the board after flashing?",
                   answer="In tray F.")
    assert r.status_code == 200


@pytest.mark.req("SG-06")
def test_answer_printed_returns_to_closed(client, as_role):
    h = as_role("hall_responsible")
    r = put_answer(client, h, 1, question="Where are the spare programmer cables?", answer="In the red box.")
    assert r.status_code == 200 and r.json()["question"]["state"] == "closed"
    assert r.json()["question"]["checked_at"] == "2026-12-14"


@pytest.mark.req("SG-05")
def test_record_body_is_topic_and_question(client, as_role):
    r = client.post("/api/stations/4/guide/questions", json={"topic": TOPIC, "texts": {"en": "Where is the tray?"}},
                    headers=as_role("hall_responsible"))
    assert r.status_code == 422 and r.json()["code"] == "QUESTION_EMPTY"
    assert r.json()["detail"] == "Write the question."


@pytest.mark.req("SG-06")
def test_answer_ignores_translation_fields(client, as_role, app):
    h = as_role("hall_responsible")
    r = put_answer(client, h, 6, translations={"pl": {"question": "Moje pytanie", "answer": "Moja odpowiedź"}})
    assert r.status_code == 200
    assert set(r.json()["question"]) == {"id", "station_id", "topic", "state", "question", "answer",
                                         "checked_by_role", "checked_at"}
    with Session(app.state.engine) as db:
        stored = db.get(GuideQuestion, 6)
        assert (stored.question, stored.answer) == ("Where is the spare tray kept?", "On the left shelf.")


@pytest.mark.req("SG-06")
def test_default_checked_by_setup_when_no_role(client, as_role):
    h = as_role("hall_responsible")
    # Lathe has no responsible but the Electronics hall responsible cannot reach it: check the read default
    assert client.get("/api/guide/questions/6", headers=h).json()["default_checked_by"] == "setup_technician"
    assert client.get("/api/guide/questions/18", headers=h).json()["default_checked_by"] == "shift_lead"


@pytest.mark.req("SG-06")
def test_omitted_checking_role_uses_default(client, as_role, app):
    h = as_role("hall_responsible")
    body = answer_body()
    del body["checked_by_role"]
    assert client.put("/api/guide/questions/18/answer", json=body, headers=h).status_code == 200
    assert client.get("/api/guide/questions/18", headers=h).json()["checked_by_role"]["id"] == "shift_lead"
    assert client.put("/api/guide/questions/6/answer", json=body, headers=h).status_code == 200
    assert client.get("/api/guide/questions/6", headers=h).json()["checked_by_role"]["id"] == "setup_technician"
    assert put_answer(client, h, 6, checked_by_role=None).status_code == 200


@pytest.mark.req("SG-06")
def test_invalid_role_422(client, as_role):
    h = as_role("hall_responsible")
    for role in ("", "halls_administrator", "nobody"):
        r = put_answer(client, h, 6, checked_by_role=role)
        assert r.status_code == 422 and r.json()["code"] == "INVALID_ROLE"
    assert put_answer(client, as_role("santa"), 6).status_code == 403
    assert put_answer(client, h, 999).status_code == 404


@pytest.mark.req("SG-04")
def test_shown_counts_repeat(client, as_role, app):
    h = as_role("hall_responsible")
    before = counts(app)
    r = client.post("/api/guide/questions/1/shown", headers=h)
    assert r.status_code == 200
    assert r.json() == {"topic": "Places and materials", "question": "Where are the spare programmer cables?",
                        "message": 'Counted as "already in the binder". Show the newcomer the sheet '
                                   '"Where are the spare programmer cables?" under "Places and materials".'}
    client.post("/api/guide/questions/1/shown", headers=h)
    assert counts(app) == (before[0], before[1] + 2)


@pytest.mark.req("SG-04")
def test_shown_only_printed_409(client, as_role, app):
    h = as_role("hall_responsible")
    before = counts(app)
    for qid in (5, 6):  # closed, open
        r = client.post("/api/guide/questions/%d/shown" % qid, headers=h)
        assert r.status_code == 409 and r.json()["code"] == "QUESTION_NOT_PRINTED"
    assert counts(app) == before


@pytest.mark.req("SG-04")
def test_shown_month_from_clock(client, as_role, app):
    app.state.clock.advance(timedelta(days=18))  # 2027-01-01
    client.post("/api/guide/questions/1/shown", headers=as_role("hall_responsible"))
    assert counts(app, "2027-01") == (0, 1)
    assert counts(app, "2026-12") == (2, 9)


@pytest.mark.req("SG-04")
def test_shown_other_hall_403(client, as_role):
    for role in ("santa", "halls_administrator", "electronics_technician", "seasonal_elf"):
        assert client.post("/api/guide/questions/1/shown", headers=as_role(role)).status_code == 403
    assert client.post("/api/guide/questions/1/shown").status_code == 401


@pytest.mark.req("SG-04")
def test_shown_removed_question_404(client, as_role, app):
    with Session(app.state.engine) as db:
        db.delete(db.get(GuideQuestion, 1))
        db.commit()
    r = client.post("/api/guide/questions/1/shown", headers=as_role("hall_responsible"))
    assert r.status_code == 404 and r.json()["code"] == "QUESTION_NOT_FOUND"
    assert HANDS

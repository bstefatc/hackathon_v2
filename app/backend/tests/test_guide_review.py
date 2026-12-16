from datetime import timedelta

import pytest
from sqlmodel import Session, select

from server.models import GuideAskCount, GuideQuestion, GuideReviewTalk

HR = "hall_responsible"
FLASHING = 4


def talk(client, headers, **over):
    body = {"changed": "A new programmer came in.", "missing": "", "wrong": ""}
    body.update(over)
    return client.put("/api/stations/%d/guide/talk" % FLASHING, json=body, headers=headers)


@pytest.mark.req("SG-09")
def test_confirm_sets_new_date_keeps_state(client, as_role, app):
    h = as_role(HR)
    app.state.clock.advance(timedelta(days=1))
    r = client.post("/api/guide/questions/1/confirm", headers=h)
    assert r.status_code == 200
    out = r.json()
    assert out["question"]["state"] == "printed" and out["question"]["checked_at"] == "2026-12-15"
    assert out["message"].endswith(": confirmed, new check date 2026-12-15.")
    assert out["message"].startswith('"')
    closed = client.post("/api/guide/questions/5/confirm", headers=h).json()
    assert closed["question"]["state"] == "closed"


@pytest.mark.req("SG-09")
def test_confirm_open_409(client, as_role):
    r = client.post("/api/guide/questions/6/confirm", headers=as_role(HR))
    assert r.status_code == 409 and r.json()["code"] == "QUESTION_OPEN"
    assert client.post("/api/guide/questions/999/confirm", headers=as_role(HR)).status_code == 404
    assert client.post("/api/guide/questions/1/confirm", headers=as_role("santa")).status_code == 403


@pytest.mark.req("SG-09")
def test_remove_deletes_question(client, as_role, app):
    h = as_role(HR)
    with Session(app.state.engine) as db:
        text = db.get(GuideQuestion, 5).question
        before = [(c.hall_id, c.month, c.new, c.repeat) for c in db.exec(select(GuideAskCount)).all()]
    r = client.delete("/api/guide/questions/5", headers=h)
    assert r.status_code == 200
    assert r.json()["message"] == '"%s" is removed from the binder. It will not be in the next print.' % text
    with Session(app.state.engine) as db:
        assert db.get(GuideQuestion, 5) is None
        assert before == [(c.hall_id, c.month, c.new, c.repeat) for c in db.exec(select(GuideAskCount)).all()]


@pytest.mark.req("SG-09")
def test_remove_twice_404(client, as_role):
    h = as_role(HR)
    assert client.delete("/api/guide/questions/1", headers=h).status_code == 200
    r = client.delete("/api/guide/questions/1", headers=h)
    assert r.status_code == 404 and r.json()["code"] == "QUESTION_NOT_FOUND"


@pytest.mark.req("SG-09")
def test_remove_open_409(client, as_role, app):
    r = client.delete("/api/guide/questions/6", headers=as_role(HR))
    assert r.status_code == 409 and r.json()["code"] == "QUESTION_OPEN"
    with Session(app.state.engine) as db:
        assert db.get(GuideQuestion, 6) is not None


@pytest.mark.req("SG-09")
@pytest.mark.req("SG-11")
def test_remove_keeps_counts(client, as_role, app):
    def snapshot():
        with Session(app.state.engine) as db:
            return sorted((c.month, c.new, c.repeat) for c in db.exec(select(GuideAskCount)).all())

    before = snapshot()
    client.delete("/api/guide/questions/2", headers=as_role(HR))
    assert snapshot() == before


@pytest.mark.req("SG-10")
def test_talk_save_and_read(client, as_role, app):
    h = as_role(HR)
    empty = client.get("/api/stations/%d/guide/talk" % FLASHING, headers=h).json()
    assert empty == {"season": "2026", "changed": "", "missing": "", "wrong": ""}
    r = talk(client, h, missing="The cable page.")
    assert r.status_code == 200 and r.json()["message"] == "Talk saved."
    got = client.get("/api/stations/%d/guide/talk" % FLASHING, headers=h).json()
    assert got["changed"] == "A new programmer came in." and got["missing"] == "The cable page."
    # readers as for the guide
    assert client.get("/api/stations/%d/guide/talk" % FLASHING, headers=as_role("santa")).status_code == 200
    assert client.get("/api/stations/%d/guide/talk" % FLASHING).status_code == 401


@pytest.mark.req("SG-10")
def test_talk_empty_422(client, as_role):
    r = talk(client, as_role(HR), changed="  ")
    assert r.status_code == 422 and r.json()["code"] == "TALK_EMPTY"
    assert r.json()["detail"] == "Write down at least one of the veteran's answers."


@pytest.mark.req("SG-10")
def test_talk_privacy_422(client, as_role, app):
    for text in ("Seen at 14:30 on the bench.", "Elf Bob knew it.", "On the night shift."):
        r = talk(client, as_role(HR), wrong=text)
        assert r.status_code == 422 and r.json()["code"] == "TEXT_NAMES_PERSON_TIME_OR_SHIFT"
    assert r.json()["detail"] == "Remove names, shifts and times: we record only the station."
    with Session(app.state.engine) as db:
        assert db.exec(select(GuideReviewTalk)).all() == []


@pytest.mark.req("SG-10")
def test_talk_replaces_in_season(client, as_role, app):
    h = as_role(HR)
    talk(client, h)
    talk(client, h, changed="Something else entirely.")
    with Session(app.state.engine) as db:
        rows = db.exec(select(GuideReviewTalk)).all()
    assert len(rows) == 1 and rows[0].changed == "Something else entirely."
    long = "x" * 2500
    talk(client, h, changed=long)
    assert client.get("/api/stations/%d/guide/talk" % FLASHING, headers=h).json()["changed"] == long


@pytest.mark.req("SG-10")
def test_season_boundary_september(client, as_role, app):
    h = as_role(HR)
    url = "/api/stations/%d/guide/talk" % FLASHING
    talk(client, h)  # season 2026
    app.state.clock.advance(timedelta(days=-105))  # 2026-08-31
    assert client.get(url, headers=h).json() == {"season": "2025", "changed": "", "missing": "", "wrong": ""}
    app.state.clock.advance(timedelta(days=1))  # 2026-09-01
    got = client.get(url, headers=h).json()
    assert got["season"] == "2026" and got["changed"] == "A new programmer came in."


@pytest.mark.req("SG-10")
def test_talk_role_scope(client, as_role, app):
    for role in ("santa", "halls_administrator", "electronics_technician", "seasonal_elf"):
        assert talk(client, as_role(role)).status_code == 403
    assert client.put("/api/stations/999/guide/talk", json={"changed": "x" * 10}, headers=as_role(HR)).status_code == 404
    assert client.get("/api/stations/10/guide/talk", headers=as_role(HR)).status_code == 403
    with Session(app.state.engine) as db:
        assert db.exec(select(GuideReviewTalk)).all() == []


@pytest.mark.req("SG-09")
def test_remove_and_confirm_refused_for_other_roles_and_halls(client, as_role, app):
    for role in ("santa", "halls_administrator", "electronics_technician", "seasonal_elf"):
        h = as_role(role)
        assert client.delete("/api/guide/questions/5", headers=h).status_code == 403, role
        assert client.post("/api/guide/questions/1/confirm", headers=h).status_code == 403, role
    assert client.delete("/api/guide/questions/5").status_code == 401
    assert client.post("/api/guide/questions/1/confirm").status_code == 401
    # a question at a station of another hall (Lathe, Woodcraft): the Electronics hall responsible is refused
    with Session(app.state.engine) as db:
        db.add(GuideQuestion(id=900, station_id=11, topic="Places and materials",
                             question="Where is the chisel kept?", answer="In the drawer.", state="printed"))
        db.commit()
    h = as_role(HR)
    for call in (client.delete("/api/guide/questions/900", headers=h),
                 client.post("/api/guide/questions/900/confirm", headers=h),
                 client.post("/api/guide/questions/900/print", headers=h),
                 client.put("/api/guide/questions/900/answer", headers=h, json={
                     "question": "Where is the chisel kept?", "answer": "In the drawer.",
                     "checked_by_role": "setup_technician", "read_back_confirmed": True}),
                 client.post("/api/stations/11/guide/print", headers=h),
                 client.put("/api/stations/11/guide/talk", headers=h, json={"changed": "x" * 6, "missing": "", "wrong": ""})):
        assert call.status_code == 403 and call.json()["code"] == "FORBIDDEN_ROLE"
    with Session(app.state.engine) as db:
        assert db.get(GuideQuestion, 900).state == "printed"

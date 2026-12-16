import pytest
from sqlmodel import Session, select

from server.models import GuideQuestion

from .conftest import seat_elf

FLASHING = 4
HR = "hall_responsible"


def state_of(app, qid):
    with Session(app.state.engine) as db:
        return db.get(GuideQuestion, qid).state


def print_q(client, headers, qid):
    return client.post("/api/guide/questions/%d/print" % qid, headers=headers)


def print_all(client, headers, station=FLASHING):
    return client.post("/api/stations/%d/guide/print" % station, headers=headers)


@pytest.mark.req("SG-07")
def test_print_closed_question_sets_printed(client, as_role, app):
    r = print_q(client, as_role(HR), 5)
    assert r.status_code == 200
    body = r.json()
    assert state_of(app, 5) == "printed"
    assert body["message"] == ("The sheet and the new contents page are printed. Put them in the station's "
                               "binder in place of the old ones.")
    assert len(body["sheets"]) == 1
    sheet = body["sheets"][0]
    assert sheet["question_id"] == 5 and sheet["station_name"] == "Flashing"
    assert sheet["checked_by"] == "Setup technician" and sheet["checked_at"] == "2026-12-12"
    assert sheet["printed_at"].endswith("Z")
    assert sheet["heading"] == sheet["blocks"][0]["question"]
    # contents: five printed questions now (1..4 and 5)
    items = sum(len(g["items"]) for g in body["contents"]["groups"])
    assert items == 5 and body["contents"]["station_name"] == "Flashing"


@pytest.mark.req("SG-07")
def test_print_not_closed_409(client, as_role, app):
    h = as_role(HR)
    for qid in (6, 1):  # open, printed
        r = print_q(client, h, qid)
        assert r.status_code == 409 and r.json()["code"] == "QUESTION_NOT_CLOSED"
    assert state_of(app, 6) == "open" and state_of(app, 1) == "printed"
    assert print_q(client, h, 999).status_code == 404
    assert print_q(client, h, 999).json()["code"] == "QUESTION_NOT_FOUND"


@pytest.mark.req("SG-07")
@pytest.mark.req("SG-12")
def test_sheet_blocks_from_table_or_translation_to_come(client, as_role, app):
    seat_elf(app, FLASHING, "pl")
    seat_elf(app, FLASHING, "uk")
    seat_elf(app, 1, "fr")
    h = as_role(HR)
    sheet = print_q(client, h, 5).json()["sheets"][0]
    blocks = {b["language"]: b for b in sheet["blocks"]}
    assert list(blocks) == ["en", "pl", "uk"]
    assert blocks["en"]["kind"] == "original" and blocks["en"]["language_name"] == "English"
    assert blocks["pl"]["kind"] == "machine" and blocks["uk"]["kind"] == "machine"
    assert blocks["pl"]["question"] == "Gdzie odłożyć płytkę, której nie udało się zaprogramować?"
    # a recorded and answered question that the table does not have
    created = client.post("/api/stations/%d/guide/questions" % FLASHING, headers=h,
                          json={"topic": "How the work goes", "question": "Where is the spare tray kept?"}).json()
    qid = created["question"]["id"]
    client.put("/api/guide/questions/%d/answer" % qid, headers=h, json={
        "question": "Where is the spare tray kept?", "answer": "On the left shelf.", "checked_by_role": "setup_technician",
        "read_back_confirmed": True})
    sheet = print_q(client, h, qid).json()["sheets"][0]
    for block in sheet["blocks"][1:]:
        assert block["question"] == "Translation to come." and block["answer"] == "Translation to come."
        assert block["kind"] == "missing"


@pytest.mark.req("SG-07")
@pytest.mark.req("SG-12")
def test_contents_translations_only_from_table(client, as_role, app):
    seat_elf(app, FLASHING, "pl")
    seat_elf(app, FLASHING, "uk")
    h = as_role(HR)
    created = client.post("/api/stations/%d/guide/questions" % FLASHING, headers=h,
                          json={"topic": "How the work goes", "question": "Where is the spare tray kept?"}).json()
    qid = created["question"]["id"]
    client.put("/api/guide/questions/%d/answer" % qid, headers=h, json={
        "question": "Where is the spare tray kept?", "answer": "On the left shelf.", "checked_by_role": "setup_technician",
        "read_back_confirmed": True})
    contents = print_q(client, h, qid).json()["contents"]
    items = {i["question"]: i["translations"] for g in contents["groups"] for i in g["items"]}
    assert items["Where are the spare programmer cables?"]["pl"] == "Gdzie leżą zapasowe kable programatora?"
    assert items["Where is the spare tray kept?"] == {}


@pytest.mark.req("SG-07")
def test_contents_grouped_by_topic_omits_empty(client, as_role, app):
    h = as_role(HR)
    # Calibration (6): 20 printed, 21 closed. Print 21: contents has the topics of 20 and 21 only.
    contents = print_q(client, h, 21).json()["contents"]
    topics = [g["topic"] for g in contents["groups"]]
    assert len(topics) == len(set(topics)) and 1 <= len(topics) <= 3
    with Session(app.state.engine) as db:
        printed = db.exec(select(GuideQuestion).where(GuideQuestion.station_id == 6,
                                                      GuideQuestion.state == "printed")).all()
    assert {g["topic"] for g in contents["groups"]} == {q.topic for q in printed}
    assert all(set(i["translations"]) <= {"pl", "uk"} for g in contents["groups"] for i in g["items"])
    assert contents["printed_at"].endswith("Z")


@pytest.mark.req("SG-08")
def test_print_binder_marks_all_closed(client, as_role, app):
    r = print_all(client, as_role(HR))
    assert r.status_code == 200
    body = r.json()
    assert len(body["sheets"]) == 5  # 4 printed + 1 closed; the open one is left out
    assert body["message"] == "The whole binder is printed: the contents and every sheet. Replace the old binder."
    assert state_of(app, 5) == "printed" and state_of(app, 6) == "open"


@pytest.mark.req("SG-08")
def test_print_binder_only_printed_returns_sheets(client, as_role):
    # Soldering (3): 13..15 printed, 16 closed, 17 open; print the closed one first, then repeat
    h = as_role(HR)
    first = print_all(client, h, 3)
    second = print_all(client, h, 3)
    assert second.status_code == 200 and len(second.json()["sheets"]) == len(first.json()["sheets"]) == 4


@pytest.mark.req("SG-08")
def test_print_binder_only_open_409(client, as_role, app):
    # Component fitting etc. have closed ones; Module assembly (5): 18 printed, 19 open -> 200.
    # Delete printed 18 so only an open question remains.
    h = as_role(HR)
    assert client.delete("/api/guide/questions/18", headers=h).status_code == 200
    r = print_all(client, h, 5)
    assert r.status_code == 409 and r.json()["code"] == "GUIDE_EMPTY"
    # an empty guide (Woodcraft is out of scope for this role) is covered by hall scope; Electronics-only here


@pytest.mark.req("SG-08")
def test_print_binder_repeat_changes_nothing(client, as_role, app):
    h = as_role(HR)
    print_all(client, h)
    with Session(app.state.engine) as db:
        before = [(q.id, q.state, q.checked_at) for q in db.exec(select(GuideQuestion)).all()]
    again = print_all(client, h)
    assert again.status_code == 200 and len(again.json()["sheets"]) == 5
    with Session(app.state.engine) as db:
        assert before == [(q.id, q.state, q.checked_at) for q in db.exec(select(GuideQuestion)).all()]


@pytest.mark.req("SG-07")
@pytest.mark.req("SG-08")
def test_print_role_scope(client, as_role, app):
    for role in ("santa", "halls_administrator", "electronics_technician", "seasonal_elf"):
        assert print_q(client, as_role(role), 5).status_code == 403
        assert print_all(client, as_role(role)).status_code == 403
    assert client.post("/api/guide/questions/5/print").status_code == 401
    assert state_of(app, 5) == "closed"
    # a hall responsible outside the station's hall is refused after the 404s
    assert print_all(client, as_role(HR), 999).status_code == 404

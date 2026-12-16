from datetime import datetime, timezone

import pytest
from sqlmodel import Session, select

from server.clock import FrozenClock
from server.models import NearMissNote

TEXT = "The tip is worn and the card shows a new one."
SOLDERING, LATHE, ELECTRONICS_CARD = 3, 11, "K-014"


def leave(client, headers, text=TEXT, station=SOLDERING, code=ELECTRONICS_CARD):
    return client.post("/api/stations/%d/cards/%s/notes" % (station, code), json={"text": text}, headers=headers)


def all_notes(app):
    with Session(app.state.engine) as db:
        return db.exec(select(NearMissNote)).all()


@pytest.mark.req("R1-32")
@pytest.mark.req("R1-18")
def test_leave_note_stores_card_month_text_only(client, as_role, app):
    before = len(all_notes(app))
    response = leave(client, as_role("hall_responsible"))
    assert response.status_code == 201, response.text
    assert response.json()["month"] == "2026-12"
    notes = all_notes(app)
    assert len(notes) == before + 1
    new = max(notes, key=lambda n: n.id)
    assert new.month == "2026-12" and new.text == TEXT and new.handled is False
    assert set(NearMissNote.model_fields) == {"id", "card_id", "month", "text", "handled"}


@pytest.mark.req("R1-32")
def test_note_too_short(client, as_role):
    response = leave(client, as_role("hall_responsible"), text="Too short")
    assert response.status_code == 422 and response.json()["code"] == "NOTE_TOO_SHORT"
    assert leave(client, as_role("hall_responsible"), text="   ").json()["code"] == "NOTE_TOO_SHORT"


@pytest.mark.req("R1-32")
@pytest.mark.parametrize("text", ["It happened at 14:30 near the oven.", "Seen around 9.15 by the door ok"])
def test_note_with_clock_time_refused(client, as_role, app, text):
    before = len(all_notes(app))
    response = leave(client, as_role("hall_responsible"), text=text)
    assert response.status_code == 422 and response.json()["code"] == "NOTE_NAMES_TIME_OR_SHIFT"
    assert response.json()["detail"] == "Do not give a time or a shift: the note must be anonymous."
    assert len(all_notes(app)) == before


@pytest.mark.req("R1-32")
@pytest.mark.parametrize("text", ["It happened on the night shift again.", "This was seen yesterday at the bench.",
                                  "Happens on my shift all the time.", "Noticed tonight when cleaning up."])
def test_note_with_shift_refused(client, as_role, text):
    response = leave(client, as_role("hall_responsible"), text=text)
    assert response.status_code == 422 and response.json()["code"] == "NOTE_NAMES_TIME_OR_SHIFT"


@pytest.mark.req("R1-32")
def test_any_viewer_may_leave_note(client, as_role):
    for role in ("santa", "halls_administrator", "hall_responsible"):
        assert leave(client, as_role(role)).status_code == 201, role


@pytest.mark.req("R1-32")
def test_hall_responsible_note_other_hall_403(client, as_role):
    response = leave(client, as_role("hall_responsible"), station=LATHE, code="K-030")
    assert response.status_code == 403
    assert leave(client, as_role("santa"), station=999).status_code == 404
    assert leave(client, as_role("santa"), code="K-999").status_code == 404
    assert leave(client, {}).status_code == 401


@pytest.mark.req("R1-32")
def test_reader_roles_read_notes_sorted(client, as_role):
    assert leave(client, as_role("hall_responsible")).status_code == 201
    for role in ("santa", "halls_administrator", "hall_responsible"):
        data = client.get("/api/stations/%d/notes" % SOLDERING, headers=as_role(role)).json()
        assert data["station"] == {"id": 3, "name": "Soldering", "hall": {"id": 1, "name": "Electronics"}}
        notes = data["notes"]
        assert [n["month"] for n in notes] == ["2026-12", "2026-11"]
        assert notes[1]["card_title"] == "Clean the tip" and notes[1]["card_code"].startswith("K-")
        assert set(notes[0]) == {"id", "month", "card_code", "card_title", "text", "handled"}


@pytest.mark.req("R1-32")
def test_notes_refused_for_technician_and_elf(client, as_role):
    for role in ("electronics_technician", "seasonal_elf"):
        headers = as_role(role)
        assert leave(client, headers).status_code == 403, role
        assert client.get("/api/stations/%d/notes" % SOLDERING, headers=headers).status_code == 403, role
        assert client.post("/api/notes/1/handled", headers=headers).status_code == 403, role


@pytest.mark.req("R1-32")
def test_other_roles_cannot_read_notes(client, as_role):
    for role in ("electronics_technician", "seasonal_elf"):
        response = client.get("/api/stations/%d/notes" % SOLDERING, headers=as_role(role))
        assert response.status_code == 403, role
        assert response.json()["code"] == "FORBIDDEN_ROLE"
    assert client.get("/api/stations/%d/notes" % LATHE, headers=as_role("hall_responsible")).status_code == 403
    assert client.get("/api/stations/999/notes", headers=as_role("santa")).status_code == 404
    assert client.get("/api/stations/%d/notes" % SOLDERING).status_code == 401


@pytest.mark.req("R1-32")
@pytest.mark.req("R1-16")
def test_no_role_station_notes_403_for_all(client, as_role):
    for role in ("santa", "halls_administrator", "hall_responsible", "electronics_technician", "seasonal_elf"):
        assert client.get("/api/stations/%d/notes" % LATHE, headers=as_role(role)).status_code == 403, role


def seeded_note(client, headers):
    return client.get("/api/stations/%d/notes" % SOLDERING, headers=headers).json()["notes"][0]


@pytest.mark.req("R1-32")
def test_mark_handled_and_repeat(client, as_role):
    headers = as_role("hall_responsible")
    note = seeded_note(client, headers)
    assert note["handled"] is False
    for _ in range(2):
        response = client.post("/api/notes/%d/handled" % note["id"], headers=headers)
        assert response.status_code == 200 and response.json()["handled"] is True
    assert seeded_note(client, headers)["handled"] is True


@pytest.mark.req("R1-32")
def test_mark_handled_wrong_role_403(client, as_role):
    note = seeded_note(client, as_role("hall_responsible"))
    for role in ("electronics_technician", "seasonal_elf"):
        assert client.post("/api/notes/%d/handled" % note["id"], headers=as_role(role)).status_code == 403
    assert seeded_note(client, as_role("hall_responsible"))["handled"] is False


@pytest.mark.req("R1-32")
def test_unknown_note_404(client, as_role):
    response = client.post("/api/notes/9999/handled", headers=as_role("hall_responsible"))
    assert response.status_code == 404 and response.json()["code"] == "NOTE_NOT_FOUND"


@pytest.mark.req("R1-32")
def test_note_month_from_clock(client, as_role, app):
    app.state.clock = FrozenClock(datetime(2027, 1, 1, 0, 0, tzinfo=timezone.utc))
    assert leave(client, as_role("hall_responsible")).json()["month"] == "2027-01"

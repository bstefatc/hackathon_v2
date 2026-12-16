import pytest
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, SQLModel, select

from server.models import Card, CardText

from .conftest import seat_elf

SOLDERING, FLASHING, INTAKE, CUTTING = 3, 4, 1, 10


def url(station, code, tail=""):
    return "/api/stations/%d/cards/%s%s" % (station, code, tail)


def get_card(client, headers, station, code):
    response = client.get(url(station, code), headers=headers)
    assert response.status_code == 200, response.text
    return response.json()


@pytest.mark.req("R1-02")
def test_card_fields(client, as_role):
    card = get_card(client, as_role("santa"), SOLDERING, "K-014")
    assert card["code"] == "K-014"
    assert card["revision"] == 2
    assert card["status"] == "current"
    assert card["board"]["code"] == "EL-01" and card["board"]["name"] == "Controller"
    assert card["station"]["name"] == "Soldering"
    assert card["station"]["hall"]["name"] == "Electronics"
    assert [t["language"] for t in card["texts"]] == ["en"]
    english = card["texts"][0]
    assert english["title"] == "Solder the connector"
    assert len(english["steps"]) == 3 and english["machine"] is False
    assert card["open_request"]["code"] == "R-1"  # R-1 stays open until K-015 is current
    assert card["can_edit"] is True


@pytest.mark.req("R1-02")
@pytest.mark.req("R1-10")
def test_card_can_edit_for_acting_roles(client, as_role):
    for role in ("santa", "halls_administrator", "hall_responsible"):
        assert get_card(client, as_role(role), SOLDERING, "K-014")["can_edit"] is True, role
    assert get_card(client, as_role("santa"), 11, "K-146")["can_edit"] is False


@pytest.mark.req("R1-02")
def test_card_at_other_station_404(client, as_role):
    response = client.get(url(FLASHING, "K-014"), headers=as_role("santa"))
    assert response.status_code == 404
    assert response.json()["code"] == "CARD_NOT_FOUND"
    for tail in ("/history", "/print"):
        assert client.get(url(FLASHING, "K-014", tail), headers=as_role("santa")).status_code == 404


@pytest.mark.req("R1-02")
def test_unknown_card_404(client, as_role):
    response = client.get(url(SOLDERING, "K-999"), headers=as_role("santa"))
    assert response.status_code == 404 and response.json()["code"] == "CARD_NOT_FOUND"
    response = client.get(url(999, "K-014"), headers=as_role("santa"))
    assert response.status_code == 404 and response.json()["code"] == "STATION_NOT_FOUND"
    assert client.get(url(SOLDERING, "K-014")).status_code == 401


@pytest.mark.req("R1-02")
def test_hall_responsible_cannot_read_other_hall_card(client, as_role):
    headers = as_role("hall_responsible")
    assert client.get(url(CUTTING, "K-145"), headers=headers).status_code == 403
    assert client.get(url(SOLDERING, "K-014"), headers=headers).status_code == 200


@pytest.mark.req("R1-03")
def test_status_check_constraint(app):
    with Session(app.state.engine) as db:
        db.add(Card(code="K-900", station_id=1, board_id=1, status="bogus"))
        with pytest.raises(IntegrityError):
            db.commit()


@pytest.mark.req("R1-04")
def test_history_newest_first_ties_by_id(client, as_role):
    rows = client.get(url(SOLDERING, "K-014", "/history"), headers=as_role("santa")).json()
    assert [(r["revision"], r["status"], r["request_code"]) for r in rows] == [
        (2, "current", "R-1"), (2, "needs_replacement", "R-1"), (1, "needs_update", "R-1"), (1, "current", None)]
    assert rows[0]["at"] == "2026-12-11T13:40:00Z"


@pytest.mark.req("R1-04")
def test_history_ties_later_row_first(app, client, as_role):
    from server.models import CardHistory
    with Session(app.state.engine) as db:
        card = db.exec(select(Card).where(Card.code == "K-100")).one()
        first = db.exec(select(CardHistory).where(CardHistory.card_id == card.id)).one()
        db.add(CardHistory(card_id=card.id, revision=1, status="needs_update", change_request_id=None, at=first.at))
        db.commit()
    rows = client.get(url(INTAKE, "K-100", "/history"), headers=as_role("santa")).json()
    assert [r["status"] for r in rows] == ["needs_update", "current"]


@pytest.mark.req("R1-04")
def test_history_rows_carry_no_person(client, as_role):
    rows = client.get(url(SOLDERING, "K-014", "/history"), headers=as_role("santa")).json()
    assert all(set(r) == {"at", "revision", "status", "request_code", "language"} for r in rows)
    one = client.get(url(INTAKE, "K-100", "/history"), headers=as_role("santa")).json()
    assert len(one) == 1 and one[0]["status"] == "current"


@pytest.mark.req("R1-07")
def test_print_blocked_for_needs_update(client, as_role):
    response = client.get(url(SOLDERING, "K-021", "/print"), headers=as_role("santa"))
    assert response.status_code == 409
    assert response.json() == {"detail": "Printing is not available: first update the card for the new board.",
                               "code": "CARD_NEEDS_UPDATE"}


@pytest.mark.req("R1-07")
@pytest.mark.req("R1-11")
def test_print_current_and_needs_replacement(client, as_role):
    for code in ("K-014", "K-015"):
        response = client.get(url(SOLDERING, code, "/print"), headers=as_role("santa"))
        assert response.status_code == 200, response.text
        assert response.json()["code"] == code


@pytest.mark.req("R1-18")
def test_print_changes_nothing(app, client, as_role):
    def snapshot():
        with app.state.engine.connect() as conn:
            return {name: conn.execute(table.select()).fetchall() for name, table in SQLModel.metadata.tables.items()
                    if name != "session"}
    headers = as_role("santa")
    before = snapshot()
    for code in ("K-014", "K-015"):
        client.get(url(SOLDERING, code, "/print"), headers=headers)
        client.get(url(SOLDERING, code, "/print?lang=pl"), headers=headers)
    assert snapshot() == before


@pytest.mark.req("R1-25")
def test_print_payload_code_line_fields(client, as_role):
    payload = client.get(url(SOLDERING, "K-014", "/print"), headers=as_role("santa")).json()
    assert payload["code"] == "K-014" and payload["board_code"] == "EL-01"
    assert payload["station_name"] == "Soldering" and payload["revision"] == 2
    assert payload["title"] == "Solder the connector" and len(payload["steps"]) == 3
    assert payload["language"] == "en" and payload["language_name"] == "English"
    assert payload["printed_at"] == "2026-12-14T09:00:00Z"


@pytest.mark.req("R1-24")
def test_print_language_must_be_station_language(app, client, as_role):
    seat_elf(app, INTAKE, "fr")
    response = client.get(url(SOLDERING, "K-014", "/print?lang=fr"), headers=as_role("santa"))
    assert response.status_code == 422 and response.json()["code"] == "LANGUAGE_MISMATCH"
    assert client.get(url(INTAKE, "K-100", "/print?lang=fr"), headers=as_role("santa")).status_code == 200


@pytest.mark.req("R1-23")
def test_machine_translation_when_missing(app, client, as_role):
    seat_elf(app, INTAKE, "pl")
    seat_elf(app, INTAKE, "fr")
    card = get_card(client, as_role("santa"), INTAKE, "K-100")
    assert [t["language"] for t in card["texts"]] == ["en", "pl", "fr"]
    fr = card["texts"][2]
    english = card["texts"][0]
    assert fr["machine"] is True
    assert fr["steps"] == english["steps"] and fr["title"] == english["title"]
    assert fr["language_name"] == "Français"
    assert card["texts"][1]["machine"] is False


@pytest.mark.req("R1-23")
@pytest.mark.req("R1-24")
def test_machine_translation_when_equal_to_english(app, client, as_role):
    seat_elf(app, INTAKE, "pl")
    with Session(app.state.engine) as db:
        card = db.exec(select(Card).where(Card.code == "K-100")).one()
        english = db.get(CardText, (card.id, "en"))
        polish = db.get(CardText, (card.id, "pl"))
        polish.steps = list(english.steps)
        db.add(polish)
        db.commit()
    headers = as_role("santa")
    assert get_card(client, headers, INTAKE, "K-100")["texts"][1]["machine"] is True
    assert client.get(url(INTAKE, "K-100", "/print?lang=pl"), headers=headers).json()["machine"] is True


@pytest.mark.req("R1-24")
def test_print_machine_flag_only_for_non_english(app, client, as_role):
    seat_elf(app, INTAKE, "pl")
    seat_elf(app, INTAKE, "fr")
    headers = as_role("santa")
    assert client.get(url(INTAKE, "K-100", "/print?lang=en"), headers=headers).json()["machine"] is False
    assert client.get(url(INTAKE, "K-100", "/print?lang=pl"), headers=headers).json()["machine"] is False
    fr = client.get(url(INTAKE, "K-100", "/print?lang=fr"), headers=headers).json()
    assert fr["machine"] is True and fr["language_name"] == "Français"


@pytest.mark.req("R1-08")
def test_needs_update_card_has_open_request(client, as_role):
    card = get_card(client, as_role("santa"), SOLDERING, "K-021")
    assert card["status"] == "needs_update"
    assert card["open_request"]["code"] == "R-2"
    assert card["open_request"]["reason"] == "Different power terminal from the supplier, fixed from the top."
    assert card["board"]["code"] == "EL-02"

"""Change 1, slice C1.6: the pre-season questionnaire (R1-41, R1-42, R1-44, R1-52, R1-56, R1-45, R1-19, R1-27,
R1-29, R1-34, SG-11)."""
import json
import logging
import socket
from pathlib import Path

import pytest
from sqlalchemy.exc import IntegrityError
from sqlmodel import Session, select

from server.models import Position, Worker

README = Path(__file__).resolve().parents[2] / "README.md"
ADDRESS = "4 Main street, Elfvale 99"


def answer(**over):
    body = {"experience_station_id": 3, "years": "4", "language": "pl", "contact_by": "email",
            "email": "elf@npe.example"}
    body.update(over)
    return {k: v for k, v in body.items() if v is not None}


def post(client, headers, **over):
    return client.post("/api/questionnaire", json=answer(**over), headers=headers)


def workers(app):
    with Session(app.state.engine) as db:
        return db.exec(select(Worker).order_by(Worker.id)).all()


@pytest.mark.req("R1-41")
@pytest.mark.req("R1-42")
def test_questionnaire_creates_free_elf(app, client, as_role):
    response = post(client, as_role("seasonal_elf"), preferred_station_id=4)
    assert response.status_code == 201
    assert response.json() == {"code": "ELF-3185", "contact_by": "email"}
    elf = workers(app)[-1]
    assert (elf.code, elf.experience_station_id, elf.years_experience, elf.language) == ("ELF-3185", 3, 4, "pl")
    assert (elf.contact_by, elf.email, elf.postal_address, elf.preferred_station_id) == ("email", "elf@npe.example", None, 4)
    with Session(app.state.engine) as db:
        assert db.exec(select(Position).where(Position.worker_id == elf.id)).first() is None
    assert not {"name", "hall_id", "position", "created_at", "session"} & set(Worker.__table__.columns.keys())


@pytest.mark.req("R1-41")
def test_questionnaire_roles(client, as_role):
    assert post(client, as_role("seasonal_elf")).status_code == 201
    assert post(client, as_role("santa"), email="b@npe.example").status_code == 201
    for role in ("halls_administrator", "hall_responsible", "electronics_technician"):
        response = post(client, as_role(role), email="c@npe.example")
        assert (response.status_code, response.json()["code"]) == (403, "FORBIDDEN_ROLE")
        assert client.get("/api/questionnaire", headers=as_role(role)).status_code == 403
    assert client.get("/api/questionnaire").status_code == 401
    view = client.get("/api/questionnaire", headers=as_role("seasonal_elf")).json()
    assert [h["name"] for h in view["halls"]][0] == "Electronics"
    assert [l["code"] for l in view["languages"]] == ["en", "pl", "uk", "fr"]


@pytest.mark.req("R1-41")
def test_questionnaire_error_order(client, as_role):
    headers = as_role("seasonal_elf")

    def code(body):
        response = client.post("/api/questionnaire", json=body, headers=headers)
        return response.status_code, response.json()["code"]

    assert code({}) == (422, "STATION_REQUIRED")
    assert code({"experience_station_id": 999, "years": "x"}) == (404, "STATION_NOT_FOUND")
    assert code({"experience_station_id": 3, "preferred_station_id": 999}) == (404, "STATION_NOT_FOUND")
    assert code({"experience_station_id": 3}) == (422, "YEARS_INVALID")
    assert code({"experience_station_id": 3, "years": "2"}) == (422, "LANGUAGE_REQUIRED")
    assert code({"experience_station_id": 3, "years": "2", "language": "de"}) == (422, "LANGUAGE_REQUIRED")
    assert code({"experience_station_id": 3, "years": 2, "language": "en"}) == (422, "CONTACT_METHOD_REQUIRED")
    assert code({"experience_station_id": 3, "years": 2, "language": "en", "contact_by": "email"}) == (422, "EMAIL_INVALID")
    assert code({"experience_station_id": 3, "years": 2, "language": "en", "contact_by": "post"}) == (422, "POSTAL_ADDRESS_INVALID")
    assert code({"experience_station_id": "x"}) == (422, "VALIDATION_ERROR")


@pytest.mark.req("R1-41")
def test_years_rules(client, as_role):
    headers = as_role("seasonal_elf")
    for i, years in enumerate([" 3 ", "03", 0, 99]):
        assert post(client, headers, years=years, email="y%d@npe.example" % i).status_code == 201, years
    for years in ["100", "-1", "3.5", "", "  "]:
        response = post(client, headers, years=years)
        assert (response.status_code, response.json()["code"]) == (422, "YEARS_INVALID"), years


@pytest.mark.req("R1-56")
@pytest.mark.req("R1-42")
def test_email_rules_and_taken(app, client, as_role):
    headers = as_role("seasonal_elf")
    for bad in ["elf", "elf@npe", "a b@npe.example", "@npe.example"]:
        response = post(client, headers, email=bad)
        assert response.json()["code"] == "EMAIL_INVALID", bad
    assert post(client, headers, email="Elf@NPE.example ").status_code == 201
    assert workers(app)[-1].email == "elf@npe.example"
    taken = post(client, headers, email="ELF@npe.example")
    assert (taken.status_code, taken.json()["code"]) == (409, "EMAIL_TAKEN")
    assert taken.json()["detail"] == "This email has already filled in the questionnaire."


@pytest.mark.req("R1-56")
@pytest.mark.req("R1-42")
def test_postal_address_rules_and_repeats(app, client, as_role):
    headers = as_role("seasonal_elf")
    for bad in ["12", "Main street 4", "Main street, Elfvale", "4 Main street", "4,\n,"]:
        response = post(client, headers, contact_by="post", email=None, postal_address=bad)
        assert response.json()["code"] == "POSTAL_ADDRESS_INVALID", bad
    for _ in range(2):
        response = post(client, headers, contact_by="post", email=None, postal_address=ADDRESS)
        assert response.status_code == 201 and response.json()["contact_by"] == "post"
    last = workers(app)[-1]
    assert (last.contact_by, last.email, last.postal_address) == ("post", None, ADDRESS)
    assert post(client, headers, contact_by="post", email=None, postal_address="House 4\nElf street\nElfvale 1").status_code == 201


@pytest.mark.req("R1-42")
def test_contact_field_mismatch_validation_error(app, client, as_role):
    headers = as_role("seasonal_elf")
    before = len(workers(app))
    for body in [answer(postal_address=ADDRESS), answer(contact_by="post", email="a@npe.example", postal_address=ADDRESS)]:
        response = client.post("/api/questionnaire", json=body, headers=headers)
        assert (response.status_code, response.json()["code"]) == (422, "VALIDATION_ERROR")
    assert len(workers(app)) == before


@pytest.mark.req("R1-56")
def test_exactly_one_contact_stored_check_constraint(app):
    def make(**over):
        base = dict(code="ELF-9001", experience_station_id=3, years_experience=1, language="en")
        base.update(over)
        return Worker(**base)

    for bad in [make(contact_by="email", email="a@b.cc", postal_address="x 1, y"),
                make(contact_by="email"), make(contact_by="post", email="a@b.cc"),
                make(contact_by="post"), make(email="a@b.cc")]:
        with Session(app.state.engine) as db:
            db.add(bad)
            with pytest.raises(IntegrityError):
                db.commit()
    with Session(app.state.engine) as db:
        db.add(make(contact_by="post", postal_address="1 Main street, Elfvale"))
        db.commit()


@pytest.mark.req("R1-42")
def test_next_code_after_largest(app, client, as_role):
    headers = as_role("seasonal_elf")
    assert post(client, headers).json()["code"] == "ELF-3185"
    assert post(client, headers, email="two@npe.example").json()["code"] == "ELF-3186"
    with Session(app.state.engine) as db:
        db.add(Worker(code="ELF-4000", experience_station_id=3, years_experience=1, language="en"))
        db.commit()
    assert post(client, headers, email="three@npe.example").json()["code"] == "ELF-4001"


@pytest.mark.req("R1-42")
@pytest.mark.req("R1-47")
def test_new_elf_in_every_free_list(client, as_role):
    headers = as_role("santa")
    assert post(client, as_role("seasonal_elf")).status_code == 201
    for station in (3, 14):
        view = client.get("/api/stations/%d/positions" % station, headers=headers).json()
        codes = [e["code"] for g in view["free_groups"] for e in g["elves"]]
        assert "ELF-3185" in codes and view["free_count"] == 61
        group = next(g for g in view["free_groups"] if "ELF-3185" in [e["code"] for e in g["elves"]])
        assert group["label"] == "Most experience: Electronics › Soldering"
    elf = next(e for g in view["free_groups"] for e in g["elves"] if e["code"] == "ELF-3185")
    assert elf["language"]["code"] == "pl" and "email" not in elf


@pytest.mark.req("R1-44")
def test_answers_count_santa_only(client, as_role):
    santa, elf = as_role("santa"), as_role("seasonal_elf")
    assert client.get("/api/questionnaire", headers=santa).json()["answers"] == 0
    assert post(client, elf).status_code == 201
    assert client.get("/api/questionnaire", headers=santa).json()["answers"] == 1
    assert client.get("/api/questionnaire", headers=elf).json()["answers"] is None


@pytest.mark.req("R1-44")
def test_refused_answer_keeps_count(app, client, as_role):
    before = len(workers(app))
    assert post(client, as_role("seasonal_elf"), years="x").status_code == 422
    assert post(client, as_role("seasonal_elf"), email="bad").status_code == 422
    assert len(workers(app)) == before
    assert client.get("/api/questionnaire", headers=as_role("santa")).json()["answers"] == 0


GETS = ["/api/roles", "/api/session", "/api/nav", "/api/halls", "/api/halls/1", "/api/stations/3",
        "/api/stations/3/positions", "/api/stations/3/cards/K-014", "/api/stations/3/cards/K-014/history",
        "/api/cards/waiting", "/api/requests", "/api/requests/options", "/api/stations/3/notes",
        "/api/stations/3/guide", "/api/report", "/api/questionnaire"]
ROLES = ["santa", "halls_administrator", "hall_responsible", "electronics_technician", "seasonal_elf"]


def keys(value):
    if isinstance(value, dict):
        for k, v in value.items():
            yield k
            yield from keys(v)
    elif isinstance(value, list):
        for v in value:
            yield from keys(v)


@pytest.mark.req("R1-45")
@pytest.mark.req("R1-42")
def test_no_response_contains_email_or_address(client, as_role):
    assert post(client, as_role("seasonal_elf"), email="secret.elf@npe.example").status_code == 201
    assert post(client, as_role("seasonal_elf"), contact_by="post", email=None, postal_address=ADDRESS).status_code == 201
    posted = client.post("/api/questionnaire", json=answer(email="third@npe.example"), headers=as_role("santa"))
    assert "third@npe.example" not in posted.text and "email" not in posted.json()
    for role in ROLES:
        headers = as_role(role)
        for path in GETS:
            response = client.get(path, headers=headers)
            if response.status_code != 200:
                continue
            text = response.text.lower()
            assert "secret.elf@npe.example" not in text and "elfvale 99" not in text, (role, path)
            assert not {"email", "postal_address", "contact_by"} & set(keys(response.json())), (role, path)


@pytest.mark.req("R1-45")
@pytest.mark.req("R1-19")
def test_readme_lists_questionnaire_fields_readers_retention():
    text = README.read_text(encoding="utf-8")
    stored = text.split("## Stored fields and readers", 1)[1].split("\n## ", 1)[0]
    row = next(line for line in stored.splitlines() if line.startswith("| `worker`"))
    for needle in ("experience_station_id", "years_experience", "language", "email", "postal_address",
                   "preferred_station_id", "nobody", "kept until a reseed", "no retention rule is set", "R1-52"):
        assert needle in row, needle
    assert any(line.startswith("| `position`") for line in stored.splitlines())
    logged = text.split("## What is logged", 1)[1].split("\n## ", 1)[0].lower()
    assert "email" in logged and "postal address" in logged


@pytest.mark.req("R1-27")
@pytest.mark.req("R1-52")
def test_questionnaire_makes_no_outbound_call(client, as_role, monkeypatch):
    calls = []

    def refuse(self, *args, **kwargs):
        calls.append(args)
        raise OSError("network is off in this test")

    monkeypatch.setattr(socket.socket, "connect", refuse)
    monkeypatch.setattr(socket.socket, "connect_ex", refuse)
    assert post(client, as_role("seasonal_elf")).status_code == 201
    assert calls == []


@pytest.mark.req("R1-29")
def test_questionnaire_logs_no_email_or_address(client, as_role, caplog):
    caplog.set_level(logging.DEBUG)
    post(client, as_role("seasonal_elf"), email="log.me@npe.example")
    post(client, as_role("seasonal_elf"), contact_by="post", email=None, postal_address=ADDRESS)
    post(client, as_role("seasonal_elf"), email="log.me@npe.example")
    text = caplog.text.lower()
    assert "log.me@npe.example" not in text and "elfvale" not in text and "main street" not in text


@pytest.mark.req("R1-34")
@pytest.mark.req("R1-44")
@pytest.mark.req("SG-11")
def test_report_has_no_questionnaire_or_returner_count(client, as_role):
    santa = as_role("santa")
    before = client.get("/api/report", headers=santa).json()
    assert post(client, as_role("seasonal_elf")).status_code == 201
    after = client.get("/api/report", headers=santa).json()
    assert json.dumps(before, sort_keys=True) == json.dumps(after, sort_keys=True)
    for key in keys(after):
        assert not any(word in key.lower() for word in ("answer", "questionnaire", "returner")), key


@pytest.mark.req("R1-45")
@pytest.mark.req("R1-18")
def test_readme_stored_fields_table_matches_the_models():
    from sqlmodel import SQLModel

    import server.models  # noqa: F401  (registers the tables)

    text = README.read_text(encoding="utf-8")
    stored = text.split("## Stored fields and readers", 1)[1].split("\n## ", 1)[0]
    rows = {}
    for line in stored.splitlines():
        if line.startswith("| `"):
            cells = [c.strip() for c in line.strip("|").split("|")]
            rows[cells[0].strip("`")] = cells[1]
    assert set(rows) == set(SQLModel.metadata.tables)
    for name, table in SQLModel.metadata.tables.items():
        for column in table.columns:
            assert "`%s`" % column.name in rows[name], (name, column.name)

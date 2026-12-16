import pytest
from sqlmodel import SQLModel

PICKER_ORDER = ["santa", "halls_administrator", "hall_responsible", "electronics_technician", "seasonal_elf"]


@pytest.mark.req("R1-38")
def test_roles_listed_in_picker_order(client):
    response = client.get("/api/roles")
    assert response.status_code == 200
    roles = response.json()
    assert [r["id"] for r in roles] == PICKER_ORDER
    for role in roles:
        assert set(role) == {"id", "label", "can"}
    assert roles[0]["can"] == "Superadmin: sees everything"
    assert roles[2]["label"] == "Electronics hall responsible"


def test_create_session_returns_token(client):
    response = client.post("/api/session", json={"role_id": "santa"})
    assert response.status_code == 200
    body = response.json()
    assert len(body["token"]) >= 32
    assert body["role"]["id"] == "santa"
    other = client.post("/api/session", json={"role_id": "santa"}).json()["token"]
    assert other != body["token"]


def test_unknown_role_404(client):
    response = client.post("/api/session", json={"role_id": "nobody"})
    assert response.status_code == 404
    assert response.json()["code"] == "ROLE_NOT_FOUND"


def test_missing_token_401(client):
    response = client.get("/api/session")
    assert response.status_code == 401
    assert response.json() == {"detail": "Pick a role first.", "code": "UNAUTHENTICATED"}


def test_invalid_token_401(client):
    response = client.get("/api/session", headers={"Authorization": "Bearer nope"})
    assert response.status_code == 401
    assert response.json()["code"] == "UNAUTHENTICATED"
    response = client.get("/api/session", headers={"Authorization": "Basic abc"})
    assert response.status_code == 401


def test_delete_session_invalidates_token(client, login):
    headers = login("santa")
    assert client.get("/api/session", headers=headers).status_code == 200
    assert client.delete("/api/session", headers=headers).status_code == 204
    assert client.get("/api/session", headers=headers).status_code == 401
    assert client.delete("/api/session", headers=headers).status_code == 401


@pytest.mark.req("R1-37")
@pytest.mark.req("R1-18")
def test_session_row_holds_only_token_and_role(client):
    columns = {c.name for c in SQLModel.metadata.tables["session"].columns}
    assert columns == {"token", "role_id"}


@pytest.mark.req("R1-39")
def test_logout_then_old_token_401(client, login):
    headers = login("hall_responsible")
    assert client.delete("/api/session", headers=headers).status_code == 204
    assert client.get("/api/session", headers=headers).status_code == 401
    assert client.delete("/api/session", headers=headers).status_code == 401


def test_me_returns_landing(client, login):
    me = client.get("/api/session", headers=login("hall_responsible")).json()
    assert me["landing"] == "/halls/1"
    assert me["hall_id"] == 1 and me["hall_name"] == "Electronics"
    assert "is_station_role" not in me
    me = client.get("/api/session", headers=login("electronics_technician")).json()
    assert me["landing"] == "/requests"
    assert me["hall_id"] is None and me["hall_name"] is None
    assert client.get("/api/session", headers=login("seasonal_elf")).json()["landing"] == "/questionnaire"
    for role_id in ("santa", "halls_administrator"):
        assert client.get("/api/session", headers=login(role_id)).json()["landing"] == "/halls"


def test_nav_counts_null_by_role(client, login):
    assert client.get("/api/nav").status_code == 401
    assert client.get("/api/nav", headers=login("santa")).json() == {"waiting_cards": 6, "open_requests": 4}
    assert client.get("/api/nav", headers=login("halls_administrator")).json() == {
        "waiting_cards": 6, "open_requests": None}
    assert client.get("/api/nav", headers=login("hall_responsible")).json() == {
        "waiting_cards": None, "open_requests": None}
    assert client.get("/api/nav", headers=login("electronics_technician")).json() == {
        "waiting_cards": None, "open_requests": 4}
    assert client.post("/api/session", json={"role_id": "shift_lead"}).status_code == 404

import pytest
from sqlmodel import SQLModel

from server.schemas import SessionCreate

ORDER = ["santa", "halls_administrator", "hall_responsible", "electronics_technician", "seasonal_elf"]
STATION_ROLES = ["setup_technician", "shift_lead", "quality_technician", "repair_technician", "intake_technician"]
ALL = {"santa", "halls_administrator", "hall_responsible", "electronics_technician", "seasonal_elf"}


@pytest.mark.req("R1-38")
def test_five_login_roles_in_picker_order(client):
    roles = client.get("/api/roles").json()
    assert [r["id"] for r in roles] == ORDER
    assert [(r["label"], r["can"]) for r in roles] == [
        ("Santa", "Superadmin: sees everything"),
        ("Halls administrator", "Sees halls and cards; selects elves for positions and removes them"),
        ("Electronics hall responsible",
         "Sees only the Electronics hall; fills its positions and keeps its station guides"),
        ("Electronics technician", "Changes boards and files board requests: sees only requests"),
        ("Seasonal elf", "Fills in the questionnaire before the season"),
    ]


@pytest.mark.req("R1-37")
@pytest.mark.req("R1-17")
def test_station_roles_cannot_log_in(client):
    for role_id in STATION_ROLES:
        response = client.post("/api/session", json={"role_id": role_id})
        assert response.status_code == 404 and response.json()["code"] == "ROLE_NOT_FOUND", role_id
    assert role_id not in [r["id"] for r in client.get("/api/roles").json()]


@pytest.mark.req("R1-38")
def test_landing_per_role(client, login):
    expected = {"santa": "/halls", "halls_administrator": "/halls", "hall_responsible": "/halls/1",
                "electronics_technician": "/requests", "seasonal_elf": "/questionnaire"}
    for role_id, landing in expected.items():
        body = client.post("/api/session", json={"role_id": role_id}).json()
        assert body["role"]["landing"] == landing
        assert client.get("/api/session", headers=login(role_id)).json()["landing"] == landing


@pytest.mark.req("R1-38")
def test_nav_per_role(client, as_role):
    shapes = {"santa": (6, 4), "halls_administrator": (6, None), "hall_responsible": (None, None),
              "electronics_technician": (None, 4), "seasonal_elf": (None, None)}
    for role_id, (waiting, requests) in shapes.items():
        assert client.get("/api/nav", headers=as_role(role_id)).json() == {
            "waiting_cards": waiting, "open_requests": requests}, role_id


READS = {  # name: (path, roles that get 200)
    "halls": ("/api/halls", {"santa", "halls_administrator"}),
    "hall1": ("/api/halls/1", {"santa", "halls_administrator", "hall_responsible"}),
    "hall2": ("/api/halls/2", {"santa", "halls_administrator"}),
    "station3": ("/api/stations/3", {"santa", "halls_administrator", "hall_responsible"}),
    "station11": ("/api/stations/11", {"santa", "halls_administrator"}),
    "card": ("/api/stations/3/cards/K-014", {"santa", "halls_administrator", "hall_responsible"}),
    "waiting": ("/api/cards/waiting", {"santa", "halls_administrator"}),
    "requests": ("/api/requests", {"santa", "electronics_technician"}),
    "notes": ("/api/stations/3/notes", {"santa", "halls_administrator", "hall_responsible"}),
    "report": ("/api/report", {"santa"}),
    "guide": ("/api/stations/3/guide", {"santa", "halls_administrator", "hall_responsible"}),
    "options": ("/api/requests/options", {"santa", "electronics_technician"}),
}


@pytest.mark.req("R1-38")
@pytest.mark.parametrize("name", sorted(READS))
@pytest.mark.parametrize("role_id", ORDER)
def test_role_matrix_reads(client, as_role, name, role_id):
    path, allowed = READS[name]
    response = client.get(path, headers=as_role(role_id))
    if role_id in allowed:
        assert response.status_code == 200, (name, role_id, response.text)
    else:
        assert response.status_code == 403 and response.json()["code"] == "FORBIDDEN_ROLE", (name, role_id)


@pytest.mark.req("R1-38")
def test_technician_sees_only_requests(client, as_role):
    headers = as_role("electronics_technician")
    for name, (path, allowed) in READS.items():
        expected = 200 if name in ("requests", "options") else 403
        assert client.get(path, headers=headers).status_code == expected, name
    assert client.get("/api/session", headers=headers).status_code == 200
    assert client.get("/api/nav", headers=headers).status_code == 200


@pytest.mark.req("R1-38")
def test_seasonal_elf_refused_everywhere(client, as_role):
    headers = as_role("seasonal_elf")
    for name, (path, _) in READS.items():
        assert client.get(path, headers=headers).status_code == 403, name
    assert client.get("/api/stations/3/cards/K-014/history", headers=headers).status_code == 403
    assert client.get("/api/stations/3/cards/K-014/print", headers=headers).status_code == 403
    assert client.get("/api/stations/3/guide/talk", headers=headers).status_code == 403
    assert client.get("/api/guide/questions/1", headers=headers).status_code == 403


@pytest.mark.req("R1-37")
def test_no_password_field(client):
    assert set(SessionCreate.model_fields) == {"role_id"}
    for table in SQLModel.metadata.tables.values():
        assert not any("password" in c.name for c in table.columns), table.name

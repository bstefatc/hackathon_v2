import ast
import logging
import re
import socket
import tomllib
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

BACKEND = Path(__file__).resolve().parents[1]
SERVER = BACKEND / "server"
README = BACKEND.parent / "README.md"


def _server_files():
    return sorted(SERVER.rglob("*.py"))


@pytest.mark.req("R1-27")
@pytest.mark.req("R1-35")
def test_no_outbound_network_during_operations(monkeypatch, tmp_path):
    from server.clock import FrozenClock
    from server.main import create_app
    from server.seed import seed_database

    from .conftest import FROZEN_NOW

    def refuse(self, *args, **kwargs):
        raise AssertionError("outbound network call attempted")

    monkeypatch.setattr(socket.socket, "connect", refuse)
    monkeypatch.setattr(socket.socket, "connect_ex", refuse)
    path = str(tmp_path / "offline.db")
    seed_database(path, FROZEN_NOW)
    app = create_app(path, clock=FrozenClock(FROZEN_NOW))
    with TestClient(app) as client:
        assert client.get("/api/health").status_code == 200
        assert client.get("/api/roles").status_code == 200
        token = client.post("/api/session", json={"role_id": "santa"}).json()["token"]
        headers = {"Authorization": "Bearer " + token}
        assert client.get("/api/session", headers=headers).status_code == 200
        assert client.get("/api/nav", headers=headers).status_code == 200
    app.state.engine.dispose()


@pytest.mark.req("R1-27")
def test_server_imports_no_http_client():
    banned = {"requests", "httpx", "aiohttp", "urllib3", "http.client", "urllib.request"}
    for file in _server_files():
        tree = ast.parse(file.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            names = []
            if isinstance(node, ast.Import):
                names = [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom) and node.module:
                names = [node.module] + [node.module + "." + a.name for a in node.names]
            for name in names:
                assert name not in banned and name.split(".")[0] not in {"requests", "httpx", "aiohttp"}, \
                    "%s imports %s" % (file.name, name)


@pytest.mark.req("R1-27")
def test_no_core_system_config_keys():
    core = re.compile(r"LISTA|FORGE|StockKeeper|Compass|ElfHR", re.I)
    for file in _server_files():
        if file.name == "seed_data.py":
            continue
        for line in file.read_text(encoding="utf-8").splitlines():
            if "environ" in line or "getenv" in line:
                assert not core.search(line), "%s reads a core-system setting: %s" % (file.name, line)


@pytest.mark.req("R1-29")
def test_access_log_disabled(client):
    client.get("/api/health")
    access = logging.getLogger("uvicorn.access")
    assert access.disabled is True
    assert access.propagate is False
    assert access.handlers == []


@pytest.mark.req("R1-29")
def test_unhandled_error_logs_no_token_or_body(app, caplog):
    async def boom():
        raise RuntimeError("boom")

    app.add_api_route("/api/_boom", boom, methods=["POST"])
    caplog.set_level(logging.DEBUG)
    with TestClient(app, raise_server_exceptions=False) as client:
        token = client.post("/api/session", json={"role_id": "santa"}).json()["token"]
        response = client.post("/api/_boom", json={"secret_body": "hunter2"},
                               headers={"Authorization": "Bearer " + token})
    assert response.status_code == 500
    assert response.json() == {"detail": "Something went wrong.", "code": "INTERNAL_ERROR"}
    text = caplog.text
    assert "RuntimeError" in text
    assert token not in text
    assert "hunter2" not in text
    assert "testclient" not in text


@pytest.mark.req("R1-29")
@pytest.mark.req("R1-30")
def test_readme_lists_stored_fields_and_logging():
    text = README.read_text(encoding="utf-8")
    assert "## Stored fields and readers" in text
    assert "## What is logged" in text
    stored = text.split("## Stored fields and readers", 1)[1].split("\n## ", 1)[0]
    for needle in ("session", "token", "role_id", "near_miss_note", "month", "guide_ask_count", "card_history"):
        assert needle in stored, needle
    logged = text.split("## What is logged", 1)[1].split("\n## ", 1)[0].lower()
    for needle in ("access log", "token", "request bod", "address"):
        assert needle in logged, needle


@pytest.mark.req("R1-28")
def test_readme_documents_local_run_only():
    text = README.read_text(encoding="utf-8")
    lower = text.lower()
    assert "uv run uvicorn server.main:app" in text
    assert "127.0.0.1" in text
    for word in ("deploy", "docker", "kubernetes", "cloud"):
        assert word not in lower, word


@pytest.mark.req("R1-36")
def test_backend_dependencies_are_pinned_open_source_only():
    data = tomllib.loads((BACKEND / "pyproject.toml").read_text(encoding="utf-8"))
    assert sorted(data["project"]["dependencies"]) == sorted([
        "fastapi==0.115.6", "uvicorn==0.34.0", "sqlmodel==0.0.22", "pydantic==2.10.4"])
    assert sorted(data["dependency-groups"]["dev"]) == sorted(["pytest==8.3.4", "httpx==0.28.1"])
    assert (BACKEND / "uv.lock").exists()


@pytest.mark.req("R1-38")
@pytest.mark.req("R1-40")
def test_readme_lists_five_login_roles():
    text = README.read_text(encoding="utf-8")
    demo = text.split("## Demo roles", 1)[1].split("\n## ", 1)[0]
    for label in ("Santa", "Halls administrator", "Electronics hall responsible", "Electronics technician",
                  "Seasonal elf"):
        assert "| %s |" % label in demo, label
    assert "no password" in demo.lower()

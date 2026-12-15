"""Draft by Codex, 15 December 2026. Not reviewed by the team.

Exercise the real CLI, loopback listener, SQLite files and PDF streams.
"""
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack, closing, contextmanager
from http.client import HTTPConnection
import json
from pathlib import Path
import re
from shutil import copyfile
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Event
import unittest
from unittest.mock import patch

from app import pdf_gen
from app.contracts import BLAME_FREE_FOOTER, ROLES, STOP_CARD_COPY
from app.db import BenchGuideDB
from app.pdf_gen import extract_pdf_text
from app.server import create_server

PKG_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = Path(__file__).resolve().parents[2]
TECH, LEAD, QUALITY, ADMIN = "setup_technician", "shift_lead", "quality_classifier", "hall_admin"


def revision(detail):
    return dict(steps=["Match the sample label."], pre_checks=detail["pre_checks"],
                change_note="Added sample label check", hollow_page_id=detail["hollow_page_id"],
                bench_run_confirmed=True, safety_copy_confirmed=True, hang_now=True)


class LiveHTTP(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Import the two CSVs once. Every test starts from a separate closed copy.
        directory = TemporaryDirectory()
        cls.addClassCleanup(directory.cleanup)
        cls.seed = Path(directory.name) / "seed.db"
        with closing(BenchGuideDB(cls.seed, REPO_ROOT / "sample_data")) as db:
            db.init_db()

    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "hall.db"
        copyfile(self.seed, self.path)
        self.servers = ExitStack()
        self.addCleanup(self.servers.close)
        self.port = None

    @contextmanager
    def running(self, hall="ELECTRONICS"):
        path = self.path if hall == "ELECTRONICS" else self.path.with_name("wood.db")
        cmd = [sys.executable, "-B", "-m", "app", "--port", "0", "--db", str(path),
               "--hall", hall, "--no-browser"]
        with subprocess.Popen(cmd, cwd=PKG_ROOT, stdout=subprocess.PIPE, text=True) as process:
            with ThreadPoolExecutor(max_workers=1) as reader:
                try:
                    banner = reader.submit(lambda: "".join(process.stdout.readline()
                                                           for _ in range(3))).result(timeout=20)
                    self.assertIn("Ctrl+C to stop", banner)
                    self.assertRegex(banner, r"http://127\.0\.0\.1:\d+/")
                    self.port = int(re.search(r":(\d+)/", banner)[1])
                    self.assertGreater(self.port, 0)
                    yield
                finally:
                    self.port = None
                    process.terminate()
                    process.wait(timeout=5)

    def request(self, path, body=None, role=None, status=200, **headers):
        if self.port is None:
            self.servers.enter_context(self.running())
        if role is not None:
            headers["X-Bench-Role"] = role
        if body is not None:
            headers["Content-Type"] = "application/json"
            if not isinstance(body, bytes):
                body = json.dumps(body).encode()
        with closing(HTTPConnection("127.0.0.1", self.port, timeout=10)) as client:
            client.request("GET" if body is None else "POST", path, body, headers)
            response = client.getresponse()
            data = response.read()
        self.assertEqual(response.status, status, (path, data[:160]))
        self.assertEqual(response.headers["X-Content-Type-Options"], "nosniff")
        self.assertEqual(response.headers["Cache-Control"], "no-store")
        self.assertEqual(int(response.headers["Content-Length"]), len(data))
        if status == 200 and path.startswith("/api/pdf/"):
            self.assertEqual(response.headers["Content-Type"], "application/pdf")
            self.assertTrue(data.startswith(b"%PDF-1.4") and data.rstrip().endswith(b"%%EOF"))
            return extract_pdf_text(data)
        if status == 200 and not path.startswith("/api/"):
            return response.headers, data
        self.assertEqual(response.headers["Content-Type"], "application/json; charset=utf-8")
        result = json.loads(data)
        if status != 200:
            self.assertEqual(set(result), {"error"})
            self.assertTrue(result["error"])
        return result

    def test_ui_files_csp_and_traversal(self):
        for name, mime in (("index.html", "text/html"), ("app.js", "text/javascript"),
                           ("icons.js", "text/javascript"), ("styles.css", "text/css")):
            headers, data = self.request("/static/" + name)
            self.assertEqual(data, (PKG_ROOT / "app" / "static" / name).read_bytes())
            self.assertEqual(headers.get_content_type(), mime)
            if name == "index.html":
                root_headers, root = self.request("/")
                self.assertEqual(root, data)
                for source in (headers, root_headers):
                    self.assertEqual(source["Content-Security-Policy"],
                                     "default-src 'self'; script-src 'self'; style-src 'self'; "
                                     "img-src 'self' data: blob:; object-src 'none'; connect-src 'self'; "
                                     "base-uri 'self'; frame-ancestors 'none'")
        for path in ("../db.py", "%2e%2e%2fschema.sql", "..%5Cserver.py",
                     "../static/app.js", "C:%5CWindows%5Cwin.ini", "missing.js", "app.js%00"):
            with self.subTest(path=path):
                self.request("/static/" + path, status=404)

    def test_demo_journey(self):
        # 1. Inspect conflicting references, link a page and bench-check a draft.
        state = self.request("/api/state")
        self.assertEqual(state["roles"], list(ROLES))
        self.assertEqual(state["counts"]["total_stations"], 10)
        self.assertEqual(self.request("/api/report")["s2_coverage"]["verified_current"]["value"], 5)
        found = self.request("/api/hollow?q=FORGE&label=no+live+owner&text_only=1&limit=3")
        self.assertEqual([p["page_id"] for p in found["items"]], ["HOL-90000", "HOL-90001", "HOL-90002"])
        self.assertEqual(found["items"][0]["competing_text_count"], 3)
        self.assertEqual(found["items"][0]["competing_details"][0]["last_edited"], "2021-12-21")
        linked = self.request("/api/stations/ST-05/link-hollow", {"hollow_page_id": "HOL-90001"}, TECH)
        self.assertIn("another version exists", linked["hollow_warnings"])
        self.assertFalse(linked["issuable"])
        live = self.request("/api/stations/ST-05/verify", revision(linked), TECH)
        self.assertEqual(live["active_rev_code"], "Rev A")
        self.assertEqual(live["verifier_role"], TECH)
        self.assertTrue(live["verified_date"])

        # 2. Compare actual text operands in the three downloaded PDFs.
        card = self.request("/api/pdf/card/ST-05")
        for text in ("ST-05 · Rev A", live["verified_date"], linked["safety_copy"],
                     "Match the sample label.", BLAME_FREE_FOOTER):
            self.assertIn(text, card)
        self.assertIn("First-Hour Walk", self.request("/api/pdf/walk"))
        strip = self.request("/api/pdf/strip")
        self.assertIn("Hall Change Strip", strip)
        self.assertIn("Added sample label check", strip)
        self.assertIn("Updated board rev D two-dot stamp check", strip)
        self.assertIn("Hang Stop Card", strip)

        # 3. Pull a safety card. The missing spare must not block free hooks.
        station = "/api/stations/ST-01"
        pulled = self.request(station + "/pull", {"reason": "Wrong label"}, LEAD)
        self.assertEqual(pulled["floor_status"], "STOP_PENDING")
        self.request("/api/pdf/card/ST-01", status=409)
        self.request(station + "/verify", revision(pulled), TECH, 400)
        hung = self.request(station + "/stop-card-hung", {}, LEAD)
        self.assertEqual(hung["floor_status"], "STOP_CARD")
        self.assertTrue(hung["open_withdrawal"]["stop_card_hung"])
        live = self.request(station + "/verify", revision(hung), TECH)
        self.assertTrue(live["issuable"])
        self.assertEqual(live["active_rev_code"], "Rev C")
        issue = live["open_withdrawal"]["pending_spares"][0]["issue_id"]
        logged = self.request(station + "/unrecovered-spare",
                              {"issue_id": issue, "reason": "SPARE_MISSING"}, LEAD)
        self.assertEqual(logged["floor_status"], "READY")
        self.assertEqual(logged["unrecovered_spares"][0]["issue_id"], issue)
        self.assertIn("Verify board stamp before soldering, except damaged carriers which go to setup lead.",
                      self.request("/api/pdf/card/ST-01"))

        # 4. October hold and unclassified station both block ordinary prints.
        hold = self.request("/api/stations/ST-04")
        self.assertIn("October", hold["open_withdrawal"]["reason"])
        for station in ("ST-04", "ST-09"):
            error = self.request("/api/pdf/card/" + station, status=409)
            self.assertIn("Printing blocked", error["error"])
        stop = self.request("/api/pdf/stop/ST-04", role=LEAD)
        self.assertIn("STOP CARD", stop)
        self.assertIn(STOP_CARD_COPY, stop)

        # 5. AF-R8 protects both the small counts and their complement.
        report = self.request("/api/report", role=ADMIN)
        self.assertEqual(report["s2_coverage"]["verified_current"]["display"], "Protected (< 5 rule)")
        for cell in [*report["s2_coverage"].values(), report["history_coverage"]]:
            self.assertTrue(cell["suppressed"])
            self.assertIsNone(cell["value"])
        for token in ("ST-01", "HOL-", LEAD, TECH, "Wrong label"):
            self.assertNotIn(token, json.dumps(report))

        # 6. Run the delivery guards, including the dropped-clause control.
        guards = self.request("/api/guardrails")
        self.assertTrue(guards["ok"])
        self.assertEqual(guards["violations"], [])
        self.assertEqual({c["gate"] for c in guards["checks"] if c["status"] == "PASS"},
                         {"AF-E2", "AF-E3", "AF-E4", "AF-E5", "AF-R2", "AF-R8", "AF-R9"})

    def test_roles_handover_and_reset(self):
        initial = self.request("/api/state")
        hook = self.request("/api/handover")["swap_hooks"][0]
        self.assertEqual(hook["station_id"], "ST-06")
        for path, body, role in (
            ("ST-09/classify", {"safety_class": "STANDARD"}, TECH),
            ("ST-05/link-hollow", {"hollow_page_id": None}, ADMIN),
            ("ST-05/verify", {}, LEAD),
            ("ST-01/pull", {"reason": "Check"}, QUALITY),
            ("ST-10/stop-card-hung", {}, ADMIN),
            ("ST-06/swap-hook", {"issue_id": hook["issue_id"]}, QUALITY),
            ("ST-06/unrecovered-spare", {"issue_id": "PI-06-S1", "reason": "SPARE_MISSING"}, QUALITY),
        ):
            with self.subTest(path=path):
                self.request("/api/stations/" + path, body, role, 403)
        self.assertEqual(self.request("/api/state"), initial)
        detail = self.request("/api/stations/ST-09/classify", {"safety_class": "STANDARD"}, QUALITY)
        self.assertEqual(detail["floor_status"], "NEEDS_VERIFY")
        self.assertEqual(hook["safety_class"], "STANDARD")
        self.request("/api/stations/ST-06/swap-hook", {"issue_id": hook["issue_id"]}, LEAD)
        self.assertEqual(self.request("/api/handover")["swap_hooks"], [])
        self.assertEqual(self.request("/api/reset", {}), initial)
        self.assertEqual(self.request("/api/state"), initial)

    def test_duty_vacancy_and_deputy(self):
        path = "/api/roles/shift_lead/duty"
        body = {"active": False, "deputy_active": False}
        self.request(path, body, TECH, 403)
        halted = self.request(path, body, ADMIN)
        self.assertFalse(any(s["issuable"] for s in halted["stations"]))
        self.request("/api/pdf/card/ST-01", status=409)
        self.request(path, dict(body, deputy_active=True), ADMIN)
        self.assertIn("ST-01", self.request("/api/pdf/card/ST-01"))

    def test_k4_breach_requires_authorized_role_and_safety_station(self):
        reason = {"reason": "Incorrect safety paper"}
        route = "/api/stations/ST-01/k4-breach"
        self.request(route, reason, TECH, 403)
        self.request(route, {"reason": " "}, ADMIN, 400)
        for station in ("ST-03", "ST-06", "ST-09"):
            self.request(f"/api/stations/{station}/k4-breach", reason, LEAD, 400)
        self.assertFalse(self.request("/api/state")["k4_halted"])
        state = self.request(route, reason, QUALITY)
        self.assertTrue(state["k4_halted"])
        self.assertEqual(state["k4_reasons"], [reason["reason"]])
        self.assertFalse(any(r["issuable"] for r in state["stations"]))
        self.request("/api/pdf/card/ST-03", status=409)
        self.assertIn("STOP CARD", self.request("/api/pdf/stop/ST-01"))

    def test_card_dispatch_rechecks_exact_edition_after_concurrent_commits(self):
        # Run the real handler in-process so the renderer can pause deterministically.
        for action in ("pull", "k4-breach", "vacancy", "replacement"):
            with self.subTest(action=action), closing(BenchGuideDB(":memory:")) as db:
                db.init_db()
                paused, release = Event(), Event()
                render = pdf_gen.render_bench_card_pdf

                def pause_old_card(detail):
                    data = render(detail)
                    if detail["active_edition"] == 2:
                        paused.set()
                        if not release.wait(10):
                            raise AssertionError("A concurrent update could not commit during rendering.")
                    return data

                with create_server(db, port=0) as server, ThreadPoolExecutor(max_workers=2) as workers:
                    self.port = server.server_port
                    serving = workers.submit(server.serve_forever, 0.02)
                    station = "/api/stations/ST-01"
                    try:
                        with patch.object(pdf_gen, "render_bench_card_pdf", pause_old_card):
                            download = workers.submit(self.request, "/api/pdf/card/ST-01", status=409)
                            try:
                                self.assertTrue(paused.wait(5))
                                if action == "vacancy":
                                    self.request("/api/roles/shift_lead/duty",
                                                 {"active": False, "deputy_active": False}, ADMIN)
                                elif action == "replacement":
                                    live = self.request(station + "/verify", revision(self.request(station)), TECH)
                                    for h in live["open_withdrawal"]["pending_hooks"]:
                                        live = self.request(station + "/swap-hook", {"issue_id": h["issue_id"]}, TECH)
                                    self.assertEqual(live["active_edition"], 3)
                                    self.assertTrue(live["issuable"])
                                else:
                                    self.request(station + "/" + action, {"reason": "Superseded"}, LEAD)
                            finally:
                                release.set()
                            error = download.result(timeout=5)
                            self.assertIn("Printing blocked", error["error"])
                    finally:
                        server.shutdown()
                        serving.result(timeout=5)
                        self.port = None

    def test_deferred_hanging_in_handover_uses_spot_or_issue_field(self):
        station = "/api/stations/ST-04"
        payload = dict(revision(self.request(station)), hang_now=False)
        verified = self.request(station + "/verify", payload, TECH)
        self.assertEqual(verified["floor_status"], "SWAP_NEEDED")
        hooks = [h for h in self.request("/api/handover")["swap_hooks"] if h["station_id"] == "ST-04"]
        self.assertEqual([h["status"] for h in hooks], ["EMPTY", "EMPTY"])
        self.request(station + "/swap-hook", {"spot": hooks[0]["spot"]}, LEAD, 403)
        first = self.request(station + "/swap-hook", {"spot": hooks[0]["spot"]}, TECH)
        self.assertEqual([h["status"] for h in first["hooks"]], ["CURRENT", "EMPTY"])
        final = self.request(station + "/swap-hook", {"issue_id": hooks[1]["spot"]}, TECH)
        self.assertEqual(final["floor_status"], "READY")
        self.assertIn("ST-04 · Rev B", self.request("/api/pdf/card/ST-04"))

    def test_unprintable_verification_never_reaches_ready(self):
        path = "/api/stations/ST-05"
        draft = self.request(path)
        for change in ({"steps": ["Read ≤ 5 Ω"]}, {"steps": ["W" * 40]}, {"change_note": "Ω"}):
            self.request(path + "/verify", dict(revision(draft), **change), TECH, 400)
            self.assertEqual(self.request(path), draft)
            self.request("/api/pdf/card/ST-05", status=409)

    def test_duplicate_host_or_origin_rejected_before_mutation(self):
        with self.running():
            host = f"127.0.0.1:{self.port}"
            for name, value in (("Host", host), ("Origin", "http://" + host)):
                with self.subTest(name=name), closing(HTTPConnection("127.0.0.1", self.port, timeout=5)) as client:
                    client.putrequest("POST", "/api/stations/ST-10/stop-card-hung")
                    if name == "Origin":
                        client.putheader("Origin", value)
                    # putrequest already includes the valid Host header.
                    client.putheader(name.lower(), value)
                    client.putheader("Content-Length", "2")
                    client.endheaders(b"{}")
                    response = client.getresponse()
                    self.assertEqual(response.status, 400)
                    self.assertIn("error", json.loads(response.read()))
            self.assertEqual(self.request("/api/stations/ST-10")["floor_status"], "STOP_PENDING")

    def test_hollow_filters_and_unlink(self):
        self.assertFalse(self.request("/api/hollow?q=HOL-00013")["items"])
        page = self.request("/api/hollow?q=HOL-00013&text_only=0")["items"][0]
        self.assertFalse(page["has_text"])
        results = self.request("/api/hollow?label=placeholder&limit=2")
        self.assertEqual(len(results["items"]), 2)
        self.assertTrue(all("placeholder" in p["labels"] for p in results["items"]))
        self.assertIsNone(self.request("/api/stations/ST-05/link-hollow", {"hollow_page_id": None})["hollow_page"])
        for query in ("limit=bad", "text_only=maybe"):
            self.request("/api/hollow?" + query, status=400)

    def test_invalid_requests_and_missing_routes(self):
        for data in (b"{", b"[]", b"null", b'{"x": NaN}', b'{"x":"\xff"}', b"[" * 1200):
            self.request("/api/reset", data, status=400)
        self.request("/api/reset", b"{}", status=400, **{"Content-Length": str(256 * 1024 + 1)})
        for role in ("", "unknown"):
            error = self.request("/api/state", role=role, status=400)
            self.assertNotIn("unknown", error["error"])
        self.request("/api/reset", {}, role="unknown", status=400)
        self.request("/api/reset", {}, Origin="null", status=403)
        self.request("/api/state", Host="not-local.invalid", status=403)
        for path in ("/api/no-route", "/api/stations/ST-99", "/api/pdf/card/ST-99", "/api/pdf/stop/ST-99"):
            self.request(path, status=404)
        self.request("/api/stations/ST-99/unrecovered-spare", {}, status=404)
        self.request("/api/stations/ST-05/no-action", {}, status=404)
        self.request("/api/stations/ST-05/link-hollow", {}, status=400)
        self.request("/api/stations/ST-05/verify", {}, status=400)

    def test_sqlite_conflict_does_not_expose_sql(self):
        with closing(sqlite3.connect(self.path)) as db:
            db.execute("""CREATE TRIGGER fail_update BEFORE UPDATE ON role_duty_state
                          BEGIN SELECT RAISE(ABORT, 'internal table detail'); END""")
        error = self.request("/api/roles/shift_lead/duty", {"active": False, "deputy_active": True}, ADMIN, 409)
        self.assertEqual(error["error"], "Action blocked by safety rule.")

    def test_identity_headers_are_not_persisted(self):
        with self.running():
            headers = {"X-Forwarded-For": "192.0.2.123", "X-Remote-User": "synthetic-test-user",
                       "Origin": f"http://127.0.0.1:{self.port}"}
            detail = self.request("/api/stations/ST-03/pull",
                                  {"reason": "Check label", "october_no_verifier": True},
                                  LEAD, **headers)
            self.assertEqual(detail["floor_status"], "SWAP_NEEDED")
            self.assertIn("October", detail["open_withdrawal"]["reason"])
        with closing(sqlite3.connect(self.path)) as db:
            stored = "\n".join(db.iterdump())
        for token in ("127.0.0.1", "192.0.2.123", "synthetic-test-user"):
            self.assertNotIn(token, stored)

    def test_af_r3_restart_and_separate_hall(self):
        with self.running():
            draft = self.request("/api/stations/ST-05")
            saved = self.request("/api/stations/ST-05/verify", revision(draft), TECH)
            self.assertEqual(saved["history_count"], 1)
        with self.running("WOODCRAFT"):
            state = self.request("/api/state")
            self.assertEqual(state["hall"]["code"], "WOODCRAFT")
            self.request("/api/stations/ST-05", status=404)
            small = self.request("/api/report")
            self.assertIsNone(small["total_stations"])
            self.assertEqual(small["s2_coverage"]["verified_current"]["display"], "Protected (small unit)")
            self.assertIn("Woodcraft Hall", self.request("/api/pdf/strip"))
        with self.running():
            self.assertEqual(self.request("/api/stations/ST-05"), saved)
            self.assertIn("ST-05 · Rev A", self.request("/api/pdf/card/ST-05"))

    def test_g2_bind_and_runtime_egress(self):
        with closing(BenchGuideDB(self.path)) as db:
            for host in ("0.0.0.0", "localhost", "::1", ""):
                with self.assertRaisesRegex(ValueError, r"^Loopback bind only: host must be 127\.0\.0\.1$"):
                    create_server(db, host=host, port=0)
            with create_server(db, port=0) as server:
                self.assertEqual(server.socket.getsockname(), ("127.0.0.1", server.server_port))

        # Use a child because audit hooks cannot be removed. Probe the real CLI
        # at the point it starts serving. Even the canaries stay on loopback.
        probe = """
import runpy, socket, sys
from http.server import ThreadingHTTPServer

def probe(server):
    with socket.socket() as tcp, socket.socket(type=socket.SOCK_DGRAM) as udp:
        for attempt in (lambda: tcp.connect(server.server_address),
                        lambda: udp.sendto(b'test', server.server_address),
                        lambda: socket.getaddrinfo('127.0.0.1', server.server_port)):
            try:
                attempt()
            except PermissionError as exc:
                if 'Bench Guide' not in str(exc):
                    raise
            else:
                raise AssertionError('Outbound operation was allowed')
    print('All probes blocked')

ThreadingHTTPServer.serve_forever = probe
runpy.run_module('app', run_name='__main__')
"""
        result = subprocess.run([sys.executable, "-B", "-c", probe, "--port", "0", "--no-browser",
                                 "--db", str(self.path)], cwd=PKG_ROOT, capture_output=True, text=True, timeout=20)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("All probes blocked", result.stdout)

"""Draft by Codex, 15 December 2026. Not reviewed by the team.

Loopback HTTP adapter for one synthetic hall. The caller owns the database.
"""
from __future__ import annotations

import json
import sqlite3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlsplit

from . import pdf_gen
from .contracts import DEFAULT_HOST, DEFAULT_PORT, ROLES, VALID_ROLE_IDS
from .db import BenchGuideDB
from .guardrails import run_all_guardrails

APP_DIR = Path(__file__).resolve().parent
STATIC_DIR = APP_DIR / "static"
MAX_BODY = 256 * 1024
CSP = (
    "default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data: blob:; "
    "object-src 'none'; connect-src 'self'; base-uri 'self'; frame-ancestors 'none'"
)
ASSET_TYPES = {".html": "text/html", ".css": "text/css", ".js": "text/javascript"}


class _HallServer(ThreadingHTTPServer):
    # Drain handlers before the CLI closes their shared connection.
    daemon_threads = False

    def server_bind(self):
        # HTTPServer normally performs a reverse DNS lookup for server_name.
        self.socket.bind(self.server_address)
        self.server_address = self.socket.getsockname()
        self.server_name, self.server_port = self.server_address


def create_server(db: BenchGuideDB, host=DEFAULT_HOST, port=DEFAULT_PORT) -> ThreadingHTTPServer:
    if host != "127.0.0.1":
        raise ValueError("Loopback bind only: host must be 127.0.0.1")
    server = _HallServer((host, port), _Handler)
    server.db = db
    return server


def _invalid_constant(value):
    raise ValueError("Invalid JSON number.")


class _Handler(BaseHTTPRequestHandler):
    timeout = 10

    def log_message(self, *args):
        # No access log, request paths, client addresses or identity headers.
        pass

    def _send(self, code, content_type, body):
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Cache-Control", "no-store")
        if content_type.startswith("text/html"):
            self.send_header("Content-Security-Policy", CSP)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def _json(self, value, code=200):
        self._send(code, "application/json; charset=utf-8", json.dumps(value).encode("utf-8"))

    def send_error(self, code, message=None, explain=None):
        self._json({"error": message or "Request failed."}, code)

    def _asset(self, parts):
        if any(p in ("", ".", "..") or any(c in p for c in "\\:\x00") for p in parts):
            return self.send_error(404, "File not found.")
        try:
            path = STATIC_DIR.joinpath(*parts).resolve(strict=True)
            if not path.is_relative_to(STATIC_DIR) or not path.is_file() or path.suffix not in ASSET_TYPES:
                return self.send_error(404, "File not found.")
            data = path.read_bytes()
        except (OSError, RuntimeError, ValueError):
            return self.send_error(404, "File not found.")
        self._send(200, ASSET_TYPES[path.suffix] + "; charset=utf-8", data)

    def _body(self):
        sizes = self.headers.get_all("Content-Length", [])
        if ("Transfer-Encoding" in self.headers or len(sizes) != 1
                or not sizes[0].isascii() or not sizes[0].isdigit() or len(sizes[0]) > 9):
            raise ValueError("Provide one valid Content-Length.")
        size = int(sizes[0])
        if size > MAX_BODY:
            raise ValueError("Request exceeds 256 KiB.")
        try:
            raw = self.rfile.read(size)
            data = json.loads(raw.decode("utf-8"), parse_constant=_invalid_constant)
        except (ValueError, RecursionError, TimeoutError):
            raise ValueError("Send valid UTF-8 JSON.") from None
        if len(raw) != size or not isinstance(data, dict):
            raise ValueError("Send one complete JSON object.")
        return data

    def _dispatch(self):
        try:
            # A foreign web page must not be able to drive the local demo.
            port = self.server.server_port
            hosts = {f"{name}:{port}" for name in (DEFAULT_HOST, "localhost")}
            if port == 80:
                hosts.update((DEFAULT_HOST, "localhost"))
            if len(self.headers.get_all("Host", [])) > 1 or len(self.headers.get_all("Origin", [])) > 1:
                raise ValueError("Duplicate Host or Origin header.")
            host = self.headers.get("Host")
            origin = self.headers.get("Origin")
            if (host not in hosts or (origin is not None and origin != "http://" + host)
                    or self.headers.get("Sec-Fetch-Site") == "cross-site"):
                raise PermissionError("Use the local Bench Guide address.")
            roles = self.headers.get_all("X-Bench-Role", ["setup_technician"])
            if len(roles) != 1 or roles[0] not in VALID_ROLE_IDS:
                raise ValueError("Choose a known Bench Guide role.")
            url = urlsplit(self.path)
            if url.scheme or url.netloc or not url.path.startswith("/"):
                return self.send_error(404, "Route not found.")
            parts = unquote(url.path[1:], errors="strict").split("/")
            if self.command == "GET":
                self._get(parts, url.query)
            else:
                self._post(parts, roles[0], self._body())
        except PermissionError as exc:
            self.send_error(403, str(exc))
        except KeyError as exc:
            self.send_error(404, str(exc))
        except sqlite3.DatabaseError:
            self.send_error(409, "Action blocked by safety rule.")
        except ValueError as exc:
            if isinstance(exc.__cause__, sqlite3.DatabaseError):
                self.send_error(409, "Action blocked by safety rule.")
            elif str(exc) == "Station not found in this hall.":
                self.send_error(404, str(exc))
            elif isinstance(exc, UnicodeError):
                self.send_error(400, "Invalid text encoding.")
            else:
                self.send_error(409 if str(exc).startswith("Printing blocked") else 400, str(exc))

    do_GET = do_POST = _dispatch

    def _state(self):
        return {**self.server.db.get_state_summary(), "roles": list(ROLES)}

    def _get(self, parts, query):
        db = self.server.db
        match parts:
            case [""]:
                return self._asset(["index.html"])
            case ["static", *files]:
                return self._asset(files)
            case ["api", "state"]:
                result = self._state()
            case ["api", "stations", station]:
                result = db.get_station_detail(station)
            case ["api", "handover"]:
                result = db.get_handover_view()
            case ["api", "report"]:
                result = db.get_weekly_report()
            case ["api", "guardrails"]:
                result = run_all_guardrails(APP_DIR, APP_DIR / "schema.sql")
            case ["api", "hollow"]:
                params = {k: v[-1] for k, v in parse_qs(query, max_num_fields=16).items()}
                text_only = params.get("text_only", "1").lower()
                limit = params.get("limit", "60")
                if text_only not in ("1", "0", "true", "false") or not limit.isdecimal() or len(limit) > 9:
                    raise ValueError("Use 1 or 0 for text_only and a nonnegative integer limit.")
                result = db.search_hollow(params.get("q", ""), params.get("label", ""),
                                          text_only in ("1", "true"), int(limit))
            case ["api", "pdf", "card", station]:
                result = db.render_issuable_bench_card_pdf(station, pdf_gen.render_bench_card_pdf)
            case ["api", "pdf", "stop", station]:
                result = pdf_gen.render_stop_card_pdf(db.get_station_detail(station))
            case ["api", "pdf", "walk"]:
                result = pdf_gen.render_first_hour_walk_pdf(db.get_first_hour_walk_data())
            case ["api", "pdf", "strip"]:
                result = pdf_gen.render_change_strip_pdf(db.get_change_strip_data())
            case _:
                return self.send_error(404, "Route not found.")
        if isinstance(result, bytes):
            return self._send(200, "application/pdf", result)
        self._json(result)

    def _post(self, parts, role, body):
        db = self.server.db
        match parts:
            case ["api", "reset"]:
                db.reset_demo()
                result = self._state()
            case ["api", "roles", target, "duty"]:
                result = db.set_role_duty_state(target, body.get("active"), body.get("deputy_active"), role)
            case ["api", "stations", station, action]:
                # Some mutations validate only the issue, so check the station too.
                db.get_station_detail(station)
                issue = body.get("issue_id")
                if action == "swap-hook" and issue is None:
                    issue = body.get("spot")
                if action in ("swap-hook", "unrecovered-spare") and not isinstance(issue, str):
                    raise ValueError("Choose a print issue.")
                match action:
                    case "classify":
                        result = db.classify_station(station, body.get("safety_class"), role)
                    case "link-hollow":
                        if "hollow_page_id" not in body:
                            raise ValueError("Provide a Hollow page ID or null to remove the link.")
                        result = db.link_hollow_page(station, body["hollow_page_id"], role)
                    case "verify":
                        result = db.author_and_verify_revision(station, role, body)
                    case "pull":
                        result = db.pull_card(station, role, body.get("reason"),
                                              body.get("october_no_verifier", False))
                    case "k4-breach":
                        result = db.record_safety_breach_k4(station, body.get("reason"), role)
                    case "stop-card-hung":
                        result = db.confirm_stop_card_hung(station, role)
                    case "swap-hook":
                        result = db.confirm_hook_swapped(station, issue, role)
                    case "unrecovered-spare":
                        result = db.log_unrecovered_spare(station, issue, body.get("reason"), role)
                    case _:
                        return self.send_error(404, "Route not found.")
            case _:
                return self.send_error(404, "Route not found.")
        self._json(result)

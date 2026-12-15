"""Draft by Codex, 15 December 2026. Not reviewed by the team."""
import argparse
from contextlib import closing
from pathlib import Path
import sqlite3
import sys
import webbrowser

from .contracts import DEFAULT_PORT
from .db import BenchGuideDB
from .server import APP_DIR, create_server

PKG_ROOT = APP_DIR.parent
ROOT = PKG_ROOT.parent if (PKG_ROOT.parent / "sample_data").is_dir() else PKG_ROOT


def _deny_egress(event, args):
    # CPython audit events cover outbound connections, datagrams and DNS.
    # Accepted connections can still receive requests and send HTTP responses.
    if event in {"socket.connect", "socket.sendto", "socket.sendmsg", "socket.getaddrinfo",
                 "socket.gethostbyname", "socket.gethostbyaddr", "socket.getnameinfo"}:
        raise PermissionError("Bench Guide does not initiate network connections.")


def main():
    parser = argparse.ArgumentParser(description="Run a synthetic Bench Guide hall on loopback.")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT, help="HTTP port (0 picks a free port)")
    parser.add_argument("--db", type=Path, help="Path to this hall's SQLite database")
    parser.add_argument("--hall", choices=("ELECTRONICS", "WOODCRAFT"), default="ELECTRONICS")
    parser.add_argument("--no-browser", action="store_true", help="Print the URL without opening it")
    args = parser.parse_args()
    if not 0 <= args.port <= 65535:
        parser.error("Choose a port between 0 and 65535.")
    path = args.db or ROOT / ".bench_guide_data" / (args.hall.lower() + ".db")
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with closing(BenchGuideDB(path, ROOT / "sample_data", args.hall)) as db:
            db.init_db()
            with create_server(db, port=args.port) as server:
                url = "http://127.0.0.1" + f":{server.server_port}/"
                print(f"Bench Guide | {args.hall.title()} Hall | Synthetic demo\n"
                      f"Open {url}\nCtrl+C to stop", flush=True)
                if not args.no_browser:
                    webbrowser.open(url)
                server.serve_forever()
    except KeyboardInterrupt:
        print("\nBench Guide stopped.")
    except (OSError, sqlite3.Error, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    # Keep this process-wide restriction out of importers and test runners.
    sys.addaudithook(_deny_egress)
    main()

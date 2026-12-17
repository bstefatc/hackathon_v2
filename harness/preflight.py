"""Check the toolchain and ports before a run starts.

Stdlib only, Python 3.9-safe (runs under the system python3).

    python3 harness/preflight.py

It checks what the app and its tests need: uv, Node 20+, npm and lsof on PATH, Python 3.12 for uv,
Playwright Chromium, and that the default ports are free. The environment goes to stdout as Markdown
(/entry saves it as output/logs/env.md, which agents read instead of probing), problems to stderr.
A missing Python or Chromium can be downloaded when it is needed, so it is a warning; anything else
is a failure.

Exit codes: 0 ready (warnings included), 1 something is missing, too old or in the way.
The `Started:` line it prints is the run's start time, which harness/budget.py reads at close.
"""
import glob
import os
import re
import shutil
import socket
import subprocess
import sys
import time

PYTHON = "3.12"        # app/backend/.python-version pins the same
PORTS = (8000, 5173)   # API and Vite dev server


def version(cmd):
    try:
        out = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                             text=True, timeout=60).stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        return ""
    return out.splitlines()[0] if out else ""


def port_busy(port):
    for family, host in ((socket.AF_INET, "127.0.0.1"), (socket.AF_INET6, "::1")):
        try:
            with socket.socket(family, socket.SOCK_STREAM) as s:
                s.settimeout(0.3)
                if s.connect_ex((host, port)) == 0:
                    return True
        except OSError:
            continue
    return False


def main():
    errors, warnings, rows = [], [], []

    for tool in ("uv", "node", "npm", "lsof"):
        path = shutil.which(tool)
        if not path:
            errors.append("`{}` not found on PATH".format(tool))
            rows.append((tool, "missing", ""))
            continue
        ver = "" if tool == "lsof" else version([tool, "--version"])
        rows.append((tool, ver or "found", path))
        if tool == "node":
            m = re.search(r"v(\d+)", ver)
            if not m or int(m.group(1)) < 20:
                errors.append("Node {} found; Node 20+ is required".format(ver or "?"))

    if shutil.which("uv"):
        py = version(["uv", "python", "find", PYTHON])
        if py and "error" not in py.lower():
            rows.append(("python (uv)", PYTHON, py))
        else:
            warnings.append("no Python {0} installed for uv; uv downloads it on first use "
                            "(needs network), or run `uv python install {0}`".format(PYTHON))
            rows.append(("python (uv)", PYTHON + " not installed yet", ""))

    browsers = os.environ.get("PLAYWRIGHT_BROWSERS_PATH") or os.path.expanduser(
        "~/Library/Caches/ms-playwright" if sys.platform == "darwin" else "~/.cache/ms-playwright")
    chromium = sorted(glob.glob(os.path.join(browsers, "chromium*")))
    if chromium:
        rows.append(("Playwright Chromium", ", ".join(os.path.basename(c) for c in chromium), browsers))
    else:
        warnings.append("no Playwright Chromium in {}; before any browser test, "
                        "run `npx playwright install chromium` (needs network)".format(browsers))
        rows.append(("Playwright Chromium", "not installed yet", browsers))

    for port in PORTS:
        busy = port_busy(port)
        rows.append(("port {}".format(port), "BUSY" if busy else "free", ""))
        if busy:
            errors.append("port {} is in use; stop whatever listens there (`lsof -ti:{}`)".format(port, port))

    print("# Environment (harness/preflight.py)\n")
    print("Toolchain facts for this run. Agents read this file instead of probing tools.\n")
    print("Started: {}\n".format(time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())))
    print("| Item | Version / state | Path |\n| --- | --- | --- |")
    for name, ver, path in rows:
        print("| {} | {} | {} |".format(name, ver, path))
    for w in warnings:
        print("\n- Warning: {}".format(w))
    for w in warnings:
        sys.stderr.write("preflight warning: {}\n".format(w))
    for e in errors:
        sys.stderr.write("preflight FAILED: {}\n".format(e))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

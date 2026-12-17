"""CLI contract of harness/preflight.py. Run from the repo root:

    python3 -m unittest discover -s harness/tests

The tools on PATH are stand-ins that answer `--version` as the real ones do.
"""
import os
import re
import socket
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from workspace import Workspace  # noqa: E402

TOOL = '#!{python}\nprint({answer!r})\n'


def listening(port):
    """True when something on this machine already answers on the port, over IPv4 or IPv6."""
    try:
        socket.create_connection(("localhost", port), timeout=0.3).close()  # tries every address of localhost
        return True
    except OSError:
        return False


class PreflightContract(unittest.TestCase):
    def setUp(self):
        self.ws = Workspace()
        self.addCleanup(self.ws.close)
        self.tool("node", "v24.1.0")
        self.tool("npm", "11.0.0")
        self.tool("lsof", "")
        self.tool("uv", "/opt/python3.12/bin/python3.12")
        self.ws.write("browsers/chromium-1148/INSTALLATION_COMPLETE", "")

    def tool(self, name, answer):
        self.ws.write_bin("bin/" + name, TOOL, answer=answer)

    def preflight(self):
        """Run with only the stand-in tools on PATH; returns (result, failures not about a busy port)."""
        result = self.ws.run("preflight.py", env={
            "PATH": self.ws.path("bin"), "PLAYWRIGHT_BROWSERS_PATH": self.ws.path("browsers")})
        failures = re.findall(r"^preflight FAILED: (.*)$", result.err, re.M)
        return result, [f for f in failures if not re.match(r"port \d+ is in use", f)]

    def test_project_prerequisites_are_enough(self):
        result, failures = self.preflight()
        self.assertEqual(failures, [], result)
        self.assertNotIn("preflight warning", result.err)
        self.assertEqual(re.findall(r"^\| ([^|]+) \|", result.out, re.M),
                         ["Item", "---", "uv", "node", "npm", "lsof", "python (uv)", "Playwright Chromium", "port 8000", "port 5173"])
        self.assertRegex(result.out, r"(?m)^Started: \d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ$")
        self.assertNotRegex((result.out + result.err).lower(), "claude|skeleton|init")
        if not listening(8000) and not listening(5173):
            self.assertEqual((result.code, result.err), (0, ""), result)

    def test_missing_tool_fails(self):
        for name in ("uv", "npm", "lsof"):
            self.ws.remove("bin/" + name)
        result, failures = self.preflight()
        self.assertEqual((result.code, failures), (1, ["`{}` not found on PATH".format(n) for n in ("uv", "npm", "lsof")]))
        self.assertIn("| uv | missing |", result.out)

    def test_old_node_fails(self):
        self.tool("node", "v18.20.0")
        result, failures = self.preflight()
        self.assertEqual((result.code, failures), (1, ["Node v18.20.0 found; Node 20+ is required"]))

    def test_busy_port_fails(self):
        with socket.socket() as sock:
            sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            try:
                sock.bind(("127.0.0.1", 8000))
                sock.listen()
            except OSError:
                pass  # busy already: the same case
            result, _ = self.preflight()
        self.assertEqual(result.code, 1)
        self.assertIn("preflight FAILED: port 8000 is in use; stop whatever listens there (`lsof -ti:8000`)\n", result.err)
        self.assertIn("| port 8000 | BUSY |", result.out)

    def test_what_can_be_downloaded_later_is_a_warning(self):
        self.tool("uv", "error: No interpreter found for Python 3.12")
        self.ws.remove("browsers/chromium-1148/INSTALLATION_COMPLETE")
        os.rmdir(self.ws.path("browsers/chromium-1148"))
        result, failures = self.preflight()
        self.assertEqual(failures, [])
        self.assertIn("preflight warning: no Python 3.12 installed for uv", result.err)
        self.assertIn("run `npx playwright install chromium`", result.err)


if __name__ == "__main__":
    unittest.main()

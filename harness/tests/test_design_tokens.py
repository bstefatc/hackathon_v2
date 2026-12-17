"""CLI contract of harness/design_tokens.py. Run from the repo root:

    python3 -m unittest discover -s harness/tests
"""
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from workspace import Workspace  # noqa: E402

PROTOTYPE = "docs/prototype/app/index.html"
TOKENS_JSON = "output/spec/tokens.json"
TOKENS_CSS = "output/spec/tokens.css"
APP_TOKENS = "app/frontend/src/styles/tokens.css"


class DesignTokensContract(unittest.TestCase):
    def setUp(self):
        self.ws = Workspace()
        self.addCleanup(self.ws.close)

    def prototype(self):
        self.ws.write(PROTOTYPE, "<style>:root { --ink: #111; --paper: #fff; }\n:root { --ink: #222; }</style>")

    def assertRun(self, command, code, line_start):
        result = self.ws.run("design_tokens.py", command)
        self.assertEqual(result.code, code, result)
        self.assertTrue(result.out.startswith("design_tokens: " + line_start), result)
        self.assertEqual(result.out.count("\n"), 1, result)
        return result

    def test_no_prototype_is_skipped(self):
        for app in (False, True):
            if app:
                self.ws.write("app/frontend/src/index.css", ":root { --background: 0 0% 100%; }")
            self.assertRun("extract", 0, "SKIPPED | no prototype (docs/prototype/app/index.html not found)")
            self.assertRun("check", 0, "SKIPPED | no prototype")
            self.assertFalse(self.ws.exists("output"))

    def test_app_with_its_own_theme_is_skipped(self):
        self.prototype()
        self.ws.write("app/frontend/src/index.css", ":root { --background: 0 0% 100%; }")
        self.assertRun("extract", 0, "SKIPPED | app/ has its own theme")
        self.assertRun("check", 0, "SKIPPED | app/ has its own theme")
        self.assertFalse(self.ws.exists(TOKENS_JSON))

    def test_fresh_bootstrap_extracts_and_enforces(self):
        self.prototype()
        self.ws.write("app/.DS_Store", "")  # still an empty app
        self.assertRun("extract", 0, "2 tokens written")
        self.assertEqual(json.loads(self.ws.read(TOKENS_JSON))["tokens"], {"--ink": "#222", "--paper": "#fff"})

        self.ws.write("app/frontend/src/index.css", ":root { --background: 0 0% 100%; }")
        self.assertIn("--ink, --paper", self.assertRun("check", 1, "FAILED | ").out)

        self.ws.write(APP_TOKENS, self.ws.read(TOKENS_CSS))
        self.assertRun("check", 0, "PASSED | 2 prototype tokens")

        self.ws.write(APP_TOKENS, self.ws.read(TOKENS_CSS).replace("#222", "#333"))
        self.assertIn("--ink is #333 in the app, #222 in the prototype", self.assertRun("check", 1, "FAILED | ").out)

    def test_app_that_adopted_the_tokens_is_checked_and_extracted_again(self):
        self.prototype()
        self.ws.write(APP_TOKENS, ":root { --ink: #111; --paper: #fff; }")
        self.assertIn("--ink is #111 in the app, #222 in the prototype", self.assertRun("check", 1, "FAILED | ").out)
        self.assertRun("extract", 0, "2 tokens written")
        self.assertRun("check", 1, "FAILED | ")

    def test_unknown_command_cannot_run(self):
        self.assertEqual(self.ws.run("design_tokens.py").code, 2)


if __name__ == "__main__":
    unittest.main()

"""Draft prototype tests by Codex, 15 December 2026. Not reviewed by the team."""
import hashlib
import json
import re
import subprocess
import sys
import unittest
from contextlib import closing
from pathlib import Path
from unittest.mock import patch

from app import guardrails as guards
from app.contracts import BLAME_FREE_FOOTER, STOP_CARD_COPY
from app.db import BenchGuideDB
from app.pdf_gen import (
    extract_pdf_text,
    render_bench_card_pdf,
    render_change_strip_pdf,
    render_first_hour_walk_pdf,
    render_stop_card_pdf,
)


APP = Path(__file__).resolve().parents[1] / "app"
SCHEMA = APP / "schema.sql"
APPROVED = "Verify board stamp before soldering, except damaged carriers which go to setup lead."
STATUS_LABELS = {
    "READY": "Current", "STOP_CARD": "STOP CARD", "STOP_PENDING": "Hang Stop Card",
    "SWAP_NEEDED": "Swap Paper", "NEEDS_VERIFY": "Needs Check", "UNCLASSIFIED": "Needs Safety Class",
}
STATION = {
    "station_id": "ST-07", "name": "Soldering Bench", "area": "Bench Row A",
    "safety_class": "SAFETY", "issuable": True, "active_rev_code": "Rev C",
    "floor_status": "READY", "verified_date": "2026-12-10", "print_date": "2026-12-15",
    "verifier_role": "setup_technician", "call_role": "shift_lead", "safety_copy": APPROVED,
    "pre_checks": ["Iron tip clean and wet sponge ready", "Fume hood ON and green light lit",
                   "Board stamp matches tray label"],
    "steps": ["Match board stamp dots against tray label.", "Place connector with key facing left.",
              "Solder pins and inspect joints against golden sample."],
    "owner": "PERSONAL_SENTINEL",
}
WALK = {
    "hall_name": "Electronics Hall", "spots": ["Tool rack by the door", "First aid at the desk"],
    "contacts": [{"role": "shift_lead", "location": "Front desk", "owner": "PERSONAL_SENTINEL"}],
    "name": "PERSONAL_SENTINEL",
}
STRIP = {
    "hall_name": "Electronics Hall", "changes": ["New carrier labels", "Second spare tray"],
    "stations": [dict(STATION, station_id=f"ST-{n:02d}", floor_status="SWAP_NEEDED",
                      safety_class="UNCLASSIFIED" if n == 10 else "SAFETY")
                 for n in range(1, 11)],
}


class PDFTests(unittest.TestCase):
    def assert_page(self, pdf, size):
        self.assertTrue(pdf.startswith(b"%PDF-1.4\n"))
        self.assertTrue(pdf.rstrip().endswith(b"%%EOF"))
        self.assertIn(b"/MediaBox [0 0 " + size + b"]", pdf)
        self.assertEqual(pdf.count(b"/Type /Page "), 1)
        xref = int(re.search(rb"startxref\n(\d+)\n%%EOF", pdf)[1])
        lines = pdf[xref:].splitlines()
        self.assertEqual(lines[0], b"xref")
        count = int(lines[1].split()[1])
        self.assertEqual(lines[2], b"0000000000 65535 f ")
        for n in range(1, count):
            entry = lines[n + 2]
            self.assertRegex(entry, rb"^\d{10} 00000 n $")
            self.assertTrue(pdf.startswith(f"{n} 0 obj\n".encode(), int(entry[:10])))
        self.assertEqual(lines[count + 2], b"trailer")
        stream = re.search(rb"/Length (\d+) >>\nstream\n", pdf)
        self.assertTrue(pdf.startswith(b"endstream", stream.end() + int(stream[1])))
        self.assertNotIn(b"/Filter", pdf)
        self.assertNotIn("PERSONAL_SENTINEL", extract_pdf_text(pdf))

    def test_all_formats_xref_and_repeatability(self):
        for render, data, size in (
            (render_bench_card_pdf, STATION, b"298 420"),
            (render_stop_card_pdf, STATION, b"298 420"),
            (render_first_hour_walk_pdf, WALK, b"595 842"),
            (render_change_strip_pdf, STRIP, b"595 842"),
        ):
            with self.subTest(renderer=render.__name__):
                pdf = render(data)
                self.assert_page(pdf, size)
                self.assertTrue(extract_pdf_text(pdf).endswith("SYNTHETIC DEMO · INVENTED SAFETY CLASS"))
                self.assertEqual(pdf, render(data))

    def test_unsupported_symbols_block_all_card_text(self):
        message = "Unsupported symbol in print text. Use plain characters such as <= or Ohm."
        for bad in ("Read ≤ 5 Ω", "5 Ω", "−5"):
            for field in ("steps", "pre_checks", "safety_copy", "change_note"):
                with self.subTest(field=field, bad=bad), self.assertRaises(ValueError) as raised:
                    if field == "change_note":
                        render_change_strip_pdf(dict(STRIP, changes=[{"change_note": bad}]))
                    else:
                        render_bench_card_pdf(dict(STATION, **{field: bad if field == "safety_copy" else [bad]}))
                self.assertEqual(str(raised.exception), message)

    def test_a6_legibility_floor_and_overflow(self):
        # 28 Helvetica W glyphs fit the 239 pt column at 9 pt. A 29th would require 8.5 pt.
        pdf = render_bench_card_pdf(dict(STATION, steps=["W" * 28]))
        self.assertEqual(min(map(float, re.findall(rb"/F\d ([\d.]+) Tf", pdf))), 9)
        self.assertEqual(pdf.count(b"10.5 10.5 re S"), len(STATION["pre_checks"]))
        footer = next(line for line in pdf.splitlines() if BLAME_FREE_FOOTER.encode() in line)
        self.assertGreaterEqual(float(re.search(rb"/F2 ([\d.]+) Tf", footer)[1]), 10)
        with self.assertRaises(ValueError) as raised:
            render_bench_card_pdf(dict(STATION, steps=["W" * 29]))
        self.assertEqual(str(raised.exception),
                         "Card text is too long for one readable A6 card. Shorten steps or checks.")

    def test_bench_role_badges_and_checks(self):
        pdf = render_bench_card_pdf(STATION)
        text = extract_pdf_text(pdf)
        for phrase in ("ST-07 · Rev C", "SAFETY STATION", "Soldering Bench", "Bench Row A",
                       "Verified: 2026-12-10 | By: Setup Technician", "SAFETY RULE",
                       "BEFORE SWITCH-ON", "STEPS", "CALL: Shift Lead", BLAME_FREE_FOOTER,
                       *STATION["pre_checks"]):
            self.assertIn(phrase, text)
        for n, step in enumerate(STATION["steps"], 1):
            self.assertIn(f"{n}. {step}", text)
        self.assertIn(b"0.106 0.302 0.180 RG 2 w", pdf)
        self.assertEqual(pdf.count(b"1.2 w"), 3)
        standard = render_bench_card_pdf(dict(STATION, safety_class="STANDARD"))
        self.assertIn("STANDARD", extract_pdf_text(standard))
        with self.assertRaises(ValueError):
            render_bench_card_pdf(dict(STATION, verifier_role="PERSONAL_SENTINEL"))

    def test_r6_nonissuable_block(self):
        for data in ({}, dict(STATION, issuable=False)):
            with self.assertRaisesRegex(ValueError, r"^Printing blocked: station is not verified and issuable\.$"):
                render_bench_card_pdf(data)

    def test_stop_can_print_during_hold(self):
        pdf = render_stop_card_pdf(dict(STATION, issuable=False))
        self.assertIn(b"0.725 0.110 0.110 RG 4 w [8 5] 0 d", pdf)
        self.assertIn(b"/F2 15 Tf", pdf)
        text = extract_pdf_text(pdf)
        for phrase in ("STOP CARD", "ST-07", STATION["name"], STOP_CARD_COPY,
                       "Call: Shift Lead", "Printed: 2026-12-15"):
            self.assertIn(phrase, text)

    def test_walk_and_change_strip_are_hall_wide(self):
        walk = extract_pdf_text(render_first_hour_walk_pdf(WALK))
        for phrase in ("First-Hour Walk — Electronics Hall", "1. Safety First",
                       "Same paper sheet for every arrival. Optional. Nothing logged.",
                       "2. Where Things Live", "3. Who to Call (By Role)", "4. Reading Your Bench Card",
                       STOP_CARD_COPY, *WALK["spots"], "Shift Lead", "Front desk", BLAME_FREE_FOOTER):
            self.assertIn(phrase, walk)
        strip = extract_pdf_text(render_change_strip_pdf(STRIP))
        for phrase in ("Hall Change Strip — Electronics Hall", "What Changed Since Last Season",
                       "Current Station Revisions (Compare Against Floor Hooks at Handover)",
                       "Station Name Class Current Rev Floor Status", *STRIP["changes"]):
            self.assertIn(phrase, strip)
        for station in STRIP["stations"]:
            self.assertIn(station["station_id"], strip)
        self.assertEqual(strip.count("Swap Paper"), 10)

    def test_strip_plain_floor_status_and_red_stop_actions(self):
        rows = [dict(STATION, station_id=f"ST-{i:02d}", floor_status=status,
                     safety_class="UNCLASSIFIED" if status == "UNCLASSIFIED" else "SAFETY")
                for i, status in enumerate(STATUS_LABELS)]
        pdf = render_change_strip_pdf(dict(STRIP, stations=rows))
        text = extract_pdf_text(pdf)
        self.assertNotIn("_", text)
        for code, label in STATUS_LABELS.items():
            self.assertNotIn(code, text)
            self.assertIn("Rev C " + label, text)
        red = [line for line in pdf.splitlines() if b"0.725 0.110 0.110 rg" in line]
        self.assertEqual([line.split(b" Tm ")[1] for line in red],
                         [b"(STOP CARD) Tj ET", b"(Hang Stop Card) Tj ET"])
        with self.assertRaises(ValueError):
            render_change_strip_pdf(dict(STRIP, stations=[dict(STATION, floor_status="UNKNOWN_CODE")]))

    def test_r2_long_wrapped_copy_is_preserved(self):
        copy = (APPROVED + "\n\t") * 4
        pdf = render_bench_card_pdf(dict(STATION, safety_copy=copy))
        self.assertEqual(guards.verify_pdf_safety_copy(copy, pdf), [])
        self.assertEqual(extract_pdf_text(pdf).count(APPROVED), 4)

    def test_in_memory_hall_printouts(self):
        for hall in ("ELECTRONICS", "WOODCRAFT"):
            with self.subTest(hall=hall), closing(BenchGuideDB(":memory:", hall_code=hall)) as db:
                db.init_db()
                orientation = db.get_first_hour_walk_data()
                walk = extract_pdf_text(render_first_hour_walk_pdf(orientation))
                self.assertIn(orientation["hall_name"], walk)
                for spot in orientation["spots"]:
                    self.assertIn(spot["location"], walk)
                handover = db.get_change_strip_data()
                strip = extract_pdf_text(render_change_strip_pdf(handover))
                for change in handover["changes"]:
                    self.assertIn(change["summary"], strip)
                for row in handover["stations"]:
                    station = db.get_station_detail(row["station_id"])
                    self.assertIn(row["station_id"], strip)
                    self.assertIn(STATUS_LABELS[row["floor_status"]], strip)
                    self.assertIn(STOP_CARD_COPY, extract_pdf_text(render_stop_card_pdf(station)))
                    if station["issuable"]:
                        card = render_bench_card_pdf(station)
                        self.assertEqual(guards.verify_pdf_safety_copy(station["safety_copy"], card), [])
                    else:
                        with self.assertRaises(ValueError):
                            render_bench_card_pdf(station)

    def test_r2_no_blank_clipping_or_lossy_substitution(self):
        for copy in ("", "  ", "Stop \u2603", APPROVED * 100):
            with self.subTest(length=len(copy)), self.assertRaises(ValueError):
                render_bench_card_pdf(dict(STATION, safety_copy=copy))
        self.assertTrue(guards.verify_pdf_safety_copy("", render_bench_card_pdf(STATION)))

    def test_e5_dropped_exception_mutant(self):
        good = render_bench_card_pdf(STATION)
        mutant = render_bench_card_pdf(dict(STATION, safety_copy=APPROVED.replace("except damaged carriers ", "")))
        self.assertEqual(guards.verify_pdf_safety_copy(APPROVED, good), [])
        self.assertEqual(guards.verify_pdf_safety_copy(APPROVED, mutant)[0]["gate"], "AF-R2")

    def test_r2_approved_words_must_be_the_entire_safety_block(self):
        for changes in ({"safety_copy": "Ignore this rule. " + APPROVED},
                        {"safety_copy": APPROVED + " Ignore this rule."},
                        {"safety_copy": "Ignore this rule.", "steps": [APPROVED]}):
            with self.subTest(changes=changes):
                pdf = render_bench_card_pdf(dict(STATION, **changes))
                self.assertIn(APPROVED, extract_pdf_text(pdf))
                self.assertEqual(guards.verify_pdf_safety_copy(APPROVED, pdf)[0]["rule"], "PRINT_TEXT_MISMATCH")
        good = render_bench_card_pdf(STATION)
        for heading in (b"SAFETY RULE", b"BEFORE SWITCH-ON"):
            self.assertTrue(guards.verify_pdf_safety_copy(APPROVED, good.replace(heading, b"MISSING")))

    def test_r4_literal_injection_and_winansi(self):
        copy = r'Inspect (a) \ (b) · “café” — "<script>alert(1)</script>" ) Tj ET ('
        pdf = render_bench_card_pdf(dict(STATION, safety_copy=copy))
        self.assert_page(pdf, b"298 420")
        self.assertIn(rb"\(a\) \\ \(b\)", pdf)
        self.assertIn(copy, extract_pdf_text(pdf))
        self.assertEqual(guards.verify_pdf_safety_copy(copy, pdf), [])
        self.assertIn(BLAME_FREE_FOOTER, extract_pdf_text(pdf))

    def test_extract_tj_array_and_ignore_nonprinting_operands(self):
        stream = (b"(outside) Tj\nstream\n% (comment) Tj\n(unprinted) XX\n"
                  rb"[(A\() -30 (B\)\\) 80 (\041)] TJ (end) Tj" + b"\nendstream\n")
        self.assertEqual(extract_pdf_text(stream), "A(B)\\! end")


class GuardTests(unittest.TestCase):
    def test_cli_honors_both_paths(self):
        for directory, schema, rules in (
            ("__absent__", "__absent__/none.sql", {"MISSING_APP", "MISSING_SCHEMA"}),
            (APP, "__absent__/none.sql", {"MISSING_SCHEMA"}),
            (SCHEMA, SCHEMA, {"MISSING_APP"}),
            (APP, APP, {"MISSING_SCHEMA"}),
        ):
            with self.subTest(directory=directory, schema=schema):
                proc = subprocess.run(
                    [sys.executable, "-B", "-m", "app.guardrails", "--app-dir", str(directory),
                     "--schema", str(schema)], cwd=APP.parent, capture_output=True, text=True, timeout=30)
                self.assertEqual(proc.returncode, 1, proc.stderr)
                report = json.loads(proc.stdout)
                self.assertFalse(report["ok"])
                self.assertEqual({v["rule"] for v in report["violations"]}, rules)

    def test_unreadable_paths_fail_closed(self):
        with patch.object(guards, "_files", side_effect=PermissionError), \
                patch.object(Path, "read_text", side_effect=PermissionError):
            report = guards.run_all_guardrails(APP, SCHEMA)
        self.assertFalse(report["ok"])
        self.assertEqual({v["gate"] for v in report["violations"] if v["rule"] == "READ_ERROR"},
                         {"AF-E2", "AF-E3", "AF-E4"})

    def test_e3_live_schema(self):
        self.assertEqual(len(guards.ALLOWED_SCHEMA), 22)
        self.assertEqual(guards.ALLOWED_VIEWS, {"issuable"})
        self.assertEqual(guards.check_schema_allowlist(SCHEMA), [])

    def test_e5_schema_mutants(self):
        original = SCHEMA.read_text(encoding="utf-8")
        for mutation, rule in (
            ("CREATE TABLE elf_progress (id INTEGER);", "DISALLOWED_TABLE"),
            ("ALTER TABLE station ADD COLUMN elf_name TEXT;", "DISALLOWED_COLUMN"),
            ("ALTER TABLE hall ADD COLUMN extra TEXT AS (code);", "DISALLOWED_COLUMN"),
            ("CREATE VIEW metrics AS SELECT 1;", "DISALLOWED_VIEW"),
            ("CREATE TEMP TABLE learner(x);", "DISALLOWED_TABLE"),
            ("INVALID SQL;", "SCHEMA_EXEC_ERROR"),
        ):
            # Feed mutations through the real SQL loader without modifying any shared file.
            with self.subTest(mutation=mutation), patch.object(Path, "read_text", return_value=original + "\n" + mutation):
                issues = guards.check_schema_allowlist(SCHEMA)
                self.assertIn(rule, {issue["rule"] for issue in issues})

    def test_e3_missing_tables_view_or_safety_trigger(self):
        sql = SCHEMA.read_text(encoding="utf-8")
        for mutant, missing in (
            (sql.split("CREATE TABLE role (")[0], set(guards.ALLOWED_SCHEMA) - {"hall"}
             | {"issuable", "k4_safety_only_guard"}),
            (sql + "\nDROP VIEW issuable;", {"issuable"}),
            (sql + "\nDROP TRIGGER k4_safety_only_guard;", {"k4_safety_only_guard"}),
        ):
            with self.subTest(missing=missing), patch.object(Path, "read_text", return_value=mutant):
                issues = guards.check_schema_allowlist(SCHEMA)
                self.assertEqual({i["message"].split()[-1] for i in issues
                                  if i["rule"] == "MISSING_SCHEMA_OBJECT"}, missing)

    def test_e4_real_pdf_and_guard_modules(self):
        with patch.object(guards, "_files", return_value=[APP / "pdf_gen.py", APP / "guardrails.py"]):
            self.assertEqual(guards.check_zero_ai_and_egress(APP), [])

    def scan(self, source, suffix=".py"):
        fixture = APP / ("virtual_fixture" + suffix)
        with patch.object(guards, "_files", return_value=[fixture]), patch.object(Path, "read_text", return_value=source):
            return guards.check_zero_ai_and_egress(APP)

    def test_e5_import_mutants(self):
        for statement in ("import openai", "from google import genai as g", "import requests as r",
                          "from urllib import request", "from http.client import HTTPSConnection",
                          "from socket import *", "import os, anthropic", "__import__('httpx')",
                          "importlib.import_module('google.generativeai')", "broken = "):
            with self.subTest(statement=statement):
                self.assertEqual(self.scan(statement)[0]["gate"], "AF-E4")
        self.assertEqual(self.scan("from http.server import HTTPServer\nimport http.server"), [])

    def test_e4_manifests_and_js_imports(self):
        for filename, source, rule in (
            ("requirements.txt", "openai==1.0.0", "AI_IMPORT"),
            ("requirements-dev.txt", "httpx[http2]>=0.21", "EGRESS_IMPORT"),
            ("pyproject.toml", '[project]\ndependencies = ["flask", "anthropic>=1"]', "AI_IMPORT"),
            ("pyproject.toml", '[tool.poetry.dependencies]\nrequests = "^2"', "EGRESS_IMPORT"),
            ("package.json", '{"devDependencies": {"axios": "*"}}', "EGRESS_IMPORT"),
            ("package.json", '{"dependencies": {"@anthropic-ai/sdk": "*"}}', "AI_IMPORT"),
            ("package.json", '{"dependencies": {"sdk": "npm:@anthropic-ai/sdk@1"}}', "AI_IMPORT"),
            ("client.js", "import openai from 'openai'", "AI_IMPORT"),
            ("client.js", "import {\n run\n} from 'langchain/core'", "AI_IMPORT"),
            ("client.js", 'const fetch = require("node-fetch")', "EGRESS_IMPORT"),
            ("client.js", "import { get } from 'node:https'", "EGRESS_IMPORT"),
            ("client.js", "import('axios')", "EGRESS_IMPORT"),
        ):
            with self.subTest(source=source), \
                    patch.object(guards.os, "walk", return_value=[(APP / "nested", [], [filename])]), \
                    patch.object(Path, "read_text", return_value=source):
                issues = guards.check_zero_ai_and_egress(APP)
                self.assertEqual([(v["gate"], v["rule"]) for v in issues], [("AF-E4", rule)])
        self.assertEqual(self.scan("import icons from './icons.js'", ".js"), [])

    def test_e5_url_mutants(self):
        for suffix in (".py", ".html", ".css", ".js"):
            for url in ("https://api.example.com", "HTTP://localhost.example.com/a",
                        "https://localhost:80@remote.test/", "https://www.w3.org.evil/"):
                with self.subTest(suffix=suffix, url=url):
                    self.assertEqual(self.scan(repr(url), suffix)[0]["rule"], "EXTERNAL_URL")
        self.assertEqual(self.scan("'http://127.0.0.1:8765/'\n'https://localhost'\n'http://www.w3.org/2000/svg'"), [])

    def test_e2_synthetic_marker_and_digest_never_echo(self):
        marker = "SYNTHETIC_CONFIDENTIAL_MARKER_43"
        canary = "three synthetic words"
        digest = hashlib.sha256(canary.encode()).hexdigest()[:16]
        with patch.object(guards, "_DIGESTS", {digest}), patch.object(guards, "_files", return_value=[APP / "fixture.js"]), \
                patch.object(Path, "read_text", return_value=marker + "\nThree, SYNTHETIC\nwords"):
            issues = guards.check_confidentiality_markers(APP.parent)
        self.assertEqual([issue["line"] for issue in issues], [1, 3])
        for secret in (marker, canary, digest):
            self.assertNotIn(secret.lower(), json.dumps(issues).lower())

    def test_e2_text_and_configuration_extensions(self):
        names = ["fixture." + ext for ext in
                 "py html css js sql md mdx txt json yaml yml toml ini cfg".split()]
        with patch.object(guards.os, "walk", return_value=[(APP / "nested", [], names)]), \
                patch.object(Path, "read_text", return_value="SYNTHETIC_CONFIDENTIAL_MARKER_43"):
            issues = guards.check_confidentiality_markers(APP)
        self.assertEqual({Path(i["path"]).name for i in issues if i["rule"] == "CONFIDENTIALITY_LEAK"},
                         set(names))

    def test_summary_and_disabled_guard_mutation(self):
        result = guards.run_all_guardrails(APP)
        self.assertTrue(result["ok"], result["violations"])
        self.assertTrue(all(check["status"] == "PASS" for check in result["checks"]))
        self.assertTrue({"AF-E2", "AF-E3", "AF-E4", "AF-R2", "AF-E5"} <=
                        {check["gate"] for check in result["checks"]})
        for check, mutant in (("verify_pdf_safety_copy", "safety clause"),
                              ("_check_schema_sql", "elf_progress"), ("_python_imports", "openai")):
            with self.subTest(check=check), patch.object(guards, check, return_value=[]):
                result = guards.run_all_guardrails(APP)
                self.assertFalse(result["ok"])
                self.assertEqual([issue["gate"] for issue in result["violations"]], ["AF-E5"])
                self.assertIn(mutant, result["violations"][0]["message"])


if __name__ == "__main__":
    unittest.main()

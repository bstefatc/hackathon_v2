"""Automated verification tests for the single-provider Claude Code delivery setup."""

from __future__ import annotations

import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

from orchestrator.claude_cli import build_claude_args, detect_auth_mode, parse_claude_envelope
from orchestrator.runner import Orchestrator
from orchestrator.schemas import evaluate_review_verdict, validate_work_plan
from orchestrator.worktree import (
    commit_worktree_changes,
    create_worktree,
    remove_worktree,
    verify_worktree_fence,
)
from process.guard import (
    SYNTHETIC_CONFIDENTIAL_CANARIES,
    check_confidentiality,
    check_schema_allowlist,
    check_zero_egress_and_ai,
    verify_print_copy_integrity,
)
from process.std_checks import check_layer_boundaries

REPO_ROOT = Path(__file__).resolve().parents[2]


def _git(cwd: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(cwd), *args], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


class ClaudeCliTests(unittest.TestCase):
    def test_build_args_enforces_strict_mcp_and_readonly_sandbox(self) -> None:
        args = build_claude_args(
            base_cmd=["claude"],
            model="claude-opus-4-6",
            read_only=True,
            max_turns=25,
            json_schema={"type": "object"},
            max_budget_usd=2.5,
            auth_mode="api_key",
        )
        self.assertIn("--strict-mcp-config", args)
        self.assertIn("--disable-slash-commands", args)
        self.assertIn("--no-session-persistence", args)
        self.assertIn("--max-budget-usd", args)
        disallowed = args[args.index("--disallowedTools") + 1]
        for tool in ("WebFetch", "WebSearch", "Skill", "Bash", "Edit", "Write"):
            self.assertIn(tool, disallowed)

    def test_oauth_omits_max_budget_usd(self) -> None:
        self.assertEqual(detect_auth_mode({}), "oauth")
        self.assertEqual(detect_auth_mode({"ANTHROPIC_API_KEY": "sk-test"}), "api_key")
        args = build_claude_args(
            base_cmd=["claude"],
            model="claude-sonnet-4-6",
            read_only=False,
            max_turns=25,
            max_budget_usd=4.0,
            auth_mode="oauth",
        )
        self.assertNotIn("--max-budget-usd", args)
        self.assertIn("--permission-mode", args)

    def test_parse_envelope_extracts_structured_output_and_flags_max_turns(self) -> None:
        ok_json = json.dumps(
            {
                "subtype": "success",
                "is_error": False,
                "result": "",
                "structured_output": {"ok": True},
                "total_cost_usd": 0.42,
                "usage": {"input_tokens": 100, "output_tokens": 20, "cache_read_input_tokens": 50},
                "session_id": "sess-1",
            }
        )
        res = parse_claude_envelope(ok_json, model="claude-sonnet-4-6", auth_mode="oauth", returncode=0)
        self.assertTrue(res.ok)
        self.assertEqual(res.structured_output, {"ok": True})
        self.assertAlmostEqual(res.cost_usd, 0.42)

        mt_json = json.dumps({"subtype": "error_max_turns", "is_error": False, "result": ""})
        mt = parse_claude_envelope(mt_json, model="claude-sonnet-4-6", auth_mode="oauth", returncode=0)
        self.assertFalse(mt.ok)
        self.assertTrue(mt.max_turns_hit)


class SchemaAndVerdictTests(unittest.TestCase):
    def _sample_reqs(self) -> dict:
        return {
            "requirements": [
                {"id": "REQ-01", "status": "active", "priority": "must"},
                {"id": "REQ-02", "status": "deferred", "priority": "stretch"},
            ]
        }

    def _sample_entries(self) -> dict:
        return {"entries": [{"id": "ENT-01"}]}

    def _valid_plan(self) -> dict:
        return {
            "rule6_flag": False,
            "spine_impacted": True,
            "spine": {"id": "SP-01", "title": "Spine", "owned_paths": ["app/data/**"], "req_ids": [], "notes": ""},
            "work_units": [
                {
                    "id": "WU-01",
                    "title": "UI",
                    "wave": 1,
                    "priority": "must",
                    "value_score": 4.5,
                    "req_ids": ["REQ-01"],
                    "entry_ids": ["ENT-01"],
                    "owned_paths": ["app/ui/**"],
                    "depends_on": [],
                    "instructions": "Build UI",
                }
            ],
            "blind_test_units": [
                {
                    "id": "BT-01",
                    "title": "Blind tests",
                    "req_ids": ["REQ-01"],
                    "entry_ids": ["ENT-01"],
                    "owned_paths": ["tests/**"],
                    "instructions": "Write tests",
                }
            ],
        }

    def test_valid_plan_accepts_deferred_stretch_and_rejects_overlap(self) -> None:
        val = validate_work_plan(self._valid_plan(), self._sample_reqs(), self._sample_entries())
        self.assertTrue(val.ok, val.errors)

        bad = self._valid_plan()
        bad["work_units"].append({**bad["work_units"][0], "id": "WU-02", "owned_paths": ["app/ui/routes.py"]})
        val_bad = validate_work_plan(bad, self._sample_reqs(), self._sample_entries())
        self.assertFalse(val_bad.ok)
        self.assertTrue(any("collision" in e for e in val_bad.errors))

    def test_review_verdict_enforces_different_model_and_auto_fails_major(self) -> None:
        same_model = evaluate_review_verdict(
            [{"lens": "L1", "verdict": "PASS", "rule6_flag": False, "findings": []}],
            builder_model="claude-opus-4-6",
            reviewer_model="claude-opus-4-6",
        )
        self.assertFalse(same_model.passed)

        # Even if model claims PASS, a MAJOR finding forces FAIL and routes by bug_owner
        major_fail = evaluate_review_verdict(
            [
                {
                    "lens": "L1",
                    "verdict": "PASS",
                    "rule6_flag": False,
                    "findings": [
                        {
                            "id": "F1",
                            "severity": "MAJOR",
                            "bug_owner": "APP_BUG",
                            "file": "app/service/report.py",
                            "line": 12,
                            "description": "Missing complementary suppression",
                        },
                        {
                            "id": "F2",
                            "severity": "BLOCKER",
                            "bug_owner": "TEST_BUG",
                            "file": "tests/e2e/test_demo.py",
                            "line": 8,
                            "description": "Wrong selector",
                        },
                    ],
                }
            ],
            builder_model="claude-sonnet-4-6",
            reviewer_model="claude-opus-4-6",
        )
        self.assertFalse(major_fail.passed)
        self.assertEqual(len(major_fail.app_bugs), 1)
        self.assertEqual(len(major_fail.test_bugs), 1)


class WorktreeFenceTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.base = Path(self._tmp.name)
        self.repo = self.base / "repo"
        self.repo.mkdir()
        _git(self.repo, "init", "-b", "main")
        _git(self.repo, "config", "user.name", "Test Bot")
        _git(self.repo, "config", "user.email", "bot@example.test")
        (self.repo / "app" / "ui").mkdir(parents=True)
        (self.repo / "app" / "ui" / "index.py").write_text("X = 1\n", encoding="utf-8")
        (self.repo / "sample_data").mkdir()
        (self.repo / "sample_data" / "data.csv").write_text("a,b\n1,2\n", encoding="utf-8")
        (self.repo / "tests").mkdir()
        (self.repo / "tests" / "__init__.py").write_text("", encoding="utf-8")
        _git(self.repo, "add", ".")
        _git(self.repo, "commit", "-m", "init")
        _git(self.repo, "remote", "add", "origin", "https://example.test/team/repo.git")
        self._old_wt_root = os.environ.get("ORCH_WT_ROOT")
        os.environ["ORCH_WT_ROOT"] = str(self.base / "wt")

    def tearDown(self) -> None:
        if self._old_wt_root is None:
            os.environ.pop("ORCH_WT_ROOT", None)
        else:
            os.environ["ORCH_WT_ROOT"] = self._old_wt_root
        self._tmp.cleanup()

    def test_fence_passes_owned_and_blocks_unowned_forbidden_and_hidden_tag(self) -> None:
        wt = create_worktree(
            repo_root=self.repo, run_id="test01", unit_id="WU-01", attempt=1, base_ref="HEAD"
        )
        try:
            # Verify pushurl lock is isolated to the worktree and does NOT mutate main repo
            wt_push = subprocess.run(
                ["git", "-C", str(wt.path), "config", "--get", "remote.origin.pushurl"],
                text=True,
                capture_output=True,
                check=False,
            ).stdout.strip()
            main_push = subprocess.run(
                ["git", "-C", str(self.repo), "config", "--get", "remote.origin.pushurl"],
                text=True,
                capture_output=True,
                check=False,
            ).stdout.strip()
            self.assertEqual(wt_push, "DISABLED_FOR_AGENTS")
            self.assertEqual(main_push, "")

            (wt.path / "app" / "ui" / "view.py").write_text("Y = 2\n", encoding="utf-8")
            ok_res = verify_worktree_fence(wt, ["app/ui/**"])
            self.assertTrue(ok_res.ok, ok_res.violations)

            # Touch forbidden sample_data + create hidden git tag
            (wt.path / "sample_data" / "data.csv").write_text("tampered\n", encoding="utf-8")
            _git(wt.path, "tag", "rogue-tag")
            bad_res = verify_worktree_fence(wt, ["app/ui/**"])
            self.assertFalse(bad_res.ok)
            self.assertTrue(any("Forbidden path" in v for v in bad_res.violations))
            self.assertTrue(any("Git refs changed" in v for v in bad_res.violations))
        finally:
            remove_worktree(self.repo, wt.path)

    def test_blind_strip_app_hides_app_and_restores_on_commit(self) -> None:
        wt = create_worktree(
            repo_root=self.repo,
            run_id="test02",
            unit_id="BT-01",
            attempt=1,
            base_ref="HEAD",
            blind_strip_app=True,
        )
        try:
            self.assertFalse((wt.path / "app").exists())
            (wt.path / "tests" / "test_sample.py").write_text("assert True\n", encoding="utf-8")
            res = verify_worktree_fence(wt, ["tests/**"])
            self.assertTrue(res.ok, res.violations)
            commit_worktree_changes(wt, "[orc:BT-01] blind tests", res.changed_files)
            self.assertTrue((wt.path / "app" / "ui" / "index.py").exists())
        finally:
            remove_worktree(self.repo, wt.path)


class GuardAndStdChecksTests(unittest.TestCase):
    def test_af_e2_zero_echo_catches_canary_without_echoing(self) -> None:
        canary = SYNTHETIC_CONFIDENTIAL_CANARIES[0]
        viols = check_confidentiality(REPO_ROOT, extra_texts=[("<mem>", f"leak: {canary}")])
        self.assertTrue(any(v.gate == "AF-E2" for v in viols))
        for v in viols:
            self.assertNotIn(canary, v.message)

    def test_af_e3_rejects_elf_table_and_unlisted_column(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            sql_file = Path(td) / "schema.sql"
            sql_file.write_text(
                "CREATE TABLE station (id INTEGER PRIMARY KEY, elf_name TEXT) STRICT;\n",
                encoding="utf-8",
            )
            viols = check_schema_allowlist(sql_file, {"station": {"id"}})
            rules = {v.rule for v in viols}
            self.assertIn("BANNED_COLUMN", rules)
            self.assertIn("UNLISTED_COLUMN", rules)

    def test_af_e4_catches_ai_sdk_egress_and_external_cdn_while_allowing_loopback(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            app_dir = Path(td) / "app"
            app_dir.mkdir()
            (app_dir / "good.py").write_text("import http.server\nimport urllib.parse\n", encoding="utf-8")
            (app_dir / "bad.py").write_text("import anthropic\nimport requests\nimport subprocess\n", encoding="utf-8")
            (app_dir / "page.html").write_text(
                '<script src="https://cdn.example.com/app.js"></script><a href="http://127.0.0.1:8000/">ok</a>',
                encoding="utf-8",
            )
            viols = check_zero_egress_and_ai(app_dir)
            self.assertGreaterEqual(len(viols), 4)
            self.assertFalse(any("good.py" in v.path for v in viols))

    def test_af_r2_detects_dropped_safety_copy(self) -> None:
        viols = verify_print_copy_integrity("Check station before start.", ["Do not start it. Call the shift lead."])
        self.assertEqual(len(viols), 1)
        self.assertEqual(viols[0].gate, "AF-R2")

    def test_layer_boundaries_block_ui_importing_sqlite_data_or_private_symbol(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "contracts").mkdir()
            (root / "contracts" / "layers.json").write_text(
                (REPO_ROOT / "contracts" / "layers.json").read_text(encoding="utf-8"),
                encoding="utf-8",
            )
            (root / "app" / "ui").mkdir(parents=True)
            (root / "app" / "ui" / "bad_ui.py").write_text(
                "import sqlite3\nfrom app.data import repo\nfrom app.service.core import _secret\n",
                encoding="utf-8",
            )
            errs = check_layer_boundaries(root)
            self.assertGreaterEqual(len(errs), 3)

    def test_orchestrator_preflight_blocks_until_decisions_finalized(self) -> None:
        import shutil
        orc = Orchestrator(REPO_ROOT, run_id="preflight-unit-test")
        try:
            errs = orc.preflight(run_cli_smoke=False)
            self.assertTrue(any("PENDING_TEAM_DECISION" in e for e in errs))
        finally:
            if orc.run_dir.exists():
                shutil.rmtree(orc.run_dir, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()

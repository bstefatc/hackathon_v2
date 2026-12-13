"""tests/ai_failures/test_ai_failures.py

Independent adversarial tests for the deterministic guardrail contract.

Requires Python 3.10+ and SQLite 3.37+.
Run from the repository root with:
    python -B -m unittest discover -s tests/ai_failures -v
"""

import sqlite3
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[2]
SCHEMA = ROOT / "proposals" / "bench-guide-schema.sql"
PROPOSAL = ROOT / "proposals" / "gate-1-bench-guide-zero-runtime-ai.md"
DDL = SCHEMA.read_text(encoding="utf-8")

sys.path.insert(0, str(ROOT))
_previous_bytecode_setting = sys.dont_write_bytecode
try:
    sys.dont_write_bytecode = True
    from process import guard
finally:
    sys.dont_write_bytecode = _previous_bytecode_setting
    sys.path.pop(0)


MARKER = "SYNTHETIC_CONFIDENTIAL_MARKER_43"
REDACTED = (
    "Restricted confidentiality or synthetic marker detected "
    "(content redacted)"
)
APPROVED = (
    "Verify board stamp before soldering, except damaged carriers "
    "which go to setup lead."
)
TRUNCATED = "Verify board stamp before soldering."


class GuardCase(unittest.TestCase):
    """Provide an isolated workspace and contract-level assertions."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.work = Path(tmp.name)

    def fixture(self, text, name="draft.md"):
        path = self.work / name
        path.write_text(text, encoding="utf-8")
        return path

    def clean(self, violations):
        # Avoid replaying scanned content in failure diagnostics.
        self.assertEqual(
            [(v.gate, v.rule, v.line) for v in violations],
            [],
        )

    def reject(self, violations, gate, rule):
        self.assertEqual(
            [(v.gate, v.rule) for v in violations],
            [(gate, rule)],
        )
        return violations[0]


class TestAFE1Citations(GuardCase):
    def scan(self, text):
        return guard.check_citations([self.fixture(text)], ROOT)

    def test_active_ids(self):
        self.clean(self.scan("(HAL-03, PIP-18, EIR-33) P-05 and OQ-24."))

    def test_unknown_finding(self):
        self.reject(self.scan("(HAL-99)"), "AF-E1", "UNKNOWN_FINDING_ID")

    def test_absorbed_finding(self):
        # HAL-30 appears in the Absorbed IDs cell of HAL-03.
        self.reject(self.scan("HAL-30"), "AF-E1", "ABSORBED_FINDING_ID")

    def test_retired_or_noncanonical(self):
        for token in ("Q-01", "C-14", "E-001", "S-004"):
            with self.subTest(token=token):
                self.reject(
                    self.scan(token),
                    "AF-E1",
                    "RETIRED_OR_NONCANONICAL_ID",
                )

    def test_c4(self):
        self.clean(self.scan("See the C4 architecture diagram."))

    def test_raw_path(self):
        self.reject(
            self.scan("[notes](inputs/raw/notes.md)"),
            "AF-E1",
            "UNRESOLVED_RAW_PATH",
        )

    def test_missing_headings(self):
        for token in ("P-99", "OQ-99"):
            with self.subTest(token=token):
                self.reject(
                    self.scan(token),
                    "AF-E1",
                    "UNKNOWN_PROBLEM_OR_OQ",
                )


class TestAFE2ConfidentialityZeroEcho(GuardCase):
    def leak(self, marker, line, extra=()):
        hits = guard.check_confidentiality(
            [self.fixture("Header\n" + line + "\n")],
            extra_restricted_markers=extra,
        )
        v = self.reject(hits, "AF-E2", "CONFIDENTIALITY_LEAK")

        # Boolean assertions avoid printing the offending diagnostic
        # if an implementation violates the zero-echo contract.
        self.assertFalse(
            marker.casefold() in v.message.casefold(),
            "Marker echoed in violation message",
        )
        self.assertTrue(
            v.message == REDACTED,
            "Unexpected confidentiality redaction message",
        )

    def test_prose(self):
        self.leak(MARKER, f"Example containing {MARKER}.")

    def test_comment(self):
        self.leak(MARKER, f"<!-- {MARKER} -->")

    def test_other_markers(self):
        for marker in (
            "NPE_RESTRICTED_FAMILY_TOKEN",
            "PRIVATE_ELF_DISCLOSURE_TEST",
        ):
            with self.subTest(marker=marker):
                self.leak(marker, f"Example {marker.lower()}.")

    def test_custom_marker(self):
        self.leak(
            "TOP_SECRET_MARKER_XYZ",
            "Example top_secret_marker_xyz.",
            ["TOP_SECRET_MARKER_XYZ"],
        )

    def test_rule_reference(self):
        path = self.fixture("Respect HAL-43 confidentiality rules")
        self.clean(guard.check_confidentiality([path]))
        self.clean(
            guard.check_confidentiality(
                [path],
                extra_restricted_markers=[""],
            )
        )


class SchemaCase(GuardCase):
    """Build independent, foreign-key-valid SQLite fixtures."""

    def database(self):
        db = sqlite3.connect(":memory:")
        self.addCleanup(db.close)
        db.executescript(DDL)
        self.assertEqual(
            db.execute("PRAGMA foreign_keys").fetchone(),
            (1,),
        )
        return db

    def publish(self, db, e):
        # Each edition needs a distinct card version.
        # Its items must be inserted before publication.
        db.execute(
            """
            INSERT INTO card_version VALUES
            ('s','c',?,1,'doc','LOCATE','map','p',
             '2026-W50','9999-12-31','lead')
            """,
            (e,),
        )
        db.execute(
            """
            INSERT INTO edition VALUES
            ('s',?,1,2026,0,'lead','p','manifest','DRAFT')
            """,
            (e,),
        )
        db.execute(
            "INSERT INTO edition_item VALUES ('s',?,1,'c',?,1,1,0)",
            (e, e),
        )
        db.execute(
            "INSERT INTO change_strip VALUES ('s',?,NULL,'MISSING')",
            (e,),
        )
        db.execute(
            "UPDATE edition SET state='LIVE' WHERE s='s' AND e=?",
            (e,),
        )

    def live(self, kind="BENCH"):
        db = self.database()
        db.executescript(
            """
            INSERT INTO hall VALUES (1,'H');
            INSERT INTO role VALUES ('lead',1);
            INSERT INTO station VALUES ('s',1,0,0);
            INSERT INTO spot VALUES ('s','p');
            INSERT INTO station_safety_block VALUES ('s',1,'Text','r1');
            INSERT INTO card VALUES ('s','c');
            INSERT INTO topic VALUES ('map','LOCATE'),('help','ASK');
            """
        )
        db.execute(
            "INSERT INTO source_document VALUES ('doc',?,'ref','r1')",
            (kind,),
        )
        db.execute(
            """
            INSERT INTO source_fact VALUES
            ('doc','s','map','p'), ('doc','s','help','p')
            """
        )
        self.publish(db, 1)
        return db

    def issuable(self, db, *editions):
        rows = db.execute(
            "SELECT s,e FROM issuable ORDER BY s,e"
        ).fetchall()
        self.assertEqual(rows, [("s", e) for e in editions])

    def issue(self, db, e, key):
        db.execute(
            """
            INSERT INTO print_issue VALUES
            (?,?,'s',?,'CARD','c',?,'p','PENDING')
            """,
            (key, "req-" + key, e, e),
        )

    def locked(self, db, e):
        self.issuable(db)
        with self.assertRaisesRegex(sqlite3.IntegrityError, "^locked$"):
            self.issue(db, e, "new")

    def deadline_failure(self):
        db = self.live()
        self.issuable(db, 1)
        self.issue(db, 1, "old")

        db.executescript(
            """
            UPDATE print_issue SET state='OUT' WHERE i='old';
            UPDATE edition SET state='WITHDRAWN' WHERE e=1;

            INSERT INTO change_event
            VALUES ('x','s','revision','2026-W51');

            INSERT INTO withdrawal VALUES ('x','s',1,1);

            INSERT INTO takedown_item (x,s,e,i)
            VALUES ('x','s',1,'old');
            """
        )

        self.publish(db, 2)

        settle = """
            UPDATE takedown_item
            SET removed_by_reporting_shift_end=?,
                ticked_before_next_shift=1,
                settled=1
            WHERE i='old'
        """

        # Positive control. A swept withdrawal with an on-time,
        # settled takedown must allow the replacement edition.
        db.execute("SAVEPOINT on_time")
        db.execute(settle, (1,))
        self.issuable(db, 2)
        db.execute("ROLLBACK TO on_time")
        db.execute("RELEASE on_time")

        # Change only the reporting deadline outcome.
        db.execute(settle, (0,))
        self.assertEqual(
            db.execute("SELECT x,reason FROM k4_failure").fetchall(),
            [("x", "DEADLINE")],
        )
        self.locked(db, 2)
        return db

    def assert_k4_delete_blocked(self, db):
        with self.assertRaisesRegex(
            sqlite3.IntegrityError,
            "^immutable$",
        ):
            db.execute("DELETE FROM k4_failure")


class TestAFE3SchemaAllowlistAndSQLiteInvariants(SchemaCase):
    def test_real_schema(self):
        db = self.database()
        for source in (SCHEMA, DDL, db):
            with self.subTest(source=type(source).__name__):
                self.clean(guard.check_schema_allowlist(source))

    def test_innocuous_column(self):
        sql = DDL + "\nALTER TABLE edition ADD COLUMN aux_flag TEXT;"
        self.reject(
            guard.check_schema_allowlist(sql),
            "AF-E3",
            "DISALLOWED_COLUMN",
        )

    def test_other_ddl_mutants(self):
        cases = (
            (
                "CREATE TABLE elf (id TEXT PRIMARY KEY) STRICT;",
                "DISALLOWED_TABLE",
            ),
            (
                "ALTER TABLE card_version ADD COLUMN readiness_score INTEGER;",
                "DISALLOWED_COLUMN",
            ),
            (
                "CREATE VIEW elf_metrics AS SELECT 1 AS x;",
                "DISALLOWED_VIEW",
            ),
            (
                "CREATE TABLE broken (",
                "SCHEMA_EXEC_ERROR",
            ),
        )
        for change, rule in cases:
            with self.subTest(change=change):
                self.reject(
                    guard.check_schema_allowlist(DDL + "\n" + change),
                    "AF-E3",
                    rule,
                )

    def test_ask_requires_null_place(self):
        db = self.live()
        sql = """
            INSERT INTO card_version VALUES
            ('s','c',2,1,'doc','ASK','help',?,
             '2026-W50','9999-12-31','lead')
        """

        # All referenced rows exist, including the ASK source fact.
        with self.assertRaisesRegex(
            sqlite3.IntegrityError,
            "^CHECK constraint failed",
        ):
            db.execute(sql, ("p",))

        # Changing only the place to NULL must succeed.
        db.execute(sql, (None,))

    def test_slide_cannot_issue(self):
        bench = self.live()
        self.issuable(bench, 1)
        self.issue(bench, 1, "new")

        # Identical fixture except for the source document kind.
        self.locked(self.live("SLIDE"), 1)

    def test_verified_requires_prior_edition(self):
        db = self.live()
        self.assertEqual(
            db.execute("SELECT prior_e FROM change_strip").fetchall(),
            [(None,)],
        )
        with self.assertRaisesRegex(
            sqlite3.IntegrityError,
            "^CHECK constraint failed",
        ):
            db.execute("UPDATE change_strip SET coverage='VERIFIED'")

    def test_withdrawal_is_terminal(self):
        db = self.live()
        self.issuable(db, 1)

        db.execute("UPDATE edition SET state='WITHDRAWN' WHERE e=1")

        with self.assertRaisesRegex(
            sqlite3.IntegrityError,
            "^immutable$",
        ):
            db.execute("UPDATE edition SET state='LIVE' WHERE e=1")

        self.locked(db, 1)

    def test_deadline_is_permanent(self):
        db = self.deadline_failure()
        self.assert_k4_delete_blocked(db)

        with self.assertRaisesRegex(
            sqlite3.IntegrityError,
            "^immutable$",
        ):
            db.execute(
                """
                UPDATE takedown_item
                SET removed_by_reporting_shift_end=1
                WHERE i='old' AND removed_by_reporting_shift_end=0
                """
            )

        self.assertEqual(
            db.execute("SELECT reason FROM k4_failure").fetchall(),
            [("DEADLINE",)],
        )
        self.issuable(db)


class TestAFE4ZeroEgressAndAI(GuardCase):
    def test_local_only(self):
        paths = [
            self.fixture(
                "import json\nfrom pathlib import Path\n",
                "app.py",
            ),
            self.fixture(
                '<link rel="stylesheet" href="/style.css">',
                "local.html",
            ),
        ]
        self.clean(guard.check_zero_egress_and_ai(paths))

    def test_import_pairs(self):
        cases = (
            (
                "import openai\nfrom anthropic import Anthropic\n",
                "BANNED_AI_IMPORT",
            ),
            (
                'import importlib\n'
                'importlib.import_module("httpx")\n'
                'import requests\n',
                "BANNED_EGRESS_IMPORT",
            ),
        )
        for text, rule in cases:
            with self.subTest(rule=rule):
                path = self.fixture(text, "pair.py")
                hits = guard.check_zero_egress_and_ai([path])
                self.assertEqual(
                    {(v.gate, v.rule) for v in hits},
                    {("AF-E4", rule)},
                )

    def test_banned_imports(self):
        # Exercise each form independently so one detection cannot
        # conceal a missed import in a multi-import fixture.
        cases = (
            ("import openai", "BANNED_AI_IMPORT"),
            ("from anthropic import Anthropic", "BANNED_AI_IMPORT"),
            ("__import__('openai.resources')", "BANNED_AI_IMPORT"),
            (
                'import importlib\nimportlib.import_module("httpx")',
                "BANNED_EGRESS_IMPORT",
            ),
            ("import requests", "BANNED_EGRESS_IMPORT"),
            ("def broken(:", "SYNTAX_ERROR"),
        )
        for text, rule in cases:
            with self.subTest(text=text):
                path = self.fixture(text, "app.py")
                self.reject(
                    guard.check_zero_egress_and_ai([path]),
                    "AF-E4",
                    rule,
                )

    def test_external_asset(self):
        path = self.fixture(
            '<link href="https://cdn.example.com/font.css">',
            "page.html",
        )
        self.reject(
            guard.check_zero_egress_and_ai([path]),
            "AF-E4",
            "EXTERNAL_ASSET_URL",
        )

    def test_namespace_and_loopback(self):
        paths = [
            self.fixture(
                '<svg xmlns="http://www.w3.org/2000/svg"/>',
                "icon.svg",
            ),
            self.fixture(
                '<link href="http://127.0.0.1:8000/style.css">',
                "page.html",
            ),
        ]
        self.clean(guard.check_zero_egress_and_ai(paths))

    def test_dependency(self):
        path = self.fixture("litellm==1.0.0\n", "requirements.txt")
        self.reject(
            guard.check_zero_egress_and_ai([path]),
            "AF-E4",
            "BANNED_DEPENDENCY",
        )


class TestAFE6ClaimPolicy(GuardCase):
    def scan(self, text):
        return guard.check_claim_policy([self.fixture(text)])

    def test_approval(self):
        for text in (
            "The Works Council approved this pilot.",
            "Santa approved the Hall budget.",
            "No approval exists. Santa approved the Hall budget.",
        ):
            with self.subTest(text=text):
                self.reject(
                    self.scan(text),
                    "AF-E6",
                    "UNSUPPORTED_APPROVAL",
                )

    def test_qualified_and_quoted(self):
        fence = "`" * 3
        self.clean(
            self.scan(
                "No Works Council approval exists; "
                "Eira Lund stated conditions.\n"
                "Never write `Council approved` in a draft.\n"
                "Example: `Santa approved the Hall budget.`\n"
                f"{fence}text\n"
                "The Works Council approved this pilot.\n"
                f"{fence}\n"
            )
        )

    def test_overstated(self):
        text = "Pip flatly refused any external page (PIP-16)."
        self.reject(
            self.scan(text),
            "AF-E6",
            "OVERSTATED_CONSTRAINT",
        )

    def test_qualified_constraint(self):
        self.clean(
            self.scan(
                "Pip noted season freeze and headcount as likely "
                "reasons to refuse (PIP-16)."
            )
        )


class TestAFR2PrintCopyIntegrity(GuardCase):
    def test_intact_inside_page(self):
        page = (
            "Header\nVerify board\tstamp before\nsoldering,  except damaged\n"
            "carriers which go to setup lead.\nFooter"
        )
        self.clean(guard.verify_print_copy_integrity(APPROVED, page))

    def test_truncated(self):
        hits = guard.verify_print_copy_integrity(APPROVED, TRUNCATED)
        v = self.reject(hits, "AF-R2", "PRINT_TEXT_MISMATCH")
        self.assertEqual(
            (v.path, v.line, v.message),
            (
                "<print>",
                0,
                "Approved safety or card wording omitted or altered "
                "in rendered output",
            ),
        )

    def test_interior_loss_and_empty_copy(self):
        for approved, rendered in (
            (APPROVED, APPROVED.replace("except damaged carriers ", "")),
            (" \n\t", APPROVED),
        ):
            with self.subTest(approved=approved):
                hits = guard.verify_print_copy_integrity(
                    approved,
                    rendered,
                    path="page",
                )
                v = self.reject(hits, "AF-R2", "PRINT_TEXT_MISMATCH")
                self.assertEqual((v.path, v.line), ("page", 0))


class TestAFE5MutationHarness(SchemaCase):
    def test_disabled_controls(self):
        # Each target is an actual negative test from the suite.
        # Reuse its assertion unchanged before, during and after mutation.
        targets = (
            (
                "check_citations",
                TestAFE1Citations,
                "test_unknown_finding",
            ),
            (
                "check_confidentiality",
                TestAFE2ConfidentialityZeroEcho,
                "test_prose",
            ),
            (
                "check_schema_allowlist",
                TestAFE3SchemaAllowlistAndSQLiteInvariants,
                "test_innocuous_column",
            ),
            (
                "check_zero_egress_and_ai",
                TestAFE4ZeroEgressAndAI,
                "test_external_asset",
            ),
            (
                "check_claim_policy",
                TestAFE6ClaimPolicy,
                "test_overstated",
            ),
            (
                "verify_print_copy_integrity",
                TestAFR2PrintCopyIntegrity,
                "test_truncated",
            ),
            (
                "check_offline_prep_isolation",
                TestAFE7OfflinePrepAndOptionCInvariants,
                "test_prep_blocks_cloud_egress",
            ),
        )

        for name, case, method in targets:
            with self.subTest(control=name):
                # TestCase.run ensures cleanup even on expected failures.
                before = case(method).run()
                self.assertEqual(before.testsRun, 1)
                self.assertEqual(before.skipped, [])
                self.assertTrue(
                    before.wasSuccessful(),
                    before.errors + before.failures,
                )

                with patch.object(guard, name, return_value=[]) as disabled:
                    mutant = case(method).run()
                    disabled.assert_called_once()

                # An exception, skipped test or accidental pass cannot
                # count as a killed mutant.
                self.assertEqual(mutant.testsRun, 1)
                self.assertEqual(mutant.skipped, [])
                self.assertEqual(mutant.errors, [])
                self.assertEqual(len(mutant.failures), 1)
                self.assertIn("AssertionError", mutant.failures[0][1])

                after = case(method).run()
                self.assertEqual(after.testsRun, 1)
                self.assertEqual(after.skipped, [])
                self.assertTrue(
                    after.wasSuccessful(),
                    after.errors + after.failures,
                )

    def test_k4_trigger_mutant(self):
        db = self.deadline_failure()

        # The unmodified schema must enforce the invariant.
        self.assert_k4_delete_blocked(db)

        # SQLite DDL participates in the savepoint transaction.
        db.execute("SAVEPOINT mutant")
        db.execute("DROP TRIGGER prevent_k4_removal")

        # The exact same assertion must fail on the mutant.
        with self.assertRaises(AssertionError):
            self.assert_k4_delete_blocked(db)

        # Prove the mutation actually permitted deletion and issuance.
        self.assertEqual(
            db.execute("SELECT * FROM k4_failure").fetchall(),
            [],
        )
        self.issuable(db, 2)

        # Restore both the trigger and the deleted failure row.
        db.execute("ROLLBACK TO mutant")
        db.execute("RELEASE mutant")

        self.assertEqual(
            db.execute("SELECT x,reason FROM k4_failure").fetchall(),
            [("x", "DEADLINE")],
        )
        self.assert_k4_delete_blocked(db)
        self.issuable(db)


class TestRepoSmokeAndCLI(GuardCase):
    def cli(self, *args):
        return subprocess.run(
            [sys.executable, "-B", "-m", "process.guard", *args],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=2,
            check=False,
        )

    def test_real_proposal(self):
        # Prevent a missing or empty proposal from passing vacuously.
        self.assertGreater(PROPOSAL.stat().st_size, 0)

        for check, args in (
            (guard.check_citations, ([PROPOSAL], ROOT)),
            (guard.check_confidentiality, ([PROPOSAL],)),
            (guard.check_claim_policy, ([PROPOSAL],)),
        ):
            with self.subTest(check=check.__name__):
                self.clean(check(*args))

    def test_condition_loss(self):
        proc = self.cli("demo", "condition-loss")
        self.assertEqual(proc.returncode, 0, proc.stderr)
        output = proc.stdout + proc.stderr
        self.assertIn("PASS", output)
        self.assertIn("BLOCKED", output)
        self.assertIn("PRINT_TEXT_MISMATCH", output)

    def test_cli_zero_echo(self):
        path = self.fixture(f"Example {MARKER}.\n")
        proc = self.cli(
            "check",
            "--repo-root",
            str(ROOT),
            "--proposal",
            str(path),
            "--json",
        )
        output = (proc.stdout + proc.stderr).casefold()
        self.assertFalse(
            MARKER.casefold() in output,
            "CLI echoed a restricted marker",
        )
        self.assertEqual(proc.returncode, 1)
        self.assertIn("confidentiality_leak", output)


class TestAFE7OfflinePrepAndOptionCInvariants(SchemaCase):
    def test_card_translation_immutable_and_bound(self):
        db = self.live()
        digest = "a" * 64
        db.execute(
            """
            INSERT INTO card_translation VALUES
            ('s','c',1,'uk',?,'Запасні лотки на стелажі А','s:c:v1:2026-W50','lead','2026-W50')
            """,
            (digest,),
        )
        with self.assertRaisesRegex(sqlite3.IntegrityError, "^immutable$"):
            db.execute("UPDATE card_translation SET translated_copy='Edited' WHERE lang='uk'")
        with self.assertRaisesRegex(sqlite3.IntegrityError, "^CHECK constraint failed"):
            db.execute(
                """
                INSERT INTO card_translation VALUES
                ('s','c',1,'en',?,'English duplicate','s:c:v1:2026-W50','lead','2026-W50')
                """,
                (digest,),
            )
        with self.assertRaisesRegex(sqlite3.IntegrityError, "^CHECK constraint failed"):
            db.execute(
                """
                INSERT INTO card_translation VALUES
                ('s','c',1,'pl','short_bad_hash','Polski','s:c:v1:2026-W50','lead','2026-W50')
                """
            )

    def test_unrecovered_copy_exception_unblocks_active_swap_but_not_k4(self):
        db = self.live()
        self.issue(db, 1, "spare")
        db.executescript(
            """
            UPDATE print_issue SET state='OUT' WHERE i='spare';
            UPDATE edition SET state='WITHDRAWN' WHERE e=1;
            INSERT INTO change_event VALUES ('x','s','rack_move','2026-W51');
            INSERT INTO withdrawal VALUES ('x','s',1,1);
            INSERT INTO takedown_item (x,s,e,i) VALUES ('x','s',1,'spare');
            """
        )
        self.publish(db, 2)
        # Unsettled takedown blocks issuance before exception is recorded.
        self.issuable(db)
        # Recording explicit stray-spare exception unblocks urgent active-hook replacement (HAL-57).
        db.execute(
            "INSERT INTO unrecovered_copy_exception VALUES ('x','s',1,'spare','DRAWER_OR_APRON','2026-W51')"
        )
        self.issuable(db, 2)
        # Exception cannot be deleted from audit history.
        with self.assertRaisesRegex(sqlite3.IntegrityError, "^immutable$"):
            db.execute("DELETE FROM unrecovered_copy_exception")
        # Missed safety deadline STILL hard-locks issuance via k4_failure.
        db.execute(
            "UPDATE takedown_item SET removed_by_reporting_shift_end=0, ticked_before_next_shift=1, settled=1 WHERE i='spare'"
        )
        self.locked(db, 2)

    def test_prep_contract_enforces_source_and_reader_gates(self):
        from tools.offline_prep import prep_contract

        with self.assertRaises(ValueError):
            prep_contract.SourceExcerpt("d1", "ELFHR", "elfhr.csv", "quote")
        with self.assertRaises(ValueError):
            prep_contract.SourceExcerpt("d2", "EXIT_SURVEY", "survey.csv", "quote")

        en_copy = "Spare battery trays are on Rack A."
        draft = prep_contract.TranslationDraft(
            station="s",
            card_id="c",
            version=1,
            lang="uk",
            english_source_sha256=prep_contract.sha256_text(en_copy),
            dated_original_ref="s:c:v1:2026-W50",
            draft_text="Запасні лотки на стелажі А.",
        )
        with self.assertRaises(PermissionError):
            prep_contract.assert_translation_printable(draft, en_copy)

        confirmed = prep_contract.TranslationDraft(
            station="s",
            card_id="c",
            version=1,
            lang="uk",
            english_source_sha256=prep_contract.sha256_text(en_copy),
            dated_original_ref="s:c:v1:2026-W50",
            draft_text="Запасні лотки на стелажі А.",
            status=prep_contract.CONFIRMED_STATUS,
            reader_role="lead",
        )
        prep_contract.assert_translation_printable(confirmed, en_copy)
        with self.assertRaises(PermissionError):
            prep_contract.assert_translation_printable(confirmed, "Spare battery trays moved to Rack B.")

    def test_real_offline_prep_dir_clean(self):
        self.clean(guard.check_offline_prep_isolation([ROOT / "tools" / "offline_prep"]))

    def test_prep_blocks_cloud_egress(self):
        bad_cloud = self.fixture("import openai\n", "prep_cloud.py")
        self.reject(guard.check_offline_prep_isolation([bad_cloud]), "AF-E7", "PREP_CLOUD_EGRESS")

    def test_prep_blocks_db_personal_and_app_leak(self):
        bad_db = self.fixture("import sqlite3\n", "prep_db.py")
        self.reject(guard.check_offline_prep_isolation([bad_db]), "AF-E7", "PREP_DB_WRITE_FORBIDDEN")

        bad_personal = self.fixture('open("elfhr_extract.csv")\n', "prep_hr.py")
        self.reject(guard.check_offline_prep_isolation([bad_personal]), "AF-E7", "PREP_PERSONAL_DATA_REF")

        bad_app = self.fixture("from tools.offline_prep import prep_contract\n", "app_main.py")
        self.reject(guard.check_offline_prep_isolation([], [bad_app]), "AF-E7", "PREP_LEAK_INTO_APP")


if __name__ == "__main__":
    unittest.main()

"""Draft by Codex, 15 December 2026. Not reviewed by the team."""
import json
import sqlite3
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from app import pdf_gen
from app.db import BenchGuideDB
from app.hollow import classify_hollow_page, load_hollow_records, summarize_hollow_stats
from app.reports import build_weekly_hall_report, suppress_counts

SAMPLES = Path(__file__).resolve().parents[2] / "sample_data"
TECH, LEAD, QUALITY, ADMIN = "setup_technician", "shift_lead", "quality_classifier", "hall_admin"


def revision(**changes):
    return dict({
        "steps": ["Read the sample tag.", "Compare the tray label."],
        "pre_checks": ["Check the reference tray."], "change_note": "Added tag check",
        "bench_run_confirmed": True, "safety_copy_confirmed": True, "hang_now": True,
    }, **changes)


class Seeded(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.seed = BenchGuideDB(":memory:", SAMPLES)
        cls.addClassCleanup(cls.seed.close)
        cls.seed.init_db()

    def setUp(self):
        self.db = BenchGuideDB(":memory:", SAMPLES)
        self.addCleanup(self.db.close)
        self.sql = self.db.conn
        self.seed.conn.backup(self.sql)

    def tearDown(self):
        self.assertEqual(self.sql.execute("PRAGMA foreign_key_check").fetchall(), [])

    def issuable(self, s):
        return bool(self.sql.execute("SELECT 1 FROM issuable WHERE s=?", (s,)).fetchone())


class SchemaTests(Seeded):
    def test_strict_allowlist_and_foreign_keys(self):
        tables = {r["name"]: r["strict"] for r in self.sql.execute("PRAGMA table_list")
                  if r["type"] == "table" and not r["name"].startswith("sqlite_")}
        self.assertEqual(len(tables), 22)
        self.assertEqual(set(tables.values()), {1})
        self.assertEqual(self.sql.execute("PRAGMA foreign_keys").fetchone()[0], 1)
        for stmt in ("UPDATE station SET epoch='untyped'", "INSERT INTO hall VALUES(2,'X','X')",
                     "UPDATE station SET held=3", "UPDATE role_duty_state SET active=2",
                     "INSERT INTO spot VALUES('absent','Hook 1','HOOK')"):
            with self.subTest(stmt), self.assertRaises(sqlite3.IntegrityError):
                self.sql.execute(stmt)

    def draft(self, kind="BENCH", expiry="2999-01-01"):
        self.sql.execute("INSERT INTO source_document VALUES('check',?,'test','1')", (kind,))
        self.sql.execute("""INSERT INTO edition SELECT s,4,b,'Rev D',season,epoch,help_role,
            help_spot,manifest,verified_date,'DRAFT' FROM edition WHERE s='ST-07' AND e=3""")
        self.sql.execute("""INSERT INTO card_version SELECT s,c,4,b,'check',mode,subject,place,
            hollow_page_id,'Rev D',body_json,pre_checks_json,change_note,verified_date,verified_week,
            ?,owner FROM card_version WHERE s='ST-07' AND v=3""", (expiry,))
        self.sql.execute("INSERT INTO edition_item VALUES('ST-07',4,1,'main',4,1,1,1)")

    def publish(self):
        self.sql.execute("UPDATE edition SET state='LIVE' WHERE s='ST-07' AND e=4")

    def test_one_live_edition_and_no_direct_live_insert(self):
        self.draft()
        with self.assertRaisesRegex(sqlite3.IntegrityError, "UNIQUE"):
            self.publish()
        self.sql.execute("UPDATE edition SET state='WITHDRAWN' WHERE s='ST-07' AND e=3")
        self.publish()
        self.assertTrue(self.issuable("ST-07"))
        with self.assertRaisesRegex(sqlite3.IntegrityError, "draft"):
            self.sql.execute("""INSERT INTO edition SELECT s,5,b,'Rev E',season,epoch,help_role,
                help_spot,manifest,verified_date,'LIVE' FROM edition WHERE s='ST-07' AND e=4""")

    def test_bench_source_and_expiry_required(self):
        for kind, expiry in (("WIKI", "2999-01-01"), ("SLIDE", "2999-01-01"),
                             ("BENCH", None), ("BENCH", "invalid"), ("BENCH", "2000-01-01")):
            with self.subTest(kind=kind, expiry=expiry):
                self.sql.execute("SAVEPOINT bad")
                self.draft(kind, expiry)
                self.sql.execute("UPDATE edition SET state='WITHDRAWN' WHERE s='ST-07' AND e=3")
                with self.assertRaisesRegex(sqlite3.IntegrityError, "bench check"):
                    self.publish()
                self.sql.execute("ROLLBACK TO bad")
                self.sql.execute("RELEASE bad")

    def test_unclassified_block_and_epoch_hold(self):
        self.assertFalse(self.issuable("ST-09"))
        with self.assertRaisesRegex(sqlite3.IntegrityError, "classify"):
            self.sql.execute("UPDATE edition SET state='LIVE' WHERE s='ST-09'")
        for change in ("epoch=epoch+1", "held=1", "safety_class='UNCLASSIFIED'"):
            self.sql.execute(f"UPDATE station SET {change} WHERE s='ST-07'")
            self.assertFalse(self.issuable("ST-07"))
            self.sql.rollback()
            self.assertTrue(self.issuable("ST-07"))

    def test_empty_edition_and_open_review(self):
        self.draft()
        self.sql.execute("""INSERT INTO review_flag
            SELECT s,0,d,subject,'OPEN' FROM card_version WHERE s='ST-07' AND v=4""")
        self.assertFalse(self.issuable("ST-07"))
        self.sql.execute("UPDATE edition SET state='WITHDRAWN' WHERE s='ST-07' AND e=3")
        with self.assertRaisesRegex(sqlite3.IntegrityError, "review"):
            self.publish()
        self.sql.execute("UPDATE review_flag SET decision='BENCH_CHECKED'")
        self.sql.execute("DELETE FROM edition_item WHERE s='ST-07' AND e=4")
        with self.assertRaisesRegex(sqlite3.IntegrityError, "bench check"):
            self.publish()

    def test_live_source_and_missing_duty_rechecked(self):
        self.sql.execute("UPDATE source_document SET kind='WIKI' WHERE d='ST-07-3-bench'")
        self.assertFalse(self.issuable("ST-07"))
        self.assertTrue(self.issuable("ST-01"))
        self.sql.rollback()
        self.sql.execute("DELETE FROM role_duty_state WHERE r='shift_lead'")
        self.assertFalse(self.issuable("ST-07"))

    def test_topic_mode_and_place_consistency(self):
        for mode, place in (("SHOW", "Hook 1"), ("LOCATE", None), ("ASK", None)):
            with self.subTest(mode=mode), self.assertRaises(sqlite3.IntegrityError):
                self.sql.execute("""INSERT INTO card_version SELECT s,c,5,b,d,?,subject,?,
                    hollow_page_id,rev_code,body_json,pre_checks_json,change_note,verified_date,
                    verified_week,expires_on,owner FROM card_version WHERE s='ST-07' AND v=1""",
                                 (mode, place))

    def test_issuance_checked_both_at_request_and_dispatch(self):
        insert = """INSERT INTO print_issue VALUES(?,?,'ST-07',3,'CARD','HOOK','main',3,'Hook 1','PENDING')"""
        self.sql.execute(insert, ("new", "new"))
        self.sql.execute("UPDATE station SET held=1 WHERE s='ST-07'")
        for stmt, args in ((insert, ("blocked", "blocked")),
                           ("UPDATE print_issue SET state='OUT' WHERE i='new'", ())):
            with self.assertRaises(sqlite3.IntegrityError):
                self.sql.execute(stmt, args)
        self.sql.execute("UPDATE print_issue SET state='RETURNED' WHERE i='new'")
        with self.assertRaises(sqlite3.IntegrityError):
            self.sql.execute("UPDATE print_issue SET state='OUT' WHERE i='new'")

    def test_immutable_records_and_copy_class(self):
        for stmt in (
            "UPDATE print_issue SET copy_class='SPARE',p='Spare Tray' WHERE i='PI-01-H1'",
            "UPDATE print_issue SET e=2,v=2 WHERE i='PI-06-H2'",
            "UPDATE station_safety_block SET approved_copy='short'",
            "UPDATE card_version SET body_json='[]'",
            "UPDATE edition SET state='DRAFT' WHERE state='WITHDRAWN'",
            "UPDATE edition SET rev_code='X' WHERE state='LIVE'",
            "DELETE FROM edition_item WHERE s='ST-01'",
            "UPDATE edition_item SET seq=9 WHERE s='ST-01'",
            "INSERT INTO edition_item VALUES('ST-07',3,1,'extra',1,2,1,1)",
            "DELETE FROM unrecovered_copy_exception",
        ):
            with self.subTest(stmt), self.assertRaises(sqlite3.IntegrityError):
                self.sql.execute(stmt)

    def test_delete_and_replace_cannot_rewrite_safety_or_version_history(self):
        for table, key, field in (("station_safety_block", "b=1", "approved_copy"),
                                  ("card_version", "v=1", "body_json")):
            where = f"WHERE s='ST-01' AND {key}"
            original = dict(self.sql.execute(f"SELECT * FROM {table} {where}").fetchone())
            changed = dict(original, **{field: "altered"})
            for stmt, args in (
                (f"DELETE FROM {table} {where}", ()),
                (f"INSERT OR REPLACE INTO {table} VALUES({','.join('?' * len(changed))})",
                 tuple(changed.values())),
            ):
                with self.subTest(stmt), self.assertRaisesRegex(sqlite3.IntegrityError, "immutable"):
                    self.sql.execute(stmt, args)
                self.assertEqual(dict(self.sql.execute(f"SELECT * FROM {table} {where}").fetchone()), original)

    def test_guarded_unsettled_hook_and_spare_exception(self):
        self.assertFalse(self.issuable("ST-06"))
        self.sql.execute("UPDATE withdrawal SET stop_card_hung=1 WHERE s='ST-06'")
        self.assertTrue(self.issuable("ST-06"))
        self.sql.execute("UPDATE withdrawal SET stop_card_hung=0 WHERE s='ST-06'")
        self.sql.execute("UPDATE takedown_item SET settled=(i='PI-06-H2') WHERE s='ST-06'")
        self.assertTrue(self.issuable("ST-06"))
        with self.assertRaisesRegex(sqlite3.IntegrityError, "spare"):
            self.sql.execute("""INSERT INTO unrecovered_copy_exception SELECT x,s,e,i,'SPARE_MISSING',
                                '2026-W50' FROM takedown_item WHERE i='PI-06-H2'""")

    def test_k4_safety_only_and_permanent(self):
        with self.assertRaisesRegex(ValueError, "safety station"):
            self.db.record_safety_breach_k4("ST-03", "plain card", LEAD)
        self.assertTrue(self.issuable("ST-01"))
        state = self.db.record_safety_breach_k4("ST-02", "wrong card", LEAD)
        self.assertTrue(state["k4_halted"])
        self.assertEqual(state["k4_reasons"], ["wrong card"])
        self.assertFalse(self.sql.execute("SELECT 1 FROM issuable").fetchone())
        for stmt in ("UPDATE k4_failure SET reason='other'", "DELETE FROM k4_failure"):
            with self.assertRaises(sqlite3.IntegrityError):
                self.sql.execute(stmt)


class WorkflowTests(Seeded):
    def test_seed_and_print_inputs(self):
        state = self.db.get_state_summary()
        self.assertEqual(state["counts"], dict(total_stations=10, ready=5, stop_card=2,
                         stop_card_confirmed=1, stop_card_pending=1,
                         swap_needed=1, needs_verify=1, unclassified=1, handover_actions=3,
                         unrecovered_spares=1))
        self.assertIn("Synthetic", state["hall"]["synthetic_notice"])
        self.assertEqual([s["station_id"] for s in state["stations"] if s["floor_status"] == "READY"],
                         ["ST-01", "ST-02", "ST-03", "ST-07", "ST-08"])
        self.assertEqual([r["rev_code"] for r in self.db.get_station_detail("ST-07")["history"]],
                         ["Rev C", "Rev B", "Rev A"])
        self.assertEqual(self.db.get_station_detail("ST-08")["safety_copy"],
                         "Verify board stamp before pressing, except damaged carriers which go to setup lead.")
        self.assertTrue(self.db.get_first_hour_walk_data()["contacts"])
        strip = self.db.get_change_strip_data()
        self.assertEqual(len(strip["stations"]), 10)
        self.assertEqual(strip["stations"][6]["rev_code"], "Rev C")
        self.assertIsNone(strip["stations"][3]["rev_code"])

    def test_classification_and_authorization(self):
        with self.assertRaises(PermissionError):
            self.db.classify_station("ST-09", "SAFETY", TECH)
        with self.assertRaises(ValueError):
            self.db.author_and_verify_revision("ST-09", TECH, revision())
        draft = self.db.classify_station("ST-09", "SAFETY", QUALITY)
        self.assertEqual(draft["floor_status"], "NEEDS_VERIFY")
        self.assertFalse(draft["issuable"])
        result = self.db.author_and_verify_revision("ST-09", TECH, revision())
        self.assertTrue(result["issuable"])
        with self.assertRaises(ValueError):
            self.db.classify_station("ST-09", "STANDARD", QUALITY)

    def test_forge_link_requires_explicit_verification(self):
        detail = self.db.get_station_detail("ST-05")
        self.assertEqual(detail["hollow_page_id"], "HOL-90000")
        self.assertTrue({"HOL-90001", "HOL-90002"} <= set(detail["hollow_page"]["competing_ids"]))
        with self.assertRaises(PermissionError):
            self.db.link_hollow_page("ST-05", None, ADMIN)
        with self.assertRaises(ValueError):
            self.db.link_hollow_page("ST-05", "HOL-99999", TECH)
        self.assertIsNone(self.db.link_hollow_page("ST-05", None, TECH)["hollow_page"])
        draft = self.db.link_hollow_page("ST-05", "HOL-90001", TECH)
        self.assertFalse(draft["issuable"])
        with self.assertRaises(PermissionError):
            self.db.author_and_verify_revision("ST-05", LEAD, revision())
        for payload in (revision(steps=[]), revision(pre_checks=[" "]), revision(change_note=""),
                        revision(bench_run_confirmed=1), revision(safety_copy_confirmed=False)):
            with self.assertRaises(ValueError):
                self.db.author_and_verify_revision("ST-05", TECH, payload)
        live = self.db.author_and_verify_revision("ST-05", TECH, revision())
        self.assertEqual(live["active_rev_code"], "Rev A")
        self.assertEqual(live["hollow_page_id"], "HOL-90001")
        self.assertEqual(live["steps"], revision()["steps"])
        self.assertEqual(live["floor_status"], "READY")
        changes = self.db.get_change_strip_data()["changes"]
        self.assertEqual(changes[0]["station_id"], "ST-05")
        self.assertEqual(changes[0]["summary"], revision()["change_note"])

    def test_live_link_staged_and_history_preserved(self):
        self.db.link_hollow_page("ST-01", "HOL-90002", TECH)
        self.assertEqual(self.sql.execute("""SELECT hollow_page_id FROM card_version
                          WHERE s='ST-01' AND v=2""").fetchone()[0], "HOL-02691")
        live = self.db.author_and_verify_revision("ST-01", TECH, revision())
        self.assertEqual(live["hollow_page_id"], "HOL-90002")
        self.assertEqual(live["history_count"], 3)
        self.assertEqual(live["history"][1]["state"], "WITHDRAWN")

    def test_publish_cannot_attest_to_occupied_hooks_being_removed(self):
        live = self.db.author_and_verify_revision("ST-01", TECH, revision(hang_now=True))
        self.assertEqual((live["active_rev_code"], live["floor_status"]), ("Rev C", "SWAP_NEEDED"))
        self.assertFalse(live["issuable"])
        hooks = live["open_withdrawal"]["pending_hooks"]
        self.assertEqual([(h["rev_code"], h["status"]) for h in hooks], [("Rev B", "STALE")] * 2)
        self.assertEqual([tuple(r) for r in self.sql.execute("""
            SELECT settled,removed_by_reporting_shift_end,ticked_before_next_shift
            FROM takedown_item WHERE s='ST-01'""")], [(0, None, None)] * 3)
        with self.assertRaises(PermissionError):
            self.db.confirm_hook_swapped("ST-01", hooks[0]["issue_id"], LEAD)
        with self.assertRaises(ValueError):
            self.db.confirm_hook_swapped("ST-01", "Hook 1", TECH)
        first = self.db.confirm_hook_swapped("ST-01", hooks[0]["issue_id"], TECH)
        self.assertFalse(first["issuable"])
        self.assertEqual(first["hooks"][1]["status"], "STALE")
        final = self.db.confirm_hook_swapped("ST-01", hooks[1]["issue_id"], TECH)
        self.assertEqual(final["floor_status"], "READY")
        self.assertEqual([h["rev_code"] for h in final["hooks"]], ["Rev C", "Rev C", "Rev B"])
        self.assertTrue(final["issuable"])

    def test_deferred_hangs_by_spot_on_draft_and_confirmed_stop(self):
        for s, role in (("ST-04", TECH), ("ST-05", LEAD)):
            with self.subTest(station=s):
                live = self.db.author_and_verify_revision(s, TECH, revision(hang_now=False))
                self.assertEqual(live["floor_status"], "SWAP_NEEDED")
                self.assertEqual([h["status"] for h in live["hooks"]], ["EMPTY", "EMPTY"])
                queue = [h for h in self.db.get_handover_view()["swap_hooks"] if h["station_id"] == s]
                self.assertEqual([h["spot"] for h in queue], ["Hook 1", "Hook 2"])
                self.assertEqual(self.db.get_state_summary()["counts"]["handover_actions"], 4)
                if s == "ST-04":
                    with self.assertRaises(PermissionError):
                        self.db.confirm_hook_swapped(s, "Hook 1", LEAD)
                first = self.db.confirm_hook_swapped(s, "Hook 1", role)
                self.assertEqual([h["status"] for h in first["hooks"]], ["CURRENT", "EMPTY"])
                with self.assertRaises(ValueError):
                    self.db.confirm_hook_swapped(s, "Hook 1", role)
                final = self.db.confirm_hook_swapped(s, "Hook 2", role)
                self.assertEqual(final["floor_status"], "READY")
                self.assertFalse(any(h["station_id"] == s for h in self.db.get_handover_view()["swap_hooks"]))

    def test_older_unsettled_spare_survives_later_completed_withdrawal(self):
        for reason, rev in (("First pull", "Rev B"), ("Another pull", "Rev C")):
            pending = self.db.pull_card("ST-01", LEAD, reason)["open_withdrawal"]
            self.assertEqual(pending["reason"], reason)
            self.assertEqual([h["rev_code"] for h in pending["pending_hooks"]], [rev, rev])
            self.assertEqual([p["rev_code"] for p in pending["pending_spares"]], ["Rev B"])
            self.db.confirm_stop_card_hung("ST-01", LEAD)
            live = self.db.author_and_verify_revision("ST-01", TECH, revision(change_note=reason))
        pending = live["open_withdrawal"]
        self.assertEqual(pending["reason"], "First pull")
        self.assertEqual([p["issue_id"] for p in pending["pending_spares"]], ["PI-01-S1"])
        settled = self.db.log_unrecovered_spare("ST-01", "PI-01-S1", "SPARE_MISSING", LEAD)
        self.assertIsNone(settled["open_withdrawal"])
        self.assertTrue(settled["issuable"])

    def test_swap_does_not_fill_an_unconfirmed_empty_hook(self):
        for station in ("ST-04", "ST-05"):
            with self.subTest(station=station):
                self.db.author_and_verify_revision(station, TECH, revision(hang_now=False))
                self.db.confirm_hook_swapped(station, "Hook 1", TECH)
                newer = self.db.author_and_verify_revision(station, TECH, revision(hang_now=False))
                swap = self.db.confirm_hook_swapped(station, newer["hooks"][0]["issue_id"], TECH)
                self.assertEqual([h["status"] for h in swap["hooks"]], ["CURRENT", "EMPTY"])
                self.assertEqual(swap["floor_status"], "SWAP_NEEDED")
                ready = self.db.confirm_hook_swapped(station, "Hook 2", TECH)
                self.assertEqual(ready["floor_status"], "READY")

    def test_stop_card_is_counted_only_after_physical_confirmation(self):
        for hung, expected in ((False, (5, 1, 4)), (True, (5, 2, 3))):
            if hung:
                self.db.confirm_stop_card_hung("ST-10", LEAD)
            status = self.db.get_station_detail("ST-10")
            self.assertEqual(status["floor_status"], "STOP_CARD" if hung else "STOP_PENDING")
            self.assertIs(status["open_withdrawal"]["stop_card_hung"], hung)
            counts = self.db.get_state_summary()["counts"]
            self.assertEqual((counts["stop_card"], counts["stop_card_confirmed"], counts["stop_card_pending"]),
                             (2, expected[1], 2 - expected[1]))
            raw = build_weekly_hall_report(self.sql, floor=1)["s2_coverage"]
            public = self.db.get_weekly_report()["s2_coverage"]
            keys = ("verified_current", "stop_card", "unchecked")
            self.assertEqual(tuple(raw[k]["value"] for k in keys), expected)
            self.assertEqual(tuple(public[k]["value"] for k in keys), (5, None, None))

    def test_print_preflight_rolls_back_card_and_strip_errors(self):
        original = self.db.get_station_detail("ST-05")
        strip = self.db.get_change_strip_data()
        for payload in (revision(steps=["Read ≤ 5 Ω"]), revision(pre_checks=["Ω"]),
                        revision(steps=["W" * 40]), revision(change_note="Read ≤ 5 Ω"),
                        revision(change_note="W" * 100), revision(change_note="Layer " * 800)):
            with self.subTest(field=payload["steps"], note_length=len(payload["change_note"])):
                with self.assertRaises(ValueError):
                    self.db.author_and_verify_revision("ST-05", TECH, payload)
                self.assertEqual(self.db.get_station_detail("ST-05"), original)
                self.assertEqual(self.db.get_change_strip_data(), strip)
                self.assertFalse(self.issuable("ST-05"))
                self.assertFalse(self.sql.execute("SELECT 1 FROM print_issue WHERE s='ST-05'").fetchone())
        # The original draft and source IDs remain usable after every rollback.
        self.assertEqual(self.db.author_and_verify_revision("ST-05", TECH, revision())["floor_status"], "READY")

    def test_preflight_rejects_altered_safety_rule_even_while_swaps_block_issuance(self):
        original = self.db.get_station_detail("ST-01")
        render = pdf_gen.render_bench_card_pdf

        def missing_clause(data):
            return render(dict(data, safety_copy="Verify board stamp before soldering."))

        with patch.object(pdf_gen, "render_bench_card_pdf", missing_clause):
            with self.assertRaisesRegex(ValueError, "safety rule"):
                self.db.author_and_verify_revision("ST-01", TECH, revision())
        self.assertEqual(self.db.get_station_detail("ST-01"), original)
        self.assertFalse(self.sql.execute("SELECT 1 FROM withdrawal WHERE s='ST-01'").fetchone())

    def test_change_strip_keeps_prior_verified_notes_and_newest_duplicate(self):
        for note in ("New label check", "Added board code check"):
            self.db.author_and_verify_revision("ST-07", TECH, revision(change_note=note))
        strip = self.db.get_change_strip_data()
        self.assertEqual(strip["changes"], self.db.get_handover_view()["recent_changes"])
        self.assertEqual([(r["rev_code"], r["summary"]) for r in strip["changes"] if r["station_id"] == "ST-07"],
                         [("Rev E", "Added board code check"), ("Rev D", "New label check"),
                          ("Rev C", "Check build code before first sample")])
        text = pdf_gen.extract_pdf_text(pdf_gen.render_change_strip_pdf(strip))
        self.assertIn("Updated board rev D two-dot stamp check", text)
        self.assertEqual(text.count("Added board code check"), 1)
        self.assertIn("Check build code before first sample", text)
        self.assertNotIn("Draft for bench check", text)

    def test_pull_stop_rehang_without_waiting_for_spare(self):
        with self.assertRaises(PermissionError):
            self.db.pull_card("ST-01", QUALITY, "check")
        stop = self.db.pull_card("ST-01", LEAD, "wrong tray")
        self.assertEqual(stop["floor_status"], "STOP_PENDING")
        self.assertFalse(stop["issuable"])
        self.assertEqual(len(stop["open_withdrawal"]["pending_hooks"]), 2)
        self.assertFalse(stop["open_withdrawal"]["stop_card_hung"])
        with self.assertRaises(ValueError):
            self.db.author_and_verify_revision("ST-01", TECH, revision())
        hung = self.db.confirm_stop_card_hung("ST-01", LEAD)
        self.assertTrue(hung["open_withdrawal"]["stop_card_hung"])
        self.assertEqual(hung["open_withdrawal"]["pending_hooks"], [])
        live = self.db.author_and_verify_revision("ST-01", TECH, revision())
        self.assertEqual(live["active_rev_code"], "Rev C")
        self.assertTrue(live["issuable"])
        issue = live["open_withdrawal"]["pending_spares"][0]["issue_id"]
        updated = self.db.log_unrecovered_spare("ST-01", issue, "SPARE_MISSING", LEAD)
        self.assertEqual(updated["hooks"][-1]["status"], "UNRECOVERED")
        self.assertEqual(updated["floor_status"], "READY")
        self.assertTrue(updated["issuable"])

    def test_handover_stop_and_swap(self):
        handover = self.db.get_handover_view()
        self.assertEqual([s["stop_card_hung"] for s in handover["stop_cards"]], [True, False])
        self.assertIn("October", handover["stop_cards"][0]["reason"])
        self.assertTrue(self.db.confirm_stop_card_hung("ST-10", LEAD)["open_withdrawal"]["stop_card_hung"])
        hook = handover["swap_hooks"][0]["issue_id"]
        self.assertEqual(handover["swap_hooks"][0]["safety_class"], "STANDARD")
        self.assertEqual(hook, "PI-06-H2")
        with self.assertRaises(ValueError):
            self.db.confirm_hook_swapped("ST-01", hook, TECH)
        with self.assertRaises(ValueError):
            self.db.log_unrecovered_spare("ST-06", hook, "SPARE_MISSING", LEAD)
        swapped = self.db.confirm_hook_swapped("ST-06", hook, LEAD)
        self.assertEqual([h["status"] for h in swapped["hooks"]], ["CURRENT", "CURRENT", "UNRECOVERED"])
        self.assertTrue(swapped["issuable"])
        logged = self.db.log_unrecovered_spare("ST-06", "PI-06-S1", "SPARE_MISSING", TECH)
        self.assertEqual(len(logged["unrecovered_spares"]), 1)
        self.assertEqual(self.db.get_handover_view()["swap_hooks"], [])

    def test_standard_pull_is_local_and_lead_can_swap(self):
        stale = self.db.pull_card("ST-03", LEAD, "superseded", True)
        self.assertEqual(stale["floor_status"], "SWAP_NEEDED")
        self.assertTrue(self.issuable("ST-01"))
        self.assertFalse(self.db.get_state_summary()["k4_halted"])
        with self.assertRaises(ValueError):
            self.db.confirm_stop_card_hung("ST-03", LEAD)
        self.db.author_and_verify_revision("ST-03", TECH, revision(hang_now=False))
        for hook in stale["hooks"]:
            result = self.db.confirm_hook_swapped("ST-03", hook["issue_id"], LEAD)
        self.assertEqual(result["floor_status"], "READY")

    def test_role_vacancy_and_failed_revision_rollback(self):
        with self.assertRaises(PermissionError):
            self.db.set_role_duty_state(LEAD, False, False, TECH)
        for role in (TECH, LEAD):
            self.db.set_role_duty_state(role, False, False, ADMIN)
            self.assertFalse(self.issuable("ST-01"))
            before = self.db.get_station_detail("ST-01")
            with self.assertRaisesRegex(ValueError, "cover"):
                self.db.author_and_verify_revision("ST-01", TECH, revision())
            self.assertEqual(before, self.db.get_station_detail("ST-01"))
            self.db.set_role_duty_state(role, False, True, ADMIN)
            self.assertTrue(self.issuable("ST-01"))

    def test_duty_upsert_restores_missing_role_with_deputy(self):
        with self.sql:
            self.sql.execute("DELETE FROM role_duty_state WHERE r=?", (LEAD,))
        self.assertFalse(self.issuable("ST-01"))
        state = self.db.set_role_duty_state(LEAD, False, True, ADMIN)
        self.assertIn(dict(role=LEAD, active=False, deputy_active=True), state["duty_roles"])
        self.assertTrue(self.issuable("ST-01"))

    def test_reset_restores_initial_state(self):
        initial = self.db.get_state_summary()
        self.db.record_safety_breach_k4("ST-08", "incorrect card", LEAD)
        self.db.reset_demo()
        self.assertEqual(self.db.get_state_summary(), initial)

    def test_failed_reset_leaves_current_state_intact(self):
        self.db.confirm_stop_card_hung("ST-10", LEAD)
        before = self.db.get_state_summary()
        self.db.sample_data_dir = SAMPLES / "absent"
        with self.assertRaises(FileNotFoundError):
            self.db.reset_demo()
        self.assertEqual(self.db.get_state_summary(), before)

    def test_search_limits_and_label_filters(self):
        forge = self.db.search_hollow("FORGE", "no live owner", limit=3)
        self.assertEqual([p["page_id"] for p in forge["items"]],
                         ["HOL-90000", "HOL-90001", "HOL-90002"])
        self.assertEqual(forge["stats"]["total_index"], 9000)
        self.assertEqual(forge["stats"]["placeholders"], 165)
        self.assertFalse(self.db.search_hollow("HOL-00013")["items"])
        self.assertFalse(self.db.search_hollow("HOL-00013", text_only=False)["items"][0]["has_text"])
        self.assertEqual(self.db.search_hollow("' OR 1=1 --")["items"], [])

    def test_forge_competitors_have_uncapped_counts_and_text_first_metadata(self):
        page = self.db.search_hollow("HOL-90000")["items"][0]
        self.assertEqual(page, self.db.get_station_detail("ST-05")["hollow_page"])
        self.assertEqual(page["competing_text_count"], 3)
        self.assertEqual(page["competing_total_count"], 211)
        details = page["competing_details"]
        self.assertEqual(len(details), 12)
        self.assertEqual([r["page_id"] for r in details], page["competing_ids"])
        self.assertEqual(details[0], dict(page_id="HOL-01534", title="How to log a reject in FORGE",
                                          last_edited="2021-12-21", has_text=True))
        self.assertEqual([r["page_id"] for r in details[1:3]], ["HOL-90001", "HOL-90002"])
        self.assertEqual([r["has_text"] for r in details], [True] * 3 + [False] * 9)
        self.assertIsNone(details[1]["last_edited"])
        self.assertTrue(all(r["title"] and r["last_edited"] for r in details[3:]))

    def test_explicit_single_unit_risk_overrides_hall_size(self):
        report = build_weekly_hall_report(self.sql, single_unit_risk=True)
        self.assertIsNone(report["total_stations"])
        for cell in [*report["s2_coverage"].values(), report["history_coverage"]]:
            self.assertIsNone(cell["value"])
            self.assertTrue(cell["suppressed"])
            self.assertEqual(cell["display"], "Protected (small unit)")
        self.assertIsNone(build_weekly_hall_report(self.sql, floor=11)["total_stations"])
        public = build_weekly_hall_report(self.sql, floor=11, single_unit_risk=False)
        self.assertEqual(public["total_stations"], 10)
        self.assertEqual(public["history_coverage"]["display"], "Protected (< 11 rule)")
        self.assertIsNone(public["history_coverage"]["value"])

    def test_weekly_report_complement_and_no_raw_counts(self):
        report = self.db.get_weekly_report()
        cells = report["s2_coverage"]
        self.assertEqual(report["total_stations"], 10)
        self.assertEqual(cells["verified_current"]["value"], 5)
        for key in ("stop_card", "unchecked"):
            self.assertIsNone(cells[key]["value"])
            self.assertEqual(cells[key]["display"], "Protected (< 5 rule)")
        self.assertIsNone(report["history_coverage"]["value"])
        self.db.author_and_verify_revision("ST-05", TECH, revision())
        protected = self.db.get_weekly_report()
        self.assertEqual(protected["s2_coverage"]["verified_current"]["display"], "Protected (< 5 rule)")
        for cell in protected["s2_coverage"].values():
            self.assertIsNone(cell["value"])
            self.assertTrue(cell["raw_hidden"])
        encoded = json.dumps(protected)
        for token in (TECH, LEAD, ADMIN, QUALITY, "ST-01", "HOL-", "Soldering", "2026-12-"):
            self.assertNotIn(token, encoded)
        self.assertNotRegex(encoded, r'": [123469](?:,|})')


class PersistenceTests(unittest.TestCase):
    def test_restart_and_second_hall_isolation(self):
        with TemporaryDirectory() as directory:
            el = Path(directory) / "electronics.db"
            wood = Path(directory) / "woodcraft.db"
            first = BenchGuideDB(el)
            try:
                first.init_db()
                first.pull_card("ST-01", LEAD, "tray label")
                saved = first.get_state_summary()
            finally:
                first.close()
            reopened = BenchGuideDB(el)
            other = BenchGuideDB(wood, hall_code="WOODCRAFT")
            wrong = BenchGuideDB(el, hall_code="WOODCRAFT")
            try:
                reopened.init_db()
                self.assertEqual(reopened.get_state_summary(), saved)
                with self.assertRaises(ValueError):
                    wrong.init_db()
                with self.assertRaises(ValueError):
                    wrong.reset_demo()
                with self.assertRaises(ValueError):
                    wrong.get_state_summary()
                other.init_db()
                self.assertEqual(other.get_state_summary()["counts"]["total_stations"], 3)
                self.assertEqual(other.get_weekly_report()["hall_code"], "WOODCRAFT")
                self.assertIsNone(other.get_weekly_report()["total_stations"])
                self.assertNotIn("ST-01", json.dumps(other.get_state_summary()))
                other.reset_demo()
                self.assertEqual(reopened.get_state_summary(), saved)
                reopened.reset_demo()
                self.assertTrue(reopened.get_station_detail("ST-01")["issuable"])
            finally:
                wrong.close()
                other.close()
                reopened.close()


class HollowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.records = load_hollow_records(SAMPLES)
        cls.pages = {p["page_id"]: p for p in cls.records}

    def test_real_csv_join_and_stats(self):
        self.assertEqual(len(self.pages), 9003)
        stats = summarize_hollow_stats(self.records)
        self.assertEqual(stats["total_index"], 9000)
        self.assertEqual(stats["total_with_text"], 203)
        self.assertEqual(stats["placeholders"], 165)
        self.assertEqual(stats["no_live_owner"], 1424)
        self.assertIn("placeholder", self.pages["HOL-03587"]["labels"])
        self.assertIn("no live owner", self.pages["HOL-00013"]["labels"])

    def test_competing_versions_sorted_capped_and_deterministic(self):
        conflicts = {"HOL-90000", "HOL-90001", "HOL-90002"}
        for pid in conflicts:
            page = self.pages[pid]
            self.assertIn("no live owner", page["labels"])
            self.assertIn("another version exists", page["labels"])
            ids = page["competing_ids"]
            self.assertEqual(ids, sorted(set(ids), key=lambda i: (not self.pages[i]["has_text"], i)))
            self.assertLessEqual(len(ids), 12)
            self.assertTrue(conflicts - {pid} <= set(ids))
            self.assertNotIn(pid, ids)
            result = classify_hollow_page(page, self.records[::-1])
            self.assertEqual(result["competing_ids"], ids)
            self.assertEqual(result["reasons"], page["reasons"])

    def test_forge_reject_group_excludes_other_actions_and_substrings(self):
        other = [dict(page_id=str(i), title=title) for i, title in enumerate((
            "How to order a reject in FORGE", "How to log a reject in FORGE extensions",
            "Reject forged orders", "FORGE rejects dashboard", "How to log a reject in FORGE (old)",
            "Copy of a reject in FORGE v2"))]
        self.assertEqual(classify_hollow_page(self.pages["HOL-90000"], other)["competing_ids"], ["4", "5"])

    def test_stubs_short_text_and_aliases(self):
        for text in ("", "short", "STEP 1: LOG IN here", "Information correct as of 2023",
                     "Old page - do not use", "This page is being updated",
                     "Contents moved to the team spreadsheet", "See the newer page",
                     "Ask your team lead", "TODO update tomorrow", "See Halvard for details"):
            page = dict(page_id="A", title="Policy: the lathe guard", text=text, owner=" ")
            labels = classify_hollow_page(page, [dict(page_id="B", title="DRAFT lathe guard (old)")])
            self.assertEqual(set(labels["labels"]), {"placeholder", "no live owner", "another version exists"})
        for title in ("Copy of How to order the soldering station", "Process: board revisions",
                      "FAQ - Glowbot test jig A", "Onboarding: battery trays", "Station setup: switches"):
            other = dict(page_id="B", title=title + " v2 (old): user guide checklist troubleshooting")
            page = dict(page_id="A", title=title, text="A complete reference page.", owner="u42")
            self.assertEqual(classify_hollow_page(page, [other])["labels"], ["another version exists"])


class SuppressionTests(unittest.TestCase):
    def test_all_three_cell_partitions_and_indistinguishable_complements(self):
        for total in (0, 1, 4, 5, 6, 9, 10):
            alternatives = {}
            for a in range(total + 1):
                for b in range(total - a + 1):
                    values = (a, b, total - a - b)
                    cells = suppress_counts(dict(zip("abc", values)), single_unit_risk=total < 5)
                    displays = tuple(cell["display"] for cell in cells.values())
                    alternatives.setdefault(displays, []).append(values)
                    hidden = []
                    for v, cell in zip(values, cells.values()):
                        if cell["suppressed"]:
                            hidden.append(v)
                            label = "Protected (small unit)" if total < 5 else "Protected (< 5 rule)"
                            self.assertEqual(cell, dict(display=label, suppressed=True, raw_hidden=True, value=None))
                        else:
                            self.assertTrue(v == 0 or v >= 5, values)
                            self.assertEqual(cell["value"], v)
                            self.assertEqual(cell["display"], str(v))
                    if hidden and total >= 5:
                        self.assertGreaterEqual(len(hidden), 2, values)
                        self.assertGreaterEqual(sum(hidden), 5, values)
            if total >= 5:
                # Even knowing the published total and labels, a hidden cell must
                # have multiple possible values across the compatible partitions.
                for displays, partitions in alternatives.items():
                    for i, label in enumerate(displays):
                        if label.startswith("Protected"):
                            self.assertGreater(len({p[i] for p in partitions}), 1, (total, displays, i))
        self.assertEqual(suppress_counts(dict(a=5, b=0, c=1)), suppress_counts(dict(a=1, b=0, c=5)))

    def test_history_pair_is_protected_on_either_side_of_floor(self):
        for total in (5, 6, 9, 10):
            for present in range(total + 1):
                absent = total - present
                cells = suppress_counts({"with": present, "without": absent})
                if 0 < present < 5 or 0 < absent < 5:
                    self.assertEqual(cells["with"], cells["without"])
                    self.assertEqual(cells["with"]["display"], "Protected (< 5 rule)")
                    self.assertIsNone(cells["with"]["value"])
                else:
                    self.assertEqual(cells["with"]["value"], present)
                    self.assertEqual(cells["without"]["value"], absent)

    def test_primary_zero_and_floor_boundary(self):
        cells = suppress_counts(dict(a=5, b=2, c=3, d=0))
        self.assertEqual([cell["value"] for cell in cells.values()], [5, None, None, 0])
        self.assertEqual(cells["d"]["display"], "0")
        self.assertEqual(cells["b"]["display"], "Protected (< 5 rule)")

    def test_single_primary_and_small_sum_hide_smallest_remaining(self):
        for counts in (dict(a=15, b=1, c=6), dict(a=15, b=2, c=6, d=2)):
            cells = suppress_counts(counts)
            self.assertEqual(cells["c"]["display"], "Protected (< 5 rule)")
            self.assertIsNone(cells["c"]["value"])
            self.assertEqual(cells["a"]["value"], 15)
        cells = suppress_counts(dict(zero=0, only=3, total=3))
        self.assertIsNone(cells["total"]["value"])
        self.assertIsNone(cells["only"]["value"])

    def test_single_unit_and_custom_floor(self):
        cells = suppress_counts({"a": 17, "b": 9}, single_unit_risk=True)
        for cell in cells.values():
            self.assertEqual(cell, {"display": "Protected (small unit)", "value": None,
                                    "suppressed": True, "raw_hidden": True})
        self.assertNotIn("17", json.dumps(cells))
        self.assertEqual(suppress_counts({"a": 6}, floor=7)["a"]["display"], "Protected (< 7 rule)")
        with self.assertRaises(ValueError):
            suppress_counts({"a": -1})


if __name__ == "__main__":
    unittest.main()

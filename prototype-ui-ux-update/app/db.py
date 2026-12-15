"""Draft by Codex, 15 December 2026. Not reviewed by the team.

One hall per database. All fixtures and classifications are synthetic.
"""
from __future__ import annotations

import json
import sqlite3
from collections import Counter
from contextlib import contextmanager
from datetime import date, timedelta
from pathlib import Path
from threading import RLock

from . import pdf_gen
from .contracts import ROLES, VALID_ROLE_IDS, STOP_CARD_COPY, BLAME_FREE_FOOTER
from .guardrails import verify_pdf_safety_copy
from .hollow import competing_counts, load_hollow_records
from .reports import build_weekly_hall_report, station_statuses

TECH = "setup_technician"
LEAD = "shift_lead"
ADMIN = "hall_admin"
QUALITY = "quality_classifier"
SCHEMA = Path(__file__).with_name("schema.sql")
NOTICE = "Synthetic pilot data · Invented safety classification"

# Name, icon, area, invented class, verified editions, optional Hollow reference,
# fixed policy copy, before-switch-on checks, technician-written steps.
ELECTRONICS = (
    ("Soldering Bench", "solder", "Bench Row A", "SAFETY", 2, "HOL-02691",
     "Verify board stamp before soldering, except damaged carriers which go to setup lead.",
     ["Iron tip clean and wet sponge ready", "Fume hood ON and green light lit",
      "Board stamp matches tray label"],
     ["Match board stamp dots against tray label.", "Place connector with key facing left.",
      "Solder pins and inspect joints against golden sample."]),
    ("Glowbot Test Jig A", "jig", "Bench Row A", "SAFETY", 1, "HOL-03838",
     "Keep the jig closed during testing. Stop if the latch is loose.",
     ["Latch intact", "Fixture label matches board"],
     ["Check jig A against the sample tag.", "Ask the technician to demonstrate the test."]),
    ("Board Revision Check", "board", "Bench Row A", "STANDARD", 2, "HOL-07675",
     "Set aside boards with missing or unclear revision marks.",
     ["Reference sample on stand", "Revision legend visible"],
     ["Match the board dots to the tray label.", "Send unmatched boards to the setup desk."]),
    ("High-Volt Burn-In", "bolt", "Test Bay", "SAFETY", 1, None,
     "Do not open the enclosure. Call the setup technician.",
     ["Enclosure closed", "Warning sign visible"],
     ["Read the bay number from outside.", "Wait for the technician at the marked line."]),
    ("Reject Desk (FORGE)", "reject", "Quality Desk", "STANDARD", 0, "HOL-90000",
     "Keep rejected boards in the marked tray until Quality releases them.",
     ["Reject tray labelled", "Sample reason sheet available"],
     ["Match the ticket to the rejected board.", "Check the reason code with Quality.",
      "Record the reject using the bench-checked procedure."]),
    ("Battery Tray Prep", "battery", "Stores Row", "STANDARD", 2, "HOL-02079",
     "Do not handle damaged cells. Stop and call the shift lead.",
     ["Tray dividers intact", "Label matches the sample tray"],
     ["Compare the empty tray with the reference.", "Put the label in the holder."]),
    ("Firmware Flash", "chip", "Test Bay", "STANDARD", 3, None,
     "Stop if the firmware label differs from the board ticket.",
     ["Release sheet on stand", "Board code legible"],
     ["Match the build code to the ticket.", "Ask the technician to check the first sample."]),
    ("Connector Press", "press", "Bench Row B", "SAFETY", 1, None,
     "Verify board stamp before pressing, except damaged carriers which go to setup lead.",
     ["Guard closed", "Carrier intact"],
     ["Match the connector to the sample.", "Wait for the technician to demonstrate the cycle."]),
    ("Wire Harness Bench", "wire", "Bench Row B", "UNCLASSIFIED", 0, None,
     "Keep leads disconnected until the setup technician checks the harness.",
     ["Harness card visible", "Connector labels clear"],
     ["Compare the harness with the sample.", "Refer mismatches to the setup desk."]),
    ("Thermal Reflow Oven", "heat", "Test Bay", "SAFETY", 1, None,
     "Keep clear of hot surfaces and call the technician for access.",
     ["Barrier in place", "Bay number visible"],
     ["Read the batch ticket from the marked line.", "Wait for the technician."]),
)

WOODCRAFT = (
    ("Timber Sorting", "board", "Stores", "STANDARD", 1, None,
     "Leave heavy bundles on the rack.", ["Bin labels visible"],
     ["Compare the timber tag with the bin label."]),
    ("Finish Samples", "press", "Sample Row", "SAFETY", 1, None,
     "Keep sample containers sealed.", ["Sample tags intact"],
     ["Match the sealed sample to the colour card."]),
    ("Pattern Library", "wire", "Pattern Row", "UNCLASSIFIED", 0, None,
     "Use only patterns signed off for this season.", ["Index in place"],
     ["Look up the pattern number on the rack."]),
)


def _require(actor, *allowed):
    if actor not in allowed:
        raise PermissionError("This action requires " + " or ".join(
            r["label"] for r in ROLES if r["id"] in allowed) + ".")


def _text(value, label):
    if not isinstance(value, str) or not value.strip() or "\x00" in value:
        raise ValueError(f"Enter a valid {label}.")
    return value.strip()


def _lines(value, label):
    if not isinstance(value, list) or not value:
        raise ValueError(f"Enter at least one {label}.")
    return [_text(line, label) for line in value]


def _revision(number):
    letters = ""
    while number:
        number, digit = divmod(number - 1, 26)
        letters = chr(65 + digit) + letters
    return "Rev " + letters


def _swap_hooks(detail):
    return [h for h in detail["hooks"] if h["copy_class"] == "HOOK" and (
        h["status"] == "STALE" or (h["status"] == "EMPTY" and detail["active_edition"]))]


class BenchGuideDB:
    def __init__(self, db_path: Path | str, sample_data_dir: Path | None = None,
                 hall_code: str = "ELECTRONICS"):
        if hall_code not in ("ELECTRONICS", "WOODCRAFT"):
            raise ValueError("Choose Electronics or Woodcraft.")
        self.hall_code = hall_code
        self.db_path = db_path
        self.sample_data_dir = sample_data_dir
        self._lock = RLock()
        self._hollow_index = None
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("PRAGMA foreign_keys = ON")
        self.conn.execute("PRAGMA recursive_triggers = ON")

    def close(self):
        with self._lock:
            self.conn.close()

    @contextmanager
    def _transaction(self, write=False):
        # Serialize access by local HTTP handler threads. Mutations and their
        # response snapshots either commit together or roll back together.
        with self._lock, self.conn:
            self.conn.execute("BEGIN IMMEDIATE" if write else "BEGIN")
            try:
                self._hall_exists()
                yield self.conn
            except sqlite3.IntegrityError as error:
                raise ValueError(str(error)) from error

    def _hall_exists(self):
        if not self.conn.execute("SELECT 1 FROM sqlite_schema WHERE type='table' AND name='hall'").fetchone():
            return False
        row = self.conn.execute("SELECT code FROM hall").fetchone()
        if row and row[0] != self.hall_code:
            raise ValueError("This database belongs to a different hall. Choose a separate file.")
        return True

    def init_db(self, seed_demo: bool = True) -> None:
        with self._lock:
            if not self._hall_exists():
                self.conn.executescript(SCHEMA.read_text(encoding="utf-8"))
            with self._transaction(True) as conn:
                if not conn.execute("SELECT 1 FROM hall").fetchone():
                    conn.execute("INSERT INTO hall VALUES(1,?,?)",
                                 (self.hall_code, self.hall_code.title() + " Hall"))
                    for r in ROLES:
                        conn.execute("INSERT INTO role VALUES(?,1)", (r["id"],))
                        conn.execute("INSERT INTO role_duty_state VALUES(?,1,1)", (r["id"],))
                if self.sample_data_dir and not conn.execute("SELECT 1 FROM hollow_page").fetchone():
                    records = load_hollow_records(self.sample_data_dir)
                    conn.executemany("INSERT INTO hollow_page VALUES(?,?,?,?,?,?,?,?,?,?)", (
                        (p["page_id"], p["title"], p["space"], p["owner"], p["last_edited"],
                         p["has_text"], p["text"], json.dumps(p["labels"]),
                         json.dumps(p["reasons"]), json.dumps(p["competing_ids"]))
                        for p in records))
                if seed_demo and not conn.execute("SELECT 1 FROM station").fetchone():
                    self._seed()

    def reset_demo(self) -> None:
        # Build the complete replacement first. A failed CSV import leaves the
        # current hall untouched. SQLite backup replaces the destination atomically.
        with self._lock:
            self._hall_exists()
            fresh = BenchGuideDB(":memory:", self.sample_data_dir, self.hall_code)
            try:
                fresh.init_db()
                fresh.conn.backup(self.conn)
                self._hollow_index = None
            finally:
                fresh.close()

    def _seed(self):
        db = self.conn
        electronics = self.hall_code == "ELECTRONICS"
        fixtures = ELECTRONICS if electronics else WOODCRAFT
        for n, (name, icon, area, safety, revisions, page, copy, checks, steps) in enumerate(fixtures, 1):
            s = f"ST-{n:02d}" if electronics else f"WC-{n:02d}"
            if not self.sample_data_dir:
                page = None
            db.execute("INSERT INTO station(s,h,name,icon,area,safety_class) VALUES(?,1,?,?,?,?)",
                       (s, name, icon, area, safety))
            for spot in ("Hook 1", "Hook 2"):
                db.execute("INSERT INTO spot VALUES(?,?,'HOOK')", (s, spot))
            if s in ("ST-01", "ST-06"):
                db.execute("INSERT INTO spot VALUES(?,'Spare Tray','SPARE')", (s,))
            policy = "POL-EL-2026-1" if electronics else "POL-WC-2026-1"
            db.execute("INSERT INTO station_safety_block VALUES(?,1,?,?)", (s, copy, policy))
            db.execute("INSERT INTO topic VALUES(?,'SHOW')", (name + " setup",))
            db.execute("INSERT INTO card VALUES(?,'main')", (s,))
            if not revisions:
                self._edition(s, 1, steps, checks, "Draft for bench check", page, None)
                continue
            for e in range(1, revisions + 1):
                if e > 1:
                    db.execute("UPDATE edition SET state='WITHDRAWN' WHERE s=? AND state='LIVE'", (s,))
                note = {
                    ("ST-01", 2): "Updated board rev D two-dot stamp check",
                    ("ST-03", 2): "Added tray label comparison",
                    ("ST-06", 2): "Moved battery trays to stores",
                    ("ST-07", 2): "Added board code check",
                    ("ST-07", 3): "Check build code before first sample",
                }.get((s, e), "Initial verified bench card")
                verified = date.today() - timedelta(days=5 + (revisions - e) * 30)
                self._edition(s, e, steps, checks, note, page, verified, baseline=e == 1)
                if e == revisions or s == "ST-06":
                    self._hang(s, e)
                if s == "ST-06" and e == 1:
                    db.execute("UPDATE print_issue SET state='RETURNED' WHERE s=? AND p='Hook 1'", (s,))
            if s == "ST-06":
                # The inspection finds old paper after the first new hook went up.
                self._withdrawal(s, 1, "Old tray card found during handover")
                self._missing(s, "PI-06-S1", "SPARE_MISSING")
            if s in ("ST-04", "ST-10"):
                self._pull(s, "October Hold — no verifier free" if n == 4 else "Oven card needs a bench check")
                if n == 4:
                    self._stop(s)

    def _station(self, s):
        row = self.conn.execute("SELECT * FROM station WHERE s=?", (s,)).fetchone()
        if not row:
            raise ValueError("Station not found in this hall.")
        return row

    def _edition(self, s, e, steps, checks, note, page, verified, *, baseline=False):
        db = self.conn
        station = self._station(s)
        code = _revision(e)
        subject = station["name"] + " setup"
        stamp = verified.isoformat() if verified else None
        week = verified.strftime("%G-W%V") if verified else None
        expiry = (verified + timedelta(days=365)).isoformat() if verified else None
        d = f"{s}-{e}-" + ("bench" if verified else "draft")
        db.execute("INSERT INTO source_document VALUES(?,?,?,?)",
                   (d, "BENCH" if verified else "NOTICE", s, code))
        v = db.execute("SELECT coalesce(max(v),0)+1 FROM card_version WHERE s=?", (s,)).fetchone()[0]
        db.execute("""INSERT INTO card_version VALUES(
                      ?,'main',?,1,?,'SHOW',?,NULL,?,?,?,?,?,?,?,?,?)""",
                   (s, v, d, subject, page, code, json.dumps(steps), json.dumps(checks),
                    note, stamp, week, expiry, TECH))
        db.execute("""INSERT INTO edition VALUES(?,?,1,?,?,?,?, 'Hook 1',?,?,'DRAFT')""",
                   (s, e, code, date.today().year, station["epoch"], LEAD,
                    json.dumps({"hollow_page_id": page}), stamp))
        db.execute("INSERT INTO edition_item VALUES(?,?,1,'main',?,1,1,?)", (s, e, v, e > 1))
        if verified:
            db.execute("UPDATE edition SET state='LIVE' WHERE s=? AND e=?", (s, e))
            db.execute("UPDATE station SET held=0 WHERE s=?", (s,))
            # Keep the seed's generic initial note in history. Only subsequent
            # changes and actual first publications belong on the handover sheet.
            if not baseline:
                db.execute("INSERT INTO change_strip VALUES(?,?,?,?,?)",
                           (s, e, e - 1 if e > 1 else None, note, "VERIFIED" if e > 1 else "MISSING"))

    def _hang(self, s, e, hooks_only=False, spots=None):
        db = self.conn
        hung = False
        version = db.execute("SELECT v FROM edition_item WHERE s=? AND e=?", (s, e)).fetchone()[0]
        for p, kind in db.execute("""SELECT p,copy_class FROM spot t WHERE s=?
                AND NOT EXISTS (SELECT 1 FROM print_issue pi WHERE pi.s=t.s AND pi.p=t.p
                                AND pi.kind='CARD' AND pi.state='OUT')""", (s,)).fetchall():
            if (hooks_only and kind != "HOOK") or (spots is not None and p not in spots):
                continue
            base = f"PI-{s.split('-')[1]}-" + ("H" + p[-1] if kind == "HOOK" else "S1")
            prior = db.execute("SELECT 1 FROM print_issue WHERE i=?", (base,)).fetchone()
            issue = f"{base}-E{e}" if prior else base
            db.execute("""INSERT INTO print_issue VALUES(?,?,?,?,'CARD',?,'main',?,?,'PENDING')""",
                       (issue, issue, s, e, kind, version, p))
            db.execute("UPDATE print_issue SET state='OUT' WHERE i=?", (issue,))
            hung = True
        return hung

    def _event(self, s, reason):
        n = self.conn.execute("SELECT count(*)+1 FROM change_event").fetchone()[0]
        x = f"CHG-{n:04d}"
        self.conn.execute("INSERT INTO change_event VALUES(?,?,?,?)",
                          (x, s, reason, date.today().strftime("%G-W%V")))
        return x

    def _withdrawal(self, s, e, reason):
        x = self._event(s, reason)
        self.conn.execute("INSERT INTO withdrawal(x,s,e) VALUES(?,?,?)", (x, s, e))
        self.conn.execute("""INSERT INTO takedown_item(x,s,e,i)
            SELECT ?,s,e,i FROM print_issue WHERE s=? AND e=? AND state IN ('PENDING','OUT')""",
                          (x, s, e))

    def _pull(self, s, reason):
        db = self.conn
        live = db.execute("SELECT e FROM edition WHERE s=? AND state='LIVE'", (s,)).fetchone()
        if not live:
            raise ValueError("There is no current edition to pull.")
        self._withdrawal(s, live[0], reason)
        db.execute("UPDATE edition SET state='WITHDRAWN' WHERE s=? AND e=?", (s, live[0]))
        db.execute("UPDATE station SET held=(safety_class='SAFETY'),epoch=epoch+1 WHERE s=?", (s,))

    def _settle(self, s, issue, missing=False):
        db = self.conn
        db.execute("""UPDATE takedown_item SET settled=1,removed_by_reporting_shift_end=?,
                      ticked_before_next_shift=1 WHERE s=? AND i=? AND settled=0""",
                   (not missing, s, issue))
        if not missing:
            db.execute("UPDATE print_issue SET state='RETURNED' WHERE s=? AND i=?", (s, issue))
        db.execute("""UPDATE withdrawal SET swept=1 WHERE s=? AND NOT EXISTS (
            SELECT 1 FROM takedown_item t WHERE t.x=withdrawal.x AND t.s=withdrawal.s
              AND t.e=withdrawal.e AND t.settled=0)""", (s,))

    def _clear_hooks(self, s):
        for row in self.conn.execute("""SELECT i FROM takedown_item JOIN print_issue USING(s,e,i)
                WHERE s=? AND settled=0 AND copy_class='HOOK'""", (s,)).fetchall():
            self._settle(s, row[0])

    def _stop(self, s):
        station = self._station(s)
        if station["safety_class"] != "SAFETY" or not station["held"]:
            raise ValueError("Only a pulled safety station can have a Stop Card hung.")
        result = self.conn.execute("UPDATE withdrawal SET stop_card_hung=1 WHERE s=? AND stop_card_hung=0", (s,))
        if not result.rowcount:
            raise ValueError("There is no Stop Card awaiting confirmation.")
        self._clear_hooks(s)

    def _missing(self, s, issue, reason):
        db = self.conn
        if reason not in ("SPARE_MISSING", "DRAWER_OR_APRON", "TRANSFERRED_ROW"):
            raise ValueError("Choose a valid missing spare reason.")
        row = db.execute("""SELECT x,e FROM takedown_item JOIN print_issue USING(s,e,i)
            WHERE s=? AND i=? AND copy_class='SPARE' AND state='OUT'""", (s, issue)).fetchone()
        if not row:
            raise ValueError("Choose a spare from a withdrawal at this station.")
        prior = db.execute("SELECT reason FROM unrecovered_copy_exception WHERE s=? AND i=?", (s, issue)).fetchone()
        if prior:
            if prior[0] != reason:
                raise ValueError("The spare already has a permanent exception record.")
            return
        db.execute("INSERT INTO unrecovered_copy_exception VALUES(?,?,?,?,?,?)",
                   (row["x"], s, row["e"], issue, reason, date.today().strftime("%G-W%V")))
        self._settle(s, issue, missing=True)

    def _check_page(self, page):
        if page is not None and (not isinstance(page, str) or not self.conn.execute(
                "SELECT 1 FROM hollow_page WHERE page_id=?", (page,)).fetchone()):
            raise ValueError("Choose an existing Hollow page or remove the link.")

    def _page(self, row):
        if not row:
            return None
        # The read-only catalog changes only on reset. Keep one metadata lookup
        # per hall, not a full copy of every topic group on each page.
        if self._hollow_index is None:
            rows = self.conn.execute("SELECT page_id,title,last_edited,has_text FROM hollow_page")
            self._hollow_index = {r["page_id"]: dict(r, has_text=bool(r["has_text"])) for r in rows}
            self._competing_counts = competing_counts(self._hollow_index.values())
        result = dict(row)
        result["has_text"] = bool(result["has_text"])
        for key in ("labels", "reasons", "competing_ids"):
            result[key] = json.loads(result.pop(key + "_json"))
        text_count, total = self._competing_counts.get(row["page_id"], (0, 0))
        result.update(competing_text_count=text_count, competing_total_count=total,
                      competing_details=[self._hollow_index[pid].copy() for pid in result["competing_ids"][:12]])
        return result

    def classify_station(self, station_id: str, safety_class: str, actor_role: str) -> dict:
        _require(actor_role, QUALITY)
        if safety_class not in ("SAFETY", "STANDARD"):
            raise ValueError("Choose Safety or Standard.")
        with self._transaction(True) as db:
            if self._station(station_id)["safety_class"] != "UNCLASSIFIED":
                raise ValueError("Quality has already classified this station.")
            db.execute("UPDATE station SET safety_class=? WHERE s=?", (safety_class, station_id))
            return self._detail(station_id)

    def link_hollow_page(self, station_id: str, hollow_page_id: str | None, actor_role: str) -> dict:
        _require(actor_role, TECH)
        with self._transaction(True) as db:
            self._check_page(hollow_page_id)
            detail = self._detail(station_id)
            # Stage links on the editable draft. Verified card versions never change.
            if not db.execute("SELECT 1 FROM edition WHERE s=? AND state='DRAFT'", (station_id,)).fetchone():
                self._edition(station_id, detail["history_count"] + 1, detail["steps"],
                              detail["pre_checks"], "Draft for bench check", hollow_page_id, None)
            db.execute("UPDATE edition SET manifest=? WHERE s=? AND state='DRAFT'",
                       (json.dumps({"hollow_page_id": hollow_page_id}), station_id))
            return self._detail(station_id)

    def author_and_verify_revision(self, station_id: str, actor_role: str, payload: dict) -> dict:
        _require(actor_role, TECH)
        if not isinstance(payload, dict) or payload.get("bench_run_confirmed") is not True:
            raise ValueError("Run the station and confirm the bench check.")
        if payload.get("safety_copy_confirmed") is not True:
            raise ValueError("Confirm the exact safety copy.")
        hang = payload.get("hang_now", False)
        if type(hang) is not bool:
            raise ValueError("Choose whether to hang the verified card now.")
        steps = _lines(payload.get("steps"), "step")
        checks = _lines(payload.get("pre_checks"), "pre-check")
        note = _text(payload.get("change_note"), "change note")
        s = station_id
        with self._transaction(True) as db:
            current = self._detail(s)
            if current["safety_class"] == "UNCLASSIFIED":
                raise ValueError("Quality must classify this station first.")
            if current["floor_status"] == "STOP_PENDING":
                raise ValueError("Confirm the Stop Card is hung before replacing it.")
            if db.execute("SELECT 1 FROM k4_failure").fetchone():
                raise ValueError("A safety breach has halted this hall.")
            page = payload.get("hollow_page_id", current["hollow_page_id"])
            self._check_page(page)
            e = current["history_count"] + 1
            if current["active_edition"]:
                self._withdrawal(s, current["active_edition"], note)
                db.execute("UPDATE edition SET state='WITHDRAWN' WHERE s=? AND state='LIVE'", (s,))
            # Replace only the draft association. Its source and immutable version
            # stay separate from the newly bench-verified source and version.
            db.execute("""DELETE FROM edition_item WHERE s=? AND e IN
                          (SELECT e FROM edition WHERE s=? AND state='DRAFT')""", (s, s))
            db.execute("DELETE FROM edition WHERE s=? AND state='DRAFT'", (s,))
            self._edition(s, e, steps, checks, note, page, date.today())
            # Verification never attests to a takedown. Old paper blocks issuance
            # until the responsible role confirms each swap.
            if hang and db.execute("SELECT 1 FROM issuable WHERE s=? AND e=?", (s, e)).fetchone():
                self._hang(s, e, hooks_only=True)
            detail = self._detail(s)
            # Dry run only. A verified edition awaiting swaps must also fit before
            # we commit it. Never return these bytes or change its issue status.
            proof = pdf_gen.render_bench_card_pdf(dict(detail, issuable=True))
            if verify_pdf_safety_copy(detail["safety_copy"], proof):
                raise ValueError("The printed safety rule does not match the approved wording.")
            pdf_gen.render_change_strip_pdf(self._change_strip_data())
            return detail

    def pull_card(self, station_id: str, actor_role: str, reason: str,
                  october_no_verifier: bool = False) -> dict:
        _require(actor_role, LEAD, TECH)
        reason = _text(reason, "reason for pulling the card")
        if type(october_no_verifier) is not bool:
            raise ValueError("Choose whether this is an October hold.")
        if october_no_verifier:
            reason = "October Hold — no verifier free. " + reason
        with self._transaction(True):
            self._station(station_id)
            self._pull(station_id, reason)
            return self._detail(station_id)

    def confirm_stop_card_hung(self, station_id: str, actor_role: str) -> dict:
        _require(actor_role, LEAD, TECH)
        with self._transaction(True):
            self._stop(station_id)
            return self._detail(station_id)

    def confirm_hook_swapped(self, station_id: str, issue_id: str, actor_role: str) -> dict:
        _require(actor_role, LEAD, TECH)
        s = station_id
        with self._transaction(True) as db:
            if self._station(s)["safety_class"] == "SAFETY":
                _require(actor_role, TECH)
            live = db.execute("SELECT e FROM edition WHERE s=? AND state='LIVE'", (s,)).fetchone()
            if not live:
                raise ValueError("Verify a replacement edition before swapping hooks.")
            stale = db.execute("""SELECT p FROM takedown_item JOIN print_issue USING(s,e,i)
                WHERE s=? AND i=? AND settled=0 AND copy_class='HOOK' AND state='OUT' AND e<>?""",
                               (s, issue_id, live[0])).fetchone()
            if stale:
                self._settle(s, issue_id)
                # Until all old hooks are clear, issuing even one replacement is blocked.
                if not db.execute("""SELECT 1 FROM takedown_item JOIN print_issue USING(s,e,i)
                                     WHERE s=? AND settled=0 AND copy_class='HOOK'""", (s,)).fetchone():
                    # Only swaps confirmed since the last Stop Card qualify. A
                    # hook that was already empty needs its own confirmation.
                    swapped = {r[0] for r in db.execute("""
                        SELECT p FROM takedown_item JOIN print_issue USING(s,e,i)
                        JOIN withdrawal USING(x,s,e)
                        WHERE s=? AND settled=1 AND stop_card_hung=0
                          AND copy_class='HOOK' AND state='RETURNED'""", (s,))}
                    self._hang(s, live[0], hooks_only=True, spots=swapped)
            else:
                # A deferred first hanging has a spot name but no old issue ID.
                if not self._hang(s, live[0], hooks_only=True, spots={issue_id}):
                    raise ValueError("Choose a stale issue or an empty hook at this station.")
            return self._detail(s)

    def log_unrecovered_spare(self, station_id: str, issue_id: str,
                              reason: str, actor_role: str) -> dict:
        _require(actor_role, LEAD, TECH)
        with self._transaction(True):
            self._missing(station_id, issue_id, reason)
            return self._detail(station_id)

    def set_role_duty_state(self, role_id: str, active: bool, deputy_active: bool, actor_role: str) -> dict:
        _require(actor_role, ADMIN)
        if not isinstance(role_id, str) or role_id not in VALID_ROLE_IDS:
            raise ValueError("Choose a valid duty role.")
        if type(active) is not bool or type(deputy_active) is not bool:
            raise ValueError("Set both duty and deputy cover to true or false.")
        with self._transaction(True) as db:
            db.execute("""INSERT INTO role_duty_state(r,active,deputy_active) VALUES(?,?,?)
                          ON CONFLICT(r) DO UPDATE SET active=excluded.active,
                            deputy_active=excluded.deputy_active""", (role_id, active, deputy_active))
            return self._summary()

    def record_safety_breach_k4(self, station_id: str, reason: str, actor_role: str) -> dict:
        _require(actor_role, LEAD, QUALITY, ADMIN)
        reason = _text(reason, "safety breach reason")
        with self._transaction(True) as db:
            if self._station(station_id)["safety_class"] != "SAFETY":
                raise ValueError("Only a safety station may halt the hall.")
            x = self._event(station_id, reason)
            db.execute("INSERT INTO k4_failure VALUES(?,?,?)", (x, station_id, reason))
            return self._summary()

    def _open_withdrawal(self, s, status):
        # Use the latest outstanding reason, but include unsettled copies from
        # every edition. A confirmed Stop Card stays visible after its sweep.
        stopped = status in ("STOP_CARD", "STOP_PENDING")
        rows = self.conn.execute("""
            SELECT w.x,c.reason,t.i,p.p,p.copy_class,p.state,a.rev_code
            FROM withdrawal w JOIN change_event c USING(x,s) JOIN edition a USING(s,e)
            LEFT JOIN takedown_item t ON (t.x,t.s,t.e)=(w.x,w.s,w.e) AND t.settled=0
            LEFT JOIN print_issue p ON p.i=t.i
            WHERE w.s=? AND (t.i IS NOT NULL OR
                (? AND w.e=(SELECT max(e) FROM withdrawal WHERE s=w.s)))
            ORDER BY w.e DESC,p.p""", (s, stopped)).fetchall()
        if not rows:
            return None
        hooks, spares = [], []
        for row in rows:
            if row["i"] is None:
                continue
            items = hooks if row["copy_class"] == "HOOK" else spares
            items.append(dict(issue_id=row["i"], spot=row["p"], rev_code=row["rev_code"],
                              copy_class=row["copy_class"], status="STALE" if row["state"] == "OUT" else row["state"]))
        return dict(change_id=rows[0]["x"], reason=rows[0]["reason"], stop_card_hung=status == "STOP_CARD",
                    pending_hooks=hooks, pending_spares=spares)

    def _detail(self, s, statuses=None, summary=False):
        db = self.conn
        station = self._station(s)
        status = (statuses or station_statuses(db))[s]
        rows = db.execute("""SELECT a.e,a.rev_code,a.state,a.verified_date,a.manifest,a.help_role,
                    cv.owner,cv.change_note,cv.subject,cv.mode,cv.pre_checks_json,cv.body_json,
                    b.approved_copy,b.policy_rev,ok.e IS NOT NULL AS issuable
                FROM edition a JOIN edition_item it USING(s,e,b)
                JOIN card_version cv USING(s,c,v,b) JOIN station_safety_block b USING(s,b)
                LEFT JOIN issuable ok USING(s,e) WHERE a.s=? ORDER BY a.e DESC""", (s,)).fetchall()
        live = next((r for r in rows if r["state"] == "LIVE"), None)
        card = live or rows[0]
        history = [dict(edition=r["e"], rev_code=r["rev_code"], state=r["state"],
                        verified_date=r["verified_date"], verifier_role=r["owner"],
                        change_note=r["change_note"]) for r in rows if r["state"] != "DRAFT"]
        page_id = json.loads(rows[0]["manifest"])["hollow_page_id"]
        page = db.execute("SELECT * FROM hollow_page WHERE page_id=?", (page_id,)).fetchone()
        hooks, missing = [], []
        for p in db.execute("""SELECT t.p,t.copy_class,pi.i,pi.e,a.rev_code,u.reason,u.logged_week
                FROM spot t LEFT JOIN print_issue pi ON pi.s=t.s AND pi.p=t.p
                    AND pi.kind='CARD' AND pi.state='OUT'
                LEFT JOIN edition a ON a.s=pi.s AND a.e=pi.e
                LEFT JOIN unrecovered_copy_exception u ON u.i=pi.i
                WHERE t.s=? ORDER BY t.p""", (s,)):
            hook = dict(issue_id=p["i"], spot=p["p"], rev_code=p["rev_code"])
            if p["reason"]:
                missing.append(dict(hook, reason=p["reason"], logged_week=p["logged_week"]))
                state = "UNRECOVERED"
            elif status == "STOP_CARD" and p["copy_class"] == "HOOK":
                state = "STOP_CARD"
            elif not p["i"]:
                state = "EMPTY"
            elif live and p["e"] == live["e"]:
                state = "CURRENT"
            else:
                state = "STALE"
            hooks.append(dict(hook, status=state, copy_class=p["copy_class"]))
        hint = {
            "READY": "All hooks current",
            "NEEDS_VERIFY": "Run the station and verify the card",
            "UNCLASSIFIED": "Quality must classify this station",
            "SWAP_NEEDED": "Hang the verified revision on each hook" if live else "Verify a replacement card",
            "STOP_CARD": "Stop Card up. Awaiting technician",
            "STOP_PENDING": "Hang and confirm the Stop Card",
        }[status]
        reason = None
        if not card["issuable"]:
            reason = hint
            if db.execute("SELECT 1 FROM k4_failure").fetchone():
                reason = "A safety breach has halted hall issuance."
            elif db.execute("""SELECT count(*) FROM role_duty_state
                    WHERE r IN (?,?) AND (active OR deputy_active)""",
                            (card["owner"], card["help_role"])).fetchone()[0] < 2:
                reason = "Duty vacancy. Restore role or deputy cover."
            elif live and any(h["copy_class"] == "HOOK" and h["status"] == "STALE" for h in hooks):
                reason = "Clear the old hooks before issuing replacements."
            elif live:
                reason = "Check the expiry date, station hold and open reviews."
        result = dict(
            station_id=s, name=station["name"], icon=station["icon"], area=station["area"],
            safety_class=station["safety_class"], floor_status=status, issuable=bool(card["issuable"]),
            issuable_block_reason=reason, active_rev_code=live["rev_code"] if live else None,
            active_edition=live["e"] if live else None, verified_date=live["verified_date"] if live else None,
            verifier_role=card["owner"] if live else None, call_role=card["help_role"], hooks=hooks,
            action_hint=hint, attention_count=0 if status == "READY" else 1,
            hollow_page_id=page_id, hollow_warnings=json.loads(page["labels_json"]) if page else [],
            history_count=len(history))
        if status == "SWAP_NEEDED":
            result["attention_count"] = len(_swap_hooks(result))
        if summary:
            return result
        return dict(result, safety_copy=card["approved_copy"], policy_rev=card["policy_rev"],
                    pre_checks=json.loads(card["pre_checks_json"]), steps=json.loads(card["body_json"]),
                    subject=card["subject"], mode=card["mode"], hollow_page=self._page(page), history=history,
                    open_withdrawal=self._open_withdrawal(s, status), unrecovered_spares=missing)

    def get_station_detail(self, station_id: str) -> dict:
        with self._transaction():
            return self._detail(station_id)

    def render_issuable_bench_card_pdf(self, station_id: str, renderer) -> bytes:
        detail = self.get_station_detail(station_id)
        if not detail["issuable"]:
            raise ValueError("Printing blocked: station is not verified and issuable.")
        edition = detail["active_edition"]
        # Do not hold a lock or a read snapshot while rendering. A concurrent
        # withdrawal, new edition or hall halt must take effect before dispatch.
        pdf = renderer(detail)
        with self._transaction() as db:
            if not db.execute("SELECT 1 FROM issuable WHERE s=? AND e=?", (station_id, edition)).fetchone():
                raise ValueError("Printing blocked: this edition is no longer issuable.")
            return pdf

    def _hall(self):
        hall = self.conn.execute("SELECT code,name FROM hall").fetchone()
        return dict(hall, synthetic_notice=NOTICE)

    def _summary(self):
        db = self.conn
        statuses = station_statuses(db)
        stations = [self._detail(s, statuses, summary=True) for s in statuses]
        totals = Counter(statuses.values())
        counts = {key.lower(): totals[key] for key in ("READY", "SWAP_NEEDED", "NEEDS_VERIFY", "UNCLASSIFIED")}
        counts["stop_card_confirmed"] = totals["STOP_CARD"]
        counts["stop_card_pending"] = totals["STOP_PENDING"]
        counts["stop_card"] = totals["STOP_CARD"] + totals["STOP_PENDING"]
        counts["total_stations"] = len(stations)
        counts["handover_actions"] = counts["stop_card"] + sum(
            row["attention_count"] for row in stations if row["floor_status"] == "SWAP_NEEDED")
        counts["unrecovered_spares"] = db.execute("SELECT count(*) FROM unrecovered_copy_exception").fetchone()[0]
        reasons = [r[0] for r in db.execute("SELECT reason FROM k4_failure ORDER BY x")]
        duty = [dict(role=r, active=bool(active), deputy_active=bool(deputy))
                for r, active, deputy in db.execute("SELECT * FROM role_duty_state ORDER BY rowid")]
        return dict(hall=self._hall(), k4_halted=bool(reasons), k4_reasons=reasons,
                    duty_roles=duty, counts=counts, stations=stations)

    def get_state_summary(self) -> dict:
        with self._transaction():
            return self._summary()

    def _changes(self):
        changes = {}
        for row in self.conn.execute("""
            SELECT s AS station_id,rev_code,summary,verified_date
            FROM change_strip cs JOIN edition USING(s,e)
            WHERE state IN ('LIVE','WITHDRAWN') AND verified_date IS NOT NULL AND season=?
            ORDER BY verified_date DESC,cs.rowid DESC""", (date.today().year,)):
            key = row["station_id"], " ".join(row["summary"].split()).casefold()
            changes.setdefault(key, dict(row))
        return list(changes.values())

    def get_handover_view(self) -> dict:
        with self._transaction() as db:
            stops, swaps, missing = [], [], []
            statuses = station_statuses(db)
            for s, status in statuses.items():
                detail = self._detail(s, statuses)
                if status in ("STOP_CARD", "STOP_PENDING"):
                    stops.append(dict(station_id=s, name=detail["name"], **detail["open_withdrawal"]))
                elif status == "SWAP_NEEDED":
                    for h in _swap_hooks(detail):
                        swaps.append(dict(h, station_id=s, name=detail["name"],
                                          safety_class=detail["safety_class"],
                                          old_rev_code=h["rev_code"], new_rev_code=detail["active_rev_code"]))
                missing.extend(dict(m, station_id=s) for m in detail["unrecovered_spares"])
            return dict(stop_cards=stops, swap_hooks=swaps, missing_spares=missing, recent_changes=self._changes())

    def search_hollow(self, query: str = "", label_filter: str = "", text_only: bool = True,
                      limit: int = 60) -> dict:
        with self._transaction() as db:
            stats = db.execute("""SELECT count(space) AS total_index, total(has_text) AS total_with_text,
                total(has_text AND instr(labels_json,'"placeholder"')>0) AS placeholders,
                total(instr(labels_json,'"no live owner"')>0) AS no_live_owner,
                total(instr(labels_json,'"another version exists"')>0) AS another_version
                FROM hollow_page""").fetchone()
            term = query.strip().lower()
            rows = db.execute("""SELECT * FROM hollow_page WHERE (NOT ? OR has_text)
                AND instr(labels_json,?) AND (instr(lower(page_id),?) OR instr(lower(title),?)
                     OR instr(lower(text),?))
                ORDER BY has_text DESC,space IS NULL DESC,page_id LIMIT ?""",
                              (text_only, json.dumps(label_filter) if label_filter else "",
                               term, term, term, min(max(0, limit), 9003)))
            return dict(stats={k: int(v) for k, v in dict(stats).items()}, items=[self._page(r) for r in rows])

    def get_first_hour_walk_data(self) -> dict:
        with self._transaction() as db:
            spots = [dict(label="Hall entrance", location="Walk sheet and current change strip")]
            spots.extend(dict(label=area, location=codes) for area, codes in db.execute(
                "SELECT area,group_concat(s, ', ') FROM station GROUP BY area ORDER BY area"))
            return dict(hall_name=self._hall()["name"], safety_basics=[STOP_CARD_COPY, BLAME_FREE_FOOTER],
                        spots=spots, contacts=[dict(role=LEAD, description="Stop or ask for help"),
                                               dict(role=TECH, description="Bench setup and card checks")])

    def _change_strip_data(self):
        statuses = station_statuses(self.conn)
        stations = [dict(row, floor_status=statuses[row["station_id"]]) for row in self.conn.execute("""
            SELECT m.s AS station_id,m.name,m.safety_class,a.rev_code FROM station m
            LEFT JOIN edition a ON a.s=m.s AND a.state='LIVE' ORDER BY m.s""")]
        return dict(hall_name=self._hall()["name"], changes=self._changes(), stations=stations)

    def get_change_strip_data(self) -> dict:
        with self._transaction():
            return self._change_strip_data()

    def get_weekly_report(self) -> dict:
        with self._transaction() as db:
            return build_weekly_hall_report(db)

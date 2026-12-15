"""Draft by Codex, 15 December 2026. Not reviewed by the team."""
import sqlite3
from collections import Counter
from datetime import date

from .contracts import COUNCIL_MIN_CELL_FLOOR


def suppress_counts(counts: dict[str, int], floor: int = COUNCIL_MIN_CELL_FLOOR,
                    single_unit_risk: bool = False) -> dict[str, dict]:
    """Protect disjoint cells. A caller publishing a separate total must protect it too."""
    if type(floor) is not int or floor < 1:
        raise ValueError("The disclosure floor must be a positive integer.")
    if any(type(v) is not int or v < 0 for v in counts.values()):
        raise ValueError("Equipment counts must be non-negative integers.")
    if single_unit_risk:
        label = "Protected (small unit)"
        hidden = {k for k, v in counts.items() if v}
    else:
        # Revealing which cell is the complement can expose both counts by subtraction.
        label = f"Protected (< {floor} rule)"
        hidden = {k for k, v in counts.items() if 0 < v < floor}
        if len(hidden) == 1 or 0 < sum(counts[k] for k in hidden) < floor:
            # Stable tie-breaking preserves the caller's category order.
            candidates = [k for k, v in counts.items() if v and k not in hidden]
            if candidates:
                hidden.add(min(candidates, key=counts.get))
    return {
        k: {"display": label if k in hidden else str(v), "suppressed": k in hidden,
            "raw_hidden": k in hidden, "value": None if k in hidden else v}
        for k, v in counts.items()
    }


def station_statuses(conn: sqlite3.Connection) -> dict[str, str]:
    """One classification for the floor grid, handover and the S2 denominator."""
    return dict(conn.execute("""
        SELECT m.s, CASE
          WHEN m.safety_class='UNCLASSIFIED' THEN 'UNCLASSIFIED'
          WHEN m.safety_class='SAFETY' AND m.held=1 AND EXISTS (
              SELECT 1 FROM withdrawal WHERE s=m.s AND stop_card_hung=0) THEN 'STOP_PENDING'
          WHEN m.safety_class='SAFETY' AND m.held=1 AND EXISTS (
              SELECT 1 FROM withdrawal WHERE s=m.s AND stop_card_hung=1) THEN 'STOP_CARD'
          WHEN EXISTS (SELECT 1 FROM print_issue p
              WHERE p.s=m.s AND p.copy_class='HOOK' AND p.state='OUT'
                AND p.kind='CARD' AND p.e IS NOT a.e) THEN 'SWAP_NEEDED'
          WHEN a.e IS NULL THEN 'NEEDS_VERIFY'
          WHEN EXISTS (SELECT 1 FROM spot t WHERE t.s=m.s AND t.copy_class='HOOK'
              AND NOT EXISTS (SELECT 1 FROM print_issue p
                  WHERE p.s=m.s AND p.p=t.p AND p.e=a.e AND p.kind='CARD'
                    AND p.state='OUT')) THEN 'SWAP_NEEDED'
          WHEN ok.e IS NULL THEN 'NEEDS_VERIFY'
          ELSE 'READY' END
        FROM station m
        LEFT JOIN edition a ON a.s=m.s AND a.state='LIVE'
        LEFT JOIN issuable ok ON ok.s=m.s AND ok.e=a.e
        ORDER BY m.s
    """))


def build_weekly_hall_report(conn: sqlite3.Connection,
                             floor: int = COUNCIL_MIN_CELL_FLOOR,
                             single_unit_risk: bool | None = None) -> dict:
    code, name = conn.execute("SELECT code,name FROM hall WHERE h=1").fetchone()
    counts = Counter(station_statuses(conn).values())
    total = counts.total()
    history = conn.execute("""
        SELECT count(DISTINCT s) FROM edition
        WHERE state IN ('LIVE','WITHDRAWN') AND verified_date IS NOT NULL
    """).fetchone()[0]
    # Staffing risk can be supplied without storing or querying a personal roster.
    small = total < floor if single_unit_risk is None else single_unit_risk
    covered = suppress_counts({
        "verified_current": counts["READY"],
        "stop_card": counts["STOP_CARD"],
        "unchecked": total - counts["READY"] - counts["STOP_CARD"],
    }, floor, small)
    for key, label in (("verified_current", "Verified Current"), ("stop_card", "Stop Card Up"),
                       ("unchecked", "Unchecked / Pending")):
        covered[key]["label"] = label
    # Even though the report shows only one cell, protect its implicit complement.
    history_cells = suppress_counts({"with": history, "without": total - history}, floor, small)
    share = history_cells["with"]
    if not small and history_cells["without"]["suppressed"]:
        share = history_cells["without"]
    share["label"] = "Stations with Verified History"
    if not share["suppressed"] and total and not small:
        share["display"] = f"{history} of {total} ({history / total:.0%})"
    return {
        "hall_code": code,
        "hall_name": name,
        "snapshot_week": date.today().strftime("%G-W%V"),
        "cadence": "Weekly snapshot only",
        "suppression_floor": floor,
        "council_notice": f"Equipment and hall totals only. Zero elf records. Counts under {floor} and complementary cells are hidden.",
        "total_stations": None if small else total,
        "s2_coverage": covered,
        "history_coverage": share,
        "governance_guarantees": [
            "Zero elf tables in database (AF-E3)",
            "No names, roles, shift times, or durations in reports",
            "Single-hall only — no hall-vs-hall people comparisons",
        ],
    }

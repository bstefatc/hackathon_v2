"""Single-command 3-tier verification runner (`python -B -m process.ci`)."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

from .check import run_check
from .doc_truth import run_doc_truth
from .evidence import emit_evidence_pack
from .guard import check_zero_egress_and_ai, run_tier1_guards
from .std_checks import run_std_checks


def run_tier1(repo_root: Path, *, scope: str) -> tuple[bool, list[str]]:
    messages: list[str] = []
    check_errs = run_check(repo_root)
    for e in check_errs:
        messages.append(f"[CHECK:{e.code}] {e.path}:{e.line}: {e.message}")

    guard_viols = run_tier1_guards(repo_root)
    for v in guard_viols:
        messages.append(f"[{v.gate}:{v.rule}] {v.path}:{v.line}: {v.message}")

    std_errs = run_std_checks(repo_root, ast_only=(scope == "worktree"))
    for s in std_errs:
        messages.append(f"[STD:{s.check}] {s.path}: {s.message}")

    if scope == "integration":
        for d in run_doc_truth(repo_root):
            messages.append(f"[DOC_TRUTH] {d.path}: {d.message}")

    return len(messages) == 0, messages


def run_tier2(repo_root: Path) -> tuple[bool, list[str]]:
    messages: list[str] = []
    for v in check_zero_egress_and_ai(repo_root / "app"):
        messages.append(f"[{v.gate}:{v.rule}] {v.path}:{v.line}: {v.message}")

    tests_dir = repo_root / "tests"
    if tests_dir.exists():
        # Run stdlib unittest discovery for deterministic zero-external-dep delivery & unit tests
        proc = subprocess.run(
            [sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests/delivery", "-v"],
            cwd=str(repo_root),
            text=True,
            capture_output=True,
            check=False,
        )
        if proc.returncode != 0:
            messages.append(f"[TIER2:UNITTEST] tests/delivery failed:\n{proc.stdout}\n{proc.stderr}")

    return len(messages) == 0, messages


def run_tier3(repo_root: Path, *, release_check: bool) -> tuple[bool, list[str]]:
    e2e_dir = repo_root / "tests" / "e2e"
    if not e2e_dir.exists() or not list(e2e_dir.glob("test_*.py")):
        return True, ["[TIER3] No tests/e2e/test_*.py present yet (skipped until app emerges)."]

    runs = 3 if release_check else 1
    messages: list[str] = []
    for i in range(1, runs + 1):
        proc = subprocess.run(
            [sys.executable, "-B", "-m", "pytest", "tests/e2e", "--retries=0", "-q"],
            cwd=str(repo_root),
            text=True,
            capture_output=True,
            check=False,
        )
        if proc.returncode != 0:
            messages.append(f"[TIER3:RUN-{i}] Playwright E2E failed:\n{proc.stdout}\n{proc.stderr}")
            return False, messages
    return True, [f"[TIER3] Passed {runs}x consecutive E2E run(s)."]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -B -m process.ci")
    parser.add_argument("--tier", default="all", choices=["1", "2", "3", "all"])
    parser.add_argument("--scope", default="integration", choices=["worktree", "integration"])
    parser.add_argument("--demo", action="store_true", help="Fast <15s stage demo check (Tier 1 + Tier 2).")
    parser.add_argument("--release-check", action="store_true", help="Run 3x consecutive clean Tier 3 E2E soak.")
    parser.add_argument("--emit-evidence", action="store_true", help="Emit 5-artifact evidence pack.")
    parser.add_argument("--run-id", default=None)
    parser.add_argument("--json-out", default=None)
    args = parser.parse_args(argv)

    repo_root = Path.cwd().resolve()
    tiers = {"1", "2"} if args.demo else ({"1", "2", "3"} if args.tier == "all" else {args.tier})
    results: dict[str, Any] = {"ok": True, "scope": args.scope}

    if "1" in tiers:
        ok1, msg1 = run_tier1(repo_root, scope=args.scope)
        results["tier1"] = {"status": "PASS" if ok1 else "FAIL", "messages": msg1}
        results["ok"] = results["ok"] and ok1

    if "2" in tiers:
        ok2, msg2 = run_tier2(repo_root)
        results["tier2"] = {"status": "PASS" if ok2 else "FAIL", "messages": msg2}
        results["ok"] = results["ok"] and ok2

    if "3" in tiers:
        ok3, msg3 = run_tier3(repo_root, release_check=args.release_check)
        results["tier3"] = {"status": "PASS" if ok3 else "FAIL", "messages": msg3}
        results["ok"] = results["ok"] and ok3

    if args.json_out:
        Path(args.json_out).write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")

    if args.emit_evidence and results["ok"]:
        rid = args.run_id or dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d-%H%M%S")
        emit_evidence_pack(repo_root, run_id=rid, ci_results=results, promote_latest=True)

    for key in ("tier1", "tier2", "tier3"):
        if key not in results:
            continue
        block = results[key]
        print(f"{key.upper()}: {block['status']}")
        for m in block["messages"]:
            print(f"  {m}", file=sys.stderr if block["status"] == "FAIL" else sys.stdout)

    return 0 if results["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())

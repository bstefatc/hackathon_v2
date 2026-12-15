"""CLI entrypoint: `python -B -m orchestrator <run|step|verify|status>`."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

from .runner import Orchestrator


def _latest_run_id(repo_root: Path) -> str | None:
    runs_dir = repo_root / ".orchestrator" / "runs"
    if not runs_dir.exists():
        return None
    dirs = sorted((p.name for p in runs_dir.iterdir() if p.is_dir()), reverse=True)
    return dirs[0] if dirs else None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -B -m orchestrator",
        description="Single-provider Claude Code L3-L4 delivery orchestrator (outside T3 Code).",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_run = sub.add_parser("run", help="Run preflight + delivery pipeline (or resume latest run).")
    p_run.add_argument("--run-id", default=None)
    p_run.add_argument("--model-profile", default="tiered", choices=["tiered", "opus-only"])
    p_run.add_argument("--allow-same-model-review", action="store_true")
    p_run.add_argument("--budget-usd", type=float, default=50.0)
    p_run.add_argument("--max-workers", type=int, default=2)
    p_run.add_argument("--cli-smoke", action="store_true", help="Include 1-turn live claude -p smoke in Phase 0.")
    p_run.add_argument("--curveball", action="store_true", help="Compute contract diff from --base-run.")
    p_run.add_argument("--base-run", default=None, help="Previous green run ID for Curveball delta.")
    p_run.add_argument("--pause-after-plan", action="store_true", help="Stop after Phase 1 plan validation.")
    p_run.add_argument("--intervention-reason", default="", help="Log a planned or unplanned human intervention.")

    p_step = sub.add_parser("step", help="L3 interactive step driver (preflight|plan|review|rc).")
    p_step.add_argument("action", choices=["preflight", "plan", "review", "rc"])
    p_step.add_argument("--run-id", default=None)
    p_step.add_argument("--model-profile", default="tiered", choices=["tiered", "opus-only"])
    p_step.add_argument("--allow-same-model-review", action="store_true")
    p_step.add_argument("--cli-smoke", action="store_true")

    p_ver = sub.add_parser("verify", help="Run single-command 3-tier verification (`process.ci`).")
    p_ver.add_argument("--tier", default="all", choices=["1", "2", "3", "all", "demo"])
    p_ver.add_argument("--scope", default="integration", choices=["worktree", "integration"])
    p_ver.add_argument("--release-check", action="store_true")
    p_ver.add_argument("--emit-evidence", action="store_true")

    p_stat = sub.add_parser("status", help="Show latest or named run status.")
    p_stat.add_argument("--run-id", default=None)

    args = parser.parse_args(argv)
    repo_root = Path.cwd().resolve()

    if args.command == "verify":
        cmd = [sys.executable, "-B", "-m", "process.ci"]
        if args.tier == "demo":
            cmd.append("--demo")
        else:
            cmd.extend(["--tier", args.tier, "--scope", args.scope])
        if args.release_check:
            cmd.append("--release-check")
        if args.emit_evidence:
            cmd.append("--emit-evidence")
        return subprocess.run(cmd, cwd=str(repo_root), check=False).returncode

    if args.command == "status":
        rid = args.run_id or _latest_run_id(repo_root)
        if not rid:
            print("No orchestrator runs found under .orchestrator/runs/.")
            return 0
        orc = Orchestrator(repo_root, run_id=rid)
        print(orc.format_status())
        return 0

    if args.command == "step":
        rid = args.run_id or _latest_run_id(repo_root)
        orc = Orchestrator(
            repo_root,
            run_id=rid,
            model_profile=args.model_profile,
            allow_same_model=args.allow_same_model_review,
        )
        if args.action == "preflight":
            errs = orc.preflight(run_cli_smoke=args.cli_smoke)
            if errs:
                print("PREFLIGHT FAILED:\n- " + "\n- ".join(errs), file=sys.stderr)
                return 1
            print(f"PREFLIGHT OK (run_id={orc.run_id}, auth={orc.auth_mode})")
            return 0
        if args.action == "plan":
            plan = orc.run_plan()
            print(json.dumps(plan, indent=2))
            return 0
        if args.action == "review":
            ci = orc.run_tier_ci(tier="all", scope="integration")
            summary = f"exit={ci.returncode}\n{ci.stdout[-2000:]}"
            out = orc.run_dual_review(integration_branch=orc.state["integration_branch"], ci_summary=summary)
            print(json.dumps(out, indent=2))
            return 0 if out["passed"] else 1
        if args.action == "rc":
            tag = orc.prepare_rc()
            print(f"RC READY: local annotated tag {tag} created (NOT pushed). See evidence/latest/RELEASE_INSTRUCTIONS.md")
            return 0

    if args.command == "run":
        orc = Orchestrator(
            repo_root,
            run_id=args.run_id,
            model_profile=args.model_profile,
            allow_same_model=args.allow_same_model_review,
            budget_usd=args.budget_usd,
            max_workers=args.max_workers,
        )
        if args.intervention_reason:
            orc.record_human_intervention("HUMAN_NOTE", args.intervention_reason)

        errs = orc.preflight(run_cli_smoke=args.cli_smoke)
        if errs:
            print("PREFLIGHT FAILED:\n- " + "\n- ".join(errs), file=sys.stderr)
            return 1

        curveball_diff = ""
        if args.curveball:
            if not args.base_run:
                print("--curveball requires --base-run <prev-run-id>", file=sys.stderr)
                return 2
            base_state_path = repo_root / ".orchestrator" / "runs" / args.base_run / "run-state.json"
            base_state = json.loads(base_state_path.read_text(encoding="utf-8"))
            base_sha = base_state["last_green_contract_sha"]
            diff_proc = subprocess.run(
                ["git", "-C", str(repo_root), "diff", f"{base_sha}..HEAD", "--", "contracts/", "standards.md"],
                text=True,
                capture_output=True,
                check=True,
            )
            curveball_diff = diff_proc.stdout.strip()
            if not curveball_diff:
                print("Curveball diff is empty: commit contract edits before running --curveball.", file=sys.stderr)
                return 2

        plan = orc.run_plan(curveball_diff=curveball_diff)
        print(f"Plan validated ({len(plan['work_units'])} WUs, {len(plan['blind_test_units'])} blind test units).")
        if args.pause_after_plan:
            print(orc.format_status())
            return 0
        orc.execute_plan(plan)
        print(orc.format_status())
        return 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

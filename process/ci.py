"""Single deterministic CI release gate: python -m process.ci"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def _run(label: str, cmd: list[str], cwd: Path) -> int:
    print(f"\n--- [{label}] {' '.join(cmd)} ---")
    proc = subprocess.run(cmd, cwd=str(cwd))
    if proc.returncode != 0:
        print(f"FAILED: {label} (exit {proc.returncode})")
    return proc.returncode


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    py = sys.executable

    steps: list[tuple[str, list[str]]] = [
        ("Canonical Knowledge Checker", [py, "process/check.py"]),
        (
            "Bench Guide Guardrails (AF-E1..AF-E3, AF-E6, AF-E7)",
            [
                py,
                "-m",
                "process.guard",
                "check",
                "--repo-root",
                str(repo_root),
                "--proposal",
                "proposals/gate-1-bench-guide-zero-runtime-ai.md",
                "--schema",
                "proposals/bench-guide-schema.sql",
                "--prep-dir",
                "tools/offline_prep",
            ],
        ),
        (
            "Executable AI Failure & Mutation Suite (AF-E1..AF-E6, AF-R2)",
            [py, "-m", "unittest", "discover", "-s", "tests/ai_failures", "-v"],
        ),
    ]

    for label, cmd in steps:
        rc = _run(label, cmd, repo_root)
        if rc != 0:
            return rc

    print("\nALL CI GUARDRAIL GATES PASSED.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

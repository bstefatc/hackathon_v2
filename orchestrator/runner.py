"""Resumable 8-phase single-provider Claude Code delivery runner (Python stdlib)."""

from __future__ import annotations

import concurrent.futures
import datetime as dt
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

from .claude_cli import AgentResult, detect_auth_mode, invoke_claude
from .schemas import PLAN_SCHEMA, REVIEW_SCHEMA, evaluate_review_verdict, validate_work_plan
from .worktree import (
    commit_worktree_changes,
    create_worktree,
    merge_branch_into,
    prune_stale_worktrees,
    remove_worktree,
    verify_worktree_fence,
)

MODEL_PROFILES: dict[str, dict[str, str]] = {
    "tiered": {
        "planner": "claude-opus-4-6",
        "spine": "claude-sonnet-4-6",
        "builder": "claude-sonnet-4-6",
        "blind_tester": "claude-sonnet-4-6",
        "reviewer": "claude-opus-4-6",
        "fixer": "claude-sonnet-4-6",
    },
    "opus-only": {
        "planner": "claude-opus-4-6",
        "spine": "claude-opus-4-6",
        "builder": "claude-opus-4-6",
        "blind_tester": "claude-opus-4-6",
        "reviewer": "claude-opus-4-6",
        "fixer": "claude-opus-4-6",
    },
}


def _utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _atomic_write_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(payload, indent=2, sort_keys=False) + "\n", encoding="utf-8")
    os.replace(tmp, path)


def _git_output(repo_root: Path, *args: str) -> str:
    proc = subprocess.run(
        ["git", "-C", str(repo_root), *args],
        text=True,
        encoding="utf-8",
        capture_output=True,
        check=True,
    )
    return proc.stdout.strip()


class Orchestrator:
    """Thin resumable L4 runner backed by deterministic `process.ci` gates."""

    def __init__(
        self,
        repo_root: Path,
        *,
        run_id: str | None = None,
        model_profile: str = "tiered",
        allow_same_model: bool = False,
        budget_usd: float = 50.0,
        max_workers: int = 2,
    ) -> None:
        self.repo_root = repo_root.resolve()
        self.run_id = run_id or dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d-%H%M%S")
        if model_profile not in MODEL_PROFILES:
            raise ValueError(f"Unknown model_profile: {model_profile}")
        if model_profile == "opus-only" and not allow_same_model:
            raise ValueError(
                "model_profile='opus-only' requires --allow-same-model-review (Goal 4 waiver)."
            )
        self.model_profile = model_profile
        self.models = MODEL_PROFILES[model_profile]
        self.allow_same_model = allow_same_model
        self.budget_usd = budget_usd
        self.max_workers = max(1, min(3, max_workers))
        self.auth_mode = detect_auth_mode()

        self.run_dir = self.repo_root / ".orchestrator" / "runs" / self.run_id
        self.state_path = self.run_dir / "run-state.json"
        self.events_path = self.run_dir / "events.jsonl"
        self.logs_dir = self.run_dir / "logs"
        self.state = self._load_or_init_state()

    def _load_or_init_state(self) -> dict[str, Any]:
        if self.state_path.exists():
            return json.loads(self.state_path.read_text(encoding="utf-8"))
        base_sha = _git_output(self.repo_root, "rev-parse", "HEAD")
        state = {
            "run_id": self.run_id,
            "created_at": _utc_now(),
            "base_sha": base_sha,
            "last_green_contract_sha": base_sha,
            "integration_branch": f"orc/{self.run_id}/integration",
            "model_profile": self.model_profile,
            "allow_same_model": self.allow_same_model,
            "auth_mode": self.auth_mode,
            "status": "INIT",
            "budget": {
                "max_usd": self.budget_usd,
                "spent_usd": 0.0,
                "tokens_in": 0,
                "tokens_out": 0,
                "cache_read_tokens": 0,
            },
            "human_interventions": [],
            "nodes": {},
        }
        _atomic_write_json(self.state_path, state)
        return state

    def _save_state(self) -> None:
        self.state["updated_at"] = _utc_now()
        _atomic_write_json(self.state_path, self.state)

    def _log_event(self, kind: str, **payload: Any) -> None:
        self.events_path.parent.mkdir(parents=True, exist_ok=True)
        record = {"ts": _utc_now(), "run_id": self.run_id, "kind": kind, **payload}
        with self.events_path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(record) + "\n")

    def _record_usage(self, res: AgentResult, node_id: str) -> None:
        b = self.state["budget"]
        b["spent_usd"] = round(float(b["spent_usd"]) + res.cost_usd, 6)
        b["tokens_in"] = int(b["tokens_in"]) + res.input_tokens
        b["tokens_out"] = int(b["tokens_out"]) + res.output_tokens
        b["cache_read_tokens"] = int(b["cache_read_tokens"]) + res.cache_read_tokens
        self._log_event(
            "agent_call",
            node_id=node_id,
            model=res.model,
            ok=res.ok,
            cost_usd=res.cost_usd,
            tokens_in=res.input_tokens,
            tokens_out=res.output_tokens,
            auth_mode=res.auth_mode,
            session_id=res.session_id,
            error=res.error,
        )
        self._save_state()

    def _check_budget(self) -> None:
        if self.auth_mode != "api_key" or self.budget_usd <= 0:
            return
        spent = float(self.state["budget"]["spent_usd"])
        if spent >= self.budget_usd:
            self.state["status"] = "PAUSED_BUDGET"
            self._save_state()
            raise RuntimeError(
                f"Budget ceiling reached (${spent:.2f} >= ${self.budget_usd:.2f}). "
                "Raise --budget-usd via Run Owner override to resume."
            )

    def record_human_intervention(self, category: str, reason: str, node_id: str = "") -> None:
        entry = {
            "ts": _utc_now(),
            "category": category,
            "node_id": node_id,
            "reason": reason,
        }
        self.state["human_interventions"].append(entry)
        self._log_event("human_intervention", **entry)
        self._save_state()

    def _read_json(self, relpath: str) -> dict[str, Any]:
        return json.loads((self.repo_root / relpath).read_text(encoding="utf-8"))

    def preflight(self, *, run_cli_smoke: bool = False) -> list[str]:
        """Phase 0: 5-point deterministic preflight before burning tokens."""
        errors: list[str] = []

        # 1. decisions.md & contracts presence + finalized check
        decisions_path = self.repo_root / "decisions.md"
        if not decisions_path.exists():
            errors.append("Missing decisions.md (Rule 7: team decisions must be recorded first).")
        else:
            text = decisions_path.read_text(encoding="utf-8")
            if "PENDING_TEAM_DECISION" in text:
                errors.append(
                    "decisions.md still contains PENDING_TEAM_DECISION; finalize human decisions before running."
                )

        for rel in (
            "standards.md",
            "contracts/profile.json",
            "contracts/requirements.json",
            "contracts/entries.json",
            "contracts/layers.json",
        ):
            p = self.repo_root / rel
            if not p.exists():
                errors.append(f"Missing required contract file: {rel}")
            elif p.suffix == ".json":
                try:
                    data = json.loads(p.read_text(encoding="utf-8"))
                    if data.get("status") == "draft_pending_decision":
                        errors.append(f"{rel} is still marked draft_pending_decision.")
                except json.JSONDecodeError as exc:
                    errors.append(f"Invalid JSON in {rel}: {exc}")

        # 2. Prune stale worktrees & test external worktree create/remove
        prune_stale_worktrees(self.repo_root)
        try:
            wt = create_worktree(
                repo_root=self.repo_root,
                run_id=self.run_id,
                unit_id="preflight-smoke",
                attempt=0,
                base_ref="HEAD",
            )
            remove_worktree(self.repo_root, wt.path)
            subprocess.run(
                ["git", "-C", str(self.repo_root), "branch", "-D", wt.branch],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                check=False,
            )
        except Exception as exc:  # noqa: BLE001
            errors.append(f"External worktree preflight failed: {exc}")

        # 3. Baseline Tier 1 worktree CI
        ci_proc = subprocess.run(
            [sys.executable, "-B", "-m", "process.ci", "--tier", "1", "--scope", "worktree"],
            cwd=str(self.repo_root),
            text=True,
            capture_output=True,
            check=False,
        )
        if ci_proc.returncode != 0:
            errors.append(f"Baseline Tier 1 CI failed:\n{ci_proc.stdout}\n{ci_proc.stderr}")

        # 4. Optional 1-turn Claude CLI production-flag smoke test
        if run_cli_smoke:
            smoke_schema = {
                "type": "object",
                "required": ["ok"],
                "properties": {"ok": {"type": "boolean"}},
            }
            res = invoke_claude(
                prompt='Return {"ok": true} immediately.',
                cwd=self.repo_root,
                model=self.models["builder"],
                read_only=True,
                max_turns=2,
                timeout_s=60,
                json_schema=smoke_schema,
                log_path=self.logs_dir / "preflight-smoke.log",
            )
            self._record_usage(res, "PREFLIGHT_SMOKE")
            if not res.ok or not (res.structured_output or {}).get("ok"):
                errors.append(f"Claude CLI smoke test failed: {res.error}")

        self._log_event("preflight", ok=len(errors) == 0, errors=errors)
        return errors

    def run_tier_ci(self, *, tier: str = "all", scope: str = "integration", release_check: bool = False) -> subprocess.CompletedProcess[str]:
        cmd = [sys.executable, "-B", "-m", "process.ci", "--tier", tier, "--scope", scope]
        if release_check:
            cmd.extend(["--release-check", "--emit-evidence"])
        return subprocess.run(cmd, cwd=str(self.repo_root), text=True, capture_output=True, check=False)

    def _run_fenced_worker(
        self,
        *,
        unit_id: str,
        prompt: str,
        agent_file: Path,
        model: str,
        owned_paths: list[str],
        base_ref: str,
        max_turns: int,
        timeout_s: int,
        blind_strip_app: bool = False,
    ) -> str:
        """Run a builder or blind-tester inside an isolated external worktree with 1 retry on fence breach."""
        self._check_budget()
        last_err = ""
        for attempt in (1, 2):
            wt = create_worktree(
                repo_root=self.repo_root,
                run_id=self.run_id,
                unit_id=unit_id,
                attempt=attempt,
                base_ref=base_ref,
                blind_strip_app=blind_strip_app,
            )
            log_path = self.logs_dir / f"{unit_id}-t{attempt}.log"
            full_prompt = prompt if attempt == 1 else f"{prompt}\n\nPREVIOUS ATTEMPT FAILED:\n{last_err}"

            def _on_start(pid: int) -> None:
                self.state["nodes"][unit_id] = {
                    "status": "RUNNING",
                    "pid": pid,
                    "attempt": attempt,
                    "model": model,
                    "log_path": str(log_path),
                    "started_at": _utc_now(),
                }
                self._save_state()

            try:
                res = invoke_claude(
                    prompt=full_prompt,
                    cwd=wt.path,
                    model=model,
                    read_only=False,
                    max_turns=max_turns,
                    timeout_s=timeout_s,
                    system_prompt_file=agent_file,
                    max_budget_usd=4.0 if self.auth_mode == "api_key" else None,
                    log_path=log_path,
                    on_start=_on_start,
                )
                self._record_usage(res, unit_id)
                if not res.ok:
                    last_err = f"Agent error: {res.error}"
                    continue

                fence = verify_worktree_fence(wt, owned_paths)
                if not fence.ok:
                    last_err = "FENCE_VIOLATION:\n" + "\n".join(fence.violations)
                    self._log_event("fence_violation", unit_id=unit_id, violations=fence.violations)
                    continue

                # Tier 1 worktree gate
                t1 = subprocess.run(
                    [sys.executable, "-B", "-m", "process.ci", "--tier", "1", "--scope", "worktree"],
                    cwd=str(wt.path),
                    text=True,
                    capture_output=True,
                    check=False,
                )
                if t1.returncode != 0:
                    last_err = f"Tier 1 worktree CI failed:\n{t1.stdout}\n{t1.stderr}"
                    continue

                commit_sha = commit_worktree_changes(wt, f"[orc:{unit_id}] complete scoped work unit", fence.changed_files)
                self.state["nodes"][unit_id] = {
                    "status": "GREEN",
                    "attempt": attempt,
                    "model": model,
                    "branch": wt.branch,
                    "commit_sha": commit_sha,
                    "changed_files": fence.changed_files,
                    "finished_at": _utc_now(),
                }
                self._save_state()
                return wt.branch
            finally:
                remove_worktree(self.repo_root, wt.path)

        self.state["nodes"][unit_id] = {"status": "ESCALATED_HUMAN", "error": last_err, "finished_at": _utc_now()}
        self.state["status"] = "ESCALATED_HUMAN"
        self._save_state()
        self.record_human_intervention("ESC_WORKER_FAILURE", last_err, node_id=unit_id)
        raise RuntimeError(f"Unit {unit_id} escalated to human after 2 attempts:\n{last_err}")

    def run_plan(self, *, curveball_diff: str = "") -> dict[str, Any]:
        """Phase 1: Opus read-only planner + deterministic DAG/coverage validation."""
        self._check_budget()
        reqs = self._read_json("contracts/requirements.json")
        entries = self._read_json("contracts/entries.json")
        layers = self._read_json("contracts/layers.json")
        profile = self._read_json("contracts/profile.json")
        standards = (self.repo_root / "standards.md").read_text(encoding="utf-8")

        prompt = (
            "Produce a minimal, collision-free delivery work plan strictly matching the JSON schema.\n"
            f"PROFILE:\n{json.dumps(profile, indent=2)}\n"
            f"REQUIREMENTS:\n{json.dumps(reqs, indent=2)}\n"
            f"ENTRIES:\n{json.dumps(entries, indent=2)}\n"
            f"LAYERS:\n{json.dumps(layers, indent=2)}\n"
            f"STANDARDS:\n{standards}\n"
        )
        if curveball_diff:
            prompt += f"\nCURVEBALL CONTRACT DIFF (plan ONLY impacted units):\n{curveball_diff}\n"

        res = invoke_claude(
            prompt=prompt,
            cwd=self.repo_root,
            model=self.models["planner"],
            read_only=True,
            max_turns=15,
            timeout_s=300,
            system_prompt_file=self.repo_root / ".claude/agents/planner.md",
            json_schema=PLAN_SCHEMA,
            max_budget_usd=2.5 if self.auth_mode == "api_key" else None,
            log_path=self.logs_dir / "phase1-plan.log",
        )
        self._record_usage(res, "PHASE1_PLAN")
        if not res.ok or not res.structured_output:
            raise RuntimeError(f"Planner failed: {res.error}")

        val = validate_work_plan(res.structured_output, reqs, entries)
        if not val.ok:
            raise RuntimeError("Plan failed deterministic validation:\n- " + "\n- ".join(val.errors))

        plan_path = self.run_dir / "work-plan.json"
        _atomic_write_json(plan_path, res.structured_output)
        self.state["nodes"]["PHASE1_PLAN"] = {"status": "GREEN", "plan_path": str(plan_path), "finished_at": _utc_now()}
        self._save_state()
        return res.structured_output

    def run_dual_review(self, *, integration_branch: str, ci_summary: str) -> dict[str, Any]:
        """Phase 5: Two parallel focused read-only Opus review lenses."""
        diff_stat = _git_output(self.repo_root, "diff", "--stat", f"{self.state['base_sha']}..{integration_branch}")
        lenses = [
            (
                "LENS_1_SECURITY_SAFETY",
                "Audit security, privacy, Works Council suppression, safety/Stop Card blocks, DB triggers/PRAGMA foreign_keys, zero-AI/zero-egress, and Rule 6 confidentiality.",
            ),
            (
                "LENS_2_CONTRACTS_TESTS_DOCS",
                "Audit active REQ/ENT coverage, blind-test integrity, PDF legibility/copy, UI error handling, run/reset scripts, and README/docs/architecture.md truth.",
            ),
        ]

        def _invoke_lens(lens_id: str, focus: str) -> dict[str, Any]:
            prompt = (
                f"Review lens: {lens_id}\nFocus: {focus}\n"
                f"Base SHA: {self.state['base_sha']} -> Branch: {integration_branch}\n"
                f"DIFF STAT:\n{diff_stat}\n\nCI SUMMARY:\n{ci_summary}\n"
            )
            res = invoke_claude(
                prompt=prompt,
                cwd=self.repo_root,
                model=self.models["reviewer"],
                read_only=True,
                max_turns=25,
                timeout_s=420,
                system_prompt_file=self.repo_root / ".claude/agents/adversarial-critic.md",
                json_schema=REVIEW_SCHEMA,
                max_budget_usd=2.5 if self.auth_mode == "api_key" else None,
                log_path=self.logs_dir / f"{lens_id}.log",
            )
            self._record_usage(res, lens_id)
            if not res.ok or not res.structured_output:
                raise RuntimeError(f"Review lens {lens_id} failed: {res.error}")
            return res.structured_output

        with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
            futs = [pool.submit(_invoke_lens, lid, focus) for lid, focus in lenses]
            results = [f.result() for f in futs]

        decision = evaluate_review_verdict(
            results,
            builder_model=self.models["builder"],
            reviewer_model=self.models["reviewer"],
            allow_same_model=self.allow_same_model,
        )
        payload = {
            "passed": decision.passed,
            "reasons": decision.reasons,
            "app_bugs": decision.app_bugs,
            "test_bugs": decision.test_bugs,
            "doc_bugs": decision.doc_bugs,
            "minors": decision.minors,
            "lenses": results,
        }
        _atomic_write_json(self.run_dir / "review-findings.json", payload)
        return payload

    def execute_plan(self, plan: dict[str, Any], *, max_fix_cycles: int = 2) -> dict[str, Any]:
        """Execute Phases 2–7: Spine -> Parallel Build & Blind Tests -> Merge -> Dual Review -> Bounded Fix -> Verify."""
        integ_branch = self.state["integration_branch"]
        subprocess.run(
            ["git", "-C", str(self.repo_root), "branch", "-f", integ_branch, self.state["base_sha"]],
            check=True,
        )

        # Phase 2: Serial Spine (always builder/Sonnet tier under tiered profile)
        spine = plan["spine"]
        if self.state["nodes"].get("SPINE", {}).get("status") != "GREEN":
            spine_branch = self._run_fenced_worker(
                unit_id="SPINE",
                prompt=(
                    f"Implement Spine ({spine['id']}: {spine['title']}).\n"
                    f"Owned paths: {spine['owned_paths']}\n"
                    f"Requirements: {spine['req_ids']}\n"
                    f"Notes: {spine['notes']}\n"
                ),
                agent_file=self.repo_root / ".claude/agents/spine-builder.md",
                model=self.models["spine"],
                owned_paths=spine["owned_paths"],
                base_ref=integ_branch,
                max_turns=30,
                timeout_s=600,
            )
            merge_branch_into(self.repo_root, integ_branch, spine_branch, f"[orc:SPINE] merge {spine['id']}")

        # Phase 3: Parallel Build (by wave) + Blind Tests (physically stripping app/)
        waves: dict[int, list[dict[str, Any]]] = {}
        for wu in plan["work_units"]:
            waves.setdefault(int(wu.get("wave", 1)), []).append(wu)

        completed_branches: list[tuple[str, str]] = []
        for wave_num in sorted(waves):
            pending_wus = [
                wu for wu in sorted(waves[wave_num], key=lambda item: item["id"])
                if self.state["nodes"].get(wu["id"], {}).get("status") != "GREEN"
            ]
            with concurrent.futures.ThreadPoolExecutor(max_workers=self.max_workers) as pool:
                futs = {}
                for wu in pending_wus:
                    is_heavy = any("ui" in p or "docs" in p for p in wu["owned_paths"])
                    futs[wu["id"]] = pool.submit(
                        self._run_fenced_worker,
                        unit_id=wu["id"],
                        prompt=(
                            f"Implement {wu['id']}: {wu['title']}\n"
                            f"Owned paths: {wu['owned_paths']}\n"
                            f"Requirements: {wu['req_ids']}\nEntries: {wu['entry_ids']}\n"
                            f"Instructions:\n{wu['instructions']}\n"
                        ),
                        agent_file=self.repo_root / ".claude/agents/module-builder.md",
                        model=self.models["builder"],
                        owned_paths=wu["owned_paths"],
                        base_ref=integ_branch,
                        max_turns=40 if is_heavy else 25,
                        timeout_s=900 if is_heavy else 600,
                    )
                for uid in sorted(futs):
                    completed_branches.append((uid, futs[uid].result()))

            for uid, br in completed_branches:
                merge_branch_into(self.repo_root, integ_branch, br, f"[orc:{uid}] merge wave {wave_num}")
            completed_branches.clear()

        # Blind test units (run from Spine base with app/ stripped)
        with concurrent.futures.ThreadPoolExecutor(max_workers=self.max_workers) as pool:
            bt_futs = {}
            for bt in sorted(plan["blind_test_units"], key=lambda item: item["id"]):
                if self.state["nodes"].get(bt["id"], {}).get("status") == "GREEN":
                    continue
                bt_futs[bt["id"]] = pool.submit(
                    self._run_fenced_worker,
                    unit_id=bt["id"],
                    prompt=(
                        f"Author blind tests {bt['id']}: {bt['title']}\n"
                        f"Owned paths: {bt['owned_paths']}\n"
                        f"Requirements: {bt['req_ids']}\nEntries: {bt['entry_ids']}\n"
                        f"Instructions:\n{bt['instructions']}\n"
                    ),
                    agent_file=self.repo_root / ".claude/agents/blind-tester.md",
                    model=self.models["blind_tester"],
                    owned_paths=bt["owned_paths"],
                    base_ref=integ_branch,
                    max_turns=40,
                    timeout_s=900,
                    blind_strip_app=True,
                )
            for btid in sorted(bt_futs):
                br = bt_futs[btid].result()
                merge_branch_into(self.repo_root, integ_branch, br, f"[orc:{btid}] merge blind tests")

        # Phase 4–6: Baseline CI + Dual Opus Review + Bounded Fix (max 2 cycles)
        for cycle in range(max_fix_cycles + 1):
            ci = self.run_tier_ci(tier="all", scope="integration")
            ci_summary = f"exit={ci.returncode}\n{ci.stdout[-2500:]}\n{ci.stderr[-1000:]}"
            review = self.run_dual_review(integration_branch=integ_branch, ci_summary=ci_summary)
            if ci.returncode == 0 and review["passed"]:
                self.state["status"] = "VERIFIED"
                self.state["last_green_contract_sha"] = _git_output(self.repo_root, "rev-parse", "HEAD")
                self._save_state()
                return review

            if cycle >= max_fix_cycles:
                self.state["status"] = "ESCALATED_HUMAN"
                self._save_state()
                self.record_human_intervention(
                    "ESC_REVIEW_FAILURE",
                    f"Unresolved after {max_fix_cycles} fix cycles: {review['reasons'][:5]}",
                    node_id="PHASE6_FIX",
                )
                raise RuntimeError("Escalated to human after bounded fix cycles:\n" + "\n".join(review["reasons"]))

            # Route APP_BUG/DOC_BUG vs TEST_BUG into separate fenced worktrees, then merge both
            fix_branches: list[tuple[str, str]] = []
            app_items = review["app_bugs"] + review["doc_bugs"]
            if app_items or ci.returncode != 0:
                app_files = sorted({f["file"] for f in app_items if f.get("file")}) or ["app/**"]
                br = self._run_fenced_worker(
                    unit_id=f"FIX-APP-C{cycle + 1}",
                    prompt=f"Fix ONLY these findings:\n{json.dumps(app_items, indent=2)}\n\nCI:\n{ci_summary}",
                    agent_file=self.repo_root / ".claude/agents/module-builder.md",
                    model=self.models["fixer"],
                    owned_paths=app_files,
                    base_ref=integ_branch,
                    max_turns=25,
                    timeout_s=600,
                )
                fix_branches.append((f"FIX-APP-C{cycle + 1}", br))
            if review["test_bugs"]:
                test_files = sorted({f["file"] for f in review["test_bugs"] if f.get("file")}) or ["tests/**"]
                br = self._run_fenced_worker(
                    unit_id=f"FIX-TEST-C{cycle + 1}",
                    prompt=f"Fix ONLY these test bugs without weakening requirements:\n{json.dumps(review['test_bugs'], indent=2)}",
                    agent_file=self.repo_root / ".claude/agents/blind-tester.md",
                    model=self.models["fixer"],
                    owned_paths=test_files,
                    base_ref=integ_branch,
                    max_turns=25,
                    timeout_s=600,
                )
                fix_branches.append((f"FIX-TEST-C{cycle + 1}", br))
            for fid, br in fix_branches:
                merge_branch_into(self.repo_root, integ_branch, br, f"[orc:{fid}] bounded fix merge")

        raise RuntimeError("Unexpected exit from fix loop")

    def prepare_rc(self) -> str:
        """Phase 8: Verify zero pending human sign-offs, commit evidence/latest, tag rc-<run-id>. NEVER pushes."""
        signoff_path = self.repo_root / "evidence" / "human-signoff.yaml"
        if not signoff_path.exists():
            raise RuntimeError("Missing evidence/human-signoff.yaml; complete human review before RC tagging.")
        signoff_text = signoff_path.read_text(encoding="utf-8")
        if "PENDING_HUMAN_SIGNOFF" in signoff_text:
            raise RuntimeError(
                "evidence/human-signoff.yaml still contains PENDING_HUMAN_SIGNOFF; human sign-off required before RC tag."
            )

        ci = self.run_tier_ci(tier="all", scope="integration", release_check=True)
        if ci.returncode != 0:
            raise RuntimeError(f"Release CI failed:\n{ci.stdout}\n{ci.stderr}")

        tag = f"rc-{self.run_id}"
        instructions = self.repo_root / "evidence" / "latest" / "RELEASE_INSTRUCTIONS.md"
        instructions.parent.mkdir(parents=True, exist_ok=True)
        instructions.write_text(
            f"> **Status.** Auto-generated by orchestrator on {_utc_now()}. Human verification required before push.\n\n"
            f"# Release Instructions (`{tag}`)\n\n"
            "1. Review `git diff main..HEAD` and inspect `evidence/latest/ai-usage-log.md` and `evidence/latest/screenshots/`.\n"
            "2. Merge the integration branch into `main` locally.\n"
            f"3. Push to the pod's GitLab over VPN (human action only — agents never push):\n\n"
            "```sh\n"
            "git push origin main\n"
            f"git push origin {tag}\n"
            "```\n\n"
            "4. Open the commit and tag in GitLab to confirm files and CI output arrived cleanly.\n",
            encoding="utf-8",
        )
        subprocess.run(["git", "-C", str(self.repo_root), "add", "evidence/latest", "evidence/human-signoff.yaml"], check=False)
        subprocess.run(
            ["git", "-C", str(self.repo_root), "commit", "--no-verify", "-m", f"Release candidate evidence {tag}"],
            check=False,
        )
        subprocess.run(["git", "-C", str(self.repo_root), "tag", "-a", tag, "-m", f"Release candidate {tag}"], check=True)
        self.state["status"] = "RC_READY"
        self.state["rc_tag"] = tag
        self._save_state()
        return tag

    def format_status(self) -> str:
        """Render concise live run status table."""
        b = self.state["budget"]
        lines = [
            f"Run ID:   {self.run_id}  (status={self.state['status']}, profile={self.model_profile}, auth={self.auth_mode})",
            f"Branch:   {self.state['integration_branch']}  (base={self.state['base_sha'][:8]})",
            f"Budget:   ${b['spent_usd']:.2f} / ${b['max_usd']:.2f}  "
            f"(in={b['tokens_in']}, out={b['tokens_out']}, cache={b['cache_read_tokens']})",
            f"Humans:   {len(self.state['human_interventions'])} intervention(s) logged",
            "",
            "Nodes:",
        ]
        if not self.state["nodes"]:
            lines.append("  (none started yet)")
        else:
            for nid, info in sorted(self.state["nodes"].items()):
                extra = f" pid={info['pid']}" if info.get("status") == "RUNNING" and info.get("pid") else ""
                lines.append(f"  - {nid:<22} {info.get('status', '?'):<16} model={info.get('model', '-')}{extra}")
        return "\n".join(lines)

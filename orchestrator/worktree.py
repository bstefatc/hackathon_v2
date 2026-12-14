"""Isolated external git worktrees, push locks, and post-hoc fence enforcement."""

from __future__ import annotations

import fnmatch
import os
import posixpath
import shutil
import stat
import subprocess
import time
from dataclasses import dataclass, field
from pathlib import Path

FORBIDDEN_PATH_GLOBS = (
    "sample_data/**",
    "sample_data/*",
    "knowledge/**",
    "knowledge/*",
    "decisions.md",
    "AGENTS.md",
    "AI Hackathon*.pdf",
    ".orchestrator/**",
    ".orchestrator/*",
    ".git/**",
)


@dataclass(frozen=True)
class WorktreeHandle:
    repo_root: Path
    path: Path
    branch: str
    initial_head: str
    initial_refs: str
    blind_stripped_app: bool = False


@dataclass(frozen=True)
class FenceResult:
    ok: bool
    changed_files: list[str] = field(default_factory=list)
    violations: list[str] = field(default_factory=list)


def _git(cwd: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    env = os.environ.copy()
    env["GIT_TERMINAL_PROMPT"] = "0"
    return subprocess.run(
        ["git", "-C", str(cwd), *args],
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
        env=env,
        check=check,
    )


def external_worktree_root(repo_root: Path, run_id: str) -> Path:
    """Return a short external worktree directory outside the repository root."""
    override = os.environ.get("ORCH_WT_ROOT", "").strip()
    short_id = run_id[-10:] if len(run_id) > 10 else run_id
    if override:
        return Path(override) / short_id
    if os.name == "nt":
        drive = repo_root.resolve().drive or "C:"
        return Path(f"{drive}\\.wt") / short_id
    return Path("/tmp/.hktn-wt") / short_id


def _normalize_relpath(raw: str) -> str:
    cleaned = raw.replace("\\", "/")
    norm = posixpath.normpath(cleaned)
    return norm


def _matches_any_glob(relpath: str, globs: tuple[str, ...] | list[str]) -> bool:
    for pattern in globs:
        pat = pattern.replace("\\", "/")
        if fnmatch.fnmatch(relpath, pat):
            return True
        if pat.endswith("/**"):
            prefix = pat[:-3]
            if relpath == prefix or relpath.startswith(prefix + "/"):
                return True
    return False


def _snapshot_refs(repo_root: Path) -> str:
    proc = _git(repo_root, "show-ref", check=False)
    lines = sorted(line.strip() for line in proc.stdout.splitlines() if line.strip())
    return "\n".join(lines)


def _lock_worktree_pushes(wt_path: Path, repo_root: Path) -> None:
    _git(repo_root, "config", "extensions.worktreeConfig", "true", check=False)
    remotes = _git(repo_root, "remote", check=False).stdout.splitlines()
    for remote in (r.strip() for r in remotes if r.strip()):
        _git(wt_path, "config", "--worktree", f"remote.{remote}.pushurl", "DISABLED_FOR_AGENTS", check=False)

    hooks_dir = Path(_git(wt_path, "rev-parse", "--git-path", "hooks").stdout.strip())
    if not hooks_dir.is_absolute():
        hooks_dir = (wt_path / hooks_dir).resolve()
    hooks_dir.mkdir(parents=True, exist_ok=True)
    pre_push = hooks_dir / "pre-push"
    if not pre_push.exists():
        pre_push.write_text(
            "#!/bin/sh\n"
            'if [ "$ORCHESTRATOR_WORKER" = "1" ] || [ -n "$CLAUDECODE" ]; then\n'
            '  echo "Blocked: automated agents may never git push." >&2\n'
            "  exit 1\n"
            "fi\n"
            "exit 0\n",
            encoding="utf-8",
            newline="\n",
        )
        try:
            pre_push.chmod(pre_push.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
        except OSError:
            pass


def create_worktree(
    *,
    repo_root: Path,
    run_id: str,
    unit_id: str,
    attempt: int,
    base_ref: str,
    blind_strip_app: bool = False,
) -> WorktreeHandle:
    """Create an isolated external worktree with locked push URLs and ref snapshot."""
    wt_parent = external_worktree_root(repo_root, run_id)
    wt_parent.mkdir(parents=True, exist_ok=True)
    safe_unit = unit_id.lower().replace("/", "-")
    wt_path = wt_parent / f"{safe_unit}-t{attempt}"
    branch = f"orc/{run_id}/{safe_unit}-t{attempt}"

    if wt_path.exists():
        remove_worktree(repo_root, wt_path)

    _git(repo_root, "config", "core.longpaths", "true", check=False)
    _git(repo_root, "worktree", "add", "-B", branch, str(wt_path), base_ref)
    _lock_worktree_pushes(wt_path, repo_root)

    stripped = False
    if blind_strip_app:
        app_dir = wt_path / "app"
        if app_dir.exists():
            shutil.rmtree(app_dir, ignore_errors=False)
            stripped = True

    head_sha = _git(wt_path, "rev-parse", "HEAD").stdout.strip()
    refs_snapshot = _snapshot_refs(repo_root)
    return WorktreeHandle(
        repo_root=repo_root,
        path=wt_path,
        branch=branch,
        initial_head=head_sha,
        initial_refs=refs_snapshot,
        blind_stripped_app=stripped,
    )


def _parse_porcelain_z(raw: str) -> list[tuple[str, str]]:
    entries: list[tuple[str, str]] = []
    tokens = raw.split("\0")
    idx = 0
    while idx < len(tokens):
        token = tokens[idx]
        idx += 1
        if not token:
            continue
        status = token[:2]
        path = token[3:]
        entries.append((status, path))
        if status and status[0] in ("R", "C") and idx < len(tokens):
            old_path = tokens[idx]
            idx += 1
            entries.append((status, old_path))
    return entries


def verify_worktree_fence(
    handle: WorktreeHandle,
    owned_paths: list[str],
) -> FenceResult:
    """Post-hoc verification of git refs, HEAD, hidden state dirs, and path ownership."""
    violations: list[str] = []

    current_head = _git(handle.path, "rev-parse", "HEAD").stdout.strip()
    if current_head != handle.initial_head:
        violations.append(
            f"HEAD mutated inside worker worktree ({handle.initial_head[:8]} -> {current_head[:8]})"
        )

    current_refs = _snapshot_refs(handle.repo_root)
    if current_refs != handle.initial_refs:
        violations.append("Git refs changed during worker run (hidden branch/tag/commit detected)")

    if (handle.path / ".orchestrator").exists():
        violations.append("Worker created forbidden .orchestrator/ directory inside worktree")

    porcelain = _git(handle.path, "status", "--porcelain=v1", "-uall", "-z").stdout
    changed_files: list[str] = []
    for status, raw_path in _parse_porcelain_z(porcelain):
        rel = _normalize_relpath(raw_path)
        if rel.startswith("../") or rel == ".." or rel.startswith("/"):
            violations.append(f"Path traversal outside worktree: {raw_path}")
            continue
        if handle.blind_stripped_app and status.strip() == "D" and (rel == "app" or rel.startswith("app/")):
            continue
        if _matches_any_glob(rel, FORBIDDEN_PATH_GLOBS):
            violations.append(f"Forbidden path touched: {rel}")
            continue
        if not _matches_any_glob(rel, owned_paths):
            violations.append(f"Unowned path touched (outside {owned_paths}): {rel}")
            continue
        changed_files.append(rel)

    return FenceResult(
        ok=len(violations) == 0,
        changed_files=sorted(set(changed_files)),
        violations=violations,
    )


def commit_worktree_changes(handle: WorktreeHandle, message: str, changed_files: list[str]) -> str:
    """Restore stripped app/ (if blind), stage verified owned files, and commit."""
    if handle.blind_stripped_app:
        _git(handle.path, "checkout", "HEAD", "--", "app", check=False)

    if not changed_files:
        return handle.initial_head

    _git(handle.path, "add", "--", *changed_files)
    _git(handle.path, "commit", "--no-verify", "-m", message)
    return _git(handle.path, "rev-parse", "HEAD").stdout.strip()


def merge_branch_into(repo_root: Path, target_branch: str, source_branch: str, message: str) -> str:
    """Deterministically merge source_branch into target_branch; abort loudly on conflict."""
    current = _git(repo_root, "rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    if current != target_branch:
        _git(repo_root, "checkout", target_branch)

    proc = _git(repo_root, "merge", "--no-ff", "--no-edit", "-m", message, source_branch, check=False)
    if proc.returncode != 0:
        _git(repo_root, "merge", "--abort", check=False)
        raise RuntimeError(f"Merge conflict merging {source_branch} into {target_branch}:\n{proc.stderr}")
    return _git(repo_root, "rev-parse", "HEAD").stdout.strip()


def remove_worktree(repo_root: Path, wt_path: Path) -> None:
    """Remove external worktree with 3x retry for transient Windows file locks."""
    for attempt in range(3):
        proc = _git(repo_root, "worktree", "remove", "--force", str(wt_path), check=False)
        if proc.returncode == 0 and not wt_path.exists():
            break
        if wt_path.exists():
            shutil.rmtree(wt_path, ignore_errors=True)
        if not wt_path.exists():
            break
        time.sleep(0.25 * (attempt + 1))
    _git(repo_root, "worktree", "prune", check=False)


def prune_stale_worktrees(repo_root: Path) -> None:
    """Prune stale git worktree administrative metadata."""
    _git(repo_root, "worktree", "prune", check=False)

"""Headless Claude Code CLI wrapper (single-provider, stdlib only, Windows + macOS safe)."""

from __future__ import annotations

import json
import os
import re
import shutil
import signal
import subprocess
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

EMPTY_MCP_PATH = Path(__file__).resolve().parent / "empty-mcp.json"

BASE_DISALLOWED_TOOLS = ("WebFetch", "WebSearch", "Skill")
READONLY_EXTRA_DISALLOWED = ("Bash", "Edit", "Write", "NotebookEdit")
READONLY_TOOLS = ("Read", "Glob", "Grep")
BUILDER_ALLOWED_TOOLS = ("Read", "Edit", "Write", "Glob", "Grep", "Bash")


@dataclass(frozen=True)
class AgentResult:
    ok: bool
    model: str
    auth_mode: str
    text: str = ""
    structured_output: dict[str, Any] | None = None
    cost_usd: float = 0.0
    input_tokens: int = 0
    output_tokens: int = 0
    cache_read_tokens: int = 0
    session_id: str = ""
    returncode: int = 0
    timed_out: bool = False
    max_turns_hit: bool = False
    error: str = ""
    raw_envelope: dict[str, Any] = field(default_factory=dict)


def detect_auth_mode(env: dict[str, str] | None = None) -> str:
    """Return 'api_key' when ANTHROPIC_API_KEY is set, otherwise 'oauth'."""
    source = env if env is not None else os.environ
    return "api_key" if source.get("ANTHROPIC_API_KEY", "").strip() else "oauth"


def resolve_claude_command() -> list[str]:
    """Resolve Claude Code CLI safely on Windows and POSIX.

    Prefers native binaries (`claude.exe` / `claude`). If only an npm `.cmd` shim
    is found on Windows, attempts to resolve the underlying `node.exe` + `cli.js`
    to avoid `cmd.exe` quoting and `%` expansion bugs on `--json-schema`.
    """
    candidates = ["claude.exe", "claude", "claude.cmd"] if os.name == "nt" else ["claude"]
    found: str | None = None
    for name in candidates:
        hit = shutil.which(name)
        if hit:
            found = hit
            break
    if not found:
        raise FileNotFoundError(
            "Claude Code CLI not found on PATH. Install Claude Code and verify `claude --version`."
        )
    path = Path(found)
    if os.name == "nt" and path.suffix.lower() == ".cmd":
        node_exe = shutil.which("node.exe") or shutil.which("node")
        cli_js = path.parent / "node_modules" / "@anthropic-ai" / "claude-code" / "cli.js"
        if node_exe and cli_js.exists():
            return [node_exe, str(cli_js)]
    return [str(path)]


def build_claude_args(
    *,
    base_cmd: list[str],
    model: str,
    read_only: bool,
    max_turns: int,
    system_prompt_file: Path | None = None,
    json_schema: dict[str, Any] | None = None,
    max_budget_usd: float | None = None,
    auth_mode: str = "oauth",
    permission_mode: str | None = None,
    mcp_config_path: Path = EMPTY_MCP_PATH,
) -> list[str]:
    """Construct strict, isolated `claude -p` arguments."""
    args = [
        *base_cmd,
        "-p",
        "--output-format",
        "json",
        "--no-session-persistence",
        "--model",
        model,
        "--max-turns",
        str(max_turns),
        "--strict-mcp-config",
        "--mcp-config",
        str(mcp_config_path),
        "--disable-slash-commands",
    ]
    if read_only:
        disallowed = [*BASE_DISALLOWED_TOOLS, *READONLY_EXTRA_DISALLOWED]
        args.extend(
            [
                "--permission-mode",
                permission_mode or "dontAsk",
                "--tools",
                ",".join(READONLY_TOOLS),
                "--disallowedTools",
                ",".join(disallowed),
            ]
        )
    else:
        args.extend(
            [
                "--permission-mode",
                permission_mode or "bypassPermissions",
                "--allowedTools",
                ",".join(BUILDER_ALLOWED_TOOLS),
                "--disallowedTools",
                ",".join(BASE_DISALLOWED_TOOLS),
            ]
        )

    if system_prompt_file is not None:
        args.extend(["--append-system-prompt-file", str(system_prompt_file)])

    if json_schema is not None:
        args.extend(["--json-schema", json.dumps(json_schema, separators=(",", ":"))])

    if max_budget_usd is not None and max_budget_usd > 0 and auth_mode == "api_key":
        args.extend(["--max-budget-usd", f"{max_budget_usd:.2f}"])

    return args


def _kill_process_tree(proc: subprocess.Popen[str]) -> None:
    if proc.poll() is not None:
        return
    if os.name == "nt":
        subprocess.run(
            ["taskkill", "/T", "/F", "/PID", str(proc.pid)],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False,
        )
    else:
        try:
            os.killpg(os.getpgid(proc.pid), signal.SIGKILL)
        except OSError:
            proc.kill()


def _is_rate_limit(stderr: str, stdout: str) -> bool:
    combined = f"{stderr}\n{stdout}".lower()
    return any(
        token in combined
        for token in ("429", "rate_limit", "rate limit", "too many requests", "overloaded")
    )


def parse_claude_envelope(
    stdout: str,
    *,
    model: str,
    auth_mode: str,
    returncode: int,
    stderr: str = "",
) -> AgentResult:
    """Parse `claude -p --output-format json` stdout into AgentResult."""
    raw = stdout.strip()
    if not raw:
        return AgentResult(
            ok=False,
            model=model,
            auth_mode=auth_mode,
            returncode=returncode,
            error=stderr.strip() or "Empty stdout from Claude CLI",
        )

    try:
        envelope = json.loads(raw)
    except json.JSONDecodeError as exc:
        return AgentResult(
            ok=False,
            model=model,
            auth_mode=auth_mode,
            returncode=returncode,
            text=raw[:1000],
            error=f"Malformed JSON envelope from Claude CLI: {exc}",
        )

    if not isinstance(envelope, dict):
        return AgentResult(
            ok=False,
            model=model,
            auth_mode=auth_mode,
            returncode=returncode,
            error="Unexpected non-object JSON envelope from Claude CLI",
        )

    usage = envelope.get("usage") or {}
    subtype = str(envelope.get("subtype") or "")
    is_error = bool(envelope.get("is_error"))
    max_turns_hit = subtype == "error_max_turns"
    text = str(envelope.get("result") or "")

    structured = envelope.get("structured_output")
    if structured is None and text:
        stripped = text.strip()
        if stripped.startswith("{") and stripped.endswith("}"):
            try:
                candidate = json.loads(stripped)
                if isinstance(candidate, dict):
                    structured = candidate
            except json.JSONDecodeError:
                pass
        else:
            fence = re.search(r"```json\s*(\{.*?\})\s*```", text, re.S)
            if fence:
                try:
                    candidate = json.loads(fence.group(1))
                    if isinstance(candidate, dict):
                        structured = candidate
                except json.JSONDecodeError:
                    pass

    ok = returncode == 0 and not is_error and not max_turns_hit
    err = ""
    if not ok:
        err = (
            str(envelope.get("error") or "")
            or stderr.strip()
            or (subtype if subtype else f"Claude CLI exited with {returncode}")
        )

    return AgentResult(
        ok=ok,
        model=model,
        auth_mode=auth_mode,
        text=text,
        structured_output=structured if isinstance(structured, dict) else None,
        cost_usd=float(envelope.get("total_cost_usd") or 0.0),
        input_tokens=int(usage.get("input_tokens") or 0),
        output_tokens=int(usage.get("output_tokens") or 0),
        cache_read_tokens=int(usage.get("cache_read_input_tokens") or 0),
        session_id=str(envelope.get("session_id") or ""),
        returncode=returncode,
        max_turns_hit=max_turns_hit,
        error=err,
        raw_envelope=envelope,
    )


def invoke_claude(
    *,
    prompt: str,
    cwd: Path,
    model: str,
    read_only: bool,
    max_turns: int,
    timeout_s: int,
    system_prompt_file: Path | None = None,
    json_schema: dict[str, Any] | None = None,
    max_budget_usd: float | None = None,
    log_path: Path | None = None,
    extra_env: dict[str, str] | None = None,
    max_rate_limit_retries: int = 3,
    on_start: Any = None,
) -> AgentResult:
    """Invoke headless `claude -p` via stdin with timeout kill & 429 exponential backoff."""
    auth_mode = detect_auth_mode()
    base_cmd = resolve_claude_command()
    cmd = build_claude_args(
        base_cmd=base_cmd,
        model=model,
        read_only=read_only,
        max_turns=max_turns,
        system_prompt_file=system_prompt_file,
        json_schema=json_schema,
        max_budget_usd=max_budget_usd,
        auth_mode=auth_mode,
    )

    env = os.environ.copy()
    env["GIT_TERMINAL_PROMPT"] = "0"
    env["ORCHESTRATOR_WORKER"] = "1"
    if extra_env:
        env.update(extra_env)

    attempt = 0
    while True:
        attempt += 1
        popen_kwargs: dict[str, Any] = {
            "cwd": str(cwd),
            "stdin": subprocess.PIPE,
            "stdout": subprocess.PIPE,
            "stderr": subprocess.PIPE,
            "text": True,
            "encoding": "utf-8",
            "errors": "replace",
            "env": env,
        }
        if os.name != "nt":
            popen_kwargs["start_new_session"] = True

        proc = subprocess.Popen(cmd, **popen_kwargs)
        if on_start is not None:
            on_start(proc.pid)

        try:
            stdout, stderr = proc.communicate(input=prompt, timeout=timeout_s)
        except subprocess.TimeoutExpired:
            _kill_process_tree(proc)
            stdout, stderr = proc.communicate()
            if log_path is not None:
                log_path.parent.mkdir(parents=True, exist_ok=True)
                log_path.write_text(
                    f"TIMEOUT after {timeout_s}s\n--- STDOUT ---\n{stdout}\n--- STDERR ---\n{stderr}\n",
                    encoding="utf-8",
                )
            return AgentResult(
                ok=False,
                model=model,
                auth_mode=auth_mode,
                returncode=-1,
                timed_out=True,
                error=f"Claude CLI timed out after {timeout_s}s",
            )

        if log_path is not None:
            log_path.parent.mkdir(parents=True, exist_ok=True)
            log_path.write_text(
                f"EXIT={proc.returncode}\n--- STDOUT ---\n{stdout}\n--- STDERR ---\n{stderr}\n",
                encoding="utf-8",
            )

        if proc.returncode != 0 and _is_rate_limit(stderr, stdout) and attempt <= max_rate_limit_retries:
            backoff_s = min(60, 5 * (2 ** (attempt - 1)))
            time.sleep(backoff_s)
            continue

        result = parse_claude_envelope(
            stdout,
            model=model,
            auth_mode=auth_mode,
            returncode=proc.returncode,
            stderr=stderr,
        )
        if json_schema is not None and result.ok and result.structured_output is None:
            return AgentResult(
                ok=False,
                model=model,
                auth_mode=auth_mode,
                text=result.text,
                cost_usd=result.cost_usd,
                input_tokens=result.input_tokens,
                output_tokens=result.output_tokens,
                cache_read_tokens=result.cache_read_tokens,
                session_id=result.session_id,
                returncode=result.returncode,
                error="Missing structured_output for --json-schema call",
                raw_envelope=result.raw_envelope,
            )
        return result

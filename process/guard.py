"""Deterministic AI-delivery guardrails (AF-E1..AF-E7, AF-R2)."""

from __future__ import annotations

import ast
import hashlib
import json
import re
import sqlite3
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

SKIP_DIRS = {".git", ".venv", ".claude", ".gate1-work", "__pycache__", "node_modules", "sources"}

RETIRED_ID_RE = re.compile(r"\b(?:Q-(?:0[1-9]|1[0-2])|C-(?:0[1-9]|[12]\d))\b")

# Synthetic built-in canary markers for AF-E2 zero-echo testing (never real confidential text)
SYNTHETIC_CONFIDENTIAL_CANARIES = (
    "CONFIDENTIAL_CANARY_HAL43_DO_NOT_ECHO",
)

BANNED_AI_AND_EGRESS_IMPORTS = {
    "openai",
    "anthropic",
    "google.genai",
    "litellm",
    "langchain",
    "transformers",
    "ollama",
    "vllm",
    "cohere",
    "mistralai",
    "requests",
    "httpx",
    "aiohttp",
    "urllib.request",
    "http.client",
    "websockets",
    "paramiko",
    "ftplib",
    "smtplib",
    "subprocess",
}

BANNED_CALL_ATTRS = {("os", "system"), ("os", "popen")}

EXTERNAL_URL_RE = re.compile(r"https?://([^/\s\"'<>)]+)", re.I)
ALLOWED_URL_HOSTS = {
    "127.0.0.1",
    "localhost",
    "::1",
    "www.w3.org",
    "w3.org",
}

UNSUPPORTED_APPROVAL_RE = re.compile(
    r"\b(?:council|helga|pip|bram|santa|eira|stakeholder|stakeholders)\s+"
    r"(?:approved|validated|confirmed|signed off)\b",
    re.I,
)
NEGATION_WINDOW_RE = re.compile(r"\b(?:not|never|no|without|pending|awaiting|unapproved)\b", re.I)


@dataclass(frozen=True)
class Violation:
    gate: str
    rule: str
    path: str
    line: int
    message: str


def _trigram_digests(text: str) -> set[str]:
    words = re.findall(r"[a-z0-9]+", text.lower())
    digests: set[str] = set()
    for i in range(len(words) - 2):
        tri = f"{words[i]} {words[i + 1]} {words[i + 2]}"
        digests.add(hashlib.sha256(tri.encode("utf-8")).hexdigest()[:16])
    return digests


def _load_opaque_digests(repo_root: Path) -> set[str]:
    digest_file = repo_root / "process" / "af_e2_digests.json"
    if not digest_file.exists():
        return set()
    data = json.loads(digest_file.read_text(encoding="utf-8"))
    return {str(d).lower() for d in (data.get("trigram_sha256_16") or [])}


def check_retired_ids(repo_root: Path) -> list[Violation]:
    """AF-E1: Reject retired IDs in new markdown docs."""
    violations: list[Violation] = []
    for md in sorted(repo_root.rglob("*.md")):
        rel = md.relative_to(repo_root).as_posix()
        if any(p in SKIP_DIRS for p in md.relative_to(repo_root).parts):
            continue
        if rel in ("AGENTS.md", "prototype/gate-1-pack.md", "knowledge/problems.md") or rel.startswith("review/"):
            continue
        for idx, line in enumerate(md.read_text(encoding="utf-8", errors="replace").splitlines(), start=1):
            clean = re.sub(r"`[^`]*`", "", line)
            for m in RETIRED_ID_RE.finditer(clean):
                violations.append(
                    Violation("AF-E1", "RETIRED_ID", rel, idx, f"Retired ID {m.group(0)} used in new text")
                )
    return violations


def check_confidentiality(repo_root: Path, extra_texts: Iterable[tuple[str, str]] = ()) -> list[Violation]:
    """AF-E2: Zero-echo confidentiality scanner (opaque SHA-256 trigram digests + synthetic canaries)."""
    violations: list[Violation] = []
    opaque_digests = _load_opaque_digests(repo_root)

    def _scan_text(label: str, text: str) -> None:
        for canary in SYNTHETIC_CONFIDENTIAL_CANARIES:
            if canary in text:
                violations.append(
                    Violation("AF-E2", "CONFIDENTIAL_ECHO", label, 1, "Confidentiality marker detected (redacted)")
                )
                return
        if opaque_digests:
            hits = opaque_digests & _trigram_digests(text)
            if len(hits) >= 2:
                violations.append(
                    Violation(
                        "AF-E2",
                        "CONFIDENTIAL_ECHO",
                        label,
                        1,
                        "Opaque confidentiality trigram digest match (content withheld per Rule 6)",
                    )
                )

    scan_exts = {".md", ".py", ".json", ".yaml", ".yml", ".txt", ".html", ".sql", ".log", ".jsonl"}
    for path in sorted(repo_root.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in scan_exts:
            continue
        parts = path.relative_to(repo_root).parts
        if any(p in SKIP_DIRS for p in parts):
            continue
        rel = path.relative_to(repo_root).as_posix()
        if rel in ("process/guard.py", "tests/delivery/test_delivery_setup.py"):
            continue
        _scan_text(rel, path.read_text(encoding="utf-8", errors="replace"))

    for label, content in extra_texts:
        _scan_text(label, content)

    return violations


def check_schema_allowlist(
    schema_sql_path: Path,
    allowed_schema: dict[str, set[str]],
    banned_column_tokens: tuple[str, ...] = ("elf", "employee", "worker", "readiness_score"),
) -> list[Violation]:
    """AF-E3: Positive SQLite table AND column allowlist check."""
    violations: list[Violation] = []
    sql = schema_sql_path.read_text(encoding="utf-8")
    conn = sqlite3.connect(":memory:")
    try:
        conn.executescript(sql)
        rows = conn.execute(
            "SELECT name FROM sqlite_schema WHERE type='table' AND name NOT LIKE 'sqlite_%'"
        ).fetchall()
        for (table,) in rows:
            t_low = table.lower()
            if any(tok in t_low for tok in banned_column_tokens):
                violations.append(
                    Violation("AF-E3", "BANNED_TABLE", str(schema_sql_path), 1, f"Banned table name: {table}")
                )
            if allowed_schema and table not in allowed_schema:
                violations.append(
                    Violation("AF-E3", "UNLISTED_TABLE", str(schema_sql_path), 1, f"Table not in allowlist: {table}")
                )
                continue
            cols = [r[1] for r in conn.execute(f"PRAGMA table_xinfo('{table}')").fetchall()]
            for col in cols:
                if any(tok in col.lower() for tok in banned_column_tokens):
                    violations.append(
                        Violation("AF-E3", "BANNED_COLUMN", str(schema_sql_path), 1, f"Banned column: {table}.{col}")
                    )
                if allowed_schema and col not in allowed_schema[table]:
                    violations.append(
                        Violation(
                            "AF-E3",
                            "UNLISTED_COLUMN",
                            str(schema_sql_path),
                            1,
                            f"Column not in allowlist: {table}.{col}",
                        )
                    )
    finally:
        conn.close()
    return violations


def check_zero_egress_and_ai(app_dir: Path) -> list[Violation]:
    """AF-E4: Static AST + template + manifest check banning AI SDKs, egress, and subprocess in app/."""
    violations: list[Violation] = []
    if not app_dir.exists():
        return violations

    for py_file in sorted(app_dir.rglob("*.py")):
        rel = py_file.as_posix()
        src = py_file.read_text(encoding="utf-8", errors="replace")
        try:
            tree = ast.parse(src, filename=rel)
        except SyntaxError as exc:
            violations.append(Violation("AF-E4", "SYNTAX_ERROR", rel, exc.lineno or 1, str(exc)))
            continue

        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    name = alias.name
                    if name in BANNED_AI_AND_EGRESS_IMPORTS or name.split(".")[0] in BANNED_AI_AND_EGRESS_IMPORTS:
                        violations.append(
                            Violation("AF-E4", "BANNED_IMPORT", rel, node.lineno, f"Banned import: {name}")
                        )
            elif isinstance(node, ast.ImportFrom) and node.module:
                mod = node.module
                if mod in BANNED_AI_AND_EGRESS_IMPORTS or mod.split(".")[0] in BANNED_AI_AND_EGRESS_IMPORTS:
                    violations.append(
                        Violation("AF-E4", "BANNED_IMPORT", rel, node.lineno, f"Banned import from: {mod}")
                    )
            elif isinstance(node, ast.Call):
                if isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name):
                    if (node.func.value.id, node.func.attr) in BANNED_CALL_ATTRS:
                        violations.append(
                            Violation(
                                "AF-E4",
                                "BANNED_CALL",
                                rel,
                                node.lineno,
                                f"Banned shell call: {node.func.value.id}.{node.func.attr}",
                            )
                        )

    for tmpl in sorted(app_dir.rglob("*")):
        if not tmpl.is_file() or tmpl.suffix.lower() not in {".html", ".htm", ".css", ".js", ".svg", ".jinja", ".j2"}:
            continue
        rel = tmpl.as_posix()
        for idx, line in enumerate(tmpl.read_text(encoding="utf-8", errors="replace").splitlines(), start=1):
            for m in EXTERNAL_URL_RE.finditer(line):
                host = m.group(1).split(":")[0].lower()
                if host not in ALLOWED_URL_HOSTS:
                    violations.append(
                        Violation("AF-E4", "EXTERNAL_URL", rel, idx, f"Non-loopback URL in app asset: {m.group(0)}")
                    )

    return violations


def check_claim_policy(repo_root: Path) -> list[Violation]:
    """AF-E6: Rule 5 linter flagging unbacked stakeholder approval claims (ignoring technical schema wording)."""
    violations: list[Violation] = []
    targets = [
        repo_root / "business-statement.md",
        repo_root / "technical-solution-overview.md",
        repo_root / "README.md",
        repo_root / "orchestration-setup.md",
    ]
    ev_latest = repo_root / "evidence" / "latest"
    if ev_latest.exists():
        targets.extend(sorted(ev_latest.glob("*.md")))

    for path in targets:
        if not path.exists():
            continue
        rel = path.relative_to(repo_root).as_posix()
        in_fence = False
        for idx, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), start=1):
            if line.lstrip().startswith(("```", "~~~")):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            clean = re.sub(r"`[^`]*`", "", line)
            clean = re.sub(r'"[^"]*"', "", clean)
            for m in UNSUPPORTED_APPROVAL_RE.finditer(clean):
                window = clean[max(0, m.start() - 35) : m.end() + 20]
                if not NEGATION_WINDOW_RE.search(window):
                    violations.append(
                        Violation(
                            "AF-E6",
                            "UNSUPPORTED_APPROVAL",
                            rel,
                            idx,
                            f"Rule 5 unsupported stakeholder approval claim: '{m.group(0)}'",
                        )
                    )
    return violations


def check_prep_firewall(repo_root: Path) -> list[Violation]:
    """AF-E7: Confirm unused tools/offline_prep/ is absent or isolated from app/."""
    prep_dir = repo_root / "tools" / "offline_prep"
    if not prep_dir.exists():
        return []
    violations: list[Violation] = []
    app_dir = repo_root / "app"
    if app_dir.exists():
        for py in sorted(app_dir.rglob("*.py")):
            text = py.read_text(encoding="utf-8", errors="replace")
            if "offline_prep" in text:
                violations.append(
                    Violation("AF-E7", "PREP_IMPORT", py.relative_to(repo_root).as_posix(), 1, "app imports offline_prep")
                )
    return violations


def verify_print_copy_integrity(rendered_text: str, required_phrases: Iterable[str]) -> list[Violation]:
    """AF-R2: Whitespace-normalized verbatim substring verification for safety/Stop Card copy."""
    norm = re.sub(r"\s+", " ", rendered_text).strip()
    violations: list[Violation] = []
    for phrase in required_phrases:
        target = re.sub(r"\s+", " ", phrase).strip()
        if target not in norm:
            violations.append(
                Violation("AF-R2", "SAFETY_COPY_LOSS", "<rendered>", 1, f"Missing exact safety copy: {target!r}")
            )
    return violations


def run_tier1_guards(repo_root: Path) -> list[Violation]:
    out: list[Violation] = []
    out.extend(check_retired_ids(repo_root))
    out.extend(check_confidentiality(repo_root))
    out.extend(check_claim_policy(repo_root))
    out.extend(check_prep_firewall(repo_root))
    return out

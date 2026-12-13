"""Deterministic AI-first engineering guardrail gates (AF-E1..AF-E4, AF-E6, AF-R2).

Implements the contract in process/guard-spec.md using Python 3.10+ stdlib only.
"""
from __future__ import annotations

import argparse
import ast
import csv
import hashlib
import json
import re
import sqlite3
import sys
from collections.abc import Mapping, Sequence, Set as AbstractSet
from dataclasses import asdict, dataclass
from pathlib import Path
from urllib.parse import urlparse


@dataclass(frozen=True)
class Violation:
    gate: str
    rule: str
    path: str
    line: int
    message: str


# Positive SQLite schema allowlist derived from proposals/bench-guide-schema.sql.
# Zero elf / employee / worker / learner / readiness_score tables or columns.
ALLOWED_SCHEMA: dict[str, frozenset[str]] = {
    "alias": frozenset({"norm", "t"}),
    "card": frozenset({"s", "c"}),
    "card_translation": frozenset(
        {
            "s",
            "c",
            "v",
            "lang",
            "english_sha256",
            "translated_copy",
            "dated_original_ref",
            "reader_role",
            "verified_week",
        }
    ),
    "card_version": frozenset(
        {"s", "c", "v", "b", "d", "mode", "subject", "place", "verified_week", "expires_on", "owner"}
    ),
    "change_event": frozenset({"x", "s", "reason", "week"}),
    "change_strip": frozenset({"s", "e", "prior_e", "coverage"}),
    "change_tag": frozenset({"x", "t"}),
    "dependency_link": frozenset({"link", "t", "s", "c", "v", "e", "d"}),
    "edition": frozenset({"s", "e", "b", "season", "epoch", "help_role", "help_spot", "manifest", "state"}),
    "edition_item": frozenset({"s", "e", "b", "c", "v", "seq", "sheet_side", "delta"}),
    "hall": frozenset({"h", "code"}),
    "k4_failure": frozenset({"x", "reason"}),
    "print_issue": frozenset({"i", "req", "s", "e", "kind", "c", "v", "p", "state"}),
    "review_flag": frozenset({"s", "epoch", "d", "subject", "decision"}),
    "role": frozenset({"r", "h"}),
    "source_document": frozenset({"d", "kind", "ref", "rev"}),
    "source_fact": frozenset({"d", "s", "subject", "p"}),
    "spot": frozenset({"s", "p"}),
    "station": frozenset({"s", "h", "epoch", "held"}),
    "station_safety_block": frozenset({"s", "b", "approved_copy", "policy_rev"}),
    "tag": frozenset({"t", "kind", "code"}),
    "takedown_item": frozenset(
        {"x", "s", "e", "i", "removed_by_reporting_shift_end", "ticked_before_next_shift", "settled"}
    ),
    "topic": frozenset({"subject", "mode"}),
    "unrecovered_copy_exception": frozenset({"x", "s", "e", "i", "reason", "logged_week"}),
    "withdrawal": frozenset({"x", "s", "e", "swept"}),
}

ALLOWED_VIEWS: frozenset[str] = frozenset({"issuable"})

SYNTHETIC_RESTRICTED_MARKERS: tuple[str, ...] = (
    "SYNTHETIC_CONFIDENTIAL_MARKER_43",
    "NPE_RESTRICTED_FAMILY_TOKEN",
    "PRIVATE_ELF_DISCLOSURE_TEST",
)

# Opaque 16-hex-char SHA-256 digests of normalized 3-grams for HAL-43 confidentiality
# detection outside sources/transcripts/. Zero plaintext is stored or echoed.
_REDACTED_TRIGRAM_DIGESTS: frozenset[str] = frozenset(
    {
        "4f14a0ef347326cd",
        "a7d2d2f2575ca6e1",
        "bf2f1313a8ef52ab",
        "be6086f4526a1ef2",
        "594456df42eee2f8",
        "dcc71944613af173",
    }
)

_FINDING_RE = re.compile(
    r"\b(?:HAL|SAG|MIR|BRA|PIP|EIR|SAN|TOV|MRS|EDW|HEL|JUN|GRE|HST)-\d{2,}\b"
)
_PROBLEM_RE = re.compile(r"\bP-\d{2}\b")
_OQ_RE = re.compile(r"\bOQ-\d{2}\b")
_RETIRED_RE = re.compile(r"\b(?:Q-(?:0[1-9]|1[0-2])|C-(?:0[1-9]|[12]\d)|(?:E|S)-\d{3})\b")
_RAW_PATH_RE = re.compile(r"inputs/raw/")

BANNED_AI_MODULES: frozenset[str] = frozenset(
    {
        "openai",
        "anthropic",
        "google.genai",
        "google.generativeai",
        "litellm",
        "langchain",
        "transformers",
        "ollama",
        "vllm",
        "cohere",
        "mistralai",
    }
)

BANNED_EGRESS_MODULES: frozenset[str] = frozenset(
    {
        "requests",
        "httpx",
        "aiohttp",
        "urllib.request",
        "http.client",
        "socket",
        "websockets",
        "paramiko",
        "ftplib",
        "smtplib",
    }
)

_BANNED_DEP_NAMES: frozenset[str] = frozenset(
    {
        "openai",
        "anthropic",
        "google-genai",
        "google-generativeai",
        "litellm",
        "langchain",
        "langchain-core",
        "langchain-openai",
        "transformers",
        "ollama",
        "vllm",
        "cohere",
        "mistralai",
        "requests",
        "httpx",
        "aiohttp",
        "websockets",
        "paramiko",
        "axios",
        "node-fetch",
    }
)

_URL_RE = re.compile(r"""https?://[^\s"'<>`)\]]+""", re.IGNORECASE)
_ALLOWED_XML_NS_PREFIXES: tuple[str, ...] = (
    "http://www.w3.org/2000/svg",
    "https://www.w3.org/2000/svg",
    "http://www.w3.org/1999/xlink",
    "https://www.w3.org/1999/xlink",
)
_ALLOWED_HOSTS: frozenset[str] = frozenset({"localhost", "127.0.0.1", "::1"})

_APPROVAL_RE = re.compile(
    r"\b(?:"
    r"(?:(?:the\s+)?(?:works\s+)?council|santa|pip(?:\s+kettleby)?|bram(?:\s+tinselwood)?|"
    r"helga(?:\s+vinter)?|elf\s+people|stakeholders?)\s+"
    r"(?:(?:has|have|already)\s+)?(?:approved|signed\s+off(?:\s+on)?)"
    r"|"
    r"(?:approved|signed\s+off)\s+by\s+(?:the\s+)?"
    r"(?:(?:works\s+)?council|santa|pip(?:\s+kettleby)?|bram(?:\s+tinselwood)?|"
    r"helga(?:\s+vinter)?|elf\s+people|stakeholders?)"
    r")\b",
    re.IGNORECASE,
)

_NEGATION_PREFIX_RE = re.compile(
    r"\b(?:not|no|never|without|neither|nor|cannot|can't|won't|would\s+not|did\s+not|has\s+not|"
    r"have\s+not|unapproved|before|until|unless|avoid|forbid(?:s|den)?|prohibit(?:s|ed)?|"
    r"flag(?:s|ging)?|catch(?:es|ing)?|example|such\s+as|like)\b",
    re.IGNORECASE,
)

_PIP16_OVERSTATE_RE = re.compile(
    r"\b(?:flatly\s+refused|categorically\s+refused|hard\s+ban|refused\s+outright|"
    r"banned\s+external\s+pages|flat\s+refusal|categorical\s+refusal)\b",
    re.IGNORECASE,
)

_INLINE_CODE_RE = re.compile(r"`[^`]*`")
_QUOTED_EXAMPLE_RE = re.compile(
    r"""(?:never|avoid|like|such\s+as|e\.g\.,?|catching|flags?)\s+["'][^"']*["']""",
    re.IGNORECASE,
)


def _iter_files(paths: Sequence[Path]) -> list[Path]:
    result: list[Path] = []
    for item in paths:
        p = Path(item)
        if p.is_dir():
            result.extend(sorted(f for f in p.rglob("*") if f.is_file()))
        elif p.is_file():
            result.append(p)
    return result


def _load_canonical_ids(repo_root: Path) -> tuple[set[str], set[str], set[str], set[str]]:
    active: set[str] = set()
    absorbed: set[str] = set()
    findings_csv = repo_root / "knowledge" / "findings.csv"
    if findings_csv.is_file():
        with findings_csv.open(encoding="utf-8", newline="") as fh:
            for row in csv.DictReader(fh):
                fid = (row.get("Finding ID") or "").strip()
                if fid:
                    active.add(fid)
                raw_abs = (row.get("Absorbed IDs") or "").strip()
                if raw_abs:
                    for tok in re.split(r"[,;\s]+", raw_abs):
                        tok = tok.strip()
                        if tok:
                            absorbed.add(tok)

    problems: set[str] = set()
    problems_md = repo_root / "knowledge" / "problems.md"
    if problems_md.is_file():
        for m in re.finditer(r"^#{2,3}\s+(P-\d{2})\b", problems_md.read_text(encoding="utf-8"), re.M):
            problems.add(m.group(1))

    oqs: set[str] = set()
    oqs_md = repo_root / "knowledge" / "open-questions.md"
    if oqs_md.is_file():
        for m in re.finditer(r"^###\s+(OQ-\d{2})\b", oqs_md.read_text(encoding="utf-8"), re.M):
            oqs.add(m.group(1))

    return active, absorbed, problems, oqs


def check_citations(paths: Sequence[Path], repo_root: Path) -> list[Violation]:
    """AF-E1: Verify canonical finding IDs, P-nn, OQ-nn, retired IDs, and raw paths."""
    active, absorbed, problems, oqs = _load_canonical_ids(Path(repo_root))
    violations: list[Violation] = []

    for path in _iter_files(paths):
        text = path.read_text(encoding="utf-8", errors="replace")
        for lineno, line in enumerate(text.splitlines(), 1):
            seen_findings: set[str] = set()
            for m in _FINDING_RE.finditer(line):
                tok = m.group(0)
                if tok in seen_findings:
                    continue
                seen_findings.add(tok)
                if tok in absorbed:
                    violations.append(
                        Violation(
                            gate="AF-E1",
                            rule="ABSORBED_FINDING_ID",
                            path=str(path),
                            line=lineno,
                            message=f"Absorbed finding ID {tok} cited instead of kept canonical ID",
                        )
                    )
                elif tok not in active:
                    violations.append(
                        Violation(
                            gate="AF-E1",
                            rule="UNKNOWN_FINDING_ID",
                            path=str(path),
                            line=lineno,
                            message=f"Unknown finding ID {tok} not found in knowledge/findings.csv",
                        )
                    )

            seen_poq: set[str] = set()
            for m in _PROBLEM_RE.finditer(line):
                tok = m.group(0)
                if tok not in problems and tok not in seen_poq:
                    seen_poq.add(tok)
                    violations.append(
                        Violation(
                            gate="AF-E1",
                            rule="UNKNOWN_PROBLEM_OR_OQ",
                            path=str(path),
                            line=lineno,
                            message=f"Unknown problem ID {tok} without heading in knowledge/problems.md",
                        )
                    )
            for m in _OQ_RE.finditer(line):
                tok = m.group(0)
                if tok not in oqs and tok not in seen_poq:
                    seen_poq.add(tok)
                    violations.append(
                        Violation(
                            gate="AF-E1",
                            rule="UNKNOWN_PROBLEM_OR_OQ",
                            path=str(path),
                            line=lineno,
                            message=f"Unknown open-question ID {tok} without heading in knowledge/open-questions.md",
                        )
                    )

            seen_ret: set[str] = set()
            for m in _RETIRED_RE.finditer(line):
                tok = m.group(0)
                if tok not in seen_ret:
                    seen_ret.add(tok)
                    violations.append(
                        Violation(
                            gate="AF-E1",
                            rule="RETIRED_OR_NONCANONICAL_ID",
                            path=str(path),
                            line=lineno,
                            message=f"Retired or non-canonical ID {tok} referenced",
                        )
                    )

            if _RAW_PATH_RE.search(line):
                violations.append(
                    Violation(
                        gate="AF-E1",
                        rule="UNRESOLVED_RAW_PATH",
                        path=str(path),
                        line=lineno,
                        message="Unresolved inputs/raw/ path reference detected",
                    )
                )

    return violations


def _is_verbatim_transcript(path: Path) -> bool:
    parts = [part.lower() for part in path.parts]
    for idx in range(len(parts) - 1):
        if parts[idx] == "sources" and parts[idx + 1] == "transcripts":
            return True
    return False


def check_confidentiality(
    paths: Sequence[Path], extra_restricted_markers: Sequence[str] = ()
) -> list[Violation]:
    """AF-E2: Zero-echo confidentiality and synthetic restricted-marker scanner."""
    markers = [m.lower() for m in SYNTHETIC_RESTRICTED_MARKERS if m]
    markers.extend(m.lower() for m in extra_restricted_markers if m)
    violations: list[Violation] = []

    for path in _iter_files(paths):
        is_transcript = _is_verbatim_transcript(path)
        text = path.read_text(encoding="utf-8", errors="replace")
        for lineno, line in enumerate(text.splitlines(), 1):
            lower = line.lower()
            matched = any(m in lower for m in markers)
            if not matched and not is_transcript:
                words = re.findall(r"[a-z]+", lower)
                for i in range(len(words) - 2):
                    trigram = f"{words[i]} {words[i + 1]} {words[i + 2]}"
                    digest = hashlib.sha256(trigram.encode("utf-8")).hexdigest()[:16]
                    if digest in _REDACTED_TRIGRAM_DIGESTS:
                        matched = True
                        break
            if matched:
                violations.append(
                    Violation(
                        gate="AF-E2",
                        rule="CONFIDENTIALITY_LEAK",
                        path=str(path),
                        line=lineno,
                        message="Restricted confidentiality or synthetic marker detected (content redacted)",
                    )
                )

    return violations


def check_schema_allowlist(
    sql_or_db: str | Path | sqlite3.Connection,
    allowlist: Mapping[str, AbstractSet[str]] | None = None,
    allowed_views: AbstractSet[str] | None = None,
) -> list[Violation]:
    """AF-E3: Positive SQLite schema allowlist check via sqlite_schema + PRAGMA table_xinfo."""
    expected_tables = ALLOWED_SCHEMA if allowlist is None else allowlist
    expected_views = ALLOWED_VIEWS if allowed_views is None else allowed_views
    violations: list[Violation] = []

    owns_conn = False
    conn: sqlite3.Connection | None = None
    source_label = "<memory>"

    try:
        if isinstance(sql_or_db, sqlite3.Connection):
            conn = sql_or_db
            source_label = "<sqlite3.Connection>"
        elif isinstance(sql_or_db, Path):
            source_label = str(sql_or_db)
            if sql_or_db.suffix.lower() == ".sql":
                conn = sqlite3.connect(":memory:")
                owns_conn = True
                conn.execute("PRAGMA foreign_keys = ON;")
                conn.executescript(sql_or_db.read_text(encoding="utf-8"))
            else:
                conn = sqlite3.connect(str(sql_or_db))
                owns_conn = True
        else:
            source_label = "<sql>"
            conn = sqlite3.connect(":memory:")
            owns_conn = True
            conn.execute("PRAGMA foreign_keys = ON;")
            conn.executescript(str(sql_or_db))
    except (sqlite3.Error, OSError) as exc:
        if owns_conn and conn is not None:
            conn.close()
        return [
            Violation(
                gate="AF-E3",
                rule="SCHEMA_EXEC_ERROR",
                path=source_label,
                line=0,
                message=f"Failed to execute or open SQLite schema: {exc}",
            )
        ]

    try:
        tables = [
            row[0]
            for row in conn.execute(
                "SELECT name FROM sqlite_schema WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name"
            )
        ]
        for table in tables:
            if table not in expected_tables:
                violations.append(
                    Violation(
                        gate="AF-E3",
                        rule="DISALLOWED_TABLE",
                        path=source_label,
                        line=0,
                        message=f"Table '{table}' is not in positive schema allowlist",
                    )
                )
                continue
            allowed_cols = expected_tables[table]
            escaped = table.replace('"', '""')
            for col_row in conn.execute(f'PRAGMA table_xinfo("{escaped}")'):
                col_name = col_row[1]
                if col_name not in allowed_cols:
                    violations.append(
                        Violation(
                            gate="AF-E3",
                            rule="DISALLOWED_COLUMN",
                            path=source_label,
                            line=0,
                            message=f"Column '{table}.{col_name}' is not in positive schema allowlist",
                        )
                    )

        views = [
            row[0]
            for row in conn.execute("SELECT name FROM sqlite_schema WHERE type='view' ORDER BY name")
        ]
        for view in views:
            if view not in expected_views:
                violations.append(
                    Violation(
                        gate="AF-E3",
                        rule="DISALLOWED_VIEW",
                        path=source_label,
                        line=0,
                        message=f"View '{view}' is not in positive view allowlist",
                    )
                )
    except sqlite3.Error as exc:
        violations.append(
            Violation(
                gate="AF-E3",
                rule="SCHEMA_EXEC_ERROR",
                path=source_label,
                line=0,
                message=f"Failed to inspect SQLite schema: {exc}",
            )
        )
    finally:
        if owns_conn and conn is not None:
            conn.close()

    return violations


def _match_banned_module(mod: str, banned: AbstractSet[str]) -> bool:
    for b in banned:
        if mod == b or mod.startswith(b + "."):
            return True
    return False


def _classify_module(mod: str) -> str | None:
    if _match_banned_module(mod, BANNED_AI_MODULES):
        return "BANNED_AI_IMPORT"
    if _match_banned_module(mod, BANNED_EGRESS_MODULES):
        return "BANNED_EGRESS_IMPORT"
    return None


def _check_python_ast(path: Path) -> list[Violation]:
    violations: list[Violation] = []
    source = path.read_text(encoding="utf-8", errors="replace")
    try:
        tree = ast.parse(source, filename=str(path))
    except SyntaxError as exc:
        return [
            Violation(
                gate="AF-E4",
                rule="SYNTAX_ERROR",
                path=str(path),
                line=exc.lineno or 0,
                message=f"Unable to parse Python file: {exc.msg}",
            )
        ]

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                rule = _classify_module(alias.name)
                if rule:
                    violations.append(
                        Violation(
                            gate="AF-E4",
                            rule=rule,
                            path=str(path),
                            line=node.lineno,
                            message=f"Disallowed import '{alias.name}' in zero-egress/zero-AI app code",
                        )
                    )
        elif isinstance(node, ast.ImportFrom):
            base = node.module or ""
            rule = _classify_module(base)
            if rule:
                violations.append(
                    Violation(
                        gate="AF-E4",
                        rule=rule,
                        path=str(path),
                        line=node.lineno,
                        message=f"Disallowed import from '{base}' in zero-egress/zero-AI app code",
                    )
                )
            else:
                for alias in node.names:
                    candidate = f"{base}.{alias.name}" if base else alias.name
                    sub_rule = _classify_module(candidate)
                    if sub_rule:
                        violations.append(
                            Violation(
                                gate="AF-E4",
                                rule=sub_rule,
                                path=str(path),
                                line=node.lineno,
                                message=f"Disallowed import '{candidate}' in zero-egress/zero-AI app code",
                            )
                        )
        elif isinstance(node, ast.Call):
            fn_name = ""
            if isinstance(node.func, ast.Name):
                fn_name = node.func.id
            elif isinstance(node.func, ast.Attribute):
                fn_name = node.func.attr
            if fn_name in {"__import__", "import_module"} and node.args:
                arg0 = node.args[0]
                if isinstance(arg0, ast.Constant) and isinstance(arg0.value, str):
                    rule = _classify_module(arg0.value)
                    if rule:
                        violations.append(
                            Violation(
                                gate="AF-E4",
                                rule=rule,
                                path=str(path),
                                line=node.lineno,
                                message=f"Disallowed dynamic import '{arg0.value}'",
                            )
                        )

    return violations


def _check_template_urls(path: Path) -> list[Violation]:
    violations: list[Violation] = []
    text = path.read_text(encoding="utf-8", errors="replace")
    for lineno, line in enumerate(text.splitlines(), 1):
        for m in _URL_RE.finditer(line):
            url = m.group(0)
            lower = url.lower()
            if any(lower.startswith(prefix) for prefix in _ALLOWED_XML_NS_PREFIXES):
                continue
            parsed = urlparse(url)
            host = (parsed.hostname or "").lower()
            if host in _ALLOWED_HOSTS:
                continue
            violations.append(
                Violation(
                    gate="AF-E4",
                    rule="EXTERNAL_ASSET_URL",
                    path=str(path),
                    line=lineno,
                    message=f"External URL host '{host or url}' is disallowed in offline templates",
                )
            )
    return violations


def _check_dependency_manifest(path: Path) -> list[Violation]:
    violations: list[Violation] = []
    name = path.name.lower()
    text = path.read_text(encoding="utf-8", errors="replace")

    if name == "package.json":
        try:
            data = json.loads(text)
        except json.JSONDecodeError:
            return violations
        for section in ("dependencies", "devDependencies", "optionalDependencies"):
            deps = data.get(section)
            if isinstance(deps, dict):
                for pkg in deps:
                    norm = pkg.lower().replace("_", "-")
                    if norm in _BANNED_DEP_NAMES:
                        violations.append(
                            Violation(
                                gate="AF-E4",
                                rule="BANNED_DEPENDENCY",
                                path=str(path),
                                line=0,
                                message=f"Banned AI/network dependency '{pkg}' in {name}",
                            )
                        )
        return violations

    for lineno, raw_line in enumerate(text.splitlines(), 1):
        line = raw_line.split("#", 1)[0].strip()
        if not line:
            continue
        if name.startswith("requirements"):
            m = re.match(r"^([A-Za-z0-9_.-]+)", line)
            if m:
                pkg = m.group(1).lower().replace("_", "-")
                if pkg in _BANNED_DEP_NAMES:
                    violations.append(
                        Violation(
                            gate="AF-E4",
                            rule="BANNED_DEPENDENCY",
                            path=str(path),
                            line=lineno,
                            message=f"Banned AI/network dependency '{pkg}' in {name}",
                        )
                    )
        elif name == "pyproject.toml":
            for m in re.finditer(r"""["']([A-Za-z0-9_.-]+)(?:\s*[<>=!~\[][^"']*)?["']""", line):
                pkg = m.group(1).lower().replace("_", "-")
                if pkg in _BANNED_DEP_NAMES:
                    violations.append(
                        Violation(
                            gate="AF-E4",
                            rule="BANNED_DEPENDENCY",
                            path=str(path),
                            line=lineno,
                            message=f"Banned AI/network dependency '{pkg}' in {name}",
                        )
                    )

    return violations


def check_zero_egress_and_ai(paths: Sequence[Path]) -> list[Violation]:
    """AF-E4: Enforce zero runtime AI SDKs, zero network egress imports, and zero external URLs."""
    violations: list[Violation] = []
    for path in _iter_files(paths):
        suffix = path.suffix.lower()
        name = path.name.lower()
        if suffix == ".py":
            violations.extend(_check_python_ast(path))
        elif suffix in {".html", ".htm", ".jinja", ".jinja2", ".css", ".svg"}:
            violations.extend(_check_template_urls(path))
        elif (
            (name.startswith("requirements") and suffix == ".txt")
            or name in {"pyproject.toml", "package.json"}
        ):
            violations.extend(_check_dependency_manifest(path))
    return violations


BANNED_PREP_CLOUD_MODULES: frozenset[str] = frozenset(
    {
        "openai",
        "anthropic",
        "google.genai",
        "google.generativeai",
        "litellm",
        "cohere",
        "mistralai",
    }
)

_PERSONAL_DATASET_RE = re.compile(
    r"""(?:elfhr|exit[_-]?survey|incident[_-]?log|behaviou?r[_-]?standing)""",
    re.IGNORECASE,
)


def check_offline_prep_isolation(
    prep_paths: Sequence[Path], app_paths: Sequence[Path] = ()
) -> list[Violation]:
    """AF-E7: Enforce strict firewall around tools/offline_prep/ (zero DB write, zero cloud, zero app import)."""
    violations: list[Violation] = []

    for path in _iter_files(app_paths):
        if path.suffix.lower() != ".py":
            continue
        source = path.read_text(encoding="utf-8", errors="replace")
        try:
            tree = ast.parse(source, filename=str(path))
        except SyntaxError as exc:
            violations.append(
                Violation(
                    gate="AF-E7",
                    rule="SYNTAX_ERROR",
                    path=str(path),
                    line=exc.lineno or 0,
                    message=f"Unable to parse app Python file: {exc.msg}",
                )
            )
            continue
        for node in ast.walk(tree):
            mods: list[str] = []
            if isinstance(node, ast.Import):
                mods = [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom):
                base = node.module or ""
                if "offline_prep" in base.split("."):
                    mods = [base]
                else:
                    mods = [f"{base}.{a.name}" if base else a.name for a in node.names]
            for mod in mods:
                if "offline_prep" in mod.split("."):
                    violations.append(
                        Violation(
                            gate="AF-E7",
                            rule="PREP_LEAK_INTO_APP",
                            path=str(path),
                            line=node.lineno,
                            message=f"Runtime app must never import offline prep module '{mod}'",
                        )
                    )

    for path in _iter_files(prep_paths):
        if path.suffix.lower() != ".py":
            continue
        source = path.read_text(encoding="utf-8", errors="replace")
        try:
            tree = ast.parse(source, filename=str(path))
        except SyntaxError as exc:
            violations.append(
                Violation(
                    gate="AF-E7",
                    rule="SYNTAX_ERROR",
                    path=str(path),
                    line=exc.lineno or 0,
                    message=f"Unable to parse offline prep Python file: {exc.msg}",
                )
            )
            continue
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    if _match_banned_module(alias.name, BANNED_PREP_CLOUD_MODULES) or _match_banned_module(
                        alias.name, BANNED_EGRESS_MODULES
                    ):
                        violations.append(
                            Violation(
                                gate="AF-E7",
                                rule="PREP_CLOUD_EGRESS",
                                path=str(path),
                                line=node.lineno,
                                message=f"Offline prep must not import cloud/network module '{alias.name}'",
                            )
                        )
                    elif alias.name == "sqlite3" or alias.name.startswith("sqlite3."):
                        violations.append(
                            Violation(
                                gate="AF-E7",
                                rule="PREP_DB_WRITE_FORBIDDEN",
                                path=str(path),
                                line=node.lineno,
                                message="Offline prep must emit JSON drafts only and never import sqlite3",
                            )
                        )
            elif isinstance(node, ast.ImportFrom):
                base = node.module or ""
                if (
                    _match_banned_module(base, BANNED_PREP_CLOUD_MODULES)
                    or _match_banned_module(base, BANNED_EGRESS_MODULES)
                    or base == "sqlite3"
                    or base.startswith("sqlite3.")
                ):
                    candidates = [base]
                else:
                    candidates = [f"{base}.{a.name}" if base else a.name for a in node.names]
                for cand in candidates:
                    if _match_banned_module(cand, BANNED_PREP_CLOUD_MODULES) or _match_banned_module(
                        cand, BANNED_EGRESS_MODULES
                    ):
                        violations.append(
                            Violation(
                                gate="AF-E7",
                                rule="PREP_CLOUD_EGRESS",
                                path=str(path),
                                line=node.lineno,
                                message=f"Offline prep must not import cloud/network module '{cand}'",
                            )
                        )
                    elif cand == "sqlite3" or cand.startswith("sqlite3."):
                        violations.append(
                            Violation(
                                gate="AF-E7",
                                rule="PREP_DB_WRITE_FORBIDDEN",
                                path=str(path),
                                line=node.lineno,
                                message="Offline prep must emit JSON drafts only and never import sqlite3",
                            )
                        )
            elif isinstance(node, ast.Call):
                # Flag literal path/open calls attempting to ingest personal HR/survey/incident CSVs
                fn_name = (
                    node.func.id
                    if isinstance(node.func, ast.Name)
                    else (node.func.attr if isinstance(node.func, ast.Attribute) else "")
                )
                if fn_name in {"open", "Path", "read_text", "read_csv", "DictReader"}:
                    for arg in node.args:
                        if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                            if _PERSONAL_DATASET_RE.search(arg.value):
                                violations.append(
                                    Violation(
                                        gate="AF-E7",
                                        rule="PREP_PERSONAL_DATA_REF",
                                        path=str(path),
                                        line=node.lineno,
                                        message="Offline prep must never ingest personal HR, survey, or incident files",
                                    )
                                )

    return violations


def check_claim_policy(paths: Sequence[Path]) -> list[Violation]:
    """AF-E6: Detect unsupported stakeholder approvals and categorical PIP-16 overstatements."""
    violations: list[Violation] = []
    for path in _iter_files(paths):
        text = path.read_text(encoding="utf-8", errors="replace")
        in_fence = False
        for lineno, raw_line in enumerate(text.splitlines(), 1):
            stripped = raw_line.strip()
            if stripped.startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue

            cleaned = _INLINE_CODE_RE.sub("", raw_line)
            cleaned = _QUOTED_EXAMPLE_RE.sub("", cleaned)

            for m in _APPROVAL_RE.finditer(cleaned):
                # Inspect the clause immediately preceding the match (back to sentence/clause boundary).
                prefix = cleaned[: m.start()]
                clause_start = max(
                    prefix.rfind("."),
                    prefix.rfind(";"),
                    prefix.rfind("!"),
                    prefix.rfind("?"),
                    prefix.rfind("|"),
                )
                clause_prefix = prefix[clause_start + 1 :]
                if _NEGATION_PREFIX_RE.search(clause_prefix):
                    continue
                violations.append(
                    Violation(
                        gate="AF-E6",
                        rule="UNSUPPORTED_APPROVAL",
                        path=str(path),
                        line=lineno,
                        message="Unsupported stakeholder approval claim detected; state conditions instead",
                    )
                )

            if "PIP-16" in cleaned:
                for m in _PIP16_OVERSTATE_RE.finditer(cleaned):
                    prefix = cleaned[: m.start()]
                    clause_start = max(prefix.rfind("."), prefix.rfind(";"), prefix.rfind("|"))
                    if _NEGATION_PREFIX_RE.search(prefix[clause_start + 1 :]):
                        continue
                    violations.append(
                        Violation(
                            gate="AF-E6",
                            rule="OVERSTATED_CONSTRAINT",
                            path=str(path),
                            line=lineno,
                            message="Categorical PIP-16 refusal overstatement; preserve freeze/headcount condition",
                        )
                    )

    return violations


def verify_print_copy_integrity(
    approved_copy: str, rendered_text: str, path: str = "<print>"
) -> list[Violation]:
    """AF-R2: Exact whitespace-normalized preservation of approved safety/card wording."""
    norm_approved = " ".join(approved_copy.split())
    norm_rendered = " ".join(rendered_text.split())
    if not norm_approved or norm_approved not in norm_rendered:
        return [
            Violation(
                gate="AF-R2",
                rule="PRINT_TEXT_MISMATCH",
                path=path,
                line=0,
                message="Approved safety or card wording omitted or altered in rendered output",
            )
        ]
    return []


def _cmd_check(args: argparse.Namespace) -> int:
    repo_root = Path(args.repo_root).resolve()
    violations: list[Violation] = []

    proposal_paths = [Path(p) for p in (args.proposal or [])]
    if proposal_paths:
        violations.extend(check_citations(proposal_paths, repo_root))
        violations.extend(check_confidentiality(proposal_paths))
        violations.extend(check_claim_policy(proposal_paths))

    if args.schema:
        violations.extend(check_schema_allowlist(Path(args.schema)))

    if args.app_dir:
        violations.extend(check_zero_egress_and_ai([Path(args.app_dir)]))

    if args.prep_dir:
        app_list = [Path(args.app_dir)] if args.app_dir else []
        violations.extend(check_offline_prep_isolation([Path(args.prep_dir)], app_list))

    if args.json:
        print(json.dumps({"ok": len(violations) == 0, "violations": [asdict(v) for v in violations]}, indent=2))
    else:
        if violations:
            for v in violations:
                print(f"[{v.gate}:{v.rule}] {v.path}:{v.line}: {v.message}")
            print(f"FAIL: {len(violations)} guardrail violation(s) found.")
        else:
            print("PASS: 0 guardrail violations.")

    return 0 if not violations else 1


def _cmd_demo(args: argparse.Namespace) -> int:
    if args.scenario != "condition-loss":
        print(f"Unknown demo scenario: {args.scenario}", file=sys.stderr)
        return 2

    approved = "Verify board stamp before soldering, except damaged carriers which go to setup lead."
    good_pdf_text = f"STATION E-04 | EDITION 1\n{approved}\nHelp: Duty setup lead - Electronics desk."
    bad_pdf_text = "STATION E-04 | EDITION 1\nVerify board stamp before soldering, which go to setup lead."

    ok_res = verify_print_copy_integrity(approved, good_pdf_text, path="card_e04_ed1.pdf")
    bad_res = verify_print_copy_integrity(approved, bad_pdf_text, path="card_e04_mutant.pdf")

    print("=== Bench Guide Guardrail Live Demo: condition-loss (AF-R2 / AF-E5) ===")
    print(f"1. Approved full wording   -> {'PASS (0 violations)' if not ok_res else 'UNEXPECTED FAIL'}")
    if bad_res:
        v = bad_res[0]
        print(f"2. Dropped-clause mutant   -> BLOCKED [{v.gate}:{v.rule}] ({v.message})")
    else:
        print("2. Dropped-clause mutant   -> UNEXPECTED PASS")
        return 1
    print("3. Negative-control check  -> KILLED (dropping 'except damaged carriers' fails exact-copy gate)")
    return 0 if (not ok_res and len(bad_res) == 1) else 1


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m process.guard")
    sub = parser.add_subparsers(dest="command", required=True)

    p_check = sub.add_parser("check", help="Run deterministic guardrails on repo targets")
    p_check.add_argument("--repo-root", default=".", help="Repository root containing knowledge/")
    p_check.add_argument("--proposal", action="append", default=[], help="Proposal/markdown path to guard")
    p_check.add_argument("--schema", default=None, help="SQLite .sql or .db path to check against allowlist")
    p_check.add_argument("--app-dir", default=None, help="Application directory to check for zero egress / zero AI")
    p_check.add_argument("--prep-dir", default=None, help="Offline prep directory to verify AF-E7 isolation")
    p_check.add_argument("--json", action="store_true", help="Emit JSON report")
    p_check.set_defaults(func=_cmd_check)

    p_demo = sub.add_parser("demo", help="Run a deterministic guardrail demonstration")
    p_demo.add_argument("scenario", choices=["condition-loss"])
    p_demo.set_defaults(func=_cmd_demo)

    parsed = parser.parse_args(argv)
    return int(parsed.func(parsed))


if __name__ == "__main__":
    raise SystemExit(main())

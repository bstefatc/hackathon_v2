"""Draft prototype by Codex, 15 December 2026. Not reviewed by the team.

Read-only delivery checks for Bench Guide. Static scans cannot prove runtime isolation.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
import re
import sqlite3
from contextlib import closing
from pathlib import Path

from .pdf_gen import extract_pdf_text, render_bench_card_pdf


ALLOWED_SCHEMA: dict[str, frozenset[str]] = {
    table: frozenset(columns.split()) for table, columns in {
        "hall": "h code name",
        "role": "r h",
        "role_duty_state": "r active deputy_active",
        "station": "s h name icon area safety_class epoch held",
        "spot": "s p copy_class",
        "station_safety_block": "s b approved_copy policy_rev",
        "hollow_page": "page_id title space owner last_edited has_text text labels_json reasons_json competing_ids_json",
        "source_document": "d kind ref rev",
        "topic": "subject mode",
        "source_fact": "d s subject p",
        "card": "s c",
        "card_version": ("s c v b d mode subject place hollow_page_id rev_code body_json "
                         "pre_checks_json change_note verified_date verified_week expires_on owner"),
        "edition": "s e b rev_code season epoch help_role help_spot manifest verified_date state",
        "edition_item": "s e b c v seq sheet_side delta",
        "change_strip": "s e prior_e summary coverage",
        "print_issue": "i req s e kind copy_class c v p state",
        "review_flag": "s epoch d subject decision",
        "change_event": "x s reason week",
        "withdrawal": "x s e stop_card_hung swept",
        "takedown_item": "x s e i removed_by_reporting_shift_end ticked_before_next_shift settled",
        "unrecovered_copy_exception": "x s e i reason logged_week",
        "k4_failure": "x s reason",
    }.items()
}
ALLOWED_VIEWS = frozenset({"issuable"})
_PERSONAL = re.compile(r"elf|employee|worker|learner|readiness", re.I)
_AI = frozenset({
    "openai", "anthropic", "google.genai", "google.generativeai", "litellm",
    "langchain", "transformers", "ollama", "vllm", "cohere", "mistralai",
    "@anthropic-ai/sdk", "@google/genai", "@google/generative-ai", "@langchain",
    "@ai-sdk", "ai",
})
_EGRESS = frozenset({
    "requests", "httpx", "aiohttp", "urllib.request", "http.client", "socket",
    "websockets", "paramiko", "ftplib", "smtplib", "urllib3", "httpcore",
    "axios", "node-fetch", "undici", "got", "superagent", "ws",
})
_NODE_NETWORK = {"http", "https", "http2", "net", "dgram", "tls", "dns"}
_URL = re.compile(r"""https?://([^\s/'"<>?#()\x60]+)""", re.I)
_LOCAL = re.compile(r"(?:127\.0\.0\.1|localhost|www\.w3\.org)(?::\d+)?", re.I)
_SOURCE = {".py", ".html", ".css", ".js"}
_APP_TEXT = _SOURCE | {
    ".sql", ".md", ".mdx", ".txt", ".json", ".yaml", ".yml", ".toml", ".ini", ".cfg",
    ".svg", ".csv",
}
_JS_IMPORT = re.compile(
    r"""\b(?:import\s*(?:[\w$*,{}\s]+?\bfrom\s*|\(\s*)?|require\s*\(\s*)['"]([^'"]+)['"]"""
)

# Split synthetic canaries so that this source is scanned on the same terms as other files.
_MARKERS = (
    "synthetic_" "confidential_marker_43",
    "npe_restricted_" "family_token",
    "private_elf_" "disclosure_test",
)
_DIGESTS = frozenset({
    "4f14a0ef347326cd", "a7d2d2f2575ca6e1", "bf2f1313a8ef52ab",
    "be6086f4526a1ef2", "594456df42eee2f8", "dcc71944613af173",
})


def _issue(gate, rule, message, path=None, line=0):
    return {"gate": gate, "rule": rule, "message": message,
            "path": str(path) if path else "", "line": line}


def _schema_authorizer(action, arg1, arg2, database, trigger):
    # Schema checks must not open a second database or write to disk via ATTACH.
    if action in (sqlite3.SQLITE_ATTACH, sqlite3.SQLITE_DETACH, sqlite3.SQLITE_CREATE_VTABLE):
        return sqlite3.SQLITE_DENY
    return sqlite3.SQLITE_OK


def check_schema_allowlist(schema_path: Path) -> list[dict]:
    """Inspect parsed SQLite objects, including generated columns and temporary objects."""
    try:
        if not schema_path.is_file():
            return [_issue("AF-E3", "MISSING_SCHEMA", "Schema file missing.", schema_path)]
        sql = schema_path.read_text(encoding="utf-8-sig")
    except (OSError, UnicodeError):
        return [_issue("AF-E3", "READ_ERROR", "Cannot read schema.", schema_path)]
    return _check_schema_sql(sql, schema_path)


def _check_schema_sql(sql, schema_path):
    issues = []
    try:
        with closing(sqlite3.connect(":memory:")) as db:
            db.set_authorizer(_schema_authorizer)
            db.executescript(sql)
            objects = db.execute("""
                SELECT type, name, 0 FROM sqlite_master WHERE type IN ('view','table')
                UNION ALL
                SELECT type, name, 1 FROM sqlite_temp_master WHERE type IN ('view','table')
                ORDER BY 1, 2
            """).fetchall()
            if not objects:
                issues.append(_issue("AF-E3", "EMPTY_SCHEMA", "No schema objects found.", schema_path))
            required = {("table", name) for name in ALLOWED_SCHEMA}
            required.update(("view", name) for name in ALLOWED_VIEWS)
            required.add(("trigger", "k4_safety_only_guard"))
            present = set(db.execute("SELECT type, name FROM main.sqlite_master"))
            for kind, name in sorted(required - present):
                issues.append(_issue("AF-E3", "MISSING_SCHEMA_OBJECT",
                                     f"Missing required {kind}: {name}", schema_path))
            for kind, name, temporary in objects:
                if name.startswith("sqlite_"):
                    continue
                allowed = ALLOWED_VIEWS if kind == "view" else ALLOWED_SCHEMA
                if temporary or name not in allowed or _PERSONAL.search(name):
                    issues.append(_issue("AF-E3", f"DISALLOWED_{kind.upper()}",
                                         f"Unlisted {kind}: {name}", schema_path))
                    continue
                columns = ALLOWED_SCHEMA[name] if kind == "table" else {"s", "e"}
                for (col,) in db.execute("SELECT name FROM pragma_table_xinfo(?)", (name,)):
                    if col not in columns or _PERSONAL.search(col):
                        issues.append(_issue("AF-E3", "DISALLOWED_COLUMN",
                                             f"Unlisted column: {name}.{col}", schema_path))
    except (sqlite3.Error, OSError, UnicodeError, ValueError):
        issues.append(_issue("AF-E3", "SCHEMA_EXEC_ERROR", "Cannot read or execute schema.", schema_path))
    return issues


def _modules(node):
    if isinstance(node, ast.Import):
        yield from (alias.name for alias in node.names)
    elif isinstance(node, ast.ImportFrom):
        for alias in node.names:
            yield f"{node.module}.{alias.name}" if node.module else alias.name
    elif isinstance(node, ast.Call) and node.args:
        func = node.func
        name = getattr(func, "id", None) or getattr(func, "attr", None)
        arg = node.args[0]
        if name in ("__import__", "import_module") and isinstance(arg, ast.Constant):
            if isinstance(arg.value, str):
                yield arg.value


def _files(directory, suffixes):
    # Path.rglob can silently skip a directory that cannot be enumerated.
    def fail(error):
        raise error

    for root, dirs, names in os.walk(directory, onerror=fail):
        dirs.sort()
        for name in sorted(names):
            path = Path(root, name)
            if path.suffix.lower() in suffixes:
                yield path


def _scan_files(directory, suffixes, gate, issues):
    try:
        if not directory.is_dir():
            issues.append(_issue(gate, "MISSING_APP", "Application directory missing.", directory))
            return
        yield from _files(directory, suffixes)
    except OSError:
        issues.append(_issue(gate, "READ_ERROR", "Cannot enumerate application files.", directory))


def _import_issues(module, path, number):
    name = module.lower().replace("_", "-")
    if path.suffix.lower() == ".js" and name.removeprefix("node:").split("/")[0] in _NODE_NETWORK:
        return [_issue("AF-E4", "EGRESS_IMPORT", f"Forbidden import: {module}", path, number)]
    if name.startswith("google-"):
        name = "google." + name[7:]
    for banned, rule in ((_AI, "AI_IMPORT"), (_EGRESS, "EGRESS_IMPORT")):
        if any(name == m or name.startswith((m + ".", m + "/", m + "-")) for m in banned):
            return [_issue("AF-E4", rule, f"Forbidden import: {module}", path, number)]
    return []


def _python_imports(source, path):
    try:
        tree = ast.parse(source)
    except SyntaxError as exc:
        return [_issue("AF-E4", "SYNTAX_ERROR", "Cannot parse Python.", path, exc.lineno)]
    return [issue for node in ast.walk(tree) for module in _modules(node)
            for issue in _import_issues(module, path, node.lineno)]


def _manifest_imports(source, path):
    issues = []
    if path.name.lower() == "package.json":
        try:
            package = json.loads(source)
            for key in ("dependencies", "devDependencies", "optionalDependencies", "peerDependencies"):
                for name, version in package.get(key, {}).items():
                    issues.extend(_import_issues(name, path, 0))
                    if isinstance(version, str) and version.startswith("npm:"):
                        # Keep a leading @ on scoped packages, strip any @version.
                        target = re.sub(r"(?<=.)@.*", "", version[4:])
                        issues.extend(_import_issues(target, path, 0))
        except (ValueError, AttributeError):
            issues.append(_issue("AF-E4", "SYNTAX_ERROR", "Cannot parse package manifest.", path))
        return issues

    for number, line in enumerate(source.splitlines(), 1):
        line = line.partition("#")[0].strip()
        if path.suffix.lower() == ".toml":
            # PEP 621 dependency strings (including arrays) and Poetry package keys.
            names = re.findall(r"""(?:^|[,\[])\s*['"]?([\w.-]+)(?=['"\s<>=!~@\[])""", line)
        else:
            names = re.findall(r"^([\w.-]+)", line)
        for name in names:
            issues.extend(_import_issues(name, path, number))
    return issues


def check_zero_ai_and_egress(app_dir: Path) -> list[dict]:
    issues = []
    for path in _scan_files(app_dir, _SOURCE | {".txt", ".toml", ".json"}, "AF-E4", issues):
        suffix = path.suffix.lower()
        name = path.name.lower()
        if (suffix not in _SOURCE and name not in {"pyproject.toml", "package.json"}
                and not (name.startswith("requirements") and suffix == ".txt")):
            continue
        try:
            source = path.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeError):
            issues.append(_issue("AF-E4", "READ_ERROR", "Cannot scan source.", path))
            continue
        for number, line in enumerate(source.splitlines(), 1):
            for url in _URL.finditer(line):
                if not _LOCAL.fullmatch(url[1]):
                    issues.append(_issue("AF-E4", "EXTERNAL_URL", "External URL in app.", path, number))
        if suffix == ".py":
            issues.extend(_python_imports(source, path))
        elif suffix == ".js":
            for match in _JS_IMPORT.finditer(source):
                issues.extend(_import_issues(match[1], path, source.count("\n", 0, match.start()) + 1))
        elif suffix not in _SOURCE:
            issues.extend(_manifest_imports(source, path))
    return issues


def verify_pdf_safety_copy(approved_copy: str, pdf_bytes: bytes) -> list[dict]:
    expected = " ".join(approved_copy.split())
    text = " " + " ".join(extract_pdf_text(pdf_bytes).split()) + " "
    start, end = " SAFETY RULE ", " BEFORE SWITCH-ON "
    section, closing_heading, _ = text.partition(start)[2].partition(end)
    if (not expected or text.count(start) != 1 or text.count(end) != 1
            or not closing_heading or section != expected):
        return [_issue("AF-R2", "PRINT_TEXT_MISMATCH", "Approved safety wording missing or altered.")]
    return []


def check_confidentiality_markers(root_dir: Path) -> list[dict]:
    """Scan app text only. Return positions without quoting any source or digest."""
    issues = []
    for path in _scan_files(root_dir, _APP_TEXT, "AF-E2", issues):
        try:
            text = path.read_text(encoding="utf-8-sig").lower()
        except (OSError, UnicodeError):
            issues.append(_issue("AF-E2", "READ_ERROR", "Cannot scan source.", path))
            continue
        previous = []
        for number, line in enumerate(text.splitlines(), 1):
            words = previous + re.findall("[a-z]+", line)
            previous = words[-2:]
            if any(marker in line for marker in _MARKERS) or any(
                hashlib.sha256(" ".join(words[i:i+3]).encode()).hexdigest()[:16] in _DIGESTS
                for i in range(len(words) - 2)
            ):
                issues.append(_issue("AF-E2", "CONFIDENTIALITY_LEAK",
                                     "Restricted marker detected. Content redacted.", path, number))
    return issues


def _proof_card(copy):
    return render_bench_card_pdf({
        "station_id": "ST-07", "name": "Print check", "area": "Row A",
        "active_rev_code": "Rev C", "verified_date": "2026-12-15",
        "verifier_role": "setup_technician", "call_role": "shift_lead",
        "issuable": True, "safety_class": "SAFETY", "safety_copy": copy,
        "pre_checks": ["Check the label."], "steps": ["Match the stamp."],
    })


def run_all_guardrails(app_dir: Path, schema_path: Path | None = None) -> dict:
    """Run static scans and synthetic, read-only controls. No production DB required."""
    checks, violations = [], []

    def record(gate, name, issues, detail):
        violations.extend(issues)
        checks.append({"gate": gate, "name": name, "status": "FAIL" if issues else "PASS",
                       "detail": f"{len(issues)} violation(s)" if issues else detail})

    record("AF-E2", "Confidentiality", check_confidentiality_markers(app_dir),
           "No restricted markers detected in app text.")
    record("AF-E3", "Schema allowlist", check_schema_allowlist(schema_path or app_dir / "schema.sql"),
           "Required tables, view and safety trigger present. Schema allowlist passed.")
    source_issues = check_zero_ai_and_egress(app_dir)
    try:
        has_reports = (app_dir / "reports.py").is_file()
        has_hollow = (app_dir / "hollow.py").is_file()
    except OSError:
        source_issues.append(_issue("AF-E4", "READ_ERROR", "Cannot inspect application modules.", app_dir))
        has_reports = has_hollow = False
    record("AF-E4", "AI and egress", source_issues,
           "Static scan found no banned imports, dependencies or external URLs.")

    approved = "Verify board stamp before soldering, except damaged carriers which go to setup lead."
    mutant = approved.replace("except damaged carriers ", "")
    try:
        good = verify_pdf_safety_copy(approved, _proof_card(approved))
        caught = verify_pdf_safety_copy(approved, _proof_card(mutant))
    except ValueError:
        good = [_issue("AF-R2", "PRINT_ERROR", "Cannot render safety proof.")]
        caught = []
    record("AF-R2", "Safety wording", good, "Synthetic PDF preserves the approved clause.")
    # Exercise the same parsers in memory. An unrelated error (such as missing
    # required tables in the minimal fixture) must never satisfy a control.
    schema_mutant = _check_schema_sql("CREATE TABLE elf_progress (id INTEGER);", "mutation.sql")
    import_mutant = _python_imports("import openai", Path("mutation.py"))
    controls = (
        ("Dropped safety clause", [] if good else caught, "AF-R2", "PRINT_TEXT_MISMATCH"),
        ("Unlisted elf_progress table", schema_mutant, "AF-E3", "DISALLOWED_TABLE"),
        ("Banned openai import", import_mutant, "AF-E4", "AI_IMPORT"),
    )
    failures = [_issue("AF-E5", "CONTROL_FAILED", f"Mutation went undetected: {name}.")
                for name, issues, gate, rule in controls
                if not any(i["gate"] == gate and i["rule"] == rule for i in issues)]
    record("AF-E5", "Mutation controls", failures,
           "Rejected dropped safety clause, elf_progress table and openai import.")

    if has_reports:
        from .reports import suppress_counts

        cells = suppress_counts({"current": 8, "held": 2})
        small = suppress_counts({"current": 9}, single_unit_risk=True)
        protected = all(c["suppressed"] and c["value"] is None
                        for c in (cells["current"], cells["held"], small["current"]))
        record("AF-R8", "Count suppression",
               [] if protected else [_issue("AF-R8", "SUPPRESSION_FAILED", "Exposed protected count.")],
               "Small, complementary and single-unit fixture counts are hidden.")
    if has_hollow:
        from .hollow import classify_hollow_page

        stub = {"page_id": "A", "title": "Test", "text": "TODO", "owner": ""}
        other = {"page_id": "B", "title": "Copy of Test"}
        labels = classify_hollow_page(stub, [stub, other])["labels"]
        correct = set(labels) == {"placeholder", "no live owner", "another version exists"}
        record("AF-R9", "Hollow labels",
               [] if correct else [_issue("AF-R9", "LABEL_FAILED", "Unexpected source labels.")],
               "Synthetic duplicate stub receives all three warning labels.")
    return {"ok": not violations, "checks": checks, "violations": violations}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Check Bench Guide application files and schema.")
    parser.add_argument("--app-dir", type=Path, default=Path(__file__).resolve().parent,
                        help="Application directory to scan (default: bundled app).")
    parser.add_argument("--schema", type=Path, help="SQL schema file (default: schema.sql in --app-dir).")
    args = parser.parse_args()
    result = run_all_guardrails(args.app_dir, args.schema)
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["ok"] else 1)

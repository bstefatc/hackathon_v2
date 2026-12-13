# Deterministic Guardrail Specification (`process/guard.py` & `process/ci.py`)

Status: Authoritative contract specification for independent-context test authoring and guardrail implementation (13 Dec 2026). Uses Python 3.10+ standard library only (`sqlite3`, `ast`, `re`, `pathlib`, `hashlib`, `json`, `argparse`, `unittest`).

## 1. Core Data Structure

`process.guard` exports:

```python
@dataclass(frozen=True)
class Violation:
    gate: str      # One of "AF-E1", "AF-E2", "AF-E3", "AF-E4", "AF-E6", "AF-R2"
    rule: str      # Stable machine-readable rule code (see below)
    path: str      # File path or "<sql>" / "<memory>"
    line: int      # 1-based line number, or 0 if not line-scoped
    message: str   # Human-readable diagnostic; MUST obey zero-echo on AF-E2
```

## 2. Public Functions & Exact Contracts

### 2.1 `check_citations(paths: Sequence[Path], repo_root: Path) -> list[Violation]` (`AF-E1`)
Reads canonical IDs from `repo_root/knowledge/findings.csv` (`Finding ID` and `Absorbed IDs`), `repo_root/knowledge/problems.md` (`## P-nn`), and `repo_root/knowledge/open-questions.md` (`### OQ-nn`).
For each file in `paths`:
- `UNKNOWN_FINDING_ID`: Any finding-shaped token matching `\b(?:HAL|SAG|MIR|BRA|PIP|EIR|SAN|TOV|MRS|EDW|HEL|JUN|GRE|HST)-\d{2,}\b` that is neither an active `Finding ID` nor an `Absorbed ID`.
- `ABSORBED_FINDING_ID`: Any token that appears in `Absorbed IDs` of `findings.csv`.
- `UNKNOWN_PROBLEM_OR_OQ`: Any `\bP-\d{2}\b` or `\bOQ-\d{2}\b` without a matching heading in `problems.md` / `open-questions.md`.
- `RETIRED_OR_NONCANONICAL_ID`: Any retired review/ledger ID (`\bQ-(?:0[1-9]|1[0-2])\b`, `\bC-(?:0[1-9]|[12]\d)\b`) or non-canonical evidence/source ID (`\b(?:E|S)-\d{3}\b`). Note: architectural `C4` is NOT flagged.
- `UNRESOLVED_RAW_PATH`: Any reference to `inputs/raw/` (unresolved local paths outside the repo).

### 2.2 `check_confidentiality(paths: Sequence[Path], extra_restricted_markers: Sequence[str] = ()) -> list[Violation]` (`AF-E2`)
Scans UTF-8 text files in `paths` line by line:
- Checks built-in synthetic test markers `SYNTHETIC_CONFIDENTIAL_MARKER_43`, `NPE_RESTRICTED_FAMILY_TOKEN`, `PRIVATE_ELF_DISCLOSURE_TEST` (case-insensitive) plus every non-empty string in `extra_restricted_markers` (case-insensitive).
- Checks hashed (zero-plaintext) confidentiality fingerprints for `HAL-43` disclosures outside `sources/transcripts/` (citing the ID `HAL-43` itself to state the confidentiality rule is allowed and must NOT trigger a violation).
- **Mandatory Zero-Echo Invariant:** Every `AF-E2` `Violation` uses `rule="CONFIDENTIALITY_LEAK"` and `message="Restricted confidentiality or synthetic marker detected (content redacted)"`. `Violation.message` and CLI output MUST NEVER contain the matched marker string or offending source line.

### 2.3 `check_schema_allowlist(sql_or_db: str | Path | sqlite3.Connection, allowlist: Mapping[str, AbstractSet[str]] | None = None, allowed_views: AbstractSet[str] | None = None) -> list[Violation]` (`AF-E3`)
- Accepts raw SQL DDL string, a `.sql`/`.db` `Path`, or an open `sqlite3.Connection`.
- Default `allowlist` (`ALLOWED_SCHEMA`, exported by `process.guard`) is the exact positive table→column-set map of `proposals/bench-guide-schema.sql` (25 tables including `card_translation` and `unrecovered_copy_exception`, zero `elf`/`employee`/`worker`/`readiness_score` tables or columns). Default `allowed_views` (`ALLOWED_VIEWS`, exported) is `frozenset({"issuable"})`.
- Inspects `sqlite_schema` (excluding `sqlite_%`) and `PRAGMA table_xinfo(<table>)`:
  - `DISALLOWED_TABLE`: Any table not in `allowlist`.
  - `DISALLOWED_COLUMN`: Any column in a table not in `allowlist[table]` (rejects both explicit tracking names like `readiness_score` and innocuously named extra columns like `aux_flag` or `notes`).
  - `DISALLOWED_VIEW`: Any view not in `allowed_views`.
  - `SCHEMA_EXEC_ERROR`: Invalid SQL that fails to execute cleanly.

### 2.4 `check_zero_egress_and_ai(paths: Sequence[Path]) -> list[Violation]` (`AF-E4`)
- For `.py` files (via `ast.parse`):
  - `BANNED_AI_IMPORT`: Any `import`, `from ... import`, `importlib.import_module("...")`, or `__import__("...")` targeting `openai`, `anthropic`, `google.genai`, `google.generativeai`, `litellm`, `langchain`, `transformers`, `ollama`, `vllm`, `cohere`, `mistralai` (or any submodule thereof).
  - `BANNED_EGRESS_IMPORT`: Any `import`, `from ... import`, `importlib.import_module("...")`, or `__import__("...")` targeting `requests`, `httpx`, `aiohttp`, `urllib.request`, `http.client`, `socket`, `websockets`, `paramiko`, `ftplib`, `smtplib`.
  - `SYNTAX_ERROR`: Unparseable Python file.
- For `.html`, `.htm`, `.jinja`, `.jinja2`, `.css`, `.svg` files:
  - `EXTERNAL_ASSET_URL`: Any `http://` or `https://` URL whose host is NOT `localhost`, `127.0.0.1`, `[::1]`, or the static XML namespaces `www.w3.org/2000/svg` and `www.w3.org/1999/xlink`.
- For `requirements*.txt`, `pyproject.toml`, `package.json`:
  - `BANNED_DEPENDENCY`: Any listed dependency matching the banned AI/HTTP package names above.

### 2.5 `check_claim_policy(paths: Sequence[Path]) -> list[Violation]` (`AF-E6`)
Scans markdown text line by line (ignoring fenced code blocks and inline backtick spans `` `...` ``):
- `UNSUPPORTED_APPROVAL`: Flags unqualified approval assertions such as `"Council approved"`, `"Works Council approved"`, `"Santa approved"`, `"Pip approved"`, `"Bram approved"`, `"Helga approved"`, `"Elf People approved"`, `"approved by the Council"`, `"approved by the Works Council"`, `"signed off by the Council"`, `"stakeholders approved"` unless negated in the same sentence/clause (e.g., `"not approved"`, `"never"`, `"no ... approval"`, `"has not approved"`, `"neither a refusal nor an approval"`, `"without ... approval"`).
- `OVERSTATED_CONSTRAINT`: Flags lines citing `PIP-16` alongside categorical refusal wording (`flatly refused`, `categorically refused`, `hard ban`, `refused outright`, `banned external pages`).

### 2.6 `verify_print_copy_integrity(approved_copy: str, rendered_text: str, path: str = "<print>") -> list[Violation]` (`AF-R2`)
- Normalizes runs of whitespace (`" ".join(s.split())`).
- Passes (`[]`) iff non-empty normalized `approved_copy` appears verbatim in normalized `rendered_text`.
- Otherwise returns `[Violation(gate="AF-R2", rule="PRINT_TEXT_MISMATCH", path=path, line=0, message="Approved safety or card wording omitted or altered in rendered output")]`.

### 2.7 `check_offline_prep_isolation(prep_paths: Sequence[Path], app_paths: Sequence[Path] = ()) -> list[Violation]` (`AF-E7`)
Enforces Option C's strict architectural firewall around `tools/offline_prep/`:
- `PREP_LEAK_INTO_APP`: Any `.py` file under `app_paths` importing `offline_prep` / `tools.offline_prep`.
- `PREP_CLOUD_EGRESS`: Any `.py` file under `prep_paths` importing external cloud LLM SDKs or outbound network modules (`PIP-31`, `PIP-18`).
- `PREP_DB_WRITE_FORBIDDEN`: Any `.py` file under `prep_paths` importing `sqlite3` (offline prep emits human-review JSON drafts only; never writes to SQLite).
- `PREP_PERSONAL_DATA_REF`: Any file/path load under `prep_paths` targeting `elfhr`, `exit_survey`, `incident_log`, or `behaviour_standing` (`EIR-36`, `SAG-50`).

## 3. CLI & Runner Contracts

- `python -m process.guard check --repo-root <dir> --proposal <path> [--schema <path>] [--app-dir <dir>] [--prep-dir <dir>] [--json]`
  - Runs `AF-E1`, `AF-E2`, `AF-E3` (if schema given), `AF-E4` (if app-dir given), `AF-E6`, and `AF-E7` (if prep-dir given).
  - Exits `0` if zero violations, `1` if one or more violations.
- `python -m process.guard demo condition-loss`
  - Executes the live approved-copy check (`PASS`) + truncated `"except damaged carriers"` mutant (`BLOCKED: PRINT_TEXT_MISMATCH`) and exits `0`.
- `python -m process.ci`
  - Runs `process/check.py`, runs `process/guard.py` against `proposals/gate-1-bench-guide-zero-runtime-ai.md` and `proposals/bench-guide-schema.sql`, and executes `unittest discover -s tests/ai_failures`. Exits `0` iff all pass.

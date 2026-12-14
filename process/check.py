"""Knowledge-base and repository link/ID consistency checker (cutoff-safe)."""

from __future__ import annotations

import csv
import re
import sys
from dataclasses import dataclass
from pathlib import Path

SKIP_DIRS = {
    ".git",
    ".venv",
    ".orchestrator",
    ".claude",
    ".gate1-work",
    "__pycache__",
    "node_modules",
    "sources",
    "evidence",
}

# Pre-existing historical relative links inside frozen knowledge/, historical review/, or archived Gate 1 docs
FROZEN_HISTORICAL_LINK_PREFIXES = (
    "../sources/",
    "../../sources/",
    "../proposals/",
    "../process/",
    "../gate-1/",
    "../monday-14-docs/",
    "../../proposals/",
    "../../process/",
    "../../tests/",
    "../../tools/",
)

FINDING_ID_RE = re.compile(
    r"\b(?:HAL|BRA|EIR|SAN|SAG|PIP|HEL|HST|MIR|DAT|NPE|ELF|CLU|MRS|TOY)-\d{2,3}\b"
)
PROBLEM_ID_RE = re.compile(r"\bP-\d{2}\b")
OQ_ID_RE = re.compile(r"\bOQ-\d{2}\b")
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


@dataclass(frozen=True)
class CheckError:
    path: str
    line: int
    code: str
    message: str


def _slugify(heading: str) -> str:
    s = heading.strip().lower()
    s = re.sub(r"[^\w\s-]", "", s)
    return re.sub(r"\s+", "-", s)


def _strip_fenced_code(text: str) -> list[tuple[int, str]]:
    lines: list[tuple[int, str]] = []
    in_fence = False
    for idx, line in enumerate(text.splitlines(), start=1):
        stripped = line.lstrip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            continue
        if not in_fence:
            lines.append((idx, line))
    return lines


def load_knowledge_registers(repo_root: Path) -> tuple[set[str], set[str], set[str], set[str]]:
    active_ids: set[str] = set()
    absorbed_ids: set[str] = set()
    findings_csv = repo_root / "knowledge" / "findings.csv"
    if findings_csv.exists():
        with findings_csv.open(encoding="utf-8-sig", newline="") as fh:
            reader = csv.DictReader(fh)
            if reader.fieldnames:
                id_col = reader.fieldnames[0]
                abs_col = next((c for c in reader.fieldnames if "absorb" in c.lower()), None)
                for row in reader:
                    fid = (row.get(id_col) or "").strip()
                    if fid:
                        active_ids.add(fid)
                    if abs_col:
                        for aid in FINDING_ID_RE.findall(row.get(abs_col) or ""):
                            absorbed_ids.add(aid)

    problem_ids: set[str] = set()
    problems_md = repo_root / "knowledge" / "problems.md"
    if problems_md.exists():
        for h in re.findall(r"^#+\s+(P-\d{2})\b", problems_md.read_text(encoding="utf-8"), re.M):
            problem_ids.add(h)

    oq_ids: set[str] = set()
    oq_md = repo_root / "knowledge" / "open-questions.md"
    if oq_md.exists():
        for h in re.findall(r"^#+\s+(OQ-\d{2})\b", oq_md.read_text(encoding="utf-8"), re.M):
            oq_ids.add(h)

    return active_ids, absorbed_ids, problem_ids, oq_ids


def _iter_markdown_files(repo_root: Path) -> list[Path]:
    out: list[Path] = []
    for path in sorted(repo_root.rglob("*.md")):
        rel_parts = path.relative_to(repo_root).parts
        if any(part in SKIP_DIRS for part in rel_parts):
            continue
        out.append(path)
    return out


def run_check(repo_root: Path) -> list[CheckError]:
    errors: list[CheckError] = []
    active_ids, absorbed_ids, problem_ids, oq_ids = load_knowledge_registers(repo_root)
    anchor_cache: dict[Path, set[str]] = {}

    def _anchors_for(target_file: Path) -> set[str]:
        if target_file not in anchor_cache:
            txt = target_file.read_text(encoding="utf-8", errors="replace")
            anchor_cache[target_file] = {_slugify(h) for h in re.findall(r"^#+\s+(.+)$", txt, re.M)}
        return anchor_cache[target_file]

    for md_path in _iter_markdown_files(repo_root):
        rel = md_path.relative_to(repo_root).as_posix()
        # prototype/gate-1-pack.md is explicitly preserved as written (AGENTS.md)
        skip_id_check = rel == "prototype/gate-1-pack.md"
        is_frozen_knowledge = rel.startswith("knowledge/")
        is_frozen_review = rel.startswith("review/")
        is_frozen_gate1 = rel in ("business-statement.md", "technical-solution-overview.md")

        text = md_path.read_text(encoding="utf-8", errors="replace")
        for line_no, line in _strip_fenced_code(text):
            if not skip_id_check:
                # Ignore inline code examples when checking IDs
                clean = re.sub(r"`[^`]*`", "", line)
                for fid in FINDING_ID_RE.findall(clean):
                    if fid in absorbed_ids:
                        errors.append(CheckError(rel, line_no, "ABSORBED_ID", f"Cited absorbed ID {fid}"))
                    elif active_ids and fid not in active_ids:
                        errors.append(CheckError(rel, line_no, "UNKNOWN_ID", f"Unknown finding ID {fid}"))
                if problem_ids:
                    for pid in PROBLEM_ID_RE.findall(clean):
                        if pid not in problem_ids:
                            errors.append(CheckError(rel, line_no, "UNKNOWN_PROBLEM", f"Unknown problem {pid}"))
                if oq_ids:
                    for qid in OQ_ID_RE.findall(clean):
                        if qid not in oq_ids:
                            errors.append(CheckError(rel, line_no, "UNKNOWN_OQ", f"Unknown open question {qid}"))

            for m in LINK_RE.finditer(line):
                raw_target = m.group(1).strip()
                if raw_target.startswith("<") and raw_target.endswith(">"):
                    raw_target = raw_target[1:-1]
                if (
                    not raw_target
                    or raw_target.startswith(("http://", "https://", "mailto:", "file://"))
                ):
                    continue
                path_part, _, anchor = raw_target.partition("#")
                if not path_part:
                    target_file = md_path
                else:
                    if (is_frozen_knowledge or is_frozen_review or is_frozen_gate1) and path_part.startswith(
                        FROZEN_HISTORICAL_LINK_PREFIXES
                    ):
                        continue
                    target_file = (md_path.parent / path_part).resolve()
                    if not target_file.exists():
                        errors.append(CheckError(rel, line_no, "BROKEN_LINK", f"Missing link target: {raw_target}"))
                        continue
                if anchor and target_file.is_file() and target_file.suffix.lower() == ".md":
                    if anchor not in _anchors_for(target_file):
                        errors.append(
                            CheckError(rel, line_no, "BROKEN_ANCHOR", f"Anchor #{anchor} not found in {target_file.name}")
                        )

    return errors


def main(argv: list[str] | None = None) -> int:
    root = Path(argv[0]).resolve() if argv else Path.cwd().resolve()
    errs = run_check(root)
    if errs:
        for e in errs:
            print(f"[CHECK:{e.code}] {e.path}:{e.line}: {e.message}", file=sys.stderr)
        print(f"check.py FAILED with {len(errs)} error(s).", file=sys.stderr)
        return 1
    print("check.py PASSED (0 errors).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

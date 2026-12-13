"""Check that the knowledge base is consistent. Run from anywhere: python process/check.py

Fails (exit 1) when
- a markdown file, or a cell of the findings table, cites a finding ID that is not in
  knowledge/findings.csv, or one that was absorbed into another row;
- a markdown file cites a problem (P-nn) or open question (OQ-nn) that has no heading;
- a relative link or its #anchor does not resolve;
- a findings row breaks the table's rules (duplicate ID, empty cell, unknown session, value outside the allowed lists);
- a sessions row has an empty required cell, an unknown format, or a transcript path that does not exist.

It does not check that a row supports the sentence citing it, that a session key or turn
number written in prose is right, or that a "brief §n" reference exists.
Files under sources/ are verbatim captures and are not checked.
"""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KNOWLEDGE = ROOT / "knowledge"

PREFIXES = "HAL SAG MIR BRA PIP EIR SAN TOV MRS EDW HEL JUN GRE HST DAT".split()
FINDING_ID = re.compile(r"\b(?:%s)-\d{2}\b" % "|".join(PREFIXES))
PROBLEM_ID = re.compile(r"\bP-\d{2}\b")
QUESTION_ID = re.compile(r"\bOQ-\d{2}\b")
LINK = re.compile(r"(?<!\!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")

EVIDENCE_BASIS = {
    "Observation", "Reported record", "Reported aggregate", "Reported precedent",
    "Process account", "Estimate", "Preference", "Stakeholder judgment",
    "Council position", "Sponsor criterion", "Operational constraint",
    "Evidence gap", "Host guidance", "Team measurement",
}
SIGNALS = {"core_problem", "hard_constraint", "measurement_trap", "process_context", "missing_data_gap"}
REQUIRED = ["Finding ID", "Stakeholder", "Topic", "Finding", "Evidence basis",
            "Scope or limitation", "Session", "Answer turns"]

errors: list[str] = []
warnings: list[str] = []


def err(where: str, message: str) -> None:
    errors.append(f"{where}: {message}")


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def slug(heading: str) -> str:
    """GitHub's anchor for a heading."""
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)  # link text only
    text = text.replace("`", "").strip().lower()
    text = re.sub(r"[^\w\- ]", "", text, flags=re.UNICODE)
    return text.replace(" ", "-")


def anchors(path: Path) -> set[str]:
    found: set[str] = set()
    counts: dict[str, int] = {}
    in_fence = False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = HEADING.match(line)
        if not match:
            continue
        base = slug(match.group(2))
        n = counts.get(base, 0)
        counts[base] = n + 1
        found.add(base if n == 0 else f"{base}-{n}")
    return found


def strip_code(text: str) -> str:
    """Drop fenced blocks so templates and examples are not checked as citations."""
    return re.sub(r"```.*?```", "", text, flags=re.S)


def check_findings() -> tuple[set[str], dict[str, str]]:
    path = KNOWLEDGE / "findings.csv"
    rows = read_csv(path)
    session_rows = read_csv(KNOWLEDGE / "sessions.csv")
    sessions = {row["Session"] for row in session_rows}
    if len(sessions) != len(session_rows):
        err("knowledge/sessions.csv", "duplicate Session key")
    for number, row in enumerate(session_rows, start=2):
        where = f"knowledge/sessions.csv row {number} ({row.get('Session')})"
        for column in ("Session", "Date", "Speakers", "Format", "Answers", "Opening words", "What it covered", "Shown a proposal", "Transcript"):
            if not (row.get(column) or "").strip():
                err(where, f"empty cell: {column}")
        if row.get("Format") not in {"solo", "group", "host", "dataset"}:
            err(where, f"unknown Format: {row.get('Format')!r}")
        if not (row.get("Answers") or "").isdigit():
            err(where, "Answers is not a number")
        transcript = (row.get("Transcript") or "").strip()
        if transcript and transcript != "team history only":
            file_part, _, anchor = transcript.partition("#")
            target = ROOT / file_part
            if not target.exists():
                err(where, f"Transcript file does not exist: {file_part}")
            elif anchor and anchor.lower() not in anchors(target):
                err(where, f"Transcript anchor does not exist: {transcript}")
    topics_file = KNOWLEDGE / "topics.csv"
    topics = {row["Topic"] for row in read_csv(topics_file)} if topics_file.exists() else None

    ids: set[str] = set()
    absorbed: dict[str, str] = {}
    for number, row in enumerate(rows, start=2):
        fid = row.get("Finding ID", "")
        where = f"knowledge/findings.csv row {number} ({fid})"
        if fid in ids:
            err(where, "duplicate Finding ID")
        ids.add(fid)
        if not FINDING_ID.fullmatch(fid):
            err(where, "Finding ID is not PREFIX-nn")
        for column in REQUIRED:
            if not (row.get(column) or "").strip():
                err(where, f"empty cell: {column}")
        if row.get("Evidence basis") not in EVIDENCE_BASIS:
            err(where, f"unknown Evidence basis: {row.get('Evidence basis')!r}")
        if "Signal" in row and row["Signal"] not in SIGNALS:
            err(where, f"unknown Signal: {row['Signal']!r}")
        if topics is not None and row.get("Topic") not in topics:
            err(where, f"Topic not in knowledge/topics.csv: {row.get('Topic')!r}")
        if row.get("Session") not in sessions:
            err(where, f"Session not in knowledge/sessions.csv: {row.get('Session')!r}")
        for part in filter(None, (p.strip() for p in (row.get("Also said in") or "").split(";"))):
            key = part.split()[0]
            if key not in sessions:
                err(where, f"'Also said in' names an unknown session: {key!r}")
        for old in filter(None, (p.strip() for p in (row.get("Absorbed IDs") or "").split(","))):
            if old in absorbed:
                err(where, f"{old} is absorbed twice")
            absorbed[old] = fid
    for old, kept in absorbed.items():
        if old in ids:
            err("knowledge/findings.csv", f"{old} is listed as absorbed into {kept} but still has its own row")
    for number, row in enumerate(rows, start=2):
        where = f"knowledge/findings.csv row {number} ({row.get('Finding ID')})"
        for column in ("Finding", "Scope or limitation"):
            for cited in set(FINDING_ID.findall(row.get(column) or "")):
                if cited in absorbed:
                    err(where, f"{column} cites {cited}, which was absorbed into {absorbed[cited]}")
                elif cited not in ids:
                    err(where, f"{column} cites {cited}, which is not in the table")
    return ids, absorbed


def markdown_files() -> list[Path]:
    # .claude and _bmad hold vendored agent skills whose links point into their upstream repos.
    skip = {".git", "sources", "node_modules", ".claude", "_bmad"}
    return sorted(p for p in ROOT.rglob("*.md") if not (set(p.relative_to(ROOT).parts[:-1]) & skip))


def check_markdown(ids: set[str], absorbed: dict[str, str]) -> None:
    files = markdown_files()
    problems_file = KNOWLEDGE / "problems.md"
    questions_file = KNOWLEDGE / "open-questions.md"
    problems = set(PROBLEM_ID.findall(" ".join(
        line for line in problems_file.read_text(encoding="utf-8").splitlines() if line.startswith("#")
    ))) if problems_file.exists() else set()
    questions = set(QUESTION_ID.findall(" ".join(
        line for line in questions_file.read_text(encoding="utf-8").splitlines() if line.startswith("#")
    ))) if questions_file.exists() else set()
    anchor_cache: dict[Path, set[str]] = {}

    for path in files:
        name = path.relative_to(ROOT).as_posix()
        text = path.read_text(encoding="utf-8")
        prose = strip_code(text)

        for fid in sorted(set(FINDING_ID.findall(prose))):
            if fid in absorbed:
                err(name, f"cites {fid}, which was absorbed into {absorbed[fid]}")
            elif fid not in ids:
                err(name, f"cites {fid}, which is not in knowledge/findings.csv")
        for pid in sorted(set(PROBLEM_ID.findall(prose))):
            if problems and pid not in problems:
                err(name, f"cites {pid}, which has no heading in knowledge/problems.md")
        for qid in sorted(set(QUESTION_ID.findall(prose))):
            if questions and qid not in questions:
                err(name, f"cites {qid}, which is not in knowledge/open-questions.md")

        for target in LINK.findall(prose):
            if re.match(r"^(https?:|mailto:)", target):
                continue
            file_part, _, anchor = target.partition("#")
            destination = path if not file_part else (path.parent / file_part).resolve()
            if not destination.exists():
                err(name, f"broken link: {target}")
                continue
            if anchor and destination.suffix == ".md":
                if destination not in anchor_cache:
                    anchor_cache[destination] = anchors(destination)
                if anchor.lower() not in anchor_cache[destination]:
                    err(name, f"broken anchor: {target}")


def main() -> int:
    ids, absorbed = check_findings()
    check_markdown(ids, absorbed)
    for line in warnings:
        print("warning:", line)
    for line in errors:
        print("error:", line)
    print(f"{len(ids)} findings, {len(absorbed)} absorbed IDs, {len(markdown_files())} markdown files checked, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

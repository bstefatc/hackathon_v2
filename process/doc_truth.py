"""Tier 1 static doc-truth verifier (paths, Rule 8 status headers, documented script presence)."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class DocTruthError:
    path: str
    message: str


PROPOSAL_DOC_FILES = (
    "orchestration-setup.md",
    "standards.md",
    "docs/architecture.md",
)

BACKTICK_PATH_RE = re.compile(r"`((?:orchestrator|process|contracts|docs)/[A-Za-z0-9_./-]+\.(?:py|json|md))`")


def run_doc_truth(repo_root: Path) -> list[DocTruthError]:
    errors: list[DocTruthError] = []

    for rel in PROPOSAL_DOC_FILES:
        p = repo_root / rel
        if not p.exists():
            continue
        first_line = p.read_text(encoding="utf-8").splitlines()[0] if p.stat().st_size > 0 else ""
        if "Status." not in first_line:
            errors.append(DocTruthError(rel, "Missing AGENTS.md Rule 8 status line on line 1."))

    arch = repo_root / "docs" / "architecture.md"
    if arch.exists():
        text = arch.read_text(encoding="utf-8")
        for m in BACKTICK_PATH_RE.finditer(text):
            target = repo_root / m.group(1)
            if not target.exists():
                errors.append(DocTruthError("docs/architecture.md", f"Documented path does not exist: {m.group(1)}"))

    return errors

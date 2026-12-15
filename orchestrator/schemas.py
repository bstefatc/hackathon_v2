"""JSON schemas and deterministic plan/review validators for the orchestrator."""

from __future__ import annotations

import fnmatch
from dataclasses import dataclass, field
from typing import Any

PLAN_SCHEMA: dict[str, Any] = {
    "type": "object",
    "required": ["rule6_flag", "spine_impacted", "spine", "work_units", "blind_test_units"],
    "properties": {
        "rule6_flag": {"type": "boolean"},
        "spine_impacted": {"type": "boolean"},
        "spine": {
            "type": "object",
            "required": ["id", "title", "owned_paths", "req_ids", "notes"],
            "properties": {
                "id": {"type": "string"},
                "title": {"type": "string"},
                "owned_paths": {"type": "array", "items": {"type": "string"}, "minItems": 1},
                "req_ids": {"type": "array", "items": {"type": "string"}},
                "notes": {"type": "string"},
            },
        },
        "work_units": {
            "type": "array",
            "minItems": 1,
            "items": {
                "type": "object",
                "required": [
                    "id",
                    "title",
                    "wave",
                    "priority",
                    "value_score",
                    "req_ids",
                    "entry_ids",
                    "owned_paths",
                    "depends_on",
                    "instructions",
                ],
                "properties": {
                    "id": {"type": "string", "pattern": "^WU-[0-9]{2}$"},
                    "title": {"type": "string"},
                    "wave": {"type": "integer", "minimum": 1},
                    "priority": {"type": "string", "enum": ["must", "stretch"]},
                    "value_score": {"type": "number", "minimum": 0, "maximum": 5},
                    "req_ids": {"type": "array", "items": {"type": "string"}},
                    "entry_ids": {"type": "array", "items": {"type": "string"}},
                    "owned_paths": {"type": "array", "items": {"type": "string"}, "minItems": 1},
                    "depends_on": {"type": "array", "items": {"type": "string"}},
                    "instructions": {"type": "string"},
                },
            },
        },
        "blind_test_units": {
            "type": "array",
            "minItems": 1,
            "items": {
                "type": "object",
                "required": ["id", "title", "req_ids", "entry_ids", "owned_paths", "instructions"],
                "properties": {
                    "id": {"type": "string", "pattern": "^BT-[0-9]{2}$"},
                    "title": {"type": "string"},
                    "req_ids": {"type": "array", "items": {"type": "string"}},
                    "entry_ids": {"type": "array", "items": {"type": "string"}},
                    "owned_paths": {"type": "array", "items": {"type": "string"}, "minItems": 1},
                    "instructions": {"type": "string"},
                },
            },
        },
    },
}

REVIEW_SCHEMA: dict[str, Any] = {
    "type": "object",
    "required": ["lens", "verdict", "rule6_flag", "summary", "checked_standards", "findings"],
    "properties": {
        "lens": {"type": "string"},
        "verdict": {"type": "string", "enum": ["PASS", "FAIL"]},
        "rule6_flag": {"type": "boolean"},
        "summary": {"type": "string", "maxLength": 600},
        "checked_standards": {"type": "array", "items": {"type": "string"}, "minItems": 1},
        "findings": {
            "type": "array",
            "items": {
                "type": "object",
                "required": [
                    "id",
                    "severity",
                    "bug_owner",
                    "category",
                    "file",
                    "line",
                    "rule_or_req",
                    "description",
                    "required_fix",
                ],
                "properties": {
                    "id": {"type": "string"},
                    "severity": {"type": "string", "enum": ["BLOCKER", "MAJOR", "MINOR"]},
                    "bug_owner": {"type": "string", "enum": ["APP_BUG", "TEST_BUG", "DOC_BUG"]},
                    "category": {
                        "type": "string",
                        "enum": [
                            "SAFETY",
                            "PRIVACY_COUNCIL",
                            "ZERO_AI_EGRESS",
                            "CORRECTNESS",
                            "LAYER_BOUNDARY",
                            "TEST_WEAKNESS",
                            "DOC_DRIFT",
                        ],
                    },
                    "file": {"type": "string"},
                    "line": {"type": "integer", "minimum": 1},
                    "rule_or_req": {"type": "string"},
                    "description": {"type": "string"},
                    "required_fix": {"type": "string"},
                },
            },
        },
    },
}


@dataclass(frozen=True)
class PlanValidationResult:
    ok: bool
    errors: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class ReviewDecision:
    passed: bool
    reasons: list[str] = field(default_factory=list)
    app_bugs: list[dict[str, Any]] = field(default_factory=list)
    test_bugs: list[dict[str, Any]] = field(default_factory=list)
    doc_bugs: list[dict[str, Any]] = field(default_factory=list)
    minors: list[dict[str, Any]] = field(default_factory=list)


def _globs_overlap(a: str, b: str) -> bool:
    na = a.replace("\\", "/").rstrip("/")
    nb = b.replace("\\", "/").rstrip("/")
    if na == nb:
        return True
    pa = na[:-3] if na.endswith("/**") else na
    pb = nb[:-3] if nb.endswith("/**") else nb
    if pa == pb or pa.startswith(pb + "/") or pb.startswith(pa + "/"):
        return True
    return fnmatch.fnmatch(na, nb) or fnmatch.fnmatch(nb, na)


def _has_cycle(nodes: dict[str, list[str]]) -> bool:
    visiting: set[str] = set()
    visited: set[str] = set()

    def dfs(node: str) -> bool:
        if node in visiting:
            return True
        if node in visited:
            return False
        visiting.add(node)
        for dep in nodes.get(node, []):
            if dep in nodes and dfs(dep):
                return True
        visiting.remove(node)
        visited.add(node)
        return False

    return any(dfs(n) for n in nodes)


def validate_work_plan(
    plan: dict[str, Any],
    requirements_cfg: dict[str, Any],
    entries_cfg: dict[str, Any],
) -> PlanValidationResult:
    """Deterministically validate a planner work-plan against contracts."""
    errors: list[str] = []

    if plan.get("rule6_flag"):
        errors.append("Planner raised rule6_flag=true (confidentiality hazard).")

    wus = plan.get("work_units") or []
    bts = plan.get("blind_test_units") or []
    spine = plan.get("spine") or {}

    if not wus:
        errors.append("Plan contains zero work_units.")
    if not bts:
        errors.append("Plan contains zero blind_test_units.")

    active_reqs = {
        r["id"]
        for r in (requirements_cfg.get("requirements") or [])
        if r.get("status", "active") == "active"
    }
    declared_entries = {e["id"] for e in (entries_cfg.get("entries") or [])}

    mapped_reqs: set[str] = set(spine.get("req_ids") or [])
    mapped_entries: set[str] = set()
    graph: dict[str, list[str]] = {}
    by_wave: dict[int, list[dict[str, Any]]] = {}

    for wu in wus:
        uid = wu["id"]
        if uid in graph:
            errors.append(f"Duplicate work_unit id: {uid}")
        graph[uid] = list(wu.get("depends_on") or [])
        mapped_reqs.update(wu.get("req_ids") or [])
        mapped_entries.update(wu.get("entry_ids") or [])
        by_wave.setdefault(int(wu.get("wave", 1)), []).append(wu)

    for bt in bts:
        for p in bt.get("owned_paths") or []:
            norm = p.replace("\\", "/")
            if not (norm == "tests" or norm.startswith("tests/")):
                errors.append(f"Blind test unit {bt['id']} owns non-test path: {p}")

    missing_reqs = sorted(active_reqs - mapped_reqs)
    if missing_reqs:
        errors.append(f"Active requirements not mapped to any WU: {missing_reqs}")

    missing_entries = sorted(declared_entries - mapped_entries)
    if missing_entries:
        errors.append(f"Declared entries not mapped to any WU: {missing_entries}")

    if _has_cycle(graph):
        errors.append("Work-unit dependency graph contains a cycle.")

    for wave, items in sorted(by_wave.items()):
        for idx, left in enumerate(items):
            for right in items[idx + 1 :]:
                for lp in left.get("owned_paths") or []:
                    for rp in right.get("owned_paths") or []:
                        if _globs_overlap(lp, rp):
                            errors.append(
                                f"Wave {wave} path collision between {left['id']} ({lp}) and {right['id']} ({rp})"
                            )

    return PlanValidationResult(ok=len(errors) == 0, errors=errors)


def evaluate_review_verdict(
    reviews: list[dict[str, Any]],
    *,
    builder_model: str,
    reviewer_model: str,
    allow_same_model: bool = False,
) -> ReviewDecision:
    """Deterministically combine review lenses and force FAIL on BLOCKER/MAJOR/rule6."""
    reasons: list[str] = []
    app_bugs: list[dict[str, Any]] = []
    test_bugs: list[dict[str, Any]] = []
    doc_bugs: list[dict[str, Any]] = []
    minors: list[dict[str, Any]] = []

    if not allow_same_model and builder_model == reviewer_model:
        reasons.append(
            f"Goal 4 violation: reviewer_model ({reviewer_model}) == builder_model ({builder_model})"
        )

    if not reviews:
        reasons.append("No review outputs received.")

    for rev in reviews:
        if rev.get("rule6_flag"):
            reasons.append(f"Lens {rev.get('lens', '?')} raised rule6_flag=true.")
        for finding in rev.get("findings") or []:
            sev = str(finding.get("severity", "")).upper()
            owner = str(finding.get("bug_owner", "APP_BUG")).upper()
            if sev in ("BLOCKER", "MAJOR"):
                reasons.append(
                    f"[{sev}] {finding.get('id', '?')} ({finding.get('file', '?')}:{finding.get('line', '?')}): "
                    f"{finding.get('description', '')}"
                )
                if owner == "TEST_BUG":
                    test_bugs.append(finding)
                elif owner == "DOC_BUG":
                    doc_bugs.append(finding)
                else:
                    app_bugs.append(finding)
            else:
                minors.append(finding)
        if str(rev.get("verdict", "")).upper() == "FAIL" and not (rev.get("findings") or []):
            reasons.append(f"Lens {rev.get('lens', '?')} returned verdict=FAIL without findings.")

    return ReviewDecision(
        passed=len(reasons) == 0,
        reasons=reasons,
        app_bugs=app_bugs,
        test_bugs=test_bugs,
        doc_bugs=doc_bugs,
        minors=minors,
    )

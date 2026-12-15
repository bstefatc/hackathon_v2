"""std.md mechanical enforcers: standards.md, layers.json AST, entries.json, and requirements.json."""

from __future__ import annotations

import ast
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class StdError:
    check: str
    path: str
    message: str


def parse_standards_table(standards_path: Path) -> list[dict[str, str]]:
    """Parse markdown table rows `| ID | Version | Level | Rule | Enforcer |` from standards.md."""
    if not standards_path.exists():
        return []
    rows: list[dict[str, str]] = []
    for line in standards_path.read_text(encoding="utf-8").splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 5:
            continue
        if not re.match(r"^STD-\d{2}$", cells[0]):
            continue
        rows.append(
            {
                "id": cells[0],
                "version": cells[1],
                "level": cells[2].upper(),
                "rule": cells[3],
                "enforcer": cells[4],
            }
        )
    return rows


def check_standards_file(repo_root: Path) -> list[StdError]:
    errors: list[StdError] = []
    path = repo_root / "standards.md"
    if not path.exists():
        return [StdError("STD", "standards.md", "Missing standards.md")]
    rows = parse_standards_table(path)
    if not rows:
        return [StdError("STD", "standards.md", "No STD-nn rows parsed from standards.md")]
    for row in rows:
        if row["level"] not in ("REQUIRED", "RECOMMENDED", "OPTIONAL"):
            errors.append(StdError("STD", "standards.md", f"{row['id']} has invalid level {row['level']}"))
        if row["level"] == "REQUIRED" and not row["enforcer"].strip("`- "):
            errors.append(StdError("STD", "standards.md", f"REQUIRED {row['id']} has no enforcer declared"))
    return errors


def _layer_for_file(rel_posix: str, layers_cfg: dict[str, Any]) -> str | None:
    for layer_name, spec in (layers_cfg.get("layers") or {}).items():
        for prefix in spec.get("paths") or []:
            norm = prefix.replace("\\", "/").rstrip("/")
            if rel_posix == norm or rel_posix.startswith(norm + "/"):
                return layer_name
    return None


def _layer_for_module(module_name: str, layers_cfg: dict[str, Any]) -> str | None:
    parts = module_name.split(".")
    if len(parts) >= 2 and parts[0] == "app":
        candidate = f"app/{parts[1]}"
        return _layer_for_file(candidate, layers_cfg)
    return None


def check_layer_boundaries(repo_root: Path) -> list[StdError]:
    """AST import-boundary and cross-layer _private symbol checker over app/."""
    errors: list[StdError] = []
    layers_path = repo_root / "contracts" / "layers.json"
    if not layers_path.exists():
        return [StdError("LAYER", "contracts/layers.json", "Missing contracts/layers.json")]

    layers_cfg = json.loads(layers_path.read_text(encoding="utf-8"))
    global_forbidden = set(layers_cfg.get("forbidden_imports") or [])
    app_dir = repo_root / "app"
    if not app_dir.exists():
        return errors

    for py in sorted(app_dir.rglob("*.py")):
        rel = py.relative_to(repo_root).as_posix()
        src_layer = _layer_for_file(rel, layers_cfg)
        if src_layer is None:
            continue
        allowed_layers = set((layers_cfg["layers"][src_layer]).get("allowed_layers") or []) | {src_layer}
        layer_forbidden = set((layers_cfg["layers"][src_layer]).get("forbidden_imports") or []) | global_forbidden

        try:
            tree = ast.parse(py.read_text(encoding="utf-8", errors="replace"), filename=rel)
        except SyntaxError as exc:
            errors.append(StdError("LAYER", rel, f"SyntaxError: {exc}"))
            continue

        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    mod = alias.name
                    if mod in layer_forbidden or mod.split(".")[0] in layer_forbidden:
                        errors.append(StdError("LAYER", rel, f"Layer '{src_layer}' imports forbidden module '{mod}'"))
                    tgt_layer = _layer_for_module(mod, layers_cfg)
                    if tgt_layer and tgt_layer not in allowed_layers:
                        errors.append(
                            StdError("LAYER", rel, f"Layer '{src_layer}' cannot import from layer '{tgt_layer}' ({mod})")
                        )
            elif isinstance(node, ast.ImportFrom) and node.module:
                mod = node.module
                if mod in layer_forbidden or mod.split(".")[0] in layer_forbidden:
                    errors.append(StdError("LAYER", rel, f"Layer '{src_layer}' imports forbidden module '{mod}'"))
                tgt_layer = _layer_for_module(mod, layers_cfg)
                if tgt_layer and tgt_layer not in allowed_layers:
                    errors.append(
                        StdError("LAYER", rel, f"Layer '{src_layer}' cannot import from layer '{tgt_layer}' ({mod})")
                    )
                if tgt_layer and tgt_layer != src_layer:
                    for alias in node.names:
                        if alias.name.startswith("_"):
                            errors.append(
                                StdError(
                                    "LAYER",
                                    rel,
                                    f"Cross-layer import of private symbol '{alias.name}' from '{mod}'",
                                )
                            )

    return errors


def check_architecture_layer_alignment(repo_root: Path) -> list[StdError]:
    """Verify docs/architecture.md names every declared layer in contracts/layers.json."""
    layers_path = repo_root / "contracts" / "layers.json"
    arch_path = repo_root / "docs" / "architecture.md"
    if not layers_path.exists() or not arch_path.exists():
        return []
    layers_cfg = json.loads(layers_path.read_text(encoding="utf-8"))
    arch_text = arch_path.read_text(encoding="utf-8").lower()
    errors: list[StdError] = []
    for layer_name in (layers_cfg.get("layers") or {}):
        if layer_name.lower() not in arch_text:
            errors.append(
                StdError("ARCH_SYNC", "docs/architecture.md", f"Declared layer '{layer_name}' missing from architecture doc")
            )
    return errors


def check_contracts_structure(repo_root: Path) -> list[StdError]:
    errors: list[StdError] = []
    for rel in ("contracts/profile.json", "contracts/requirements.json", "contracts/entries.json", "contracts/layers.json"):
        p = repo_root / rel
        if not p.exists():
            errors.append(StdError("CONTRACT", rel, f"Missing {rel}"))
            continue
        try:
            json.loads(p.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(StdError("CONTRACT", rel, f"Invalid JSON: {exc}"))
    return errors


def run_std_checks(repo_root: Path, *, ast_only: bool = False) -> list[StdError]:
    errors: list[StdError] = []
    errors.extend(check_contracts_structure(repo_root))
    errors.extend(check_standards_file(repo_root))
    errors.extend(check_layer_boundaries(repo_root))
    if not ast_only:
        errors.extend(check_architecture_layer_alignment(repo_root))
    return errors

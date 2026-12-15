"""Launcher for Bench Guide v3.2 UI/UX prototype from the repository root.

Usage:
    python -B prototype-ui-ux-update/run.py
"""
from __future__ import annotations

import runpy
import sys
from pathlib import Path

PKG_DIR = Path(__file__).resolve().parent
if str(PKG_DIR) not in sys.path:
    sys.path.insert(0, str(PKG_DIR))

if __name__ == "__main__":
    runpy.run_module("app", run_name="__main__")

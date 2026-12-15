"""Locked domain constants and seam contracts for Bench Guide v3.2.

Zero external dependencies. Stdlib only. No AI, no network egress, no elf tables.
"""
from __future__ import annotations

from typing import Final

# Exact mandated copy (AF-R2 / HAL-60 / business-statement.md)
STOP_CARD_TITLE: Final[str] = "STOP CARD"
STOP_CARD_COPY: Final[str] = (
    "This station is not checked right now. Do not start it. Call the shift lead."
)
BLAME_FREE_FOOTER: Final[str] = (
    "If anything looks wrong, STOP and call the shift lead."
)

# Synthetic roles mapped from personal IT login (app stores role ONLY — never personal names)
ROLES: Final[tuple[dict[str, str], ...]] = (
    {
        "id": "setup_technician",
        "label": "Setup Technician",
        "short": "Setup Tech",
        "can_do": "Write & bench-check cards, hang verified cards on Safety stations",
    },
    {
        "id": "shift_lead",
        "label": "Shift Lead",
        "short": "Shift Lead",
        "can_do": "Pull wrong cards, hang Stop Cards, confirm handover swaps",
    },
    {
        "id": "quality_classifier",
        "label": "Quality",
        "short": "Quality",
        "can_do": "Classify stations as Safety or Standard before first print",
    },
    {
        "id": "hall_admin",
        "label": "Hall Admin",
        "short": "Hall Admin",
        "can_do": "View floor status, print First-Hour Walk & Change Strip, manage role duty cover",
    },
)

VALID_ROLE_IDS: Final[frozenset[str]] = frozenset(r["id"] for r in ROLES)

SAFETY_CLASSES: Final[frozenset[str]] = frozenset({"UNCLASSIFIED", "SAFETY", "STANDARD"})

COPY_CLASSES: Final[frozenset[str]] = frozenset({"HOOK", "SPARE"})

# Works Council proposed minimum cell floor (EIR-05, EIR-49..51, AF-R8)
COUNCIL_MIN_CELL_FLOOR: Final[int] = 5

# Default loopback bind (G2 isolation)
DEFAULT_HOST: Final[str] = "127.0.0.1"
DEFAULT_PORT: Final[int] = 8765

# Deterministic Hollow label slugs (AF-R9 / technical-solution-overview.md §3)
HOLLOW_LABEL_PLACEHOLDER: Final[str] = "placeholder"
HOLLOW_LABEL_NO_LIVE_OWNER: Final[str] = "no live owner"
HOLLOW_LABEL_ANOTHER_VERSION: Final[str] = "another version exists"

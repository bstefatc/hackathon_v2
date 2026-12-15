"""Draft by Codex, 15 December 2026. Not reviewed by the team.

Read-only Hollow import. Match titles once per corpus, never compare every pair.
"""
import csv
import re
from collections import defaultdict
from pathlib import Path

from .contracts import (
    HOLLOW_LABEL_ANOTHER_VERSION as VERSION,
    HOLLOW_LABEL_NO_LIVE_OWNER as NO_OWNER,
    HOLLOW_LABEL_PLACEHOLDER as STUB,
)

_STUBS = (
    "step 1: log in", "information correct as of", "old page - do not use",
    "this page is being updated", "contents moved to the team spreadsheet",
    "see the newer page", "ask your team lead", "todo", "see halvard",
)
_PREFIX = re.compile(r"^(?:(?:copy of|draft|policy|process|faq|onboarding|station setup|the|a|an)\s+)+")
_HOW_TO = re.compile(r"^how to(?: (?:clean|print|label|log|order|request|set up|report|use|"
                     r"calibrate|find|reset|check|change|book|update|open|fix))?\s+")
_SUFFIX = re.compile(r"(?:\s+(?:v\d+|old|user guide|checklist|troubleshooting|draft))+$")
_ALIASES = {"soldering stations": "soldering station", "board revisions": "board revision",
            "battery trays": "battery tray", "lathe guards": "lathe guard"}


def _topic(title: str) -> str:
    words = " ".join(re.findall(r"\w+", title.casefold()))
    topic = _PREFIX.sub("", _SUFFIX.sub("", words))
    # Keep other FORGE actions and extra qualifiers distinct from logging rejects.
    if re.fullmatch(r"(?:(?:how to )?log (?:a |the )?)?rejects? in forge", topic):
        return "reject in forge"
    if re.search(r"\bforge\b", topic):
        return topic
    topic = _PREFIX.sub("", _HOW_TO.sub("", topic))
    if re.fullmatch(r"(?:board )?rev(?:ision)? [cd]", topic):
        return "board revision"
    return _ALIASES.get(topic, topic)


def _group_pages(pages):
    groups = defaultdict(list)
    keys = {}
    for page in pages:
        pid = page["page_id"]
        key = keys[pid] = _topic(page["title"])
        if key:
            # Keep text-bearing conflicts visible even in very large topic groups.
            groups[key].append((not page.get("has_text", bool(page.get("text"))), pid))
    for group in groups.values():
        group.sort()
    return keys, groups


def competing_counts(pages):
    """Count the full topic groups without storing every pair of matching IDs."""
    _, groups = _group_pages(pages)
    counts = {}
    for group in groups.values():
        texts = sum(not index_only for index_only, _ in group)
        for index_only, pid in group:
            counts[pid] = (texts - int(not index_only), len(group) - 1)
    return counts


def _classify(page, group):
    labels, reasons = [], []
    text = (page.get("text") or "").strip().casefold()
    if len(text) < 15 or any(stub in text for stub in _STUBS):
        labels.append(STUB)
        reasons.append("No text supplied, short text or a known stub phrase.")
    if page.get("space", "") is None or (page.get("owner") or "").strip().casefold() in (
        "", "(deactivated user)"
    ):
        labels.append(NO_OWNER)
        reasons.append("Missing index entry, blank owner or deactivated account.")
    count = len(group) - 1
    competing = []
    if count > 0:
        labels.append(VERSION)
        reasons.append(f"{count} other pages match this topic. Check against the bench.")
        competing = [pid for _, pid in group[:13] if pid != page["page_id"]][:12]
    return {"labels": labels, "reasons": reasons, "competing_ids": competing}


def classify_hollow_page(page: dict, all_pages: list[dict]) -> dict:
    pages = [p for p in all_pages if p["page_id"] != page["page_id"]]
    keys, groups = _group_pages([*pages, page])
    return _classify(page, groups[keys[page["page_id"]]])


def load_hollow_records(sample_data_dir: Path) -> list[dict]:
    root = Path(sample_data_dir)
    pages = {}
    with (root / "hollow_page_index.csv").open(encoding="utf-8-sig", newline="") as src:
        for row in csv.DictReader(src):
            page = {k: row[k] for k in ("page_id", "title", "space", "owner", "last_edited")}
            pages[row["page_id"]] = dict(page, has_text=False, text="")
    with (root / "hollow_page_texts.csv").open(encoding="utf-8-sig", newline="") as src:
        for row in csv.DictReader(src):
            pid = row["page_id"]
            page = pages.setdefault(pid, dict(page_id=pid, title=row["title"],
                                              space=None, owner=None, last_edited=None))
            page.update(has_text=True, text=row["text"])
    records = list(pages.values())
    keys, groups = _group_pages(records)
    for page in records:
        page.update(_classify(page, groups[keys[page["page_id"]]]))
    return records


def summarize_hollow_stats(records: list[dict]) -> dict:
    # Count placeholders among supplied texts. An index entry alone is not a text sample.
    return {
        "total_index": sum(p["space"] is not None for p in records),
        "total_with_text": sum(p["has_text"] for p in records),
        "placeholders": sum(p["has_text"] and STUB in p["labels"] for p in records),
        "no_live_owner": sum(NO_OWNER in p["labels"] for p in records),
        "another_version": sum(VERSION in p["labels"] for p in records),
    }


load_hollow_pages = load_hollow_records


def load_hollow_catalog(sample_data_dir: Path) -> tuple[list[dict], dict]:
    records = load_hollow_records(sample_data_dir)
    return records, summarize_hollow_stats(records)

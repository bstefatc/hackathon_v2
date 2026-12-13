"""Bounded Offline Preparation Contract (Option C — Pre-Season Non-Personal Prep Only).

Hard architectural guarantees enforced by AF-E7 (process/guard.py):
- Zero runtime imports into or from the hall-office web app.
- Zero external cloud LLM SDKs or outbound network calls (PIP-31, PIP-18).
- Zero SQLite / database write access: emits human-review JSON drafts only (HAL-54, HAL-55).
- Physically rejects personal-data source kinds (ElfHR, exit survey, incident log: EIR-36, SAG-50).
- Every translation draft binds via SHA-256 to its English card_version + dated_original_ref and
  is hard-blocked from print until a bilingual station reader confirms (SAG-36).
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass
from pathlib import Path

ALLOWED_PREP_SOURCE_KINDS: frozenset[str] = frozenset({"WIKI", "SLIDE"})
DRAFT_STATUS: str = "PRIVATE_DRAFT_UNVERIFIED"
CONFIRMED_STATUS: str = "READER_CONFIRMED"


def sha256_text(text: str) -> str:
    """Canonical SHA-256 digest of whitespace-normalized approved English copy."""
    normalized = " ".join(text.split())
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class SourceExcerpt:
    doc_id: str
    kind: str
    ref: str
    quote: str

    def __post_init__(self) -> None:
        if self.kind not in ALLOWED_PREP_SOURCE_KINDS:
            raise ValueError(
                f"Disallowed offline prep source kind {self.kind!r}; "
                "only non-personal WIKI or SLIDE inputs are permitted"
            )
        if not self.quote.strip():
            raise ValueError("SourceExcerpt requires a non-empty verbatim quote for grounding")


@dataclass(frozen=True)
class DraftCardCandidate:
    station: str
    subject: str
    suggested_mode: str
    cited_excerpts: tuple[SourceExcerpt, ...]
    conflict_note: str = ""
    status: str = DRAFT_STATUS

    def __post_init__(self) -> None:
        if self.status != DRAFT_STATUS:
            raise ValueError("Offline prep must emit PRIVATE_DRAFT_UNVERIFIED candidates only")
        if self.suggested_mode not in {"LOCATE", "SHOW", "ASK"}:
            raise ValueError(f"Invalid mode: {self.suggested_mode!r}")
        if not self.cited_excerpts:
            raise ValueError("DraftCardCandidate requires at least one grounded SourceExcerpt")


@dataclass(frozen=True)
class TranslationDraft:
    station: str
    card_id: str
    version: int
    lang: str
    english_source_sha256: str
    dated_original_ref: str
    draft_text: str
    status: str = DRAFT_STATUS
    reader_role: str | None = None

    def __post_init__(self) -> None:
        if not self.lang or self.lang.lower() == "en":
            raise ValueError("TranslationDraft requires a non-English target language code")
        if not self.dated_original_ref.strip():
            raise ValueError("TranslationDraft must carry the dated original reference (SAG-36)")
        if self.status == CONFIRMED_STATUS and not self.reader_role:
            raise ValueError("Confirmed translation requires a station reader_role (SAG-36)")


def assert_translation_printable(draft: TranslationDraft, approved_english_copy: str) -> None:
    """Hard gate blocking unverified or stale translation drafts from printing (SAG-36)."""
    if draft.status != CONFIRMED_STATUS or not draft.reader_role:
        raise PermissionError("Unverified translation draft cannot print before bilingual station-reader sign-off")
    if draft.english_source_sha256 != sha256_text(approved_english_copy):
        raise PermissionError("Translation draft hash does not match current approved English card_version")


def export_private_draft_bundle(
    candidates: list[DraftCardCandidate],
    translations: list[TranslationDraft],
    output_path: Path,
) -> Path:
    """Write human-review JSON drafts for private veteran bench review (zero DB writes)."""
    payload = {
        "bundle_status": DRAFT_STATUS,
        "db_write_allowed": False,
        "card_candidates": [asdict(c) for c in candidates],
        "translation_drafts": [asdict(t) for t in translations],
    }
    output_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return output_path

from __future__ import annotations

from dataclasses import dataclass


VALID_DOC_STATUSES = {"Required", "Added", "Missing", "Expired", "Unclear", "Needs Review"}


@dataclass
class ReadinessSummary:
    total_required: int
    added_count: int
    missing_count: int
    expired_count: int
    needs_review_count: int
    ready_for_draft: bool
    note: str


class DocSenseEngine:
    """Document checklist & readiness engine (OCR suggestions never authenticate documents)."""

    def summarize_readiness(self, documents: list[dict]) -> ReadinessSummary:
        required = [d for d in documents if d.get("required", True)]
        added = sum(1 for d in required if d.get("status") == "Added")
        missing = sum(1 for d in required if d.get("status") in {"Missing", "Required"})
        expired = sum(1 for d in required if d.get("status") == "Expired")
        review = sum(1 for d in required if d.get("status") in {"Unclear", "Needs Review"})
        ready = len(required) > 0 and missing == 0 and expired == 0 and review == 0
        note = (
            "Local checklist complete for draft review. Local validation is NOT official approval."
            if ready
            else "Some required documents are missing, expired, or need manual review."
        )
        return ReadinessSummary(
            total_required=len(required),
            added_count=added,
            missing_count=missing,
            expired_count=expired,
            needs_review_count=review,
            ready_for_draft=ready,
            note=note,
        )

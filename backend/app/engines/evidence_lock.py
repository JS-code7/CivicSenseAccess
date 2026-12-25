from __future__ import annotations

from app.ai.schemas.assistant import SourceCitation


_DEMO_SOURCE_REGISTRY: list[SourceCitation] = [
    SourceCitation(
        source_id="DEMO-GOV-001",
        issuer="CivicSense Synthetic Service Pack (DEMO)",
        title="Public Document & Income Certificate Readiness Checklist",
        jurisdiction="India / Local (Demo Pack — Not Official)",
        reference="local://packs/demo/gov-service-pack-v1",
        version_date="2026-12-01",
        last_checked="2026-12-25",
        section="Section 2.1 — Required Documents & Draft Review",
        freshness="DEMO_PACK",
        excerpt=(
            "SERVICE PACK CONFIGURATION REQUIRED: This synthetic demo entry illustrates how a citizen "
            "reviews identity proof, address proof, and form fields locally before visiting an authorised office. "
            "It does not establish official eligibility or submit an application."
        ),
    ),
    SourceCitation(
        source_id="DEMO-HLT-001",
        issuer="CivicSense Safety Reference (DEMO)",
        title="Medication Reminder & Non-Diagnostic Guidance",
        jurisdiction="General Consumer Safety",
        reference="local://packs/demo/health-safety-v1",
        version_date="2026-12-01",
        last_checked="2026-12-25",
        section="Section 1 — User-Entered Schedules",
        freshness="DEMO_PACK",
        excerpt=(
            "Medication reminders store user-entered or clinician-confirmed instructions only. "
            "CivicSense does not diagnose conditions, adjust doses, or advise missed-dose compensation."
        ),
    ),
    SourceCitation(
        source_id="DEMO-HLT-002",
        issuer="CivicSense Safety Reference (DEMO)",
        title="Allergy Label Preflight Notice",
        jurisdiction="General Consumer Safety",
        reference="local://packs/demo/allergy-preflight-v1",
        version_date="2026-12-01",
        last_checked="2026-12-25",
        section="Section 3 — Uncertainty Handling",
        freshness="DEMO_PACK",
        excerpt=(
            "Ingredient matching only flags visible text matches ('Declared allergen found' or 'May contain'). "
            "It can never guarantee food safety, especially when labels are incomplete or illegible."
        ),
    ),
    SourceCitation(
        source_id="DEMO-EVD-001",
        issuer="CivicSense Everyday Pack (DEMO)",
        title="Household Bill Tracking & Reminder Policy",
        jurisdiction="Local Offline Tool",
        reference="local://packs/demo/everyday-bills-v1",
        version_date="2026-12-01",
        last_checked="2026-12-25",
        section="Section 1 — Offline Tracking",
        freshness="DEMO_PACK",
        excerpt=(
            "Bills tracked in CivicSense remain on-device unless backed up by the user. "
            "OCR values are review suggestions only; no payments are processed without authorised integration."
        ),
    ),
]


class EvidenceLockEngine:
    """Approved-source registry & grounded retrieval engine."""

    def __init__(self, sources: list[SourceCitation] | None = None) -> None:
        self._sources = list(sources) if sources is not None else list(_DEMO_SOURCE_REGISTRY)

    def list_sources(self) -> list[SourceCitation]:
        return list(self._sources)

    def retrieve_for_intent(self, intent: str) -> list[SourceCitation]:
        mapping = {
            "gov_service_check": ["DEMO-GOV-001"],
            "health_medication": ["DEMO-HLT-001"],
            "health_allergy_check": ["DEMO-HLT-002"],
            "everyday_bill": ["DEMO-EVD-001"],
        }
        ids = mapping.get(intent, [])
        return [src for src in self._sources if src.source_id in ids]

    def search(self, query: str) -> list[SourceCitation]:
        q = query.strip().lower()
        if not q:
            return list(self._sources)
        return [
            s
            for s in self._sources
            if q in s.title.lower() or q in s.excerpt.lower() or q in s.source_id.lower()
        ]

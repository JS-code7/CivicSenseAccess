from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any
from app.ai.schemas.assistant import Sector


@dataclass
class JourneyPlan:
    sector: Sector
    intent: str
    state: str
    missing_fields: list[str]
    next_question: str | None
    next_permitted_action: str
    requires_confirmation: bool = True
    allowed_transitions: list[str] = field(default_factory=list)


_VALID_TRANSITIONS: dict[str, list[str]] = {
    "intake": ["collecting_facts", "cancelled"],
    "collecting_facts": ["review_evidence", "paused", "cancelled"],
    "paused": ["collecting_facts", "cancelled"],
    "review_evidence": ["ready_for_confirmation", "collecting_facts", "cancelled"],
    "ready_for_confirmation": ["saved_draft", "collecting_facts", "cancelled"],
    "saved_draft": ["archived"],
    "cancelled": [],
    "archived": [],
}

_REQUIRED_FIELDS: dict[str, list[tuple[str, str]]] = {
    "gov_service_check": [
        ("district", "Which district or city should we check (manual entry)?"),
        ("has_id_doc", "Do you already have an identity proof ready to review?"),
    ],
    "health_medication": [
        ("medicine_name", "What medicine label name would you like to record?"),
        ("schedule_time", "What reminder time did your clinician specify?"),
    ],
    "health_allergy_check": [
        ("ingredients_text", "Please paste or type the exact ingredient list from the package."),
    ],
    "health_emergency": [],
    "everyday_bill": [
        ("bill_category", "Which bill category is this (electricity, water, gas, internet, rent)?"),
        ("due_date", "What is the due date printed on the bill?"),
    ],
}


class Need2PathEngine:
    """Deterministic intent router and workflow state machine."""

    def classify_and_plan(self, transcript: str, confirmed_facts: dict[str, Any]) -> JourneyPlan:
        lower = transcript.lower()

        if any(k in lower for k in ["emergency", "sos", "fall", "ambulance", "112", "આપાતકાલ", "आपातकाल"]):
            return JourneyPlan(
                sector=Sector.health,
                intent="health_emergency",
                state="ready_for_confirmation",
                missing_fields=[],
                next_question=None,
                next_permitted_action="Open Emergency Plan and wait for explicit user tap to dial 112.",
                requires_confirmation=True,
                allowed_transitions=_VALID_TRANSITIONS["ready_for_confirmation"],
            )

        if any(k in lower for k in ["allerg", "ingredient", "peanut", "milk", "gluten", "એલર્જી", "एलर्जी"]):
            sector, intent = Sector.health, "health_allergy_check"
        elif any(k in lower for k in ["medicine", "medication", "pill", "tablet", "reminder", "દવા", "दवा"]):
            sector, intent = Sector.health, "health_medication"
        elif any(k in lower for k in ["bill", "electricity", "water", "gas", "rent", "internet", "બિલ", "बिल"]):
            sector, intent = Sector.everyday, "everyday_bill"
        elif any(k in lower for k in ["ration", "pension", "certificate", "scheme", "passport", "aadhaar", "government", "yojana", "યોજના", "योजना", "દાખલો"]):
            sector, intent = Sector.government, "gov_service_check"
        else:
            return JourneyPlan(
                sector=Sector.general,
                intent="general_help",
                state="intake",
                missing_fields=[],
                next_question="Which area would you like help with: Health, Government Services, or Everyday Life?",
                next_permitted_action="Choose a sector to continue with deterministic guidance.",
                requires_confirmation=False,
                allowed_transitions=_VALID_TRANSITIONS["intake"],
            )

        required = _REQUIRED_FIELDS.get(intent, [])
        missing = [key for key, _ in required if not confirmed_facts.get(key)]
        if missing:
            first_key = missing[0]
            prompt = dict(required)[first_key]
            return JourneyPlan(
                sector=sector,
                intent=intent,
                state="collecting_facts",
                missing_fields=missing,
                next_question=prompt,
                next_permitted_action=f"Provide '{first_key}' or go back/pause.",
                requires_confirmation=True,
                allowed_transitions=_VALID_TRANSITIONS["collecting_facts"],
            )

        return JourneyPlan(
            sector=sector,
            intent=intent,
            state="ready_for_confirmation",
            missing_fields=[],
            next_question=None,
            next_permitted_action="Review EvidenceLock cards and explicitly confirm to save draft.",
            requires_confirmation=True,
            allowed_transitions=_VALID_TRANSITIONS["ready_for_confirmation"],
        )

    @staticmethod
    def can_transition(current_state: str, next_state: str) -> bool:
        return next_state in _VALID_TRANSITIONS.get(current_state, [])

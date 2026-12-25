from __future__ import annotations

from app.ai.providers import get_ai_provider
from app.ai.schemas.assistant import AssistantRequest, AssistantResponse, Sector
from app.core.config import get_settings
from app.engines.access_core import AccessCoreEngine
from app.engines.bhasha_bridge import BhashaBridgeEngine
from app.engines.civic_pulse import CivicPulseEngine
from app.engines.doc_sense import DocSenseEngine
from app.engines.evidence_lock import EvidenceLockEngine
from app.engines.need2path import Need2PathEngine


_SAFETY_NOTES = {
    Sector.health: "Non-diagnostic guidance only. CivicSense does not diagnose, prescribe, or guarantee allergen safety.",
    Sector.government: "Potential-match pathway only — not official eligibility, legal advice, or government submission.",
    Sector.everyday: "Local offline planning support. OCR values are suggestions; payments are not processed.",
    Sector.general: "Review citations and confirm every step before saving, calling, sharing, or deleting.",
}


class CivicSenseOrchestrator:
    """Single central coordinator for all six CivicSense engines."""

    def __init__(self) -> None:
        settings = get_settings()
        self.bhasha = BhashaBridgeEngine(speech_provider=settings.speech_provider)
        self.need2path = Need2PathEngine()
        self.evidence = EvidenceLockEngine()
        self.docsense = DocSenseEngine()
        self.access = AccessCoreEngine()
        self.pulse = CivicPulseEngine()

    async def handle_assistant(self, req: AssistantRequest) -> AssistantResponse:
        trace = ["BhashaBridge", "Need2Path", "EvidenceLock"]
        bhasha_res = self.bhasha.process(req.query, req.language, req.input_mode)
        plan = self.need2path.classify_and_plan(bhasha_res.transcript, req.confirmed_facts)
        citations = self.evidence.retrieve_for_intent(plan.intent)

        provider = get_ai_provider()
        ai_res = await provider.explain(
            query=bhasha_res.transcript,
            language=bhasha_res.language,
            intent=plan.intent,
            citations=citations,
        )
        trace.extend(["AIProvider", "AccessCore"])

        tone_note = {
            "kids_play": "Friendly step-by-step tip (with a parent/guardian when needed): ",
            "wonderland": "Calm, gentle guidance — take your time, one step at a time: ",
            "everyday_life": "",
        }.get(req.experience_theme.value, "")

        return AssistantResponse(
            status=ai_res.status,
            provider_name=ai_res.provider_name,
            language=bhasha_res.language,
            experience_theme=req.experience_theme,
            sector=plan.sector,
            intent=plan.intent,
            transcript=bhasha_res.transcript,
            summary=tone_note + ai_res.summary,
            explanation=ai_res.explanation,
            next_question=plan.next_question,
            next_permitted_action=plan.next_permitted_action,
            citations=citations,
            requires_confirmation=plan.requires_confirmation,
            safety_note=_SAFETY_NOTES[plan.sector],
            engine_trace=trace,
        )

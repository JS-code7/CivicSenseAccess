from __future__ import annotations

from app.ai.providers.base import AIProvider, AIProviderResult
from app.ai.schemas.assistant import AIStatus, LanguageCode, SourceCitation


_LOCALIZED_PREFIX = {
    LanguageCode.en: "Demo Mode guidance (no external AI key configured): ",
    LanguageCode.hi: "डेमो मोड मार्गदर्शन (कोई बाहरी AI कुंजी कॉन्फ़िगर नहीं है): ",
    LanguageCode.gu: "ડેમો મોડ માર્ગદર્શન (કોઈ બાહ્ય AI કી ગોઠવેલી નથી): ",
}

_NO_SOURCE_TEXT = {
    LanguageCode.en: "Not Verified: no approved source pack matches this request yet. Add or configure an official source pack before acting.",
    LanguageCode.hi: "सत्यापित नहीं: इस अनुरोध से मेल खाने वाला कोई स्वीकृत स्रोत पैक उपलब्ध नहीं है।",
    LanguageCode.gu: "ચકાસાયેલ નથી: આ વિનંતી માટે કોઈ મંજૂર સોર્સ પેક ઉપલબ્ધ નથી.",
}


class DemoProvider(AIProvider):
    name = "DemoProvider"

    def status(self) -> AIStatus:
        return AIStatus.demo_mode

    async def explain(
        self,
        query: str,
        language: LanguageCode,
        intent: str,
        citations: list[SourceCitation],
    ) -> AIProviderResult:
        prefix = _LOCALIZED_PREFIX[language]
        if not citations:
            return AIProviderResult(
                status=AIStatus.demo_mode,
                provider_name=self.name,
                model_id="deterministic-demo-v2",
                summary=prefix + _NO_SOURCE_TEXT[language],
                explanation=(
                    "EvidenceLock returned no approved source citation for this query. "
                    "CivicSense refuses to invent official requirements, eligibility decisions, or clinical advice."
                ),
            )

        lead = citations[0]
        summary = (
            f"{prefix}Intent '{intent}' matched reference '{lead.title}' ({lead.source_id}). "
            "Review the source card and confirm each step before saving or proceeding."
        )
        explanation = (
            f"Based strictly on retrieved excerpt ({lead.section}, freshness={lead.freshness}): "
            f"{lead.excerpt}"
        )
        return AIProviderResult(
            status=AIStatus.demo_mode,
            provider_name=self.name,
            model_id="deterministic-demo-v2",
            summary=summary,
            explanation=explanation,
        )

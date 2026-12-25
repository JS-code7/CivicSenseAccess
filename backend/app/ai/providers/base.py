from __future__ import annotations

from abc import ABC, abstractmethod
from pydantic import BaseModel
from app.ai.schemas.assistant import AIStatus, LanguageCode, SourceCitation


class AIProviderResult(BaseModel):
    status: AIStatus
    provider_name: str
    summary: str
    explanation: str
    model_id: str


class AIProvider(ABC):
    name: str = "base"

    @abstractmethod
    def status(self) -> AIStatus:
        """Report current runtime readiness without exposing secrets."""

    @abstractmethod
    async def explain(
        self,
        query: str,
        language: LanguageCode,
        intent: str,
        citations: list[SourceCitation],
    ) -> AIProviderResult:
        """Explain retrieved, approved source content in plain language."""

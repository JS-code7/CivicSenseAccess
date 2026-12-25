from __future__ import annotations

from app.ai.providers.base import AIProvider
from app.ai.providers.demo import DemoProvider
from app.ai.providers.gemini import GeminiProvider
from app.core.config import get_settings


def get_ai_provider() -> AIProvider:
    settings = get_settings()
    if settings.ai_provider.lower() == "gemini" and settings.gemini_api_key:
        return GeminiProvider(
            api_key=settings.gemini_api_key,
            model=settings.gemini_model,
            timeout_seconds=settings.ai_timeout_seconds,
        )
    return DemoProvider()

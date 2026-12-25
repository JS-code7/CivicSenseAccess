from __future__ import annotations

from dataclasses import dataclass
from app.ai.schemas.assistant import LanguageCode


@dataclass
class BhashaResult:
    language: LanguageCode
    transcript: str
    input_mode: str
    speech_status: str
    captions_enabled: bool = True


class BhashaBridgeEngine:
    """Voice, language, speech and text normalisation engine."""

    def __init__(self, speech_provider: str = "demo") -> None:
        self._speech_provider = speech_provider

    def process(self, text: str, requested_language: LanguageCode, input_mode: str) -> BhashaResult:
        cleaned = " ".join(text.strip().split())
        detected = self._detect_script(cleaned, requested_language)
        speech_status = "Demo speech adapter" if self._speech_provider == "demo" else f"Configured: {self._speech_provider}"
        return BhashaResult(
            language=detected,
            transcript=cleaned,
            input_mode=input_mode,
            speech_status=speech_status,
            captions_enabled=True,
        )

    @staticmethod
    def _detect_script(text: str, fallback: LanguageCode) -> LanguageCode:
        for ch in text:
            code = ord(ch)
            if 0x0A80 <= code <= 0x0AFF:
                return LanguageCode.gu
            if 0x0900 <= code <= 0x097F:
                return LanguageCode.hi
        return fallback

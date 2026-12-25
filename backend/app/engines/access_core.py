from __future__ import annotations

from typing import Any


DEFAULT_ACCESSIBILITY_PROFILE: dict[str, Any] = {
    "language": "en",
    "view_mode": "standard",  # standard | simple
    "theme_mode": "system",  # light | dark | system
    "surface_mode": "adaptive_glass",  # adaptive_glass | solid | high_contrast
    "font_scale": 1.0,
    "reduced_motion": False,
    "captions_enabled": True,
    "tts_enabled": False,
    "haptics_enabled": False,
}

DEFAULT_AAC_PHRASES: list[dict[str, str]] = [
    {"id": "aac-1", "en": "I need help please.", "hi": "मुझे कृपया मदद चाहिए।", "gu": "મને કૃપા કરીને મદદ જોઈએ છે."},
    {"id": "aac-2", "en": "Please speak more slowly.", "hi": "कृपया धीरे बोलें।", "gu": "કૃપા કરીને ધીમે બોલો."},
    {"id": "aac-3", "en": "Please show me this in writing.", "hi": "कृपया यह लिखकर दिखाएँ।", "gu": "કૃપા કરીને આ લખીને બતાવો."},
    {"id": "aac-4", "en": "I am okay right now.", "hi": "मैं अभी ठीक हूँ।", "gu": "હું અત્યારે ઠીક છું."},
    {"id": "aac-5", "en": "Please call my trusted contact.", "hi": "कृपया मेरे विश्वसनीय संपर्क को कॉल करें।", "gu": "કૃપા કરીને મારા વિશ્વસનીય સંપર્કને કૉલ કરો."},
    {"id": "aac-6", "en": "I need water.", "hi": "मुझे पानी चाहिए।", "gu": "મને પાણી જોઈએ છે."},
]


class AccessCoreEngine:
    """Cross-cutting accessibility and AAC phrase engine."""

    def sanitize_profile(self, incoming: dict[str, Any]) -> dict[str, Any]:
        merged = dict(DEFAULT_ACCESSIBILITY_PROFILE)
        for key in DEFAULT_ACCESSIBILITY_PROFILE:
            if key in incoming:
                merged[key] = incoming[key]
        scale = float(merged["font_scale"])
        merged["font_scale"] = max(0.9, min(1.6, scale))
        return merged

    def aac_phrases(self) -> list[dict[str, str]]:
        return list(DEFAULT_AAC_PHRASES)

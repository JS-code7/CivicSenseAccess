from __future__ import annotations

from enum import Enum
from typing import Any
from pydantic import BaseModel, Field


class LanguageCode(str, Enum):
    en = "en"
    hi = "hi"
    gu = "gu"


class AIStatus(str, Enum):
    connected = "Connected"
    demo_mode = "Demo Mode"
    unavailable = "Unavailable"
    error = "Error"


class Sector(str, Enum):
    health = "health"
    government = "government"
    everyday = "everyday"
    general = "general"


class SourceCitation(BaseModel):
    source_id: str
    issuer: str
    title: str
    jurisdiction: str
    reference: str
    version_date: str
    last_checked: str
    section: str
    freshness: str = "DEMO_PACK"
    excerpt: str


class ExperienceTheme(str, Enum):
    kids_play = "kids_play"
    everyday_life = "everyday_life"
    wonderland = "wonderland"


class AssistantRequest(BaseModel):
    query: str = Field(..., min_length=1, max_length=2000)
    language: LanguageCode = LanguageCode.en
    experience_theme: ExperienceTheme = ExperienceTheme.everyday_life
    input_mode: str = Field(default="text", pattern="^(text|voice)$")
    session_id: str = Field(default="default-session", max_length=120)
    confirmed_facts: dict[str, Any] = Field(default_factory=dict)


class AssistantResponse(BaseModel):
    status: AIStatus
    provider_name: str
    language: LanguageCode
    experience_theme: ExperienceTheme = ExperienceTheme.everyday_life
    sector: Sector
    intent: str
    transcript: str
    summary: str
    explanation: str
    next_question: str | None = None
    next_permitted_action: str
    citations: list[SourceCitation] = Field(default_factory=list)
    requires_confirmation: bool = True
    safety_note: str
    engine_trace: list[str] = Field(default_factory=list)

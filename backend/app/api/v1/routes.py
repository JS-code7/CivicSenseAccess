from __future__ import annotations

from typing import Any
from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field

from app.ai.providers import get_ai_provider
from app.ai.schemas.assistant import AssistantRequest, AssistantResponse
from app.api.v1.v5_routes import get_profile_id, get_repo
from app.core.config import get_settings
from app.core.email_provider import get_email_provider
from app.core.security import require_admin_token
from app.engines.orchestrator import CivicSenseOrchestrator
from app.repositories.v5_repo import V5Repository

router = APIRouter(prefix="/api/v1")

_orchestrator = CivicSenseOrchestrator()


class GenericRecordIn(BaseModel):
    data: dict[str, Any]
    idempotency_key: str | None = Field(default=None, max_length=120)


class AllergyCheckRequest(BaseModel):
    ingredients_text: str = Field(..., min_length=1, max_length=4000)
    declared_allergens: list[str] = Field(default_factory=list)


class ProfileUpdateIn(BaseModel):
    display_name: str | None = Field(default=None, min_length=1, max_length=100)
    is_child_profile: bool | None = None
    emergency_contact: str | None = Field(default=None, max_length=120)
    preferred_hospital: str | None = Field(default=None, max_length=160)


@router.get("/status")
def runtime_status(repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    settings = get_settings()
    provider = get_ai_provider()
    email_provider = get_email_provider()
    return {
        "app": "CivicSense Access",
        "version": "6.0.0",
        "environment": settings.app_env,
        "db_dialect": repo.db.dialect,
        "data_origin": repo.db.data_origin,
        "ai_provider": provider.name,
        "ai_status": provider.status().value,
        "speech_provider": settings.speech_provider,
        "speech_server_active": settings.speech_provider.lower() != "demo" and bool(settings.speech_api_key),
        "ocr_provider": settings.ocr_provider,
        "ocr_active": settings.ocr_provider.lower() != "demo" and bool(settings.ocr_api_key),
        "email_provider": email_provider.name,
        "email_active": email_provider.enabled,
        "push_notifications": "in_app_only",
        "guest_mode_enabled": settings.guest_mode_enabled,
        "engines": ["BhashaBridge", "Need2Path", "EvidenceLock", "DocSense", "AccessCore", "CivicPulse"],
        "service_pack_status": "DEMO_PACK_ONLY",
    }


@router.get("/release/android")
def android_release_info() -> dict[str, Any]:
    settings = get_settings()
    return {
        "name": "CivicSense Access",
        "version": settings.apk_version,
        "build_type": settings.apk_build_type,
        "architecture": settings.apk_arch,
        "file_name": "CivicSenseAccess-debug-arm64-v8a.apk",
        "file_size": settings.apk_size_label,
        "sha256": settings.apk_sha256,
        "download_url": settings.apk_download_url,
        "release_notes": settings.apk_release_notes,
        "available": bool(settings.apk_download_url),
    }


@router.post("/assistant", response_model=AssistantResponse)
async def ask_assistant(req: AssistantRequest) -> AssistantResponse:
    return await _orchestrator.handle_assistant(req)


@router.get("/sources")
def list_sources(q: str = Query(default=""), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    items = repo.search_sources(q)
    return {"sources": items, "notice": "Approved demo registry only."}


@router.get("/government/services")
def list_gov_services(repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    return {
        "pack_status": "SERVICE PACK CONFIGURATION REQUIRED",
        "services": repo.demo_gov_services(),
        "disclaimer": "Potential-match pathways only — never official eligibility or portal submission.",
    }


@router.post("/health/allergy-preflight")
def allergy_preflight(req: AllergyCheckRequest) -> dict[str, Any]:
    text = req.ingredients_text.lower()
    found = [a.strip() for a in req.declared_allergens if a.strip() and a.strip().lower() in text]
    may_contain = "may contain" in text or "traces of" in text or "processed in" in text
    if found:
        verdict = "Declared allergen found"
    elif may_contain:
        verdict = "May contain"
    elif len(text.strip()) < 8:
        verdict = "Unable to verify"
    else:
        verdict = "No match visible"
    return {
        "verdict": verdict,
        "matched_allergens": found,
        "disclaimer": "Text matching only. Never guarantees food safety, especially with incomplete or illegible labels.",
    }


@router.get("/health/{collection}")
def list_health(
    collection: str,
    profile_id: str = Depends(get_profile_id),
    repo: V5Repository = Depends(get_repo),
) -> dict[str, Any]:
    if collection not in {"medications", "appointments", "allergies"}:
        raise HTTPException(status_code=404, detail="Unknown health collection.")
    return {
        "items": repo.list_domain_records(profile_id, f"health_{collection}"),
        "disclaimer": "Non-diagnostic user-entered records only. Not connected to Apple Health or Health Connect.",
    }


@router.post("/health/{collection}")
def add_health(
    collection: str,
    body: GenericRecordIn,
    profile_id: str = Depends(get_profile_id),
    repo: V5Repository = Depends(get_repo),
) -> dict[str, Any]:
    if collection not in {"medications", "appointments", "allergies"}:
        raise HTTPException(status_code=404, detail="Unknown health collection.")
    try:
        return repo.create_domain_record(profile_id, f"health_{collection}", body.data, idempotency_key=body.idempotency_key)
    except ValueError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc


@router.delete("/health/{collection}/{record_id}")
def delete_health(
    collection: str,
    record_id: str,
    profile_id: str = Depends(get_profile_id),
    repo: V5Repository = Depends(get_repo),
) -> dict[str, Any]:
    if collection not in {"medications", "appointments", "allergies"}:
        raise HTTPException(status_code=404, detail="Unknown health collection.")
    if not repo.delete_domain_record(profile_id, f"health_{collection}", record_id):
        raise HTTPException(status_code=404, detail="Record not found.")
    return {"deleted": True, "id": record_id}


@router.get("/everyday/{collection}")
def list_everyday(
    collection: str,
    profile_id: str = Depends(get_profile_id),
    repo: V5Repository = Depends(get_repo),
) -> dict[str, Any]:
    if collection not in {"bills", "tasks", "objects"}:
        raise HTTPException(status_code=404, detail="Unknown everyday collection.")
    return {"items": repo.list_domain_records(profile_id, f"everyday_{collection}")}


@router.post("/everyday/{collection}")
def add_everyday(
    collection: str,
    body: GenericRecordIn,
    profile_id: str = Depends(get_profile_id),
    repo: V5Repository = Depends(get_repo),
) -> dict[str, Any]:
    if collection not in {"bills", "tasks", "objects"}:
        raise HTTPException(status_code=404, detail="Unknown everyday collection.")
    try:
        return repo.create_domain_record(profile_id, f"everyday_{collection}", body.data, idempotency_key=body.idempotency_key)
    except ValueError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc


@router.delete("/everyday/{collection}/{record_id}")
def delete_everyday(
    collection: str,
    record_id: str,
    profile_id: str = Depends(get_profile_id),
    repo: V5Repository = Depends(get_repo),
) -> dict[str, Any]:
    if collection not in {"bills", "tasks", "objects"}:
        raise HTTPException(status_code=404, detail="Unknown everyday collection.")
    if not repo.delete_domain_record(profile_id, f"everyday_{collection}", record_id):
        raise HTTPException(status_code=404, detail="Record not found.")
    return {"deleted": True, "id": record_id}


@router.get("/devices")
def list_devices(repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    return {"devices": repo.demo_devices(), "notice": "Hardware integrations marked simulated are demo scaffolds only."}


@router.get("/aac/phrases")
def list_aac_phrases() -> dict[str, Any]:
    return {
        "phrases": _orchestrator.access.aac_phrases(),
        "notice": "AAC-first communication board. Confirm before speaking.",
    }


@router.get("/profile")
def get_profile(profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    prof = repo.ensure_profile(profile_id)
    meta_rows = repo.list_domain_records(profile_id, "profile")
    meta = meta_rows[0] if meta_rows else {}
    return {"profile": {**prof, "emergency_contact": meta.get("emergency_contact", ""), "preferred_hospital": meta.get("preferred_hospital", "")}}


@router.post("/profile")
def save_profile(body: GenericRecordIn, profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    display_name = body.data.get("display_name")
    is_child = body.data.get("is_child_profile")
    prof = repo.update_profile_info(profile_id, display_name=display_name, is_child_profile=is_child)
    meta = repo.create_domain_record(profile_id, "profile", {"id": "active-profile", **body.data})
    return {"profile": {**prof, **meta}}


@router.put("/profile")
def update_profile(body: ProfileUpdateIn, profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    prof = repo.update_profile_info(profile_id, display_name=body.display_name, is_child_profile=body.is_child_profile)
    meta = repo.create_domain_record(
        profile_id,
        "profile",
        {
            "id": "active-profile",
            "emergency_contact": body.emergency_contact or "",
            "preferred_hospital": body.preferred_hospital or "",
        },
    )
    return {"profile": {**prof, "emergency_contact": meta.get("emergency_contact", ""), "preferred_hospital": meta.get("preferred_hospital", "")}}


@router.get("/consent")
def list_consent(profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    return {"consents": repo.list_consents(profile_id)}


@router.post("/consent")
def set_consent(body: GenericRecordIn, profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    scope = str(body.data.get("scope", "general")).strip()[:64]
    granted = bool(body.data.get("granted", False))
    return repo.set_consent(profile_id, scope, granted)


@router.get("/privacy/export")
def export_data(profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    return repo.export_profile_data(profile_id)


@router.delete("/privacy/data")
def delete_all_data(
    confirm: bool = Query(default=False),
    profile_id: str = Depends(get_profile_id),
    repo: V5Repository = Depends(get_repo),
) -> dict[str, Any]:
    if not confirm:
        raise HTTPException(status_code=400, detail="Explicit confirmation required (?confirm=true).")
    deleted = repo.delete_profile_data(profile_id)
    return {"deleted_count": deleted, "status": "profile_data_deleted"}


@router.get("/theme")
def get_theme(profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    p = repo.get_preferences(profile_id)
    return {
        "theme": {
            "experience_theme": p["experience_theme"],
            "appearance": p["appearance"],
            "surface_mode": p["surface_mode"],
            "font_scale": p["font_scale"],
            "reduced_motion": p["reduced_motion"],
            "language": p["language"],
        },
        "available": ["kids_play", "everyday_life", "wonderland"],
    }


@router.post("/theme")
def save_theme(body: GenericRecordIn, profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    theme_id = str(body.data.get("experience_theme", "everyday_life"))
    if theme_id not in {"kids_play", "everyday_life", "wonderland"}:
        raise HTTPException(status_code=400, detail="Unsupported experience_theme.")
    return repo.update_preferences(profile_id, body.data)


@router.get("/admin/audit", dependencies=[Depends(require_admin_token)])
def admin_audit(repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    return {"events": repo.list_audit()}

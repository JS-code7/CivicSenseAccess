from __future__ import annotations

from typing import Any
from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field

from app.ai.providers import get_ai_provider
from app.ai.schemas.assistant import AssistantRequest, AssistantResponse
from app.core.security import require_admin_token
from app.engines.orchestrator import CivicSenseOrchestrator
from app.repositories.store import LocalDomainStore

router = APIRouter(prefix="/api/v1")

_orchestrator = CivicSenseOrchestrator()
_store = LocalDomainStore()


def get_store() -> LocalDomainStore:
    return _store


def set_store_for_tests(store: LocalDomainStore) -> None:
    global _store
    _store = store


class GenericRecordIn(BaseModel):
    data: dict[str, Any]
    idempotency_key: str | None = Field(default=None, max_length=120)


class AllergyCheckRequest(BaseModel):
    ingredients_text: str = Field(..., min_length=1, max_length=4000)
    declared_allergens: list[str] = Field(default_factory=list)


@router.get("/status")
def runtime_status() -> dict[str, Any]:
    provider = get_ai_provider()
    return {
        "app": "CivicSense Access",
        "version": "2.0.0",
        "ai_provider": provider.name,
        "ai_status": provider.status().value,
        "engines": ["BhashaBridge", "Need2Path", "EvidenceLock", "DocSense", "AccessCore", "CivicPulse"],
        "service_pack_status": "DEMO_PACK_ONLY",
    }


@router.post("/assistant", response_model=AssistantResponse)
async def ask_assistant(req: AssistantRequest) -> AssistantResponse:
    return await _orchestrator.handle_assistant(req)


@router.get("/sources")
def list_sources(q: str = Query(default="")) -> dict[str, Any]:
    items = _orchestrator.evidence.search(q)
    return {"sources": [s.model_dump() for s in items], "notice": "Approved demo registry only."}


@router.get("/government/services")
def list_gov_services(store: LocalDomainStore = Depends(get_store)) -> dict[str, Any]:
    return {
        "pack_status": "SERVICE PACK CONFIGURATION REQUIRED",
        "services": store.demo_gov_services(),
        "disclaimer": "Potential-match pathways only — never official eligibility or portal submission.",
    }


@router.post("/health/allergy-preflight")
def allergy_preflight(req: AllergyCheckRequest) -> dict[str, Any]:
    text = req.ingredients_text.lower()
    found = [a for a in req.declared_allergens if a.strip() and a.strip().lower() in text]
    may_contain = "may contain" in text or "traces of" in text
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
        "disclaimer": "Never guarantees food safety, especially with incomplete or illegible labels.",
    }


@router.get("/health/{collection}")
def list_health(collection: str, store: LocalDomainStore = Depends(get_store)) -> dict[str, Any]:
    if collection not in {"medications", "appointments", "allergies"}:
        raise HTTPException(status_code=404, detail="Unknown health collection.")
    return {"items": store.list_records(f"health_{collection}"), "disclaimer": "Non-diagnostic local records only."}


@router.post("/health/{collection}")
def add_health(collection: str, body: GenericRecordIn, store: LocalDomainStore = Depends(get_store)) -> dict[str, Any]:
    if collection not in {"medications", "appointments", "allergies"}:
        raise HTTPException(status_code=404, detail="Unknown health collection.")
    try:
        return store.create_record(f"health_{collection}", body.data, idempotency_key=body.idempotency_key)
    except ValueError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc


@router.delete("/health/{collection}/{record_id}")
def delete_health(collection: str, record_id: str, store: LocalDomainStore = Depends(get_store)) -> dict[str, Any]:
    if collection not in {"medications", "appointments", "allergies"}:
        raise HTTPException(status_code=404, detail="Unknown health collection.")
    if not store.delete_record(f"health_{collection}", record_id):
        raise HTTPException(status_code=404, detail="Record not found.")
    return {"deleted": True, "id": record_id}


@router.get("/everyday/{collection}")
def list_everyday(collection: str, store: LocalDomainStore = Depends(get_store)) -> dict[str, Any]:
    if collection not in {"bills", "tasks", "objects"}:
        raise HTTPException(status_code=404, detail="Unknown everyday collection.")
    return {"items": store.list_records(f"everyday_{collection}")}


@router.post("/everyday/{collection}")
def add_everyday(collection: str, body: GenericRecordIn, store: LocalDomainStore = Depends(get_store)) -> dict[str, Any]:
    if collection not in {"bills", "tasks", "objects"}:
        raise HTTPException(status_code=404, detail="Unknown everyday collection.")
    return store.create_record(f"everyday_{collection}", body.data, idempotency_key=body.idempotency_key)


@router.delete("/everyday/{collection}/{record_id}")
def delete_everyday(collection: str, record_id: str, store: LocalDomainStore = Depends(get_store)) -> dict[str, Any]:
    if collection not in {"bills", "tasks", "objects"}:
        raise HTTPException(status_code=404, detail="Unknown everyday collection.")
    if not store.delete_record(f"everyday_{collection}", record_id):
        raise HTTPException(status_code=404, detail="Record not found.")
    return {"deleted": True, "id": record_id}


@router.get("/documents")
def list_documents(store: LocalDomainStore = Depends(get_store)) -> dict[str, Any]:
    docs = store.list_records("documents")
    summary = _orchestrator.docsense.summarize_readiness(docs)
    return {"documents": docs, "readiness": summary.__dict__}


@router.post("/documents")
def add_document(body: GenericRecordIn, store: LocalDomainStore = Depends(get_store)) -> dict[str, Any]:
    return store.create_record("documents", body.data, idempotency_key=body.idempotency_key)


@router.get("/devices")
def list_devices(store: LocalDomainStore = Depends(get_store)) -> dict[str, Any]:
    return {"devices": store.list_records("devices")}


@router.get("/notifications")
def list_notifications(store: LocalDomainStore = Depends(get_store)) -> dict[str, Any]:
    return {"notifications": store.list_records("notifications")}


@router.get("/aac/phrases")
def list_aac_phrases() -> dict[str, Any]:
    return {
        "phrases": _orchestrator.access.aac_phrases(),
        "notice": "AAC-first communication board. Confirm before speaking.",
    }


@router.get("/journeys")
def list_journeys(store: LocalDomainStore = Depends(get_store)) -> dict[str, Any]:
    return {"journeys": store.list_records("journeys")}


@router.post("/journeys")
def create_journey(body: GenericRecordIn, store: LocalDomainStore = Depends(get_store)) -> dict[str, Any]:
    try:
        return store.create_record("journeys", body.data, idempotency_key=body.idempotency_key)
    except ValueError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc


@router.get("/profile")
def get_profile(store: LocalDomainStore = Depends(get_store)) -> dict[str, Any]:
    records = store.list_records("profile")
    profile = records[0] if records else _orchestrator.access.sanitize_profile({})
    return {"profile": profile}


@router.post("/profile")
def save_profile(body: GenericRecordIn, store: LocalDomainStore = Depends(get_store)) -> dict[str, Any]:
    sanitized = _orchestrator.access.sanitize_profile(body.data)
    return store.create_record("profile", {"id": "active-profile", **sanitized})


@router.get("/consent")
def list_consent(store: LocalDomainStore = Depends(get_store)) -> dict[str, Any]:
    return {"consents": store.list_records("consent")}


@router.post("/consent")
def set_consent(body: GenericRecordIn, store: LocalDomainStore = Depends(get_store)) -> dict[str, Any]:
    scope = str(body.data.get("scope", "general"))
    return store.create_record("consent", {"id": f"consent-{scope}", **body.data})


@router.get("/privacy/export")
def export_data(store: LocalDomainStore = Depends(get_store)) -> dict[str, Any]:
    return store.export_all()


@router.delete("/privacy/data")
def delete_all_data(confirm: bool = Query(default=False), store: LocalDomainStore = Depends(get_store)) -> dict[str, Any]:
    if not confirm:
        raise HTTPException(status_code=400, detail="Explicit confirmation required (?confirm=true).")
    deleted = store.delete_all_user_data()
    return {"deleted_count": deleted, "status": "local_data_deleted"}


@router.get("/theme")
def get_theme(store: LocalDomainStore = Depends(get_store)) -> dict[str, Any]:
    records = store.list_records("theme_prefs")
    return {
        "theme": records[0] if records else {
            "experience_theme": "everyday_life",
            "appearance": "light",
            "surface_mode": "adaptive_glass",
            "font_scale": 1.0,
            "reduced_motion": False,
        },
        "available": ["kids_play", "everyday_life", "wonderland"],
    }


@router.post("/theme")
def save_theme(body: GenericRecordIn, store: LocalDomainStore = Depends(get_store)) -> dict[str, Any]:
    theme_id = str(body.data.get("experience_theme", "everyday_life"))
    if theme_id not in {"kids_play", "everyday_life", "wonderland"}:
        raise HTTPException(status_code=400, detail="Unsupported experience_theme.")
    return store.create_record("theme_prefs", {"id": "active-theme", **body.data})


@router.get("/admin/audit", dependencies=[Depends(require_admin_token)])
def admin_audit(store: LocalDomainStore = Depends(get_store)) -> dict[str, Any]:
    return {"events": store.list_audit()}

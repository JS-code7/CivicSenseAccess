from __future__ import annotations

from typing import Any, Literal
from fastapi import APIRouter, Depends, Header, HTTPException, Query, status
from pydantic import BaseModel, Field

from app.ai.schemas.assistant import AssistantRequest, ExperienceTheme, LanguageCode
from app.db.database import DatabaseManager
from app.db.migrations import run_migrations
from app.engines.orchestrator import CivicSenseOrchestrator
from app.repositories.v5_repo import V5Repository

router = APIRouter(prefix="/api/v1")

_db = DatabaseManager()
run_migrations(_db)
_repo = V5Repository(_db)
_orchestrator = CivicSenseOrchestrator()


def get_repo() -> V5Repository:
    return _repo


def set_v5_db_for_tests(db: DatabaseManager) -> V5Repository:
    global _db, _repo
    _db = db
    run_migrations(_db)
    _repo = V5Repository(_db)
    return _repo


def get_profile_id(x_profile_id: str | None = Header(default="local-default")) -> str:
    pid = (x_profile_id or "local-default").strip()
    if not pid or len(pid) > 64 or "/" in pid or ".." in pid:
        raise HTTPException(status_code=400, detail="Invalid X-Profile-Id header.")
    return pid


# --- Pydantic Schemas ---
class PreferencesPatch(BaseModel):
    experience_theme: Literal["kids_play", "everyday_life", "wonderland"] | None = None
    language: Literal["en", "hi", "gu"] | None = None
    appearance: Literal["light", "dark", "system"] | None = None
    surface_mode: Literal["adaptive_glass", "solid", "high_contrast"] | None = None
    font_scale: float | None = Field(default=None, ge=0.9, le=1.6)
    reduced_motion: bool | None = None
    reduced_transparency: bool | None = None
    simple_language: bool | None = None
    card_density: Literal["compact", "comfortable", "spacious"] | None = None
    quiet_hours_start: str | None = None
    quiet_hours_end: str | None = None
    notifications_enabled: bool | None = None
    haptics_enabled: bool | None = None
    store_conversations: bool | None = None


class JourneyCreateIn(BaseModel):
    sector: Literal["health", "government", "everyday", "general"] = "government"
    service_code: str = Field(..., min_length=1, max_length=80)
    title: str = Field(..., min_length=1, max_length=160)
    steps: list[str] = Field(default_factory=list, max_length=20)
    idempotency_key: str | None = Field(default=None, max_length=120)


class JourneyStepIn(BaseModel):
    step_index: int = Field(..., ge=0)
    answer_text: str = Field(default="", max_length=2000)
    status: Literal["pending", "completed", "skipped"] = "completed"


class DocumentCreateIn(BaseModel):
    title: str = Field(..., min_length=1, max_length=160)
    category: str = Field(default="General", max_length=60)
    status: Literal["Required", "Added", "Missing", "Expired", "Unclear", "Needs Review"] = "Required"
    required: bool = True
    expiry_date: str | None = None
    notes: str = Field(default="", max_length=2000)


class DocumentPatchIn(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=160)
    category: str | None = Field(default=None, max_length=60)
    status: Literal["Required", "Added", "Missing", "Expired", "Unclear", "Needs Review"] | None = None
    required: bool | None = None
    expiry_date: str | None = None
    notes: str | None = Field(default=None, max_length=2000)


class ReminderCreateIn(BaseModel):
    title: str = Field(..., min_length=1, max_length=160)
    notes: str = Field(default="", max_length=1000)
    category: str = Field(default="general", max_length=50)
    due_at: str = Field(..., min_length=4, max_length=64)
    repeat_rule: Literal["none", "daily", "weekly", "monthly"] = "none"


class ReminderPatchIn(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=160)
    notes: str | None = Field(default=None, max_length=1000)
    category: str | None = Field(default=None, max_length=50)
    due_at: str | None = Field(default=None, min_length=4, max_length=64)
    repeat_rule: Literal["none", "daily", "weekly", "monthly"] | None = None
    status: Literal["pending", "completed", "cancelled"] | None = None


class NotificationCreateIn(BaseModel):
    title: str = Field(..., min_length=1, max_length=160)
    body: str = Field(..., min_length=1, max_length=1000)
    category: str = Field(default="general", max_length=50)


class CommunicationSendIn(BaseModel):
    message: str = Field(..., min_length=1, max_length=2000)
    session_id: str | None = None
    language: LanguageCode | None = None
    experience_theme: ExperienceTheme | None = None
    input_mode: Literal["text", "voice"] = "text"


class EvidenceReportIn(BaseModel):
    source_id: str = Field(..., min_length=1, max_length=80)
    issue_note: str = Field(..., min_length=3, max_length=1000)


# --- DB Health & Dashboard ---
@router.get("/health/db")
def health_db(repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    return repo.db_health()


@router.get("/dashboard/summary")
def dashboard_summary(profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    return repo.dashboard_summary(profile_id)


# --- Preferences, Experiences & Accessibility ---
@router.get("/preferences")
def get_preferences(profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    return repo.get_preferences(profile_id)


@router.put("/preferences")
def put_preferences(body: PreferencesPatch, profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    return repo.update_preferences(profile_id, body.model_dump(exclude_none=True))


@router.get("/accessibility")
def get_accessibility(profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    p = repo.get_preferences(profile_id)
    return {k: p[k] for k in ("font_scale", "surface_mode", "reduced_motion", "reduced_transparency", "simple_language", "appearance", "card_density", "haptics_enabled")}


@router.put("/accessibility")
def put_accessibility(body: PreferencesPatch, profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    return repo.update_preferences(profile_id, body.model_dump(exclude_none=True))


@router.get("/experiences")
def get_experiences(profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    p = repo.get_preferences(profile_id)
    return {
        "active": p["experience_theme"],
        "experiences": [
            {"id": "kids_play", "name": "Kids Play & Discover", "guardian_controls": True},
            {"id": "everyday_life", "name": "Everyday Life", "guardian_controls": False},
            {"id": "wonderland", "name": "Wonderland Experience", "guardian_controls": False},
        ],
    }


@router.put("/experiences")
def put_experience(body: PreferencesPatch, profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    if not body.experience_theme:
        raise HTTPException(status_code=400, detail="experience_theme is required.")
    return repo.update_preferences(profile_id, {"experience_theme": body.experience_theme})


# --- Need2Path Journeys CRUD ---
@router.get("/journeys")
def v5_list_journeys(status_filter: str | None = Query(default=None, alias="status"), profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    return {"items": repo.list_journeys(profile_id, status=status_filter)}


@router.post("/journeys", status_code=status.HTTP_201_CREATED)
def v5_create_journey(body: JourneyCreateIn, profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    steps = body.steps or ["Review requirements", "Confirm details", "Verify documents"]
    try:
        return repo.create_journey(profile_id, body.sector, body.service_code, body.title, steps, body.idempotency_key)
    except ValueError as exc:
        raise HTTPException(status_code=409, detail=str(exc)) from exc


@router.get("/journeys/{journey_id}")
def v5_get_journey(journey_id: str, profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    item = repo.get_journey(profile_id, journey_id)
    if not item:
        raise HTTPException(status_code=404, detail="Journey not found.")
    return item


@router.post("/journeys/{journey_id}/steps")
def v5_save_step(journey_id: str, body: JourneyStepIn, profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    updated = repo.save_journey_step(profile_id, journey_id, body.step_index, body.answer_text, body.status)
    if not updated:
        raise HTTPException(status_code=404, detail="Journey or step not found.")
    return updated


@router.post("/journeys/{journey_id}/complete")
def v5_complete_journey(journey_id: str, profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    updated = repo.update_journey_status(profile_id, journey_id, "completed")
    if not updated:
        raise HTTPException(status_code=404, detail="Journey not found.")
    return updated


@router.post("/journeys/{journey_id}/cancel")
def v5_cancel_journey(journey_id: str, profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    updated = repo.update_journey_status(profile_id, journey_id, "cancelled")
    if not updated:
        raise HTTPException(status_code=404, detail="Journey not found.")
    return updated


@router.delete("/journeys/{journey_id}")
def v5_delete_journey(journey_id: str, profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    if not repo.delete_journey(profile_id, journey_id):
        raise HTTPException(status_code=404, detail="Journey not found.")
    return {"deleted": True, "id": journey_id}


# --- DocSense Documents CRUD ---
@router.get("/documents")
def v5_list_documents(q: str = Query(default=""), category: str = Query(default=""), profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    docs = repo.list_documents(profile_id, search=q, category=category)
    readiness = _orchestrator.docsense.summarize_readiness(docs)
    return {"items": docs, "documents": docs, "readiness": readiness.__dict__}


@router.post("/documents", status_code=status.HTTP_201_CREATED)
def v5_create_document(body: DocumentCreateIn, profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    return repo.create_document(profile_id, body.model_dump())


@router.get("/documents/{doc_id}")
def v5_get_document(doc_id: str, profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    doc = repo.get_document(profile_id, doc_id)
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found.")
    return doc


@router.patch("/documents/{doc_id}")
def v5_update_document(doc_id: str, body: DocumentPatchIn, profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    doc = repo.update_document(profile_id, doc_id, body.model_dump(exclude_none=True))
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found.")
    return doc


@router.delete("/documents/{doc_id}")
def v5_delete_document(doc_id: str, profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    if not repo.delete_document(profile_id, doc_id):
        raise HTTPException(status_code=404, detail="Document not found.")
    return {"deleted": True, "id": doc_id}


# --- CivicPulse Reminders & Notifications CRUD ---
@router.get("/reminders")
def v5_list_reminders(status_filter: str | None = Query(default=None, alias="status"), profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    return {"items": repo.list_reminders(profile_id, status=status_filter)}


@router.post("/reminders", status_code=status.HTTP_201_CREATED)
def v5_create_reminder(body: ReminderCreateIn, profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    return repo.create_reminder(profile_id, body.model_dump())


@router.patch("/reminders/{rem_id}")
def v5_update_reminder(rem_id: str, body: ReminderPatchIn, profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    updated = repo.update_reminder(profile_id, rem_id, body.model_dump(exclude_none=True))
    if not updated:
        raise HTTPException(status_code=404, detail="Reminder not found.")
    return updated


@router.post("/reminders/{rem_id}/complete")
def v5_complete_reminder(rem_id: str, profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    updated = repo.complete_reminder(profile_id, rem_id)
    if not updated:
        raise HTTPException(status_code=404, detail="Reminder not found.")
    return updated


@router.delete("/reminders/{rem_id}")
def v5_delete_reminder(rem_id: str, profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    if not repo.delete_reminder(profile_id, rem_id):
        raise HTTPException(status_code=404, detail="Reminder not found.")
    return {"deleted": True, "id": rem_id}


@router.get("/notifications")
def v5_list_notifications(profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    data = repo.list_notifications(profile_id)
    return {"notifications": data["items"], **data}


@router.post("/notifications", status_code=status.HTTP_201_CREATED)
def v5_create_notification(body: NotificationCreateIn, profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    return repo.create_notification(profile_id, body.title, body.body, body.category)


@router.patch("/notifications/{notif_id}/read")
def v5_mark_read(notif_id: str, profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    if not repo.mark_notification_read(profile_id, notif_id):
        raise HTTPException(status_code=404, detail="Notification not found.")
    return {"read": True, "id": notif_id}


@router.post("/notifications/read-all")
def v5_mark_all_read(profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    return {"updated_count": repo.mark_all_notifications_read(profile_id)}


@router.delete("/notifications/{notif_id}")
def v5_delete_notification(notif_id: str, profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    if not repo.delete_notification(profile_id, notif_id):
        raise HTTPException(status_code=404, detail="Notification not found.")
    return {"deleted": True, "id": notif_id}


# --- BhashaBridge Communication Sessions ---
@router.get("/communication/sessions")
def v5_list_sessions(profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    return {"items": repo.list_sessions(profile_id)}


@router.get("/communication/sessions/{session_id}/messages")
def v5_list_messages(session_id: str, profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    msgs = repo.list_messages(profile_id, session_id)
    if msgs is None:
        raise HTTPException(status_code=404, detail="Conversation session not found.")
    return {"items": msgs}


@router.post("/communication/send")
async def v5_comm_send(body: CommunicationSendIn, profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    prefs = repo.get_preferences(profile_id)
    theme = body.experience_theme or ExperienceTheme(prefs["experience_theme"])
    lang = body.language or LanguageCode(prefs["language"])
    session_id = body.session_id
    if not session_id and prefs["store_conversations"]:
        session_id = repo.create_session(profile_id, theme.value, lang.value)["id"]
    resp = await _orchestrator.handle_assistant(
        AssistantRequest(
            query=body.message,
            language=lang,
            experience_theme=theme,
            input_mode=body.input_mode,
            session_id=session_id or "ephemeral",
        )
    )
    if session_id and prefs["store_conversations"]:
        repo.append_message(profile_id, session_id, "user", resp.transcript)
        repo.append_message(
            profile_id,
            session_id,
            "assistant",
            resp.summary,
            intent=resp.intent,
            source_ids=[c.source_id for c in resp.citations],
            provider_status=resp.status.value,
        )
    return {"session_id": session_id, "stored": bool(session_id and prefs["store_conversations"]), "response": resp.model_dump()}


@router.delete("/communication/sessions/{session_id}")
def v5_delete_session(session_id: str, profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    if not repo.delete_session(profile_id, session_id):
        raise HTTPException(status_code=404, detail="Conversation session not found.")
    return {"deleted": True, "id": session_id}


# --- EvidenceLock Approved Sources & Reports ---
@router.get("/evidence/search")
def v5_evidence_search(q: str = Query(default=""), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    items = repo.search_sources(q)
    return {"items": items, "count": len(items), "notice": "Approved demo registry only."}


@router.get("/evidence/sources/{source_id}")
def v5_evidence_get(source_id: str, repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    src = repo.get_source(source_id)
    if not src:
        raise HTTPException(status_code=404, detail="Source not found.")
    return src


@router.post("/evidence/report", status_code=status.HTTP_201_CREATED)
def v5_evidence_report(body: EvidenceReportIn, profile_id: str = Depends(get_profile_id), repo: V5Repository = Depends(get_repo)) -> dict[str, Any]:
    rep = repo.report_source_issue(profile_id, body.source_id, body.issue_note)
    if not rep:
        raise HTTPException(status_code=404, detail="Source not found.")
    return rep

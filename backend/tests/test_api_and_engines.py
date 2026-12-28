from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from app.api.v1.routes import set_store_for_tests
from app.core.security import redact_sensitive
from app.engines.need2path import Need2PathEngine
from app.main import app
from app.repositories.store import LocalDomainStore


@pytest.fixture(autouse=True)
def fresh_store():
    store = LocalDomainStore(":memory:")
    set_store_for_tests(store)
    yield store


def test_healthz_and_status():
    client = TestClient(app)
    assert client.get("/healthz").json() == {"status": "ok"}
    st = client.get("/api/v1/status").json()
    assert st["ai_status"] == "Demo Mode"
    assert len(st["engines"]) == 6


def test_assistant_demo_citations_and_script_detection():
    client = TestClient(app)
    resp = client.post(
        "/api/v1/assistant",
        json={"query": "મારે આવકનો દાખલો યોજના તપાસવી છે", "language": "en", "input_mode": "text"},
    )
    assert resp.status_code == 200
    data = resp.json()
    assert data["language"] == "gu"
    assert data["sector"] == "government"
    assert data["citations"][0]["source_id"] == "DEMO-GOV-001"
    assert "not official eligibility" in data["safety_note"].lower()


def test_need2path_state_transitions():
    engine = Need2PathEngine()
    assert engine.can_transition("intake", "collecting_facts")
    assert not engine.can_transition("intake", "saved_draft")


def test_allergy_preflight_uncertainty():
    client = TestClient(app)
    r1 = client.post(
        "/api/v1/health/allergy-preflight",
        json={"ingredients_text": "Sugar, wheat flour, peanut oil", "declared_allergens": ["peanut"]},
    ).json()
    assert r1["verdict"] == "Declared allergen found"
    r2 = client.post(
        "/api/v1/health/allergy-preflight",
        json={"ingredients_text": "Water, salt, may contain milk traces", "declared_allergens": ["peanut"]},
    ).json()
    assert r2["verdict"] == "May contain"
    r3 = client.post(
        "/api/v1/health/allergy-preflight",
        json={"ingredients_text": "?", "declared_allergens": ["peanut"]},
    ).json()
    assert r3["verdict"] == "Unable to verify"


def test_duplicate_submission_prevented(tmp_path):
    from app.api.v1.v5_routes import set_v5_db_for_tests
    from app.db.database import DatabaseManager
    set_v5_db_for_tests(DatabaseManager(str(tmp_path / "dup.db")))
    client = TestClient(app)
    payload = {"sector": "government", "service_code": "INCOME_DRAFT", "title": "Income Draft", "idempotency_key": "uniq-123"}
    assert client.post("/api/v1/journeys", json=payload).status_code == 201
    assert client.post("/api/v1/journeys", json=payload).status_code == 409


def test_privacy_delete_requires_confirmation_and_admin_is_gated():
    client = TestClient(app)
    assert client.delete("/api/v1/privacy/data").status_code == 400
    assert client.delete("/api/v1/privacy/data?confirm=true").status_code == 200
    assert client.get("/api/v1/admin/audit").status_code in {403, 503}


def test_secret_redaction():
    assert "[REDACTED]" in redact_sensitive("GEMINI_API_KEY=AIzaSyFakeKeyValue1234567890")


def test_experience_themes_adapt_tone_without_changing_safety_rules():
    client = TestClient(app)
    for theme in ["kids_play", "everyday_life", "wonderland"]:
        r = client.post(
            "/api/v1/assistant",
            json={"query": "income certificate scheme", "language": "en", "experience_theme": theme},
        )
        assert r.status_code == 200
        body = r.json()
        assert body["experience_theme"] == theme
        assert body["citations"][0]["source_id"] == "DEMO-GOV-001"
        assert "not official eligibility" in body["safety_note"].lower()
        assert body["requires_confirmation"] is True


def test_theme_persistence_does_not_lose_user_records():
    client = TestClient(app)
    assert client.post("/api/v1/everyday/bills", json={"data": {"name": "Water Bill"}}).status_code == 200
    assert client.post("/api/v1/theme", json={"data": {"experience_theme": "wonderland", "font_scale": 1.15}}).status_code == 200
    assert client.get("/api/v1/theme").json()["theme"]["experience_theme"] == "wonderland"
    assert len(client.get("/api/v1/everyday/bills").json()["items"]) == 1


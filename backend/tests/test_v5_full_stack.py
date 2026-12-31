from __future__ import annotations

from pathlib import Path
import pytest
from fastapi.testclient import TestClient

from app.api.v1.v5_routes import set_v5_db_for_tests
from app.core.auth_security import auth_rate_limiter
from app.db.database import DatabaseManager
from app.main import app


@pytest.fixture()
def isolated_db(tmp_path: Path):
    auth_rate_limiter.reset()
    db_file = tmp_path / "test_v5.db"
    db = DatabaseManager(str(db_file))
    set_v5_db_for_tests(db)
    yield db_file


def _register_and_login(client: TestClient, email: str, name: str, password: str = "strong-pass-1234"):
    r = client.post("/api/v1/auth/register", json={"display_name": name, "email": email, "password": password})
    assert r.status_code == 201
    login = client.post("/api/v1/auth/login", json={"email": email, "password": password})
    assert login.status_code == 200
    data = login.json()
    return data["user"]["id"], {"Authorization": f"Bearer {data['session']['access_token']}"}


def test_db_health_and_migrations(isolated_db: Path):
    client = TestClient(app)
    r = client.get("/api/v1/health/db")
    assert r.status_code == 200
    body = r.json()
    assert body["status"] == "ok"
    assert body["dialect"] == "sqlite"
    assert "001_v5_relational_schema" in body["schema_versions"]
    assert "004_unified_profile_isolation" in body["schema_versions"]
    assert body["table_counts"]["approved_sources"] >= 4


def test_preferences_themes_and_authenticated_profile_isolation(isolated_db: Path):
    client = TestClient(app)
    # Unauthenticated request trying to access a private profile must be rejected
    assert client.get("/api/v1/preferences", headers={"X-Profile-Id": "usr-victim"}).status_code == 401

    uid_a, hdr_a = _register_and_login(client, "alice@example.com", "Alice")
    uid_b, hdr_b = _register_and_login(client, "bob@example.com", "Bob")

    # Alice selects Wonderland + Gujarati + font scale 1.2
    r1 = client.put(
        "/api/v1/preferences",
        headers=hdr_a,
        json={"experience_theme": "wonderland", "language": "gu", "font_scale": 1.2, "reduced_motion": True},
    )
    assert r1.status_code == 200
    # Bob remains isolated on defaults
    r2 = client.get("/api/v1/preferences", headers=hdr_b)
    assert r2.status_code == 200
    assert r2.json()["experience_theme"] == "everyday_life"
    assert r2.json()["language"] == "en"

    # Forging X-Profile-Id while authenticated must be rejected with 403
    assert client.get("/api/v1/preferences", headers={**hdr_b, "X-Profile-Id": uid_a}).status_code == 403

    # Alice switches to Kids without losing language/font
    r3 = client.put("/api/v1/experiences", headers=hdr_a, json={"experience_theme": "kids_play"})
    assert r3.status_code == 200
    assert r3.json()["language"] == "gu"
    assert r3.json()["font_scale"] == 1.2


def test_journeys_crud_steps_pause_resume_and_duplicate_guard(isolated_db: Path):
    client = TestClient(app)
    payload = {"sector": "government", "service_code": "INC_CERT", "title": "Income Cert", "idempotency_key": "k-001"}
    created = client.post("/api/v1/journeys", json=payload)
    assert created.status_code == 201
    jid = created.json()["id"]
    # Duplicate prevented within same profile
    assert client.post("/api/v1/journeys", json=payload).status_code == 409
    # Pause & Resume
    assert client.post(f"/api/v1/journeys/{jid}/pause").json()["status"] == "paused"
    assert client.post(f"/api/v1/journeys/{jid}/resume").json()["status"] == "in_progress"
    # Save step & complete
    s = client.post(f"/api/v1/journeys/{jid}/steps", json={"step_index": 0, "answer_text": "Reviewed ID", "status": "completed"})
    assert s.status_code == 200
    assert s.json()["steps"][0]["status"] == "completed"
    comp = client.post(f"/api/v1/journeys/{jid}/complete")
    assert comp.status_code == 200
    assert comp.json()["status"] == "completed"
    assert client.delete(f"/api/v1/journeys/{jid}").status_code == 200
    assert client.get(f"/api/v1/journeys/{jid}").status_code == 404


def test_documents_crud_and_real_readiness(isolated_db: Path):
    client = TestClient(app)
    d1 = client.post("/api/v1/documents", json={"title": "ID Proof", "status": "Added", "required": True}).json()
    d2 = client.post("/api/v1/documents", json={"title": "Address Proof", "status": "Missing", "required": True}).json()
    dash = client.get("/api/v1/dashboard/summary").json()
    assert dash["documents"]["total"] == 2
    assert dash["documents"]["readiness_percent"] == 50
    u = client.patch(f"/api/v1/documents/{d2['id']}", json={"status": "Added"})
    assert u.status_code == 200
    assert client.get("/api/v1/dashboard/summary").json()["documents"]["readiness_percent"] == 100
    assert client.delete(f"/api/v1/documents/{d1['id']}").status_code == 200


def test_reminders_transactional_notification_archive_and_unread(isolated_db: Path):
    client = TestClient(app)
    rem = client.post("/api/v1/reminders", json={"title": "Take Evening Vitamin", "due_at": "2026-12-30T20:00"}).json()
    comp = client.post(f"/api/v1/reminders/{rem['id']}/complete")
    assert comp.status_code == 200
    assert comp.json()["status"] == "completed"
    ntfs = client.get("/api/v1/notifications").json()
    assert ntfs["unread_count"] == 1
    nid = ntfs["items"][0]["id"]
    assert client.post("/api/v1/notifications/read-all").json()["updated_count"] == 1
    assert client.get("/api/v1/notifications").json()["unread_count"] == 0
    assert client.patch(f"/api/v1/notifications/{nid}/archive").status_code == 200
    assert len(client.get("/api/v1/notifications").json()["items"]) == 0
    assert len(client.get("/api/v1/notifications?include_archived=true").json()["items"]) == 1


def test_communication_persistence_and_consent_flag(isolated_db: Path):
    client = TestClient(app)
    out = client.post("/api/v1/communication/send", json={"message": "income certificate", "experience_theme": "kids_play"}).json()
    assert out["stored"] is True
    sid = out["session_id"]
    msgs = client.get(f"/api/v1/communication/sessions/{sid}/messages").json()["items"]
    assert len(msgs) == 2
    client.put("/api/v1/preferences", json={"store_conversations": False})
    out2 = client.post("/api/v1/communication/send", json={"message": "hello"}).json()
    assert out2["stored"] is False


def test_evidence_search_and_report(isolated_db: Path):
    client = TestClient(app)
    res = client.get("/api/v1/evidence/search?q=income").json()
    assert res["count"] >= 1
    rep = client.post("/api/v1/evidence/report", json={"source_id": "DEMO-GOV-001", "issue_note": "Verify date formatting."})
    assert rep.status_code == 201
    assert client.post("/api/v1/evidence/report", json={"source_id": "NO-SUCH", "issue_note": "Bad id"}).status_code == 404


def test_restart_persistence_across_new_db_instance(isolated_db: Path):
    client = TestClient(app)
    client.put("/api/v1/preferences", json={"experience_theme": "wonderland", "language": "hi", "font_scale": 1.25})
    client.post("/api/v1/reminders", json={"title": "Renew ID", "due_at": "2027-01-10T10:00"})
    client.post("/api/v1/documents", json={"title": "Passport Copy", "status": "Added"})
    client.post("/api/v1/journeys", json={"sector": "government", "service_code": "PASS", "title": "Passport Draft"})

    set_v5_db_for_tests(DatabaseManager(str(isolated_db)))
    client2 = TestClient(app)
    prefs = client2.get("/api/v1/preferences").json()
    assert prefs["experience_theme"] == "wonderland"
    assert prefs["language"] == "hi"
    assert prefs["font_scale"] == 1.25
    assert len(client2.get("/api/v1/reminders").json()["items"]) == 1
    assert len(client2.get("/api/v1/documents").json()["items"]) == 1
    assert len(client2.get("/api/v1/journeys").json()["items"]) == 1

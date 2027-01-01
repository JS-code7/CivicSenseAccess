from __future__ import annotations

from pathlib import Path
import pytest
from fastapi.testclient import TestClient

from app.api.v1.v5_routes import set_v5_db_for_tests
from app.core.auth_security import auth_rate_limiter
from app.db.database import DatabaseManager, _split_sql_script, _translate_placeholders, resolve_db_config
from app.main import app


@pytest.fixture()
def isolated_auth_db(tmp_path: Path):
    auth_rate_limiter.reset()
    db = DatabaseManager(str(tmp_path / "sec_test.db"))
    set_v5_db_for_tests(db)
    yield db


def _make_user(client: TestClient, email: str, name: str):
    pw = "SecurePassword!99"
    assert client.post("/api/v1/auth/register", json={"display_name": name, "email": email, "password": pw}).status_code == 201
    login = client.post("/api/v1/auth/login", json={"email": email, "password": pw})
    assert login.status_code == 200
    body = login.json()
    return body["user"]["id"], body["session"]["access_token"]


def test_cross_user_isolation_across_all_domains(isolated_auth_db: DatabaseManager):
    client = TestClient(app)
    uid_a, tok_a = _make_user(client, "usera@example.com", "User A")
    uid_b, tok_b = _make_user(client, "userb@example.com", "User B")
    ha = {"Authorization": f"Bearer {tok_a}"}
    hb = {"Authorization": f"Bearer {tok_b}"}

    # User A creates private records in every domain
    jrn = client.post("/api/v1/journeys", headers=ha, json={"sector": "government", "service_code": "S1", "title": "Alice Secret", "idempotency_key": "same-key"}).json()
    # User B CAN use the exact same idempotency_key (per-profile unique)
    jrn_b = client.post("/api/v1/journeys", headers=hb, json={"sector": "government", "service_code": "S1", "title": "Bob Own", "idempotency_key": "same-key"})
    assert jrn_b.status_code == 201

    doc = client.post("/api/v1/documents", headers=ha, json={"title": "Alice Passport", "status": "Added"}).json()
    rem = client.post("/api/v1/reminders", headers=ha, json={"title": "Alice Meds", "due_at": "2027-01-01T08:00"}).json()
    med = client.post("/api/v1/health/medications", headers=ha, json={"data": {"name": "Alice Rx"}}).json()
    bill = client.post("/api/v1/everyday/bills", headers=ha, json={"data": {"name": "Alice Electric"}}).json()

    # User B cannot access User A's records by ID
    assert client.get(f"/api/v1/journeys/{jrn['id']}", headers=hb).status_code == 404
    assert client.delete(f"/api/v1/journeys/{jrn['id']}", headers=hb).status_code == 404
    assert client.get(f"/api/v1/documents/{doc['id']}", headers=hb).status_code == 404
    assert client.delete(f"/api/v1/documents/{doc['id']}", headers=hb).status_code == 404
    assert client.delete(f"/api/v1/reminders/{rem['id']}", headers=hb).status_code == 404
    assert client.delete(f"/api/v1/health/medications/{med['id']}", headers=hb).status_code == 404
    assert client.delete(f"/api/v1/everyday/bills/{bill['id']}", headers=hb).status_code == 404

    # User B cannot impersonate User A via X-Profile-Id header
    assert client.get("/api/v1/documents", headers={**hb, "X-Profile-Id": uid_a}).status_code == 403
    assert client.get("/api/v1/privacy/export", headers={**hb, "X-Profile-Id": uid_a}).status_code == 403
    assert client.delete("/api/v1/privacy/data?confirm=true", headers={**hb, "X-Profile-Id": uid_a}).status_code == 403

    # User B's lists contain zero of User A's items
    assert len(client.get("/api/v1/documents", headers=hb).json()["items"]) == 0
    assert len(client.get("/api/v1/health/medications", headers=hb).json()["items"]) == 0
    assert len(client.get("/api/v1/everyday/bills", headers=hb).json()["items"]) == 0


def test_account_deletion_cascades_and_revokes(isolated_auth_db: DatabaseManager):
    client = TestClient(app)
    uid, tok = _make_user(client, "delete-me@example.com", "Delete Me")
    h = {"Authorization": f"Bearer {tok}"}
    assert client.delete("/api/v1/auth/account", headers=h).status_code == 400
    assert client.delete("/api/v1/auth/account?confirm=true", headers=h).status_code == 200
    assert client.get("/api/v1/auth/me", headers=h).status_code == 401


def test_postgres_url_parsing_and_prod_fail_closed(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("APP_ENV", "production")
    monkeypatch.setenv("ALLOW_SQLITE_IN_PRODUCTION", "false")
    with pytest.raises(RuntimeError, match="Refusing to run SQLite"):
        resolve_db_config("sqlite:///./local.db")
    with pytest.raises(RuntimeError, match="DATABASE_URL is not configured"):
        resolve_db_config("")
    dialect, url = resolve_db_config("postgres://user:pass@host:5432/db?sslmode=require")
    assert dialect == "postgres"
    assert url.startswith("postgresql://")

    translated = _translate_placeholders(
        "SELECT * FROM t WHERE a = ? AND b = '?' AND c LIKE '%x%'", "postgres"
    )
    assert translated == "SELECT * FROM t WHERE a = %s AND b = '?' AND c LIKE '%%x%%'"
    stmts = _split_sql_script("CREATE TABLE a (x TEXT DEFAULT 'a;b'); CREATE TABLE b (y INT);")
    assert len(stmts) == 2


def test_modular_web_assets_and_release_endpoint(isolated_auth_db: DatabaseManager):
    client = TestClient(app)
    for asset in (
        "/static/css/tokens.css",
        "/static/css/layout.css",
        "/static/css/civicsense.css",
        "/static/css/landing.css",
        "/static/css/motion.css",
        "/static/js/icons.js",
        "/static/js/fire-engine.js",
        "/static/js/motion.js",
        "/static/js/api.js",
        "/static/js/app.js",
        "/static/civic-community-illustration.webp",
    ):
        assert client.get(asset).status_code == 200, f"Missing asset: {asset}"
    rel = client.get("/api/v1/release/android")
    assert rel.status_code == 200
    assert rel.json()["architecture"] == "arm64-v8a"

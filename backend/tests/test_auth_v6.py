from __future__ import annotations

from pathlib import Path
import pytest
from fastapi.testclient import TestClient

from app.api.v1.v5_routes import set_v5_db_for_tests
from app.core.auth_security import auth_rate_limiter, hash_token, future_iso_minutes
from app.core.security import utc_now_iso
from app.db.database import DatabaseManager
from app.main import app


@pytest.fixture()
def auth_db(tmp_path: Path):
    auth_rate_limiter.reset()
    db_file = tmp_path / "test_auth.db"
    db = DatabaseManager(str(db_file))
    set_v5_db_for_tests(db)
    yield db


def test_register_login_me_refresh_rotation_and_logout(auth_db: DatabaseManager):
    client = TestClient(app)

    # Register
    r = client.post(
        "/api/v1/auth/register",
        json={"display_name": "Priya Patel", "email": "priya@example.com", "password": "correct horse battery staple"},
    )
    assert r.status_code == 201
    reg = r.json()
    assert reg["user"]["email"] == "priya@example.com"
    assert "password_hash" not in reg["user"]
    assert reg["email_delivery"] == "unavailable"

    # Duplicate rejected
    dup = client.post(
        "/api/v1/auth/register",
        json={"display_name": "Priya 2", "email": "PRIYA@example.com", "password": "another-long-password"},
    )
    assert dup.status_code == 409

    # Wrong password -> generic 401
    bad = client.post("/api/v1/auth/login", json={"email": "priya@example.com", "password": "wrong-password"})
    assert bad.status_code == 401
    assert bad.json()["detail"] == "Invalid email or password."

    # Valid login
    ok = client.post(
        "/api/v1/auth/login",
        json={"email": "priya@example.com", "password": "correct horse battery staple", "remember_device": True},
    )
    assert ok.status_code == 200
    sess = ok.json()["session"]
    access_token = sess["access_token"]
    old_refresh = sess["refresh_token"]

    # /me via Bearer token returns safe profile only
    me = client.get("/api/v1/auth/me", headers={"Authorization": f"Bearer {access_token}"})
    assert me.status_code == 200
    assert me.json()["user"]["display_name"] == "Priya Patel"
    assert "password_hash" not in me.json()["user"]

    # Refresh rotates token and revokes old refresh token
    ref = client.post("/api/v1/auth/refresh", json={"refresh_token": old_refresh})
    assert ref.status_code == 200
    new_refresh = ref.json()["session"]["refresh_token"]
    assert new_refresh != old_refresh
    assert client.post("/api/v1/auth/refresh", json={"refresh_token": old_refresh}).status_code == 401

    # Logout revokes new refresh token
    lo = client.post("/api/v1/auth/logout", json={"refresh_token": new_refresh})
    assert lo.status_code == 200
    assert client.post("/api/v1/auth/refresh", json={"refresh_token": new_refresh}).status_code == 401


def test_unauthenticated_me_and_email_unavailable_notices(auth_db: DatabaseManager):
    client = TestClient(app)
    assert client.get("/api/v1/auth/me").status_code == 401
    rst = client.post("/api/v1/auth/password-reset/request", json={"email": "nobody@example.com"})
    assert rst.status_code == 200
    assert rst.json()["email_delivery"] == "unavailable"
    res = client.post("/api/v1/auth/email/resend", json={"email": "nobody@example.com"})
    assert res.status_code == 200
    assert res.json()["email_delivery"] == "unavailable"


def test_one_time_password_reset_confirm_revokes_sessions(auth_db: DatabaseManager):
    client = TestClient(app)
    reg = client.post(
        "/api/v1/auth/register",
        json={"display_name": "Aarav", "email": "aarav@example.com", "password": "old-strong-password"},
    ).json()
    uid = reg["user"]["id"]
    login = client.post("/api/v1/auth/login", json={"email": "aarav@example.com", "password": "old-strong-password"}).json()
    refresh_tok = login["session"]["refresh_token"]

    # Insert hashed one-time reset token directly to verify redeem flow
    raw_reset = "test-reset-token-1234567890"
    with auth_db.transaction() as conn:
        conn.execute(
            "INSERT INTO auth_one_time_tokens (id, user_id, purpose, token_hash, expires_at, created_at) VALUES (?, ?, 'password_reset', ?, ?, ?)",
            ("ott-1", uid, hash_token(raw_reset), future_iso_minutes(15), utc_now_iso()),
        )

    assert client.post("/api/v1/auth/password-reset/confirm", json={"token": raw_reset, "new_password": "new-strong-password"}).status_code == 200
    # Token is single-use
    assert client.post("/api/v1/auth/password-reset/confirm", json={"token": raw_reset, "new_password": "third-strong-password"}).status_code == 400
    # Old refresh session revoked
    assert client.post("/api/v1/auth/refresh", json={"refresh_token": refresh_tok}).status_code == 401
    # New password works
    assert client.post("/api/v1/auth/login", json={"email": "aarav@example.com", "password": "new-strong-password"}).status_code == 200


def test_static_illustration_served_locally(auth_db: DatabaseManager):
    client = TestClient(app)
    img = client.get("/static/civic-community-illustration.webp")
    assert img.status_code == 200
    assert len(img.content) > 10000
    assert client.get("/").status_code == 200
    assert client.get("/preview").status_code == 200

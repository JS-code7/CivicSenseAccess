from __future__ import annotations

from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_env: str = "development"
    app_host: str = "127.0.0.1"
    app_port: int = 8000
    app_base_url: str = "http://127.0.0.1:8000"
    cors_origins: str = "http://127.0.0.1:8000,http://localhost:8000"

    # Persistence: SQLite for local dev/tests, PostgreSQL (Neon/Supabase) for production
    database_url: str = "sqlite:///./civicsense_local.db"
    allow_sqlite_in_production: bool = False
    db_connect_timeout_seconds: int = 10

    # Authentication & session settings
    auth_signing_key: str = ""
    access_token_ttl_minutes: int = 15
    refresh_token_ttl_days: int = 30
    cookie_secure: bool | None = None
    guest_mode_enabled: bool = True

    # Runtime AI provider: demo (default deterministic fallback) | gemini
    ai_provider: str = "demo"
    gemini_api_key: str = ""
    gemini_model: str = "gemini-2.5-flash"
    ai_timeout_seconds: float = 15.0

    # Optional speech / OCR providers (honest status; not active unless configured)
    speech_provider: str = "demo"
    speech_api_key: str = ""
    ocr_provider: str = "demo"
    ocr_api_key: str = ""

    # Optional email provider: disabled | resend | smtp
    email_provider: str = "disabled"
    email_from: str = "CivicSense Access <no-reply@example.com>"
    resend_api_key: str = ""
    smtp_host: str = ""
    smtp_port: int = 587
    smtp_user: str = ""
    smtp_password: str = ""
    smtp_use_tls: bool = True

    # Admin role token for separate role-restricted audit route (empty disables it)
    admin_access_token: str = ""

    # Optional Android APK release metadata shown in the web download section
    apk_download_url: str = ""
    apk_version: str = "2.0.0-debug"
    apk_build_type: str = "Debug (Testing Build)"
    apk_arch: str = "arm64-v8a"
    apk_size_label: str = ""
    apk_sha256: str = ""
    apk_release_notes: str = "Native Qt 6.12 / QML Android build with real FastAPI HTTPS authentication."

    @property
    def is_production(self) -> bool:
        return self.app_env.strip().lower() == "production"

    @property
    def is_postgres(self) -> bool:
        u = self.database_url.strip().lower()
        return u.startswith("postgresql://") or u.startswith("postgres://")

    @property
    def effective_cookie_secure(self) -> bool:
        if self.cookie_secure is not None:
            return self.cookie_secure
        return self.is_production

    def cors_origin_list(self) -> list[str]:
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()

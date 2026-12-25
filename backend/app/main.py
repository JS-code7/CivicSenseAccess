from __future__ import annotations

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from app.api.v1.routes import router as v1_router
from app.core.config import get_settings
from app.web_ui import API_EXPLORER_HTML, LIVE_APP_HTML

settings = get_settings()

app = FastAPI(
    title="CivicSense Access API",
    version="2.0.0",
    description="Six-engine citizen assistance backend with deterministic guardrails and DemoProvider fallback.",
    docs_url=None,
    redoc_url=None,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list(),
    allow_credentials=False,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["Content-Type", "X-Admin-Token"],
)

app.include_router(v1_router)


@app.get("/", response_class=HTMLResponse, include_in_schema=False)
def root_preview() -> HTMLResponse:
    return HTMLResponse(content=LIVE_APP_HTML)


@app.get("/preview", response_class=HTMLResponse, include_in_schema=False)
def preview_alias() -> HTMLResponse:
    return HTMLResponse(content=LIVE_APP_HTML)


@app.get("/docs", response_class=HTMLResponse, include_in_schema=False)
def offline_docs() -> HTMLResponse:
    return HTMLResponse(content=API_EXPLORER_HTML)


@app.get("/healthz")
def healthz() -> dict[str, str]:
    return {"status": "ok"}

from __future__ import annotations

from pathlib import Path
from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from app.api.v1.auth_routes import router as auth_router
from app.api.v1.v5_routes import get_repo, router as v5_router
from app.api.v1.routes import router as v1_router
from app.core.config import get_settings
from app.web_ui import API_EXPLORER_HTML, LIVE_APP_HTML

settings = get_settings()

app = FastAPI(
    title="CivicSense Access API",
    version="6.0.0",
    description="Six-engine citizen assistance backend with Argon2id auth, SQLite/PostgreSQL persistence, migrations, and DemoProvider fallback.",
    docs_url=None,
    redoc_url=None,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list(),
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization", "X-Admin-Token", "X-Profile-Id"],
)


@app.middleware("http")
async def security_headers(request: Request, call_next) -> Response:
    response = await call_next(request)
    response.headers.setdefault("X-Content-Type-Options", "nosniff")
    response.headers.setdefault("X-Frame-Options", "DENY")
    response.headers.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")
    response.headers.setdefault("Permissions-Policy", "camera=(), geolocation=(), microphone=(self)")
    return response


_STATIC_DIR = Path(__file__).resolve().parent / "static"
if _STATIC_DIR.exists():
    app.mount("/static", StaticFiles(directory=str(_STATIC_DIR)), name="static")

app.include_router(auth_router)
app.include_router(v5_router)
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
def healthz() -> JSONResponse:
    try:
        repo = get_repo()
        return JSONResponse(
            status_code=200,
            content={"status": "ok", "db_dialect": repo.db.dialect, "data_origin": repo.db.data_origin},
        )
    except Exception as exc:
        return JSONResponse(
            status_code=503,
            content={"status": "error", "detail": str(exc)},
        )

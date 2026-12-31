# Vercel Deployment Guide — CivicSense Access

## Live Deployment

- **Project:** `sonijeet660-9008s-projects/civicsense-access`
- **Production URL:** https://civicsense-access.vercel.app
- **Health Endpoint:** https://civicsense-access.vercel.app/healthz
- **Status Endpoint:** https://civicsense-access.vercel.app/api/v1/status
- **API Explorer:** https://civicsense-access.vercel.app/docs

## Architecture

Vercel deploys CivicSense Access using its native **FastAPI / Python 3.12** runtime:

- `pyproject.toml` specifies `[tool.vercel] entrypoint = "asgi:app"` and runtime dependencies.
- `asgi.py` adds `backend/` to `sys.path` and exports `app` from `app.main`.
- `.vercelignore` excludes local `.env`, `*.db`, `artifacts/`, `build/`, `native/`, `docs/`, and tests so the deployment bundle stays ~507 KB.
- Static assets (`civicsense.css`, `api.js`, `app.js`, `civic-community-illustration.webp`) are served on the **same origin** at `/static/*`.

## Supabase PostgreSQL Database

A dedicated Supabase PostgreSQL 17.12 project has been created and migrated:

- **Project Name:** `civicsense-access`
- **Project Ref:** `enbrfxyvpsvfngtzinvd`
- **Region:** `ap-south-1`
- **Host:** `db.enbrfxyvpsvfngtzinvd.supabase.co`
- **Migrations Applied:** `001_v5_relational_schema`, `002_audit_events_profile_id`, `003_auth_tables`, `004_unified_profile_isolation`
- **RLS:** Enabled on all public tables (locking out unauthenticated PostgREST access while FastAPI server-side Postgres connections bypass RLS cleanly).

## Required Vercel Environment Variables (to complete live persistence)

Add these under **Vercel Dashboard → Project `civicsense-access` → Settings → Environment Variables** (or via `vercel env add`), then redeploy (`vercel --prod`):

```env
APP_ENV=production
APP_BASE_URL=https://civicsense-access.vercel.app
CORS_ORIGINS=https://civicsense-access.vercel.app
DATABASE_URL=postgresql://postgres.<PROJECT_REF>:<DB_PASSWORD>@aws-0-ap-south-1.pooler.supabase.com:6543/postgres?sslmode=require
AUTH_SIGNING_KEY=<generate-at-least-32-random-characters>
AI_PROVIDER=demo
EMAIL_PROVIDER=disabled
APK_DOWNLOAD_URL=<github-release-apk-asset-url>
APK_VERSION=2.0.0-debug
APK_BUILD_TYPE=Debug (Testing Build)
APK_ARCH=arm64-v8a
APK_SIZE_LABEL=<size-mb>
APK_SHA256=<verified-sha256>
```

> Copy the exact **Transaction Pooler (port 6543)** URI from **Supabase Dashboard → `civicsense-access` → Connect → Connection string** and replace `[YOUR-PASSWORD]` with your database password. Never paste database passwords into Git or chat.

## Verify After Setting Environment Variables

```bash
curl -s https://civicsense-access.vercel.app/healthz
# Expected: {"status":"ok","db_dialect":"postgres","data_origin":"LIVE_POSTGRESQL_DATABASE"}

curl -s https://civicsense-access.vercel.app/api/v1/health/db
# Expected: {"status":"ok","dialect":"postgres","schema_versions":[...],"table_counts":{...}}
```

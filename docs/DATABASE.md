# Database Schema & Migrations — CivicSense Access v5.0

Engine: **SQLite 3** (`PRAGMA foreign_keys = ON;`, `PRAGMA journal_mode = WAL;`)<br>
Manager: [`backend/app/db/database.py`](../backend/app/db/database.py)<br>
Migrations: [`backend/app/db/migrations.py`](../backend/app/db/migrations.py) (`schema_migrations` tracks applied versions)

## Migration `001_v5_relational_schema`
- `profiles` — local installation / multi-profile ownership boundary (`id` PK)
- `preferences` — `experience_theme`, `language`, `appearance`, `surface_mode`, `font_scale`, `reduced_motion`, `reduced_transparency`, `simple_language`, `card_density`, `quiet_hours_*`, `notifications_enabled`, `haptics_enabled`, `store_conversations` (FK → `profiles`)
- `journeys` — Need2Path service journeys (`idempotency_key` UNIQUE, FK → `profiles`)
- `journey_steps` — ordered steps (`UNIQUE(journey_id, step_index)`, FK → `journeys` ON DELETE CASCADE)
- `documents` — DocSense metadata, category, status, required flag, expiry date, optional file metadata (FK → `profiles`)
- `reminders` — CivicPulse persistent reminders with due time, repeat rule, completion state (FK → `profiles`)
- `notifications` — in-app notifications with `reminder_id` FK ON DELETE SET NULL, `delivery_state`, `is_read`, `archived`
- `conversation_sessions` & `conversation_messages` — BhashaBridge history gated by `store_conversations` consent flag
- `approved_sources` — EvidenceLock seeded registry (DEMO pack)
- `evidence_reports` — citizen-reported source issues (FK → `approved_sources`)
- `consent_records` — per-scope consent tracking (`UNIQUE(profile_id, scope)`)
- `audit_events` — safe operational audit log

## Backup & Recovery
Copy the SQLite database file (`civicsense_local.db`) only while stopped or via SQLite's online `.backup` API. Never commit `.db` files to Git.

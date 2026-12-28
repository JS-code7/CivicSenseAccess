from __future__ import annotations

from app.core.security import utc_now_iso
from app.db.database import DatabaseManager

MIGRATIONS: list[tuple[str, str]] = [
    (
        "001_v5_relational_schema",
        """
        CREATE TABLE IF NOT EXISTS profiles (
            id TEXT PRIMARY KEY,
            display_name TEXT NOT NULL DEFAULT 'Local Citizen',
            is_child_profile INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS preferences (
            profile_id TEXT PRIMARY KEY,
            experience_theme TEXT NOT NULL DEFAULT 'everyday_life'
                CHECK (experience_theme IN ('kids_play', 'everyday_life', 'wonderland')),
            language TEXT NOT NULL DEFAULT 'en'
                CHECK (language IN ('en', 'hi', 'gu')),
            appearance TEXT NOT NULL DEFAULT 'light'
                CHECK (appearance IN ('light', 'dark', 'system')),
            surface_mode TEXT NOT NULL DEFAULT 'adaptive_glass'
                CHECK (surface_mode IN ('adaptive_glass', 'solid', 'high_contrast')),
            font_scale REAL NOT NULL DEFAULT 1.0
                CHECK (font_scale >= 0.9 AND font_scale <= 1.6),
            reduced_motion INTEGER NOT NULL DEFAULT 0,
            reduced_transparency INTEGER NOT NULL DEFAULT 0,
            simple_language INTEGER NOT NULL DEFAULT 0,
            card_density TEXT NOT NULL DEFAULT 'comfortable'
                CHECK (card_density IN ('compact', 'comfortable', 'spacious')),
            quiet_hours_start TEXT,
            quiet_hours_end TEXT,
            notifications_enabled INTEGER NOT NULL DEFAULT 1,
            haptics_enabled INTEGER NOT NULL DEFAULT 0,
            store_conversations INTEGER NOT NULL DEFAULT 1,
            updated_at TEXT NOT NULL,
            FOREIGN KEY (profile_id) REFERENCES profiles(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS journeys (
            id TEXT PRIMARY KEY,
            profile_id TEXT NOT NULL,
            sector TEXT NOT NULL CHECK (sector IN ('health', 'government', 'everyday', 'general')),
            service_code TEXT NOT NULL,
            title TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'in_progress'
                CHECK (status IN ('in_progress', 'paused', 'completed', 'cancelled')),
            current_step INTEGER NOT NULL DEFAULT 0,
            idempotency_key TEXT UNIQUE,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            FOREIGN KEY (profile_id) REFERENCES profiles(id) ON DELETE CASCADE
        );
        CREATE INDEX IF NOT EXISTS idx_journeys_profile ON journeys(profile_id);

        CREATE TABLE IF NOT EXISTS journey_steps (
            id TEXT PRIMARY KEY,
            journey_id TEXT NOT NULL,
            step_index INTEGER NOT NULL,
            prompt TEXT NOT NULL,
            answer_text TEXT NOT NULL DEFAULT '',
            status TEXT NOT NULL DEFAULT 'pending'
                CHECK (status IN ('pending', 'completed', 'skipped')),
            updated_at TEXT NOT NULL,
            UNIQUE (journey_id, step_index),
            FOREIGN KEY (journey_id) REFERENCES journeys(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS documents (
            id TEXT PRIMARY KEY,
            profile_id TEXT NOT NULL,
            title TEXT NOT NULL,
            category TEXT NOT NULL DEFAULT 'General',
            status TEXT NOT NULL DEFAULT 'Required'
                CHECK (status IN ('Required', 'Added', 'Missing', 'Expired', 'Unclear', 'Needs Review')),
            required INTEGER NOT NULL DEFAULT 1,
            expiry_date TEXT,
            notes TEXT NOT NULL DEFAULT '',
            file_ref TEXT,
            mime_type TEXT,
            file_size_bytes INTEGER,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            FOREIGN KEY (profile_id) REFERENCES profiles(id) ON DELETE CASCADE
        );
        CREATE INDEX IF NOT EXISTS idx_documents_profile ON documents(profile_id);

        CREATE TABLE IF NOT EXISTS reminders (
            id TEXT PRIMARY KEY,
            profile_id TEXT NOT NULL,
            title TEXT NOT NULL,
            notes TEXT NOT NULL DEFAULT '',
            category TEXT NOT NULL DEFAULT 'general',
            due_at TEXT NOT NULL,
            repeat_rule TEXT NOT NULL DEFAULT 'none'
                CHECK (repeat_rule IN ('none', 'daily', 'weekly', 'monthly')),
            status TEXT NOT NULL DEFAULT 'pending'
                CHECK (status IN ('pending', 'completed', 'cancelled')),
            completed_at TEXT,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            FOREIGN KEY (profile_id) REFERENCES profiles(id) ON DELETE CASCADE
        );
        CREATE INDEX IF NOT EXISTS idx_reminders_profile ON reminders(profile_id);

        CREATE TABLE IF NOT EXISTS notifications (
            id TEXT PRIMARY KEY,
            profile_id TEXT NOT NULL,
            reminder_id TEXT,
            title TEXT NOT NULL,
            body TEXT NOT NULL,
            category TEXT NOT NULL DEFAULT 'general',
            delivery_state TEXT NOT NULL DEFAULT 'delivered'
                CHECK (delivery_state IN ('scheduled', 'requested', 'sent', 'delivered', 'read')),
            is_read INTEGER NOT NULL DEFAULT 0,
            archived INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL,
            FOREIGN KEY (profile_id) REFERENCES profiles(id) ON DELETE CASCADE,
            FOREIGN KEY (reminder_id) REFERENCES reminders(id) ON DELETE SET NULL
        );
        CREATE INDEX IF NOT EXISTS idx_notifications_profile ON notifications(profile_id);

        CREATE TABLE IF NOT EXISTS conversation_sessions (
            id TEXT PRIMARY KEY,
            profile_id TEXT NOT NULL,
            experience_theme TEXT NOT NULL DEFAULT 'everyday_life',
            language TEXT NOT NULL DEFAULT 'en',
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            FOREIGN KEY (profile_id) REFERENCES profiles(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS conversation_messages (
            id TEXT PRIMARY KEY,
            session_id TEXT NOT NULL,
            role TEXT NOT NULL CHECK (role IN ('user', 'assistant')),
            content TEXT NOT NULL,
            intent TEXT,
            source_ids_json TEXT NOT NULL DEFAULT '[]',
            provider_status TEXT,
            created_at TEXT NOT NULL,
            FOREIGN KEY (session_id) REFERENCES conversation_sessions(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS approved_sources (
            source_id TEXT PRIMARY KEY,
            issuer TEXT NOT NULL,
            title TEXT NOT NULL,
            jurisdiction TEXT NOT NULL,
            reference TEXT NOT NULL,
            version_date TEXT NOT NULL,
            last_checked TEXT NOT NULL,
            section TEXT NOT NULL,
            freshness TEXT NOT NULL,
            excerpt TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS evidence_reports (
            id TEXT PRIMARY KEY,
            profile_id TEXT NOT NULL,
            source_id TEXT NOT NULL,
            issue_note TEXT NOT NULL,
            created_at TEXT NOT NULL,
            FOREIGN KEY (profile_id) REFERENCES profiles(id) ON DELETE CASCADE,
            FOREIGN KEY (source_id) REFERENCES approved_sources(source_id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS consent_records (
            id TEXT PRIMARY KEY,
            profile_id TEXT NOT NULL,
            scope TEXT NOT NULL,
            granted INTEGER NOT NULL DEFAULT 0,
            updated_at TEXT NOT NULL,
            UNIQUE (profile_id, scope),
            FOREIGN KEY (profile_id) REFERENCES profiles(id) ON DELETE CASCADE
        );

        CREATE TABLE IF NOT EXISTS audit_events (
            id TEXT PRIMARY KEY,
            profile_id TEXT,
            event_type TEXT NOT NULL,
            domain TEXT NOT NULL,
            summary TEXT NOT NULL,
            created_at TEXT NOT NULL
        );
        """,
    ),
]


_SEED_SOURCES = [
    (
        "DEMO-GOV-001",
        "CivicSense Synthetic Service Pack (DEMO)",
        "Public Document & Income Certificate Readiness Checklist",
        "India / Local (Demo Pack — Not Official)",
        "local://packs/demo/gov-service-pack-v1",
        "2026-12-01",
        "2026-12-25",
        "Section 2.1 — Required Documents & Draft Review",
        "DEMO_PACK",
        "SERVICE PACK CONFIGURATION REQUIRED: Illustrative checklist only. Does not establish official eligibility or submit an application.",
    ),
    (
        "DEMO-HLT-001",
        "CivicSense Safety Reference (DEMO)",
        "Medication Reminder & Non-Diagnostic Guidance",
        "General Consumer Safety",
        "local://packs/demo/health-safety-v1",
        "2026-12-01",
        "2026-12-25",
        "Section 1 — User-Entered Schedules",
        "DEMO_PACK",
        "Medication reminders store user-entered or clinician-confirmed instructions only. No diagnosis or dose adjustment.",
    ),
    (
        "DEMO-HLT-002",
        "CivicSense Safety Reference (DEMO)",
        "Allergy Label Preflight Notice",
        "General Consumer Safety",
        "local://packs/demo/allergy-preflight-v1",
        "2026-12-01",
        "2026-12-25",
        "Section 3 — Uncertainty Handling",
        "DEMO_PACK",
        "Ingredient matching flags visible text matches only and never guarantees food safety.",
    ),
    (
        "DEMO-EVD-001",
        "CivicSense Everyday Pack (DEMO)",
        "Household Bill Tracking & Reminder Policy",
        "Local Offline Tool",
        "local://packs/demo/everyday-bills-v1",
        "2026-12-01",
        "2026-12-25",
        "Section 1 — Offline Tracking",
        "DEMO_PACK",
        "Bills tracked in CivicSense remain on-device unless backed up by the user. No payment processing without authorised integration.",
    ),
]


def run_migrations(db: DatabaseManager) -> list[str]:
    """Apply pending schema migrations atomically and seed approved source registry."""
    applied_now: list[str] = []
    with db.transaction() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS schema_migrations (
                version TEXT PRIMARY KEY,
                applied_at TEXT NOT NULL
            )
            """
        )
        existing = {
            row["version"]
            for row in conn.execute("SELECT version FROM schema_migrations").fetchall()
        }
        for version, sql in MIGRATIONS:
            if version in existing:
                continue
            conn.executescript(sql)
            conn.execute(
                "INSERT INTO schema_migrations (version, applied_at) VALUES (?, ?)",
                (version, utc_now_iso()),
            )
            applied_now.append(version)

        # Migration 002: upgrade legacy v2 audit_events table without dropping rows
        if "002_audit_events_profile_id" not in existing:
            cols = {row["name"] for row in conn.execute("PRAGMA table_info(audit_events)").fetchall()}
            if "profile_id" not in cols:
                conn.execute("ALTER TABLE audit_events ADD COLUMN profile_id TEXT")
            conn.execute(
                "INSERT INTO schema_migrations (version, applied_at) VALUES (?, ?)",
                ("002_audit_events_profile_id", utc_now_iso()),
            )
            applied_now.append("002_audit_events_profile_id")

        # Migration 003: real authentication tables (Argon2id users, hashed refresh sessions, one-time tokens)
        if "003_auth_tables" not in existing:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS users (
                    id TEXT PRIMARY KEY,
                    email TEXT NOT NULL UNIQUE COLLATE NOCASE,
                    display_name TEXT NOT NULL,
                    password_hash TEXT NOT NULL,
                    email_verified INTEGER NOT NULL DEFAULT 0,
                    account_status TEXT NOT NULL DEFAULT 'active'
                        CHECK (account_status IN ('active', 'disabled')),
                    privacy_policy_version TEXT NOT NULL DEFAULT '2026-12',
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                );
                CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);

                CREATE TABLE IF NOT EXISTS auth_sessions (
                    id TEXT PRIMARY KEY,
                    user_id TEXT NOT NULL,
                    refresh_token_hash TEXT NOT NULL UNIQUE,
                    remember_device INTEGER NOT NULL DEFAULT 0,
                    expires_at TEXT NOT NULL,
                    revoked_at TEXT,
                    created_at TEXT NOT NULL,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                );
                CREATE INDEX IF NOT EXISTS idx_auth_sessions_user ON auth_sessions(user_id);

                CREATE TABLE IF NOT EXISTS auth_one_time_tokens (
                    id TEXT PRIMARY KEY,
                    user_id TEXT NOT NULL,
                    purpose TEXT NOT NULL CHECK (purpose IN ('email_verify', 'password_reset')),
                    token_hash TEXT NOT NULL UNIQUE,
                    expires_at TEXT NOT NULL,
                    used_at TEXT,
                    created_at TEXT NOT NULL,
                    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
                );
                """
            )
            conn.execute(
                "INSERT INTO schema_migrations (version, applied_at) VALUES (?, ?)",
                ("003_auth_tables", utc_now_iso()),
            )
            applied_now.append("003_auth_tables")

        # Ensure default local profile & approved demo sources exist idempotently
        now = utc_now_iso()
        conn.execute(
            """
            INSERT OR IGNORE INTO profiles (id, display_name, is_child_profile, created_at, updated_at)
            VALUES ('local-default', 'Local Citizen', 0, ?, ?)
            """,
            (now, now),
        )
        conn.execute(
            """
            INSERT OR IGNORE INTO preferences (profile_id, updated_at)
            VALUES ('local-default', ?)
            """,
            (now,),
        )
        conn.executemany(
            """
            INSERT OR IGNORE INTO approved_sources
                (source_id, issuer, title, jurisdiction, reference, version_date, last_checked, section, freshness, excerpt)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            _SEED_SOURCES,
        )
    return applied_now

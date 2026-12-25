from __future__ import annotations

import json
import sqlite3
import uuid
from pathlib import Path
from typing import Any
from app.core.security import utc_now_iso


_SEED_DEVICES = [
    {"id": "dev-phone", "name": "Smartphone (Built-in)", "kind": "phone", "connection": "Connected", "permission": "Granted (Local)", "simulated": False},
    {"id": "dev-glasses", "name": "Assistive Glasses", "kind": "glasses", "connection": "Not Connected", "permission": "Not Requested", "simulated": True},
    {"id": "dev-band", "name": "Wellness Wristband", "kind": "wristband", "connection": "Demo Mode", "permission": "Demo Only", "simulated": True},
    {"id": "dev-ring", "name": "Smart Ring", "kind": "ring", "connection": "Not Connected", "permission": "Not Requested", "simulated": True},
    {"id": "dev-earbuds", "name": "Audio Earbuds", "kind": "earbuds", "connection": "Not Connected", "permission": "Not Requested", "simulated": True},
    {"id": "dev-eeg", "name": "Research EEG Headband (Simulation)", "kind": "eeg_research", "connection": "Simulation", "permission": "Research Demo Only", "simulated": True},
]

_SEED_SERVICES = [
    {
        "id": "svc-income-cert",
        "title": "Income Certificate Preparation (DEMO)",
        "category": "Certificates",
        "jurisdiction": "District Office (Synthetic Demo Pack)",
        "status": "Demo",
        "source_id": "DEMO-GOV-001",
        "required_docs": ["Identity Proof", "Address Proof", "Income Declaration Draft"],
        "summary": "SERVICE PACK CONFIGURATION REQUIRED. Synthetic workflow showing how document readiness works locally.",
    },
    {
        "id": "svc-senior-welfare",
        "title": "Welfare Pension Document Checklist (DEMO)",
        "category": "Social Support",
        "jurisdiction": "State Portal (Synthetic Demo Pack)",
        "status": "Requires Authorisation",
        "source_id": "DEMO-GOV-001",
        "required_docs": ["Identity Proof", "Bank Passbook Copy", "Age Document"],
        "summary": "Potential-match guide only — never an official eligibility determination or portal submission.",
    },
]


class LocalDomainStore:
    """Domain-separated SQLite persistence store for local dev & offline sync."""

    def __init__(self, db_path: str = "civicsense_local.db") -> None:
        self.db_path = db_path
        self._mem_conn: sqlite3.Connection | None = None
        if db_path == ":memory:":
            self._mem_conn = sqlite3.connect(":memory:", check_same_thread=False)
            self._mem_conn.row_factory = sqlite3.Row
        else:
            Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        self._init_schema()

    def _connect(self) -> sqlite3.Connection:
        if self._mem_conn is not None:
            return self._mem_conn
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_schema(self) -> None:
        with self._connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS domain_records (
                    id TEXT PRIMARY KEY,
                    domain TEXT NOT NULL,
                    payload_json TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                );
                CREATE INDEX IF NOT EXISTS idx_domain_records_domain ON domain_records(domain);

                CREATE TABLE IF NOT EXISTS audit_events (
                    id TEXT PRIMARY KEY,
                    event_type TEXT NOT NULL,
                    domain TEXT NOT NULL,
                    summary TEXT NOT NULL,
                    created_at TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS idempotency_keys (
                    key TEXT PRIMARY KEY,
                    created_at TEXT NOT NULL
                );
                """
            )
            if not self._list_with_conn(conn, "devices"):
                for d in _SEED_DEVICES:
                    self._upsert_with_conn(conn, "devices", d["id"], d)
            if not self._list_with_conn(conn, "notifications"):
                self._upsert_with_conn(
                    conn,
                    "notifications",
                    "notif-welcome",
                    {
                        "id": "notif-welcome",
                        "title": "CivicSense Access ready (Demo Mode)",
                        "body": "No external AI API key is configured. Deterministic DemoProvider is active.",
                        "category": "system",
                        "delivery_state": "delivered",
                        "read": False,
                    },
                )

    @staticmethod
    def _list_with_conn(conn: sqlite3.Connection, domain: str) -> list[dict[str, Any]]:
        rows = conn.execute(
            "SELECT id, payload_json, created_at, updated_at FROM domain_records WHERE domain = ? ORDER BY updated_at DESC",
            (domain,),
        ).fetchall()
        result: list[dict[str, Any]] = []
        for r in rows:
            item = json.loads(r["payload_json"])
            item.setdefault("id", r["id"])
            item.setdefault("created_at", r["created_at"])
            item.setdefault("updated_at", r["updated_at"])
            result.append(item)
        return result

    @staticmethod
    def _upsert_with_conn(conn: sqlite3.Connection, domain: str, rec_id: str, payload: dict[str, Any]) -> dict[str, Any]:
        now = utc_now_iso()
        data = dict(payload)
        data["id"] = rec_id
        conn.execute(
            """
            INSERT INTO domain_records (id, domain, payload_json, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET payload_json = excluded.payload_json, updated_at = excluded.updated_at
            """,
            (rec_id, domain, json.dumps(data), now, now),
        )
        data["updated_at"] = now
        return data

    def list_records(self, domain: str) -> list[dict[str, Any]]:
        with self._connect() as conn:
            return self._list_with_conn(conn, domain)

    def create_record(self, domain: str, payload: dict[str, Any], idempotency_key: str | None = None) -> dict[str, Any]:
        rec_id = payload.get("id") or f"{domain[:3]}-{uuid.uuid4().hex[:8]}"
        with self._connect() as conn:
            if idempotency_key:
                existing = conn.execute("SELECT key FROM idempotency_keys WHERE key = ?", (idempotency_key,)).fetchone()
                if existing:
                    raise ValueError("Duplicate submission prevented by idempotency guard.")
                conn.execute("INSERT INTO idempotency_keys (key, created_at) VALUES (?, ?)", (idempotency_key, utc_now_iso()))
            saved = self._upsert_with_conn(conn, domain, rec_id, payload)
            self._audit_with_conn(conn, "record_created", domain, f"Created record {rec_id}")
            return saved

    def update_record(self, domain: str, rec_id: str, patch: dict[str, Any]) -> dict[str, Any] | None:
        with self._connect() as conn:
            row = conn.execute(
                "SELECT payload_json FROM domain_records WHERE domain = ? AND id = ?",
                (domain, rec_id),
            ).fetchone()
            if not row:
                return None
            current = json.loads(row["payload_json"])
            current.update(patch)
            saved = self._upsert_with_conn(conn, domain, rec_id, current)
            self._audit_with_conn(conn, "record_updated", domain, f"Updated record {rec_id}")
            return saved

    def delete_record(self, domain: str, rec_id: str) -> bool:
        with self._connect() as conn:
            cur = conn.execute("DELETE FROM domain_records WHERE domain = ? AND id = ?", (domain, rec_id))
            if cur.rowcount > 0:
                self._audit_with_conn(conn, "record_deleted", domain, f"Deleted record {rec_id}")
                return True
            return False

    def delete_all_user_data(self) -> int:
        with self._connect() as conn:
            cur = conn.execute("DELETE FROM domain_records WHERE domain != 'devices'")
            conn.execute("DELETE FROM idempotency_keys")
            self._audit_with_conn(conn, "data_wiped", "privacy", "User deleted all local domain records")
            return cur.rowcount

    def export_all(self) -> dict[str, Any]:
        domains = ["health_medications", "health_appointments", "health_allergies", "everyday_bills", "everyday_tasks", "everyday_objects", "documents", "journeys", "notifications", "consent", "profile", "devices"]
        return {
            "exported_at": utc_now_iso(),
            "notice": "Local export only — verify before sharing.",
            "domains": {d: self.list_records(d) for d in domains},
        }

    def list_audit(self) -> list[dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute("SELECT id, event_type, domain, summary, created_at FROM audit_events ORDER BY created_at DESC LIMIT 100").fetchall()
            return [dict(r) for r in rows]

    @staticmethod
    def _audit_with_conn(conn: sqlite3.Connection, event_type: str, domain: str, summary: str) -> None:
        conn.execute(
            "INSERT INTO audit_events (id, event_type, domain, summary, created_at) VALUES (?, ?, ?, ?, ?)",
            (f"aud-{uuid.uuid4().hex[:8]}", event_type, domain, summary, utc_now_iso()),
        )

    @staticmethod
    def demo_gov_services() -> list[dict[str, Any]]:
        return list(_SEED_SERVICES)

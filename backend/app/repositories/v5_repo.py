from __future__ import annotations

import json
import uuid
from typing import Any

from app.core.security import utc_now_iso
from app.db.database import DatabaseManager


def _row_to_dict(row: Any) -> dict[str, Any]:
    return dict(row) if row is not None else {}


class V5Repository:
    """Normalized relational SQLite repository with strict profile ownership & transactions."""

    def __init__(self, db: DatabaseManager) -> None:
        self.db = db

    def ensure_profile(self, profile_id: str, display_name: str = "Local Citizen") -> dict[str, Any]:
        now = utc_now_iso()
        with self.db.transaction() as conn:
            conn.execute(
                "INSERT OR IGNORE INTO profiles (id, display_name, is_child_profile, created_at, updated_at) VALUES (?, ?, 0, ?, ?)",
                (profile_id, display_name, now, now),
            )
            conn.execute(
                "INSERT OR IGNORE INTO preferences (profile_id, updated_at) VALUES (?, ?)",
                (profile_id, now),
            )
            row = conn.execute("SELECT * FROM profiles WHERE id = ?", (profile_id,)).fetchone()
            return _row_to_dict(row)

    def db_health(self) -> dict[str, Any]:
        with self.db.transaction() as conn:
            versions = [r["version"] for r in conn.execute("SELECT version FROM schema_migrations ORDER BY version").fetchall()]
            tables = [
                "profiles", "preferences", "journeys", "journey_steps", "documents",
                "reminders", "notifications", "conversation_sessions", "conversation_messages",
                "approved_sources", "evidence_reports", "consent_records", "audit_events",
            ]
            counts = {t: conn.execute(f"SELECT COUNT(*) AS c FROM {t}").fetchone()["c"] for t in tables}
            return {
                "status": "ok",
                "db_path": self.db.db_path,
                "schema_versions": versions,
                "table_counts": counts,
            }

    # --- Preferences & Accessibility ---
    def get_preferences(self, profile_id: str) -> dict[str, Any]:
        self.ensure_profile(profile_id)
        with self.db.transaction() as conn:
            row = conn.execute("SELECT * FROM preferences WHERE profile_id = ?", (profile_id,)).fetchone()
            data = _row_to_dict(row)
            for k in ("reduced_motion", "reduced_transparency", "simple_language", "notifications_enabled", "haptics_enabled", "store_conversations"):
                if k in data:
                    data[k] = bool(data[k])
            return data

    def update_preferences(self, profile_id: str, patch: dict[str, Any]) -> dict[str, Any]:
        self.ensure_profile(profile_id)
        allowed = {
            "experience_theme", "language", "appearance", "surface_mode", "font_scale",
            "reduced_motion", "reduced_transparency", "simple_language", "card_density",
            "quiet_hours_start", "quiet_hours_end", "notifications_enabled", "haptics_enabled",
            "store_conversations",
        }
        updates = {k: int(v) if isinstance(v, bool) else v for k, v in patch.items() if k in allowed and v is not None}
        if not updates:
            return self.get_preferences(profile_id)
        updates["updated_at"] = utc_now_iso()
        cols = ", ".join(f"{k} = ?" for k in updates)
        with self.db.transaction() as conn:
            conn.execute(f"UPDATE preferences SET {cols} WHERE profile_id = ?", [*updates.values(), profile_id])
            self._audit(conn, profile_id, "preferences_updated", "preferences", f"Updated keys: {', '.join(k for k in updates if k != 'updated_at')}")
        return self.get_preferences(profile_id)

    # --- Journeys & Steps (atomic multi-table transactions) ---
    def create_journey(self, profile_id: str, sector: str, service_code: str, title: str, steps: list[str], idempotency_key: str | None = None) -> dict[str, Any]:
        self.ensure_profile(profile_id)
        jid = f"jrn-{uuid.uuid4().hex[:8]}"
        now = utc_now_iso()
        with self.db.transaction() as conn:
            if idempotency_key:
                dup = conn.execute("SELECT id FROM journeys WHERE idempotency_key = ?", (idempotency_key,)).fetchone()
                if dup:
                    raise ValueError("Duplicate journey submission prevented.")
            conn.execute(
                """
                INSERT INTO journeys (id, profile_id, sector, service_code, title, status, current_step, idempotency_key, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, 'in_progress', 0, ?, ?, ?)
                """,
                (jid, profile_id, sector, service_code, title, idempotency_key, now, now),
            )
            for idx, prompt in enumerate(steps):
                conn.execute(
                    """
                    INSERT INTO journey_steps (id, journey_id, step_index, prompt, answer_text, status, updated_at)
                    VALUES (?, ?, ?, ?, '', 'pending', ?)
                    """,
                    (f"stp-{uuid.uuid4().hex[:8]}", jid, idx, prompt, now),
                )
            self._audit(conn, profile_id, "journey_created", "journeys", f"Created journey {jid} ({service_code})")
        return self.get_journey(profile_id, jid) or {}

    def list_journeys(self, profile_id: str, status: str | None = None) -> list[dict[str, Any]]:
        self.ensure_profile(profile_id)
        with self.db.transaction() as conn:
            if status:
                rows = conn.execute("SELECT * FROM journeys WHERE profile_id = ? AND status = ? ORDER BY updated_at DESC", (profile_id, status)).fetchall()
            else:
                rows = conn.execute("SELECT * FROM journeys WHERE profile_id = ? ORDER BY updated_at DESC", (profile_id,)).fetchall()
            out = []
            for r in rows:
                j = _row_to_dict(r)
                j["steps"] = [_row_to_dict(s) for s in conn.execute("SELECT * FROM journey_steps WHERE journey_id = ? ORDER BY step_index", (j["id"],)).fetchall()]
                out.append(j)
            return out

    def get_journey(self, profile_id: str, journey_id: str) -> dict[str, Any] | None:
        with self.db.transaction() as conn:
            row = conn.execute("SELECT * FROM journeys WHERE id = ? AND profile_id = ?", (journey_id, profile_id)).fetchone()
            if not row:
                return None
            j = _row_to_dict(row)
            j["steps"] = [_row_to_dict(s) for s in conn.execute("SELECT * FROM journey_steps WHERE journey_id = ? ORDER BY step_index", (journey_id,)).fetchall()]
            return j

    def save_journey_step(self, profile_id: str, journey_id: str, step_index: int, answer_text: str, status: str = "completed") -> dict[str, Any] | None:
        now = utc_now_iso()
        with self.db.transaction() as conn:
            jrow = conn.execute("SELECT id FROM journeys WHERE id = ? AND profile_id = ?", (journey_id, profile_id)).fetchone()
            if not jrow:
                return None
            cur = conn.execute(
                "UPDATE journey_steps SET answer_text = ?, status = ?, updated_at = ? WHERE journey_id = ? AND step_index = ?",
                (answer_text, status, now, journey_id, step_index),
            )
            if cur.rowcount == 0:
                return None
            conn.execute("UPDATE journeys SET current_step = ?, updated_at = ? WHERE id = ?", (step_index + 1, now, journey_id))
            self._audit(conn, profile_id, "journey_step_saved", "journeys", f"Journey {journey_id} step {step_index} -> {status}")
        return self.get_journey(profile_id, journey_id)

    def update_journey_status(self, profile_id: str, journey_id: str, new_status: str) -> dict[str, Any] | None:
        now = utc_now_iso()
        with self.db.transaction() as conn:
            cur = conn.execute("UPDATE journeys SET status = ?, updated_at = ? WHERE id = ? AND profile_id = ?", (new_status, now, journey_id, profile_id))
            if cur.rowcount == 0:
                return None
            if new_status == "completed":
                conn.execute(
                    "INSERT INTO notifications (id, profile_id, title, body, category, delivery_state, is_read, archived, created_at) VALUES (?, ?, ?, ?, 'journeys', 'delivered', 0, 0, ?)",
                    (f"ntf-{uuid.uuid4().hex[:8]}", profile_id, "Journey Completed", f"Saved draft journey {journey_id} marked complete locally.", now),
                )
            self._audit(conn, profile_id, "journey_status", "journeys", f"Journey {journey_id} -> {new_status}")
        return self.get_journey(profile_id, journey_id)

    def delete_journey(self, profile_id: str, journey_id: str) -> bool:
        with self.db.transaction() as conn:
            cur = conn.execute("DELETE FROM journeys WHERE id = ? AND profile_id = ?", (journey_id, profile_id))
            if cur.rowcount > 0:
                self._audit(conn, profile_id, "journey_deleted", "journeys", f"Deleted journey {journey_id}")
                return True
            return False

    # --- Documents & Readiness ---
    def create_document(self, profile_id: str, data: dict[str, Any]) -> dict[str, Any]:
        self.ensure_profile(profile_id)
        doc_id = f"doc-{uuid.uuid4().hex[:8]}"
        now = utc_now_iso()
        with self.db.transaction() as conn:
            conn.execute(
                """
                INSERT INTO documents (id, profile_id, title, category, status, required, expiry_date, notes, file_ref, mime_type, file_size_bytes, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    doc_id, profile_id, data["title"], data.get("category", "General"),
                    data.get("status", "Required"), int(bool(data.get("required", True))),
                    data.get("expiry_date"), data.get("notes", ""), data.get("file_ref"),
                    data.get("mime_type"), data.get("file_size_bytes"), now, now,
                ),
            )
            self._audit(conn, profile_id, "document_created", "documents", f"Created document {doc_id}")
            row = conn.execute("SELECT * FROM documents WHERE id = ?", (doc_id,)).fetchone()
            out = _row_to_dict(row)
            out["required"] = bool(out["required"])
            return out

    def list_documents(self, profile_id: str, search: str = "", category: str = "") -> list[dict[str, Any]]:
        self.ensure_profile(profile_id)
        sql = "SELECT * FROM documents WHERE profile_id = ?"
        params: list[Any] = [profile_id]
        if search:
            sql += " AND (LOWER(title) LIKE ? OR LOWER(notes) LIKE ?)"
            q = f"%{search.lower()}%"
            params.extend([q, q])
        if category:
            sql += " AND category = ?"
            params.append(category)
        sql += " ORDER BY updated_at DESC"
        with self.db.transaction() as conn:
            rows = conn.execute(sql, params).fetchall()
            out = []
            for r in rows:
                d = _row_to_dict(r)
                d["required"] = bool(d["required"])
                out.append(d)
            return out

    def get_document(self, profile_id: str, doc_id: str) -> dict[str, Any] | None:
        with self.db.transaction() as conn:
            row = conn.execute("SELECT * FROM documents WHERE id = ? AND profile_id = ?", (doc_id, profile_id)).fetchone()
            if not row:
                return None
            d = _row_to_dict(row)
            d["required"] = bool(d["required"])
            return d

    def update_document(self, profile_id: str, doc_id: str, patch: dict[str, Any]) -> dict[str, Any] | None:
        allowed = {"title", "category", "status", "required", "expiry_date", "notes"}
        updates = {k: int(v) if isinstance(v, bool) else v for k, v in patch.items() if k in allowed and v is not None}
        if not updates:
            return self.get_document(profile_id, doc_id)
        updates["updated_at"] = utc_now_iso()
        cols = ", ".join(f"{k} = ?" for k in updates)
        with self.db.transaction() as conn:
            cur = conn.execute(f"UPDATE documents SET {cols} WHERE id = ? AND profile_id = ?", [*updates.values(), doc_id, profile_id])
            if cur.rowcount == 0:
                return None
            self._audit(conn, profile_id, "document_updated", "documents", f"Updated document {doc_id}")
        return self.get_document(profile_id, doc_id)

    def delete_document(self, profile_id: str, doc_id: str) -> bool:
        with self.db.transaction() as conn:
            cur = conn.execute("DELETE FROM documents WHERE id = ? AND profile_id = ?", (doc_id, profile_id))
            if cur.rowcount > 0:
                self._audit(conn, profile_id, "document_deleted", "documents", f"Deleted document {doc_id}")
                return True
            return False

    # --- Reminders & Notifications (transactional completion) ---
    def create_reminder(self, profile_id: str, data: dict[str, Any]) -> dict[str, Any]:
        self.ensure_profile(profile_id)
        rid = f"rem-{uuid.uuid4().hex[:8]}"
        now = utc_now_iso()
        with self.db.transaction() as conn:
            conn.execute(
                """
                INSERT INTO reminders (id, profile_id, title, notes, category, due_at, repeat_rule, status, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, 'pending', ?, ?)
                """,
                (rid, profile_id, data["title"], data.get("notes", ""), data.get("category", "general"), data["due_at"], data.get("repeat_rule", "none"), now, now),
            )
            self._audit(conn, profile_id, "reminder_created", "reminders", f"Created reminder {rid}")
            return _row_to_dict(conn.execute("SELECT * FROM reminders WHERE id = ?", (rid,)).fetchone())

    def list_reminders(self, profile_id: str, status: str | None = None) -> list[dict[str, Any]]:
        self.ensure_profile(profile_id)
        with self.db.transaction() as conn:
            if status:
                rows = conn.execute("SELECT * FROM reminders WHERE profile_id = ? AND status = ? ORDER BY due_at ASC", (profile_id, status)).fetchall()
            else:
                rows = conn.execute("SELECT * FROM reminders WHERE profile_id = ? ORDER BY due_at ASC", (profile_id,)).fetchall()
            return [_row_to_dict(r) for r in rows]

    def update_reminder(self, profile_id: str, rem_id: str, patch: dict[str, Any]) -> dict[str, Any] | None:
        allowed = {"title", "notes", "category", "due_at", "repeat_rule", "status"}
        updates = {k: v for k, v in patch.items() if k in allowed and v is not None}
        if not updates:
            with self.db.transaction() as conn:
                row = conn.execute("SELECT * FROM reminders WHERE id = ? AND profile_id = ?", (rem_id, profile_id)).fetchone()
                return _row_to_dict(row) if row else None
        updates["updated_at"] = utc_now_iso()
        cols = ", ".join(f"{k} = ?" for k in updates)
        with self.db.transaction() as conn:
            cur = conn.execute(f"UPDATE reminders SET {cols} WHERE id = ? AND profile_id = ?", [*updates.values(), rem_id, profile_id])
            if cur.rowcount == 0:
                return None
            return _row_to_dict(conn.execute("SELECT * FROM reminders WHERE id = ?", (rem_id,)).fetchone())

    def complete_reminder(self, profile_id: str, rem_id: str) -> dict[str, Any] | None:
        now = utc_now_iso()
        with self.db.transaction() as conn:
            row = conn.execute("SELECT * FROM reminders WHERE id = ? AND profile_id = ?", (rem_id, profile_id)).fetchone()
            if not row:
                return None
            conn.execute("UPDATE reminders SET status = 'completed', completed_at = ?, updated_at = ? WHERE id = ?", (now, now, rem_id))
            notif_id = f"ntf-{uuid.uuid4().hex[:8]}"
            conn.execute(
                "INSERT INTO notifications (id, profile_id, reminder_id, title, body, category, delivery_state, is_read, archived, created_at) VALUES (?, ?, ?, ?, ?, 'reminders', 'delivered', 0, 0, ?)",
                (notif_id, profile_id, rem_id, f"Completed: {row['title']}", "Reminder marked completed locally.", now),
            )
            self._audit(conn, profile_id, "reminder_completed", "reminders", f"Completed {rem_id} + notification {notif_id}")
            return _row_to_dict(conn.execute("SELECT * FROM reminders WHERE id = ?", (rem_id,)).fetchone())

    def delete_reminder(self, profile_id: str, rem_id: str) -> bool:
        with self.db.transaction() as conn:
            cur = conn.execute("DELETE FROM reminders WHERE id = ? AND profile_id = ?", (rem_id, profile_id))
            return cur.rowcount > 0

    def create_notification(self, profile_id: str, title: str, body: str, category: str = "general", reminder_id: str | None = None) -> dict[str, Any]:
        self.ensure_profile(profile_id)
        nid = f"ntf-{uuid.uuid4().hex[:8]}"
        now = utc_now_iso()
        with self.db.transaction() as conn:
            conn.execute(
                "INSERT INTO notifications (id, profile_id, reminder_id, title, body, category, delivery_state, is_read, archived, created_at) VALUES (?, ?, ?, ?, ?, ?, 'delivered', 0, 0, ?)",
                (nid, profile_id, reminder_id, title, body, category, now),
            )
            row = conn.execute("SELECT * FROM notifications WHERE id = ?", (nid,)).fetchone()
            d = _row_to_dict(row)
            d["is_read"] = bool(d["is_read"])
            d["archived"] = bool(d["archived"])
            return d

    def list_notifications(self, profile_id: str) -> dict[str, Any]:
        self.ensure_profile(profile_id)
        with self.db.transaction() as conn:
            rows = conn.execute("SELECT * FROM notifications WHERE profile_id = ? AND archived = 0 ORDER BY created_at DESC", (profile_id,)).fetchall()
            items = []
            unread = 0
            for r in rows:
                d = _row_to_dict(r)
                d["is_read"] = bool(d["is_read"])
                d["archived"] = bool(d["archived"])
                if not d["is_read"]:
                    unread += 1
                items.append(d)
            return {"items": items, "unread_count": unread}

    def mark_notification_read(self, profile_id: str, notif_id: str) -> bool:
        with self.db.transaction() as conn:
            cur = conn.execute("UPDATE notifications SET is_read = 1, delivery_state = 'read' WHERE id = ? AND profile_id = ?", (notif_id, profile_id))
            return cur.rowcount > 0

    def mark_all_notifications_read(self, profile_id: str) -> int:
        with self.db.transaction() as conn:
            cur = conn.execute("UPDATE notifications SET is_read = 1, delivery_state = 'read' WHERE profile_id = ? AND is_read = 0", (profile_id,))
            return cur.rowcount

    def delete_notification(self, profile_id: str, notif_id: str) -> bool:
        with self.db.transaction() as conn:
            cur = conn.execute("DELETE FROM notifications WHERE id = ? AND profile_id = ?", (notif_id, profile_id))
            return cur.rowcount > 0

    # --- Communication Sessions & Messages ---
    def create_session(self, profile_id: str, experience_theme: str, language: str) -> dict[str, Any]:
        self.ensure_profile(profile_id)
        sid = f"ses-{uuid.uuid4().hex[:8]}"
        now = utc_now_iso()
        with self.db.transaction() as conn:
            conn.execute(
                "INSERT INTO conversation_sessions (id, profile_id, experience_theme, language, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?)",
                (sid, profile_id, experience_theme, language, now, now),
            )
            return _row_to_dict(conn.execute("SELECT * FROM conversation_sessions WHERE id = ?", (sid,)).fetchone())

    def append_message(self, profile_id: str, session_id: str, role: str, content: str, intent: str | None = None, source_ids: list[str] | None = None, provider_status: str | None = None) -> dict[str, Any] | None:
        now = utc_now_iso()
        with self.db.transaction() as conn:
            exists = conn.execute("SELECT id FROM conversation_sessions WHERE id = ? AND profile_id = ?", (session_id, profile_id)).fetchone()
            if not exists:
                return None
            mid = f"msg-{uuid.uuid4().hex[:8]}"
            conn.execute(
                "INSERT INTO conversation_messages (id, session_id, role, content, intent, source_ids_json, provider_status, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (mid, session_id, role, content, intent, json.dumps(source_ids or []), provider_status, now),
            )
            conn.execute("UPDATE conversation_sessions SET updated_at = ? WHERE id = ?", (now, session_id))
            d = _row_to_dict(conn.execute("SELECT * FROM conversation_messages WHERE id = ?", (mid,)).fetchone())
            d["source_ids"] = json.loads(d.pop("source_ids_json"))
            return d

    def list_sessions(self, profile_id: str) -> list[dict[str, Any]]:
        self.ensure_profile(profile_id)
        with self.db.transaction() as conn:
            return [_row_to_dict(r) for r in conn.execute("SELECT * FROM conversation_sessions WHERE profile_id = ? ORDER BY updated_at DESC", (profile_id,)).fetchall()]

    def list_messages(self, profile_id: str, session_id: str) -> list[dict[str, Any]] | None:
        with self.db.transaction() as conn:
            own = conn.execute("SELECT id FROM conversation_sessions WHERE id = ? AND profile_id = ?", (session_id, profile_id)).fetchone()
            if not own:
                return None
            rows = conn.execute("SELECT * FROM conversation_messages WHERE session_id = ? ORDER BY created_at ASC", (session_id,)).fetchall()
            out = []
            for r in rows:
                d = _row_to_dict(r)
                d["source_ids"] = json.loads(d.pop("source_ids_json"))
                out.append(d)
            return out

    def delete_session(self, profile_id: str, session_id: str) -> bool:
        with self.db.transaction() as conn:
            cur = conn.execute("DELETE FROM conversation_sessions WHERE id = ? AND profile_id = ?", (session_id, profile_id))
            return cur.rowcount > 0

    # --- Approved Evidence Sources & Issue Reporting ---
    def search_sources(self, q: str = "") -> list[dict[str, Any]]:
        with self.db.transaction() as conn:
            if not q.strip():
                rows = conn.execute("SELECT * FROM approved_sources ORDER BY source_id").fetchall()
            else:
                pat = f"%{q.strip().lower()}%"
                rows = conn.execute(
                    "SELECT * FROM approved_sources WHERE LOWER(source_id) LIKE ? OR LOWER(title) LIKE ? OR LOWER(excerpt) LIKE ? ORDER BY source_id",
                    (pat, pat, pat),
                ).fetchall()
            return [_row_to_dict(r) for r in rows]

    def get_source(self, source_id: str) -> dict[str, Any] | None:
        with self.db.transaction() as conn:
            row = conn.execute("SELECT * FROM approved_sources WHERE source_id = ?", (source_id,)).fetchone()
            return _row_to_dict(row) if row else None

    def report_source_issue(self, profile_id: str, source_id: str, issue_note: str) -> dict[str, Any] | None:
        self.ensure_profile(profile_id)
        with self.db.transaction() as conn:
            if not conn.execute("SELECT source_id FROM approved_sources WHERE source_id = ?", (source_id,)).fetchone():
                return None
            rep_id = f"rep-{uuid.uuid4().hex[:8]}"
            now = utc_now_iso()
            conn.execute(
                "INSERT INTO evidence_reports (id, profile_id, source_id, issue_note, created_at) VALUES (?, ?, ?, ?, ?)",
                (rep_id, profile_id, source_id, issue_note, now),
            )
            self._audit(conn, profile_id, "evidence_reported", "evidence", f"Reported issue on {source_id}")
            return _row_to_dict(conn.execute("SELECT * FROM evidence_reports WHERE id = ?", (rep_id,)).fetchone())

    # --- Real DB-Driven Dashboard Metrics ---
    def dashboard_summary(self, profile_id: str) -> dict[str, Any]:
        self.ensure_profile(profile_id)
        with self.db.transaction() as conn:
            pending_journeys = conn.execute("SELECT COUNT(*) AS c FROM journeys WHERE profile_id = ? AND status = 'in_progress'", (profile_id,)).fetchone()["c"]
            completed_journeys = conn.execute("SELECT COUNT(*) AS c FROM journeys WHERE profile_id = ? AND status = 'completed'", (profile_id,)).fetchone()["c"]
            doc_rows = conn.execute("SELECT status, required FROM documents WHERE profile_id = ?", (profile_id,)).fetchall()
            req_docs = [d for d in doc_rows if d["required"]]
            added = sum(1 for d in req_docs if d["status"] == "Added")
            missing = sum(1 for d in req_docs if d["status"] in {"Missing", "Required"})
            review = sum(1 for d in req_docs if d["status"] in {"Unclear", "Needs Review", "Expired"})
            readiness_pct = round((added / len(req_docs)) * 100) if req_docs else 0
            pending_reminders = conn.execute("SELECT COUNT(*) AS c FROM reminders WHERE profile_id = ? AND status = 'pending'", (profile_id,)).fetchone()["c"]
            completed_reminders = conn.execute("SELECT COUNT(*) AS c FROM reminders WHERE profile_id = ? AND status = 'completed'", (profile_id,)).fetchone()["c"]
            unread_notifications = conn.execute("SELECT COUNT(*) AS c FROM notifications WHERE profile_id = ? AND archived = 0 AND is_read = 0", (profile_id,)).fetchone()["c"]
            recent = [_row_to_dict(r) for r in conn.execute("SELECT event_type, domain, summary, created_at FROM audit_events WHERE profile_id = ? ORDER BY created_at DESC LIMIT 8", (profile_id,)).fetchall()]
            return {
                "data_origin": "LIVE_SQLITE_DATABASE",
                "journeys": {"pending": pending_journeys, "completed": completed_journeys},
                "documents": {"total": len(doc_rows), "required": len(req_docs), "added": added, "missing": missing, "review": review, "readiness_percent": readiness_pct},
                "reminders": {"pending": pending_reminders, "completed": completed_reminders},
                "notifications": {"unread": unread_notifications},
                "recent_activity": recent,
            }

    @staticmethod
    def _audit(conn: Any, profile_id: str, event_type: str, domain: str, summary: str) -> None:
        conn.execute(
            "INSERT INTO audit_events (id, profile_id, event_type, domain, summary, created_at) VALUES (?, ?, ?, ?, ?, ?)",
            (f"aud-{uuid.uuid4().hex[:8]}", profile_id, event_type, domain, summary, utc_now_iso()),
        )

from __future__ import annotations

import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

from app.core.config import get_settings


def resolve_db_path(database_url: str | None = None) -> str:
    url = database_url or get_settings().database_url
    if url.startswith("sqlite:///"):
        raw = url[len("sqlite:///"):]
        if raw == ":memory:":
            return ":memory:"
        return str(Path(raw).resolve())
    return str(Path("civicsense_local.db").resolve())


class DatabaseManager:
    """Manages SQLite connections, WAL mode, foreign keys, and atomic transactions."""

    def __init__(self, db_path: str | None = None) -> None:
        self.db_path = db_path if db_path is not None else resolve_db_path()
        self._mem_conn: sqlite3.Connection | None = None
        if self.db_path == ":memory:":
            self._mem_conn = sqlite3.connect(":memory:", check_same_thread=False)
            self._configure(self._mem_conn)
        else:
            Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)

    @staticmethod
    def _configure(conn: sqlite3.Connection) -> None:
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON;")
        try:
            conn.execute("PRAGMA journal_mode = WAL;")
        except sqlite3.OperationalError:
            pass

    def connect(self) -> sqlite3.Connection:
        if self._mem_conn is not None:
            return self._mem_conn
        conn = sqlite3.connect(self.db_path, timeout=15.0)
        self._configure(conn)
        return conn

    @contextmanager
    def transaction(self) -> Iterator[sqlite3.Connection]:
        conn = self.connect()
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            if self._mem_conn is None:
                conn.close()

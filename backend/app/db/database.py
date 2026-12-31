from __future__ import annotations

import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Any, Iterable, Iterator, Sequence

from app.core.config import get_settings


def _is_postgres_url(url: str) -> bool:
    u = (url or "").strip().lower()
    return u.startswith("postgresql://") or u.startswith("postgres://")


def _normalize_postgres_url(url: str) -> str:
    clean = url.strip()
    if clean.startswith("postgres://"):
        clean = "postgresql://" + clean[len("postgres://"):]
    return clean


def _translate_placeholders(sql: str, dialect: str) -> str:
    """Convert `?` parameter markers to `%s` for PostgreSQL while skipping quoted literals."""
    if dialect != "postgres" or "?" not in sql:
        return sql
    out: list[str] = []
    in_single = False
    i = 0
    n = len(sql)
    while i < n:
        ch = sql[i]
        if ch == "'":
            out.append(ch)
            if in_single and i + 1 < n and sql[i + 1] == "'":
                out.append("'")
                i += 2
                continue
            in_single = not in_single
        elif ch == "?" and not in_single:
            out.append("%s")
        elif ch == "%":
            out.append("%%")
        else:
            out.append(ch)
        i += 1
    return "".join(out)


def _split_sql_script(script: str) -> list[str]:
    """Split a multi-statement SQL script safely outside single-quoted literals."""
    statements: list[str] = []
    buf: list[str] = []
    in_single = False
    i = 0
    n = len(script)
    while i < n:
        ch = script[i]
        if ch == "'":
            buf.append(ch)
            if in_single and i + 1 < n and script[i + 1] == "'":
                buf.append("'")
                i += 2
                continue
            in_single = not in_single
        elif ch == ";" and not in_single:
            stmt = "".join(buf).strip()
            if stmt:
                statements.append(stmt)
            buf = []
        else:
            buf.append(ch)
        i += 1
    tail = "".join(buf).strip()
    if tail:
        statements.append(tail)
    return statements


def resolve_db_config(database_url: str | None = None) -> tuple[str, str]:
    """Return `(dialect, target)` where dialect is `'sqlite'` or `'postgres'`.

    Never silently falls back to SQLite for non-SQLite URLs or unconfigured production.
    """
    settings = get_settings()
    env_url = os.getenv("DATABASE_URL")
    url = (database_url if database_url is not None else (env_url or settings.database_url)).strip()
    app_env = (os.getenv("APP_ENV") or settings.app_env or "development").strip().lower()
    allow_sqlite_prod = (
        os.getenv("ALLOW_SQLITE_IN_PRODUCTION", "").strip().lower() == "true"
        or settings.allow_sqlite_in_production
    )

    if not url:
        if app_env == "production":
            raise RuntimeError(
                "DATABASE_URL is not configured. Production requires a persistent PostgreSQL URL (Neon or Supabase)."
            )
        return "sqlite", str(Path("civicsense_local.db").resolve())

    if _is_postgres_url(url):
        return "postgres", _normalize_postgres_url(url)

    if url.startswith("sqlite:///"):
        if app_env == "production" and not allow_sqlite_prod:
            raise RuntimeError(
                "Refusing to run SQLite in production (APP_ENV=production). "
                "Configure a persistent PostgreSQL DATABASE_URL (Neon or Supabase)."
            )
        raw = url[len("sqlite:///"):]
        if raw == ":memory:":
            return "sqlite", ":memory:"
        return "sqlite", str(Path(raw).resolve())

    # If a bare file path or :memory: was passed directly (e.g., from unit tests)
    if url == ":memory:" or url.endswith(".db") or url.endswith(".sqlite") or url.endswith(".sqlite3"):
        if app_env == "production" and not allow_sqlite_prod:
            raise RuntimeError(
                "Refusing to run local SQLite database file in production (APP_ENV=production)."
            )
        if url == ":memory:":
            return "sqlite", ":memory:"
        return "sqlite", str(Path(url).resolve())

    raise RuntimeError(
        "Unsupported DATABASE_URL scheme. Use 'postgresql://...' for production or 'sqlite:///...' for local development."
    )


def resolve_db_path(database_url: str | None = None) -> str:
    """Backward-compatible helper returning the resolved path or sanitized dialect label."""
    dialect, target = resolve_db_config(database_url)
    if dialect == "postgres":
        return "postgresql://<configured>"
    return target


class DBConnection:
    """Thin dual-dialect wrapper exposing uniform execute/executemany/executescript."""

    def __init__(self, raw_conn: Any, dialect: str) -> None:
        self._conn = raw_conn
        self.dialect = dialect

    def execute(self, sql: str, params: Sequence[Any] | tuple[Any, ...] = ()) -> Any:
        q = _translate_placeholders(sql, self.dialect)
        if self.dialect == "postgres":
            cur = self._conn.cursor()
            cur.execute(q, tuple(params))
            return cur
        return self._conn.execute(q, tuple(params))

    def executemany(self, sql: str, seq_of_params: Iterable[Sequence[Any]]) -> Any:
        q = _translate_placeholders(sql, self.dialect)
        if self.dialect == "postgres":
            cur = self._conn.cursor()
            cur.executemany(q, list(seq_of_params))
            return cur
        return self._conn.executemany(q, seq_of_params)

    def executescript(self, script: str) -> None:
        if self.dialect == "sqlite":
            self._conn.executescript(script)
            return
        cur = self._conn.cursor()
        for stmt in _split_sql_script(script):
            cur.execute(stmt)

    def commit(self) -> None:
        self._conn.commit()

    def rollback(self) -> None:
        self._conn.rollback()

    def close(self) -> None:
        self._conn.close()


class DatabaseManager:
    """Manages SQLite (local/tests) and PostgreSQL (production via psycopg v3) connections."""

    def __init__(self, db_path: str | None = None, database_url: str | None = None) -> None:
        raw_input = database_url if database_url is not None else db_path
        self.dialect, self._target = resolve_db_config(raw_input)
        self.db_path = self._target if self.dialect == "sqlite" else "postgresql://<configured>"
        self._mem_conn: sqlite3.Connection | None = None
        if self.dialect == "sqlite":
            if self._target == ":memory:":
                self._mem_conn = sqlite3.connect(":memory:", check_same_thread=False)
                self._configure_sqlite(self._mem_conn)
            else:
                Path(self._target).parent.mkdir(parents=True, exist_ok=True)
        else:
            # Verify psycopg driver is installed early with an explicit message
            try:
                import psycopg  # noqa: F401
            except ImportError as exc:
                raise RuntimeError(
                    "PostgreSQL DATABASE_URL requires psycopg. Install with `pip install 'psycopg[binary]>=3.2.0'`."
                ) from exc

    @property
    def data_origin(self) -> str:
        return "LIVE_POSTGRESQL_DATABASE" if self.dialect == "postgres" else "LIVE_SQLITE_DATABASE"

    @staticmethod
    def _configure_sqlite(conn: sqlite3.Connection) -> None:
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON;")
        try:
            conn.execute("PRAGMA journal_mode = WAL;")
        except sqlite3.OperationalError:
            pass

    def connect(self) -> DBConnection:
        if self.dialect == "sqlite":
            if self._mem_conn is not None:
                return DBConnection(self._mem_conn, "sqlite")
            conn = sqlite3.connect(self._target, timeout=15.0)
            self._configure_sqlite(conn)
            return DBConnection(conn, "sqlite")

        import psycopg
        from psycopg.rows import dict_row

        settings = get_settings()
        conn = psycopg.connect(
            self._target,
            row_factory=dict_row,
            connect_timeout=settings.db_connect_timeout_seconds,
            prepare_threshold=None,  # Safe with PgBouncer / Supabase transaction poolers
        )
        return DBConnection(conn, "postgres")

    @contextmanager
    def transaction(self) -> Iterator[DBConnection]:
        conn = self.connect()
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            if self.dialect == "postgres" or self._mem_conn is None:
                conn.close()

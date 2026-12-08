import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "metrics.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS api_metrics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                url TEXT NOT NULL,
                method TEXT,
                status_code INTEGER,
                response_time REAL,
                success BOOLEAN,
                error TEXT,
                checked_at TEXT
            )
        """)


def save_metric(result):
    with get_connection() as connection:
        connection.execute("""
            INSERT INTO api_metrics (
                url, method, status_code,
                response_time, success, error, checked_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            result["url"],
            result["method"],
            result["status_code"],
            result["response_time"],
            result["success"],
            result["error"],
            result["checked_at"]
        ))


def get_metrics(limit=100):
    with get_connection() as connection:
        connection.row_factory = sqlite3.Row

        rows = connection.execute("""
            SELECT * FROM api_metrics
            ORDER BY id DESC
            LIMIT ?
        """, (limit,)).fetchall()

        return [dict(row) for row in rows]
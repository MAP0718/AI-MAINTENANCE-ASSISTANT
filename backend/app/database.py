import sqlite3
from contextlib import closing

DB_PATH = "maintenance.db"

def init_db():
    with closing(sqlite3.connect(DB_PATH)) as conn, conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS complaints (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                complaint TEXT NOT NULL,
                category TEXT NOT NULL,
                priority TEXT NOT NULL,
                reason TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)

def save_complaint(complaint, result):
    with closing(sqlite3.connect(DB_PATH)) as conn, conn:
        cursor = conn.execute(
            "INSERT INTO complaints (complaint, category, priority, reason) VALUES (?, ?, ?, ?)",
            (complaint, result.category, result.priority, result.reason),
        )
        return cursor.lastrowid


def get_complaints():
    with closing(sqlite3.connect(DB_PATH)) as conn:
        conn.row_factory = sqlite3.Row      
        rows = conn.execute("SELECT * FROM complaints").fetchall()
        return [dict(row) for row in rows]
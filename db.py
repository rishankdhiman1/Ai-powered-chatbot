import sqlite3
from contextlib import contextmanager
from datetime import datetime
from .config import settings

def init_db():
    with sqlite3.connect(settings.DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS interactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_text TEXT NOT NULL,
                bot_text TEXT NOT NULL,
                matched_question TEXT,
                confidence REAL NOT NULL,
                ts TEXT NOT NULL
            )
        """)
        conn.commit()

@contextmanager
def get_conn():
    conn = sqlite3.connect(settings.DB_PATH)
    try:
        yield conn
    finally:
        conn.close()

def log_interaction(user_text: str, bot_text: str, matched_question: str, confidence: float):
    with get_conn() as conn:
        conn.execute(
            "INSERT INTO interactions (user_text, bot_text, matched_question, confidence, ts) VALUES (?, ?, ?, ?, ?)",
            (user_text, bot_text, matched_question or "", float(confidence), datetime.utcnow().isoformat())
        )
        conn.commit()

def get_recent(limit: int = 20):
    with get_conn() as conn:
        cur = conn.execute(
            "SELECT id, user_text, bot_text, matched_question, confidence, ts FROM interactions ORDER BY id DESC LIMIT ?",
            (limit,)
        )
        return cur.fetchall()

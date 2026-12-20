import sqlite3
from pathlib import Path

def save(question, response, path=None):
    path = Path(path) if path else Path.home() / "Library/Application Support/RadiologyAI/history.sqlite3"
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    with sqlite3.connect(path) as db:
        db.execute("CREATE TABLE IF NOT EXISTS history (id INTEGER PRIMARY KEY, question TEXT NOT NULL, answer TEXT NOT NULL, created_at TEXT DEFAULT CURRENT_TIMESTAMP)")
        db.execute("INSERT INTO history(question, answer) VALUES (?, ?)", (question, response))
    path.chmod(0o600)


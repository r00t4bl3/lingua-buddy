import sqlite3
from datetime import datetime

class DatabaseManager:
    def __init__(self, db_path='data/conversation.db'):
        self.db_path = db_path
        self.init_db()

    def init_db(self):
        """Initialize the database with required tables."""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute('''CREATE TABLE IF NOT EXISTS sessions (
                id INTEGER PRIMARY KEY,
                date TEXT,
                language TEXT,
                duration_seconds INTEGER
            )''')
            conn.execute('''CREATE TABLE IF NOT EXISTS utterances (
                id INTEGER PRIMARY KEY,
                session_id INTEGER,
                expected_text TEXT,
                spoken_text TEXT,
                confidence_score REAL,
                needs_correction INTEGER,
                FOREIGN KEY(session_id) REFERENCES sessions(id)
            )''')
            conn.execute('''CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT
            )''')

    def save_setting(self, key, value):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute('INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)', (key, value))
            logging.info(f"Setting saved: {key} = {value}")

    def log_utterance(self, session_id, expected, spoken, confidence, needs_correction):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute('''INSERT INTO utterances (session_id, expected_text, spoken_text, confidence_score, needs_correction)
                            VALUES (?, ?, ?, ?, ?)''', (session_id, expected, spoken, confidence, needs_correction))
            logging.info(f"Utterance logged: {spoken} (conf: {confidence})")

    def get_setting(self, key):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute('SELECT value FROM settings WHERE key = ?', (key,))
            row = cursor.fetchone()
            return row[0] if row else None
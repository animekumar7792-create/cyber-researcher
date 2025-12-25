import sqlite3
import json
import hashlib
from datetime import datetime, timedelta

class SearchCache:
    def __init__(self, db_path="cache.db"):
        self.db_path = db_path
        self._prepare_db()

    def _prepare_db(self):
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS search_cache (
                    query_hash TEXT PRIMARY KEY,
                    query_text TEXT,
                    results TEXT,
                    timestamp DATETIME
                )
            """)

    def get(self, query: str):
        query_hash = hashlib.md5(query.lower().strip().encode()).hexdigest()
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute(
                "SELECT results, timestamp FROM search_cache WHERE query_hash = ?", 
                (query_hash,)
            )
            row = cursor.fetchone()
            if row:
                # Cache valid for 24 hours
                ts = datetime.fromisoformat(row[1])
                if datetime.now() - ts < timedelta(hours=24):
                    return json.loads(row[0])
        return None

    def set(self, query: str, results: list):
        query_hash = hashlib.md5(query.lower().strip().encode()).hexdigest()
        with sqlite3.connect(self.db_path) as conn:
            conn.execute(
                "INSERT OR REPLACE INTO search_cache VALUES (?, ?, ?, ?)",
                (query_hash, query, json.dumps(results), datetime.now().isoformat())
            )

"""
Response Cache — SQLite-based caching to avoid redundant LLM calls.
"""

import hashlib
import json
import sqlite3
import os
import time


DB_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
    "knowledge_base",
    "cache.db",
)


def _get_connection() -> sqlite3.Connection:
    """Get SQLite connection, creating table if needed."""
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS response_cache (
            cache_key TEXT PRIMARY KEY,
            query TEXT,
            model TEXT,
            response TEXT,
            metadata TEXT,
            created_at REAL,
            hit_count INTEGER DEFAULT 0
        )
    """)
    conn.commit()
    return conn


def make_cache_key(query: str, model: str) -> str:
    """Generate a deterministic cache key from query + model."""
    normalized = query.lower().strip()
    raw = f"{model}:{normalized}"
    return hashlib.sha256(raw.encode()).hexdigest()


def get_cached_response(query: str, model: str) -> dict | None:
    """
    Look up a cached response.
    Returns the cached result dict or None if not found.
    """
    key = make_cache_key(query, model)
    conn = _get_connection()
    try:
        cursor = conn.execute(
            "SELECT response, metadata, hit_count FROM response_cache WHERE cache_key = ?",
            (key,),
        )
        row = cursor.fetchone()
        if row:
            # Increment hit count
            conn.execute(
                "UPDATE response_cache SET hit_count = hit_count + 1 WHERE cache_key = ?",
                (key,),
            )
            conn.commit()
            return {
                "response": row[0],
                "metadata": json.loads(row[1]) if row[1] else {},
                "cache_hit": True,
                "hit_count": row[2] + 1,
            }
        return None
    finally:
        conn.close()


def cache_response(query: str, model: str, response: str, metadata: dict = None) -> None:
    """Store a response in the cache."""
    key = make_cache_key(query, model)
    conn = _get_connection()
    try:
        conn.execute(
            """INSERT OR REPLACE INTO response_cache 
               (cache_key, query, model, response, metadata, created_at, hit_count)
               VALUES (?, ?, ?, ?, ?, ?, 0)""",
            (key, query, model, response, json.dumps(metadata or {}), time.time()),
        )
        conn.commit()
    finally:
        conn.close()


def get_cache_stats() -> dict:
    """Return cache statistics."""
    conn = _get_connection()
    try:
        cursor = conn.execute("SELECT COUNT(*), SUM(hit_count) FROM response_cache")
        row = cursor.fetchone()
        return {
            "total_entries": row[0] or 0,
            "total_hits": int(row[1] or 0),
        }
    finally:
        conn.close()


def clear_cache() -> int:
    """Clear all cached responses. Returns number of entries deleted."""
    conn = _get_connection()
    try:
        cursor = conn.execute("SELECT COUNT(*) FROM response_cache")
        count = cursor.fetchone()[0]
        conn.execute("DELETE FROM response_cache")
        conn.commit()
        return count
    finally:
        conn.close()

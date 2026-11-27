"""
StateFold Persistent SQLite Store — Durable Memory Ledger & Startup Telemetry.

Uses SQLite in WAL mode (zero external dependencies) to persist:
  1. `memory_ledger`: Every ADD / DROP operation with domain, cycle, status, timestamp.
  2. `request_metrics`: Cumulative raw tokens, folded tokens, compression ratio, latency,
     and estimated cloud LLM cost savings ($/1M tokens vs GPT-4o / Claude baseline).
"""

from __future__ import annotations

import os
import sqlite3
import threading
import time
from contextlib import contextmanager
from pathlib import Path
from typing import Any

# Conservative cloud frontier LLM input price ($3.00 / 1M input tokens)
CLOUD_USD_PER_1M_TOKENS = 3.00


class StateFoldDB:
    def __init__(self, db_path: str | Path | None = None):
        if db_path is None:
            root = Path(__file__).resolve().parents[2]
            data_dir = root / "data"
            data_dir.mkdir(parents=True, exist_ok=True)
            db_path = data_dir / "statefold.db"
        self.db_path = str(db_path)
        self._lock = threading.Lock()
        self._init_schema()

    @contextmanager
    def _connect(self):
        conn = sqlite3.connect(self.db_path, timeout=10.0)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute("PRAGMA synchronous=NORMAL;")
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def _init_schema(self) -> None:
        with self._lock, self._connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS memory_ledger (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    created_at REAL NOT NULL,
                    domain TEXT NOT NULL,
                    op TEXT NOT NULL CHECK(op IN ('ADD', 'DROP')),
                    fact TEXT NOT NULL,
                    rule TEXT DEFAULT '',
                    cycle INTEGER DEFAULT 0
                );
                CREATE INDEX IF NOT EXISTS idx_ledger_domain_created
                    ON memory_ledger(domain, created_at DESC);

                CREATE TABLE IF NOT EXISTS request_metrics (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    created_at REAL NOT NULL,
                    endpoint TEXT NOT NULL,
                    domain TEXT NOT NULL,
                    raw_tokens INTEGER NOT NULL,
                    fold_tokens INTEGER NOT NULL,
                    compression_ratio REAL NOT NULL,
                    latency_ms REAL NOT NULL,
                    noise_dropped INTEGER DEFAULT 0
                );
                CREATE INDEX IF NOT EXISTS idx_metrics_created
                    ON request_metrics(created_at DESC);
                """
            )

    def record_ops(
        self,
        domain: str,
        ops: list[dict[str, Any]],
        rule: str = "",
        cycle: int = 0,
    ) -> int:
        if not ops:
            return 0
        now = time.time()
        rows = []
        for o in ops:
            op = str(o.get("op", "ADD")).upper()
            if op not in ("ADD", "DROP"):
                op = "ADD"
            fact = str(o.get("fact") or o.get("text") or "").strip()
            if fact:
                rows.append((now, domain, op, fact, rule[:240], int(cycle)))
        if not rows:
            return 0
        with self._lock, self._connect() as conn:
            conn.executemany(
                "INSERT INTO memory_ledger (created_at, domain, op, fact, rule, cycle) VALUES (?, ?, ?, ?, ?, ?)",
                rows,
            )
        return len(rows)

    def record_metric(
        self,
        endpoint: str,
        domain: str,
        raw_tokens: int,
        fold_tokens: int,
        compression_ratio: float,
        latency_ms: float,
        noise_dropped: int = 0,
    ) -> None:
        with self._lock, self._connect() as conn:
            conn.execute(
                """
                INSERT INTO request_metrics
                    (created_at, endpoint, domain, raw_tokens, fold_tokens, compression_ratio, latency_ms, noise_dropped)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    time.time(),
                    endpoint,
                    domain,
                    max(0, int(raw_tokens)),
                    max(0, int(fold_tokens)),
                    float(compression_ratio),
                    float(latency_ms),
                    max(0, int(noise_dropped)),
                ),
            )

    def get_metrics(self) -> dict[str, Any]:
        with self._lock, self._connect() as conn:
            m = conn.execute(
                """
                SELECT
                    COUNT(*) AS total_requests,
                    COALESCE(SUM(raw_tokens), 0) AS total_raw_tokens,
                    COALESCE(SUM(fold_tokens), 0) AS total_fold_tokens,
                    COALESCE(SUM(noise_dropped), 0) AS total_noise_dropped,
                    COALESCE(AVG(compression_ratio), 0) AS avg_compression,
                    COALESCE(AVG(latency_ms), 0) AS avg_latency_ms
                FROM request_metrics
                """
            ).fetchone()
            l = conn.execute(
                """
                SELECT
                    SUM(CASE WHEN op = 'ADD' THEN 1 ELSE 0 END) AS total_adds,
                    SUM(CASE WHEN op = 'DROP' THEN 1 ELSE 0 END) AS total_drops
                FROM memory_ledger
                """
            ).fetchone()

        raw_tok = int(m["total_raw_tokens"] or 0)
        fold_tok = int(m["total_fold_tokens"] or 0)
        saved_tok = max(0, raw_tok - fold_tok)
        est_usd_saved = round((saved_tok / 1_000_000.0) * CLOUD_USD_PER_1M_TOKENS, 4)

        return {
            "total_requests": int(m["total_requests"] or 0),
            "total_raw_tokens": raw_tok,
            "total_fold_tokens": fold_tok,
            "tokens_saved": saved_tok,
            "total_noise_dropped": int(m["total_noise_dropped"] or 0),
            "avg_compression_ratio": round(float(m["avg_compression"] or 0.0), 2),
            "avg_latency_ms": round(float(m["avg_latency_ms"] or 0.0), 1),
            "est_usd_saved": est_usd_saved,
            "total_adds": int(l["total_adds"] or 0),
            "total_drops": int(l["total_drops"] or 0),
        }

    def get_ledger(self, domain: str | None = None, limit: int = 100) -> list[dict[str, Any]]:
        limit = max(1, min(500, int(limit)))
        with self._lock, self._connect() as conn:
            if domain:
                rows = conn.execute(
                    "SELECT id, created_at, domain, op, fact, rule, cycle FROM memory_ledger WHERE domain = ? ORDER BY id DESC LIMIT ?",
                    (domain, limit),
                ).fetchall()
            else:
                rows = conn.execute(
                    "SELECT id, created_at, domain, op, fact, rule, cycle FROM memory_ledger ORDER BY id DESC LIMIT ?",
                    (limit,),
                ).fetchall()
        return [dict(r) for r in rows]

    def export_snapshot(self) -> dict[str, Any]:
        return {
            "exported_at": time.time(),
            "metrics": self.get_metrics(),
            "ledger": self.get_ledger(limit=500),
        }

    def clear_ledger(self) -> None:
        with self._lock, self._connect() as conn:
            conn.execute("DELETE FROM memory_ledger")
            conn.execute("DELETE FROM request_metrics")


# Global singleton used by FastAPI app
db = StateFoldDB(os.environ.get("STATEFOLD_DB_PATH") or None)

"""
SQLite Storage Layer for TELEOS
Stores raw signals, clustered problem spaces, and forensically validated dossiers.
Enforces UTC timezone-aware timestamps and provides domain cluster clearing.
"""

import sqlite3
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Dict, Any, Optional

DB_FILE = Path(__file__).parent.parent / "teleos.db"

def get_utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()

class TeleosDB:
    def __init__(self, db_path: Path = DB_FILE):
        self.db_path = db_path
        self.conn = sqlite3.connect(str(self.db_path))
        self.conn.row_factory = sqlite3.Row
        self._init_tables()

    def _init_tables(self):
        with self.conn:
            self.conn.executescript("""
            CREATE TABLE IF NOT EXISTS signals (
                id TEXT PRIMARY KEY,
                source TEXT NOT NULL,
                cohort TEXT NOT NULL,
                title TEXT,
                text TEXT NOT NULL,
                url TEXT,
                author TEXT,
                timestamp TEXT,
                domain TEXT NOT NULL,
                pain_score REAL,
                economic_score REAL,
                workaround_score REAL,
                raw_metadata TEXT,
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS clusters (
                id TEXT PRIMARY KEY,
                domain TEXT NOT NULL,
                title TEXT NOT NULL,
                summary TEXT,
                consensus_score REAL NOT NULL,
                friction_score REAL NOT NULL,
                economic_score REAL NOT NULL,
                feasibility_score REAL NOT NULL,
                resonance_score REAL NOT NULL,
                cohort_count INTEGER NOT NULL,
                signal_count INTEGER NOT NULL,
                primary_wedge TEXT,
                root_cause TEXT,
                workaround_pattern TEXT,
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS cluster_signals (
                cluster_id TEXT NOT NULL,
                signal_id TEXT NOT NULL,
                relevance_weight REAL DEFAULT 1.0,
                PRIMARY KEY (cluster_id, signal_id),
                FOREIGN KEY (cluster_id) REFERENCES clusters (id) ON DELETE CASCADE,
                FOREIGN KEY (signal_id) REFERENCES signals (id) ON DELETE CASCADE
            );

            CREATE INDEX IF NOT EXISTS idx_signals_domain ON signals(domain);
            CREATE INDEX IF NOT EXISTS idx_signals_source ON signals(source);
            CREATE INDEX IF NOT EXISTS idx_clusters_domain ON clusters(domain);
            CREATE INDEX IF NOT EXISTS idx_clusters_resonance ON clusters(resonance_score DESC);
            """)

    def insert_signal(self, signal: Dict[str, Any]):
        now_ts = get_utc_now()
        with self.conn:
            self.conn.execute("""
            INSERT OR REPLACE INTO signals (
                id, source, cohort, title, text, url, author, timestamp,
                domain, pain_score, economic_score, workaround_score, raw_metadata, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                signal["id"],
                signal["source"],
                signal["cohort"],
                signal.get("title", ""),
                signal["text"],
                signal.get("url", ""),
                signal.get("author", ""),
                signal.get("timestamp", now_ts),
                signal["domain"],
                signal.get("pain_score", 0.0),
                signal.get("economic_score", 0.0),
                signal.get("workaround_score", 0.0),
                json.dumps(signal.get("raw_metadata", {})),
                now_ts
            ))

    def insert_signals_bulk(self, signals: List[Dict[str, Any]]):
        now_ts = get_utc_now()
        data = [
            (
                s["id"],
                s["source"],
                s["cohort"],
                s.get("title", ""),
                s["text"],
                s.get("url", ""),
                s.get("author", ""),
                s.get("timestamp", now_ts),
                s["domain"],
                s.get("pain_score", 0.0),
                s.get("economic_score", 0.0),
                s.get("workaround_score", 0.0),
                json.dumps(s.get("raw_metadata", {})),
                now_ts
            )
            for s in signals
        ]
        with self.conn:
            self.conn.executemany("""
            INSERT OR REPLACE INTO signals (
                id, source, cohort, title, text, url, author, timestamp,
                domain, pain_score, economic_score, workaround_score, raw_metadata, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, data)

    def clear_domain_clusters(self, domain: Optional[str] = None):
        """Clears existing clusters for a domain before saving a freshly filtered scan."""
        with self.conn:
            if domain and domain != "all":
                self.conn.execute(
                    "DELETE FROM cluster_signals WHERE cluster_id IN (SELECT id FROM clusters WHERE domain = ?)",
                    (domain,)
                )
                self.conn.execute("DELETE FROM clusters WHERE domain = ?", (domain,))
            else:
                self.conn.execute("DELETE FROM cluster_signals")
                self.conn.execute("DELETE FROM clusters")

    def insert_cluster(self, cluster: Dict[str, Any], signal_ids: List[str]):
        now_ts = get_utc_now()
        with self.conn:
            self.conn.execute("""
            INSERT OR REPLACE INTO clusters (
                id, domain, title, summary, consensus_score, friction_score,
                economic_score, feasibility_score, resonance_score,
                cohort_count, signal_count, primary_wedge, root_cause,
                workaround_pattern, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                cluster["id"],
                cluster["domain"],
                cluster["title"],
                cluster["summary"],
                cluster["consensus_score"],
                cluster["friction_score"],
                cluster["economic_score"],
                cluster["feasibility_score"],
                cluster["resonance_score"],
                cluster["cohort_count"],
                len(signal_ids),
                cluster.get("primary_wedge", ""),
                cluster.get("root_cause", ""),
                cluster.get("workaround_pattern", ""),
                now_ts
            ))

            for sig_id in signal_ids:
                self.conn.execute("""
                INSERT OR REPLACE INTO cluster_signals (cluster_id, signal_id, relevance_weight)
                VALUES (?, ?, ?)
                """, (cluster["id"], sig_id, 1.0))

    def get_clusters(self, domain: Optional[str] = None, limit: int = 50) -> List[Dict[str, Any]]:
        cursor = self.conn.cursor()
        if domain and domain != "all":
            cursor.execute(
                "SELECT * FROM clusters WHERE domain = ? ORDER BY resonance_score DESC LIMIT ?",
                (domain, limit)
            )
        else:
            cursor.execute(
                "SELECT * FROM clusters ORDER BY resonance_score DESC LIMIT ?",
                (limit,)
            )
        clusters = [dict(row) for row in cursor.fetchall()]

        for cl in clusters:
            cursor.execute("""
            SELECT s.* FROM signals s
            JOIN cluster_signals cs ON s.id = cs.signal_id
            WHERE cs.cluster_id = ?
            ORDER BY s.pain_score DESC
            """, (cl["id"],))
            cl["signals"] = [dict(r) for r in cursor.fetchall()]
        return clusters

    def get_signals_for_domain(self, domain: str) -> List[Dict[str, Any]]:
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM signals WHERE domain = ? ORDER BY pain_score DESC", (domain,))
        return [dict(row) for row in cursor.fetchall()]

    def close(self):
        self.conn.close()

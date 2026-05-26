"""SQLite store for parsed test results. Stdlib only (sqlite3 native).

Schema is intentionally flat — one row per test report. Real production would
normalize (separate tables for units, operators, anomalies) but for a demo this
is enough to show 'data alive' queries.
"""

from __future__ import annotations

import sqlite3
from dataclasses import asdict
from pathlib import Path
from typing import Iterable

from parser import TestResult


SCHEMA = """
CREATE TABLE IF NOT EXISTS test_results (
    report_id        TEXT PRIMARY KEY,
    timestamp        TEXT NOT NULL,
    operator         TEXT NOT NULL,
    unit_serial      TEXT NOT NULL,
    unit_variant     TEXT NOT NULL,
    customer_order   TEXT,
    earth_bond_ohm   REAL,
    earth_bond_pass  INTEGER,
    insulation_mohm  REAL,
    insulation_pass  INTEGER,
    leakage_ma       REAL,
    leakage_pass     INTEGER,
    global_pass      INTEGER NOT NULL,
    duration_sec     INTEGER,
    anomaly_note     TEXT
);
CREATE INDEX IF NOT EXISTS idx_variant ON test_results(unit_variant);
CREATE INDEX IF NOT EXISTS idx_global_pass ON test_results(global_pass);
CREATE INDEX IF NOT EXISTS idx_timestamp ON test_results(timestamp);
"""


def init_db(db_path: str | Path) -> sqlite3.Connection:
    conn = sqlite3.connect(str(db_path))
    conn.executescript(SCHEMA)
    conn.commit()
    return conn


def insert(conn: sqlite3.Connection, result: TestResult) -> None:
    d = asdict(result)
    # Cast bools to int for SQLite
    for k in ("earth_bond_pass", "insulation_pass", "leakage_pass", "global_pass"):
        d[k] = int(d[k])
    cols = ", ".join(d.keys())
    placeholders = ", ".join("?" for _ in d)
    conn.execute(
        f"INSERT OR REPLACE INTO test_results ({cols}) VALUES ({placeholders})",
        list(d.values()),
    )
    conn.commit()


def insert_many(conn: sqlite3.Connection, results: Iterable[TestResult]) -> int:
    n = 0
    for r in results:
        insert(conn, r)
        n += 1
    return n


# --- Query helpers (the "data alive" payoff) ---

def pass_fail_rate(conn: sqlite3.Connection) -> tuple[int, int]:
    """Return (n_pass, n_fail) total."""
    cur = conn.execute(
        "SELECT SUM(global_pass), SUM(1 - global_pass) FROM test_results"
    )
    p, f = cur.fetchone()
    return int(p or 0), int(f or 0)


def fails_by_variant(conn: sqlite3.Connection) -> list[tuple[str, int, int]]:
    """Return list of (variant, n_pass, n_fail) per variant."""
    cur = conn.execute(
        "SELECT unit_variant, SUM(global_pass), SUM(1 - global_pass) "
        "FROM test_results GROUP BY unit_variant ORDER BY unit_variant"
    )
    return [(v, int(p or 0), int(f or 0)) for v, p, f in cur.fetchall()]


def recent_fails(conn: sqlite3.Connection, limit: int = 5) -> list[dict]:
    """Most recent failures (with anomaly notes)."""
    cur = conn.execute(
        "SELECT timestamp, unit_serial, unit_variant, leakage_ma, "
        "insulation_mohm, anomaly_note FROM test_results "
        "WHERE global_pass = 0 ORDER BY timestamp DESC LIMIT ?",
        (limit,),
    )
    cols = [c[0] for c in cur.description]
    return [dict(zip(cols, row)) for row in cur.fetchall()]


def leakage_stats_by_variant(conn: sqlite3.Connection) -> list[tuple[str, float, float, float]]:
    """For each variant : (variant, n_tests, avg_leakage_ma, max_leakage_ma)."""
    cur = conn.execute(
        "SELECT unit_variant, COUNT(*), AVG(leakage_ma), MAX(leakage_ma) "
        "FROM test_results GROUP BY unit_variant ORDER BY unit_variant"
    )
    return [(v, n, float(a or 0), float(m or 0)) for v, n, a, m in cur.fetchall()]

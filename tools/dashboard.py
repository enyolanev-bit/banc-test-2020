"""CLI dashboard. Prints pass/fail stats, fails per variant, leakage drift, recent fails.

This is the 'data alive' payoff: same dataset that lived as dead PDFs in 2020
now answers questions in milliseconds.
"""

from __future__ import annotations

import sqlite3
import sys
from pathlib import Path

from store import (
    pass_fail_rate,
    fails_by_variant,
    recent_fails,
    leakage_stats_by_variant,
)


def hr(char: str = "=", width: int = 56) -> str:
    return char * width


def show(conn: sqlite3.Connection) -> None:
    print(hr())
    print(" ENYOLAB Bench Test Dashboard (demo)")
    print(hr())

    # Overall pass/fail
    p, f = pass_fail_rate(conn)
    total = p + f
    rate = (100.0 * p / total) if total else 0.0
    print(f"\n[Global] {total} tests in DB")
    print(f"         PASS = {p}   FAIL = {f}   pass-rate = {rate:5.1f}%")

    # By variant
    print("\n[Per variant]")
    rows = fails_by_variant(conn)
    if not rows:
        print("  (no data)")
    else:
        print(f"  {'variant':<10} {'pass':>5} {'fail':>5} {'rate':>7}")
        for v, np_, nf in rows:
            t = np_ + nf
            r = (100.0 * np_ / t) if t else 0.0
            print(f"  {v:<10} {np_:>5} {nf:>5} {r:>6.1f}%")

    # Leakage drift per variant (which variant runs hot ?)
    print("\n[Leakage stats per variant] (limit: 0.5 mA)")
    rows2 = leakage_stats_by_variant(conn)
    if not rows2:
        print("  (no data)")
    else:
        print(f"  {'variant':<10} {'tests':>6} {'avg mA':>8} {'max mA':>8}  status")
        for v, n, avg, mx in rows2:
            flag = "OK" if mx < 0.5 else "OVER LIMIT"
            print(f"  {v:<10} {n:>6} {avg:>8.3f} {mx:>8.3f}  {flag}")

    # Recent failures with context
    print("\n[Recent failures] (top 5)")
    fails = recent_fails(conn, limit=5)
    if not fails:
        print("  (no failures recorded)")
    else:
        for r in fails:
            note = r.get("anomaly_note") or "(no note)"
            print(f"  {r['timestamp']}  {r['unit_serial']}  {r['unit_variant']}")
            print(f"     leakage={r['leakage_ma']:.3f} mA  insulation={r['insulation_mohm']:.1f} MOhm")
            print(f"     note: {note}")
    print()
    print(hr())
    print(" In 2020 this was a binder of printed PDFs.")
    print(" In 2026 it's a 50-line query loop.")
    print(hr())


if __name__ == "__main__":
    db = sys.argv[1] if len(sys.argv) > 1 else "bench.db"
    if not Path(db).exists():
        print(f"DB {db} not found. Run demo.py first to populate it.", file=sys.stderr)
        sys.exit(1)
    conn = sqlite3.connect(db)
    show(conn)

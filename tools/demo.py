"""End-to-end demo : sample reports -> parser -> SQLite -> dashboard.

Run from the tools/ directory:
    python3 demo.py

That's the whole loop. ~250 lines of stdlib Python total across the 4 files.
"""

from __future__ import annotations

from pathlib import Path

from parser import parse_file
from store import init_db, insert_many
from dashboard import show


DB_PATH = Path(__file__).parent / "bench.db"
SAMPLE_DIR = Path(__file__).parent / "sample_data"


def main() -> None:
    print(f"[1/3] parsing reports from {SAMPLE_DIR.name}/ ...")
    reports = sorted(SAMPLE_DIR.glob("*.txt"))
    results = []
    for rpt in reports:
        r = parse_file(rpt)
        results.append(r)
        flag = "PASS" if r.global_pass else "FAIL"
        print(f"      {rpt.name}  -> {r.unit_serial}  {flag}")

    # Fresh DB for the demo (delete prior to start clean)
    if DB_PATH.exists():
        DB_PATH.unlink()

    print(f"\n[2/3] init SQLite at {DB_PATH.name} and insert {len(results)} rows ...")
    conn = init_db(DB_PATH)
    n = insert_many(conn, results)
    print(f"      inserted {n} rows")

    print(f"\n[3/3] running dashboard:\n")
    show(conn)


if __name__ == "__main__":
    main()

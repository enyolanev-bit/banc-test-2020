"""Parse a Fluke-class test report (text format) into a structured dict.

Real instruments output PDF; production parser would use pdfplumber. We use
plain text here to keep the demo pip-install-free. The pattern is identical.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Optional


@dataclass
class TestResult:
    report_id: str
    timestamp: str       # ISO-ish, as written by the instrument
    operator: str
    unit_serial: str
    unit_variant: str
    customer_order: str
    earth_bond_ohm: float
    earth_bond_pass: bool
    insulation_mohm: float
    insulation_pass: bool
    leakage_ma: float
    leakage_pass: bool
    global_pass: bool
    duration_sec: int
    anomaly_note: Optional[str] = None


def _grab(text: str, pattern: str, group: int = 1, default=None, cast=str):
    m = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
    if not m:
        return default
    return cast(m.group(group))


def parse_report(text: str) -> TestResult:
    """Parse one Fluke text report. Raises ValueError if required fields missing."""
    report_id = _grab(text, r"Report ID:\s*(\S+)")
    if not report_id:
        raise ValueError("missing Report ID")

    return TestResult(
        report_id=report_id,
        timestamp=(_grab(text, r"Date:\s*(.+?)\n", default="") or "").strip(),
        operator=_grab(text, r"Operator:\s*(\S+)", default=""),
        unit_serial=_grab(text, r"Serial:\s*(\S+)", default=""),
        unit_variant=_grab(text, r"Variant:\s*(\S+)", default=""),
        customer_order=_grab(text, r"Customer order:\s*(\S+)", default=""),
        earth_bond_ohm=_grab(text, r"\[1/3\].*?Measured:\s*([\d.]+)\s*ohm",
                             default=0.0, cast=float),
        earth_bond_pass=_grab(text, r"\[1/3\].*?Result:\s*(PASS|FAIL)",
                              default="FAIL") == "PASS",
        insulation_mohm=_grab(text, r"\[2/3\].*?Measured:\s*([\d.]+)\s*Mohm",
                              default=0.0, cast=float),
        insulation_pass=_grab(text, r"\[2/3\].*?Result:\s*(PASS|FAIL)",
                              default="FAIL") == "PASS",
        leakage_ma=_grab(text, r"\[3/3\].*?Measured:\s*([\d.]+)\s*mA",
                         default=0.0, cast=float),
        leakage_pass=_grab(text, r"\[3/3\].*?Result:\s*(PASS|FAIL)",
                           default="FAIL") == "PASS",
        global_pass=_grab(text, r"GLOBAL RESULT:\s*(PASS|FAIL)",
                          default="FAIL") == "PASS",
        duration_sec=_grab(text, r"Test duration:\s*(\d+)\s*sec",
                           default=0, cast=int),
        anomaly_note=_grab(text, r"Anomaly note:\s*(.+?)\n=", default=None),
    )


def parse_file(path: str | Path) -> TestResult:
    return parse_report(Path(path).read_text())


if __name__ == "__main__":
    # Quick sanity check: parse the 3 sample reports and pretty-print.
    import json
    sample_dir = Path(__file__).parent / "sample_data"
    for f in sorted(sample_dir.glob("*.txt")):
        r = parse_file(f)
        print(f"--- {f.name} ---")
        print(json.dumps(asdict(r), indent=2, default=str))
        print()

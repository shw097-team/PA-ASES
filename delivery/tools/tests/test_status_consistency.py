"""The drift checker must catch a document that claims the full denominator."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import status_consistency as sc  # noqa: E402

TRUTH = {"executed": 226, "remaining": 65, "run": "48704557769",
         "trust_root": "a" * 40, "checks": "7"}


def test_291_over_291_is_drift_while_65_cases_remain():
    out = sc.scan_doc("ACCEPTANCE-REPORT.md", "現況：291/291 executed",
                      TRUTH, set(), strict_runs=False)
    assert any(f["issue"] == "EXECUTED_COUNT" for f in out), out


def test_the_true_count_still_passes():
    out = sc.scan_doc("ACCEPTANCE-REPORT.md", "現況：226/291 executed",
                      TRUTH, set(), strict_runs=False)
    assert out == [], out

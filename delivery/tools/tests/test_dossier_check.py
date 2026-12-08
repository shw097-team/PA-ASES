"""Tests for the dossier re-checker."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import dossier_check as dc


def base(tmp_path):
    (tmp_path / "PROBE.json").write_text("{}", encoding="utf-8")
    dossier = {"entries": [{
        "case_id": "SRC11:T99", "status": "EXECUTED_ELSEWHERE",
        "expected": "x", "proposed_disposition": "COVERED_BY SRC01:T01",
        "covering_cases": ["SRC01:T01"], "referenced_runs": [],
        "referenced_files": [{"file": "PROBE.json", "found": True}]}]}
    adjudication = {"denominator": 3, "cases": [{"case_id": "SRC11:T99",
                                                   "status": "EXECUTED_ELSEWHERE"}]}
    manifest = {"product_subject": {"case_details": {"SRC01:T01": "ACCEPTED",
                                                     "SRC01:T02": "ACCEPTED"}}}
    return dossier, adjudication, manifest


def test_good(tmp_path):
    d, a, m = base(tmp_path)
    out = dc.evaluate(d, a, m, [str(tmp_path)])
    assert out["verdict"] == "PASS", out["detail"]


def test_missing_entry(tmp_path):
    d, a, m = base(tmp_path)
    a["cases"].append({"case_id": "SRC11:T98", "status": "HOST_REQUIRED"})
    out = dc.evaluate(d, a, m, [str(tmp_path)])
    assert out["checks"]["matches_adjudication"] is False


def test_status_mismatch(tmp_path):
    d, a, m = base(tmp_path)
    a["cases"][0]["status"] = "HUMAN_REQUIRED"
    out = dc.evaluate(d, a, m, [str(tmp_path)])
    assert out["checks"]["statuses_match"] is False


def test_executed_listed(tmp_path):
    d, a, m = base(tmp_path)
    d["entries"][0]["case_id"] = "SRC01:T01"
    a["cases"][0]["case_id"] = "SRC01:T01"
    out = dc.evaluate(d, a, m, [str(tmp_path)])
    assert out["checks"]["no_executed_case"] is False


def test_coverage_unresolvable(tmp_path):
    d, a, m = base(tmp_path)
    d["entries"][0]["covering_cases"] = []
    d["entries"][0]["referenced_files"] = []
    d["entries"][0]["proposed_disposition"] = "UNRESOLVED"
    out = dc.evaluate(d, a, m, [str(tmp_path)])
    assert out["checks"]["executed_elsewhere_resolvable"] is False


def test_covering_not_executed(tmp_path):
    d, a, m = base(tmp_path)
    d["entries"][0]["covering_cases"] = ["SRC01:T99"]
    out = dc.evaluate(d, a, m, [str(tmp_path)])
    assert out["checks"]["covering_cases_executed"] is False


def test_missing_citation(tmp_path):
    d, a, m = base(tmp_path)
    d["entries"][0]["referenced_files"] = [{"file": "NOPE.json", "found": True}]
    out = dc.evaluate(d, a, m, [str(tmp_path)])
    assert out["checks"]["citations_resolve"] is False

"""Tests for the O2D registry."""
import copy
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import o2d_trial as o2d


def protocol():
    return {"fixture_sha256": "f" * 64, "rubric": "hard tests + evidence",
            "seed": "s1", "limits": {"seconds": 600},
            "lanes": o2d.LANES, "runs_per_lane": 3, "metrics": o2d.METRICS}


def result(lane="A", run=1, value=1):
    return {"lane": lane, "run": run, "fixture_sha256": "f" * 64,
            "hard_gates": {"tests": True, "no_false_completion": True},
            "metrics": {m: value for m in o2d.METRICS},
            "raw_refs": ["raw.json"]}


def test_freeze_and_bad_protocol():
    reg = o2d.freeze(protocol())
    assert len(reg["protocol_digest"]) == 64
    bad = copy.deepcopy(protocol())
    bad["runs_per_lane"] = 2
    with pytest.raises(SystemExit):
        o2d.freeze(bad)


def test_record_and_duplicate():
    reg = o2d.freeze(protocol())
    reg = o2d.record(reg, result())
    with pytest.raises(SystemExit):
        o2d.record(reg, result())


def test_record_rejects_missing_metric_and_wrong_fixture():
    reg = o2d.freeze(protocol())
    r = result()
    r["metrics"].pop(o2d.METRICS[0])
    with pytest.raises(SystemExit):
        o2d.record(reg, r)
    r2 = result()
    r2["fixture_sha256"] = "e" * 64
    with pytest.raises(SystemExit):
        o2d.record(reg, r2)


def test_report_measured_only_with_all_runs():
    reg = o2d.freeze(protocol())
    for lane in o2d.LANES:
        for run in (1, 2, 3):
            reg = o2d.record(reg, result(lane, run))
    out = o2d.report(reg)
    assert out["verdict"] == "MEASURED", out["reasons"]


def test_report_not_measured_when_missing_or_nm():
    reg = o2d.freeze(protocol())
    for run in (1, 2, 3):
        reg = o2d.record(reg, result("A", run))
    out = o2d.report(reg)
    assert out["verdict"] == "NOT_MEASURED"
    assert any(x.startswith("RUNS:B-core") for x in out["reasons"])


def test_report_not_measured_for_one_nm_metric():
    reg = o2d.freeze(protocol())
    for lane in o2d.LANES:
        for run in (1, 2, 3):
            r = result(lane, run)
            if lane == "A" and run == 1:
                r["metrics"]["human_interventions"] = "NOT_MEASURED"
            reg = o2d.record(reg, r)
    out = o2d.report(reg)
    assert out["verdict"] == "NOT_MEASURED"
    assert "human_interventions" in out["not_measured"]


def test_booleans_and_non_finite_numbers_are_not_measurements():
    reg = o2d.freeze(protocol())
    with pytest.raises(SystemExit):
        o2d.record(reg, result(value=True))
    reg2 = o2d.freeze(protocol())
    with pytest.raises(SystemExit):
        o2d.record(reg2, result(value=float("nan")))


def test_report_does_not_count_booleans_even_if_recorded_directly():
    reg = o2d.freeze(protocol())
    for lane in o2d.LANES:
        for run in (1, 2, 3):
            r = result(lane, run)
            r["metrics"] = {m: True for m in o2d.METRICS}
            reg["trials"].append(r)
    out = o2d.report(reg)
    assert out["verdict"] == "NOT_MEASURED"
    assert out["measured_metrics"] == []

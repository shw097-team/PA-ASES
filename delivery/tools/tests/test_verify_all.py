"""Tests for the aggregate verification gate."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import verify_all


def test_all_pass():
    out = verify_all.combine([{"name": "a", "verdict": "PASS"},
                              {"name": "b", "verdict": "PASS"}])
    assert out["verdict"] == "PASS"


def test_one_fail_blocks():
    out = verify_all.combine([{"name": "a", "verdict": "PASS"},
                              {"name": "b", "verdict": "FAIL"}])
    assert out["verdict"] == "FAIL"
    assert out["failed"] == ["b"]


def test_all_skip_is_not_a_pass():
    out = verify_all.combine([{"name": "a", "verdict": "SKIP"}])
    assert out["verdict"] == "FAIL"


def test_skip_plus_pass_is_pass():
    out = verify_all.combine([{"name": "a", "verdict": "PASS"},
                              {"name": "b", "verdict": "SKIP"}])
    assert out["verdict"] == "PASS"
    assert out["ran"] == 1

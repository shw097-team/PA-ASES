"""Tests for artifact/local raw re-comparison."""
import json
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import raw_recompare as rr


def case(cid, exit_code=0, observed=None):
    return {"case_id": cid, "exit": exit_code, "expected": "e",
            "observed": observed or {"ok": True}, "detail": ""}


def make(tmp_path, observed=None, skip=None):
    z = tmp_path / "art.zip"
    local = tmp_path / "raw"
    local.mkdir()
    with zipfile.ZipFile(z, "w") as zf:
        for cid in ("A", "B"):
            doc = case(cid, observed=observed if cid == "A" else None)
            zf.writestr(f"raw/{cid}.json", json.dumps(doc))
    for cid in ("A", "B"):
        if cid == skip:
            continue
        (local / f"{cid}.json").write_text(
            json.dumps(case(cid)), encoding="utf-8")
    return z, local


def test_match(tmp_path):
    z, local = make(tmp_path)
    out = rr.evaluate(rr.load_artifact(z)[0], rr.load_local(local)[0])
    assert out["verdict"] == "MATCH"


def test_observed_mismatch(tmp_path):
    z, local = make(tmp_path, observed={"ok": False})
    out = rr.evaluate(rr.load_artifact(z)[0], rr.load_local(local)[0])
    assert out["verdict"] == "DIFFERENCES"
    assert out["mismatches"][0]["case"] == "A"
    assert "observed" in out["mismatches"][0]["fields"]


def test_missing_local(tmp_path):
    z, local = make(tmp_path, skip="B")
    out = rr.evaluate(rr.load_artifact(z)[0], rr.load_local(local)[0])
    assert any(p.startswith("MISSING_LOCAL") for p in out["problems"])


def test_duplicate_case(tmp_path):
    z = tmp_path / "dup.zip"
    with zipfile.ZipFile(z, "w") as zf:
        zf.writestr("raw/1.json", json.dumps(case("A")))
        zf.writestr("raw/2.json", json.dumps(case("A")))
    cases, dups = rr.load_artifact(z)
    out = rr.evaluate(cases, cases, dups)
    assert any(p.startswith("DUPLICATE_CASE") for p in out["problems"])

"""Fixture tests for the 65-case docket consistency checker."""

import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import docket_check


def write_json(path, obj):
    Path(path).write_text(json.dumps(obj, ensure_ascii=False), encoding="utf-8")


def build(tmp_path):
    evidence = tmp_path / "evidence"
    evidence.mkdir()
    payload = evidence / "e1.json"
    payload.write_bytes(b'{"ok":true}')
    digest = hashlib.sha256(payload.read_bytes()).hexdigest()
    size = payload.stat().st_size

    cases = tmp_path / "cases.tsv"
    cases.write_text(
        "case_id\tsource\treq\toutcome\tscope\tprecondition_fixture\texpected\n"
        "A\tL1\tR1\tO1\tS\tP1\te-one\n"
        "B\tL2\tR2\tO2\tS\tP2\te-two\n"
        "C\tL3\tR3\tO3\tS\tP3\te-three\n",
        encoding="utf-8",
    )
    manifest = tmp_path / "manifest.json"
    write_json(manifest, {"product_subject": {"case_details": {"A": {}}}})
    entry = lambda cid, anchor, expected, status: {
        "case_id": cid, "authority_anchor": anchor, "frozen_expected": expected,
        "adjudication_status": status,
        "evidence": [{"ref": "evidence/e1.json", "bytes": size, "sha256": digest}],
    }
    docket = tmp_path / "docket.json"
    write_json(docket, {
        "entries": [entry("B", "L2", "e-two", "HUMAN_REQUIRED"),
                    entry("C", "L3", "e-three", "EVIDENCE_AVAILABLE")],
        "counts": {"HUMAN_REQUIRED": 1, "EVIDENCE_AVAILABLE": 1},
        "authority": {"revision": "rev-1", "spec_sha256": "spec-1"},
    })
    signoff = tmp_path / "signoff.md"
    signoff.write_text(
        "| 1 | `B` | X | e-two | evidence |  |  |\n"
        "| 2 | `C` | X | e-three | evidence |  |  |\n",
        encoding="utf-8",
    )
    active = tmp_path / "active.json"
    write_json(active, {"revision": "rev-1", "spec_sha256": "spec-1"})
    return docket, cases, manifest, signoff, active, evidence


def run(fixture):
    return docket_check.evaluate(
        docket_check.load_json(fixture[0]),
        docket_check.load_cases(fixture[1]),
        docket_check.load_json(fixture[2]),
        fixture[3], docket_check.load_json(fixture[4]), fixture[0].parent,
        expected_denominator=3, expected_remaining=2,
    )


def test_consistent_docket_passes(tmp_path):
    result = run(build(tmp_path))
    assert result["verdict"] == "PASS", result


def test_expected_drift_fails(tmp_path):
    fixture = build(tmp_path)
    data = json.loads(fixture[0].read_text(encoding="utf-8"))
    data["entries"][0]["frozen_expected"] = "changed"
    fixture[0].write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    assert run(fixture)["verdict"] == "FAIL"


def test_overlap_with_executed_fails(tmp_path):
    fixture = build(tmp_path)
    data = json.loads(fixture[0].read_text(encoding="utf-8"))
    data["entries"][0]["case_id"] = "A"
    fixture[0].write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    assert run(fixture)["verdict"] == "FAIL"


def test_evidence_digest_mismatch_fails(tmp_path):
    fixture = build(tmp_path)
    (fixture[5] / "e1.json").write_bytes(b"tampered")
    assert run(fixture)["verdict"] == "FAIL"


def test_duplicate_ids_fail(tmp_path):
    fixture = build(tmp_path)
    data = json.loads(fixture[0].read_text(encoding="utf-8"))
    data["entries"][1]["case_id"] = "B"
    fixture[0].write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    assert run(fixture)["verdict"] == "FAIL"

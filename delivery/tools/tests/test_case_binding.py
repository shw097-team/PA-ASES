"""Case binding must never turn another subject's evidence into a PASS."""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import case_binding  # noqa: E402

SUBJECT = "c" * 40
OTHER = "a" * 40
CASES = "case_id\texpected\nSRC01:T01\talpha\nSRC01:T02\tbeta\nSRC01:T03\tgamma\n"


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fixture(tmp_path):
    cases = tmp_path / "cases.tsv"
    cases.write_text(CASES, encoding="utf-8")
    ev = tmp_path / "evidence"
    d1 = write(ev / "bound.json", {"candidate_sha": SUBJECT, "verdict": "PASS"})
    d2 = write(ev / "other.json", {"candidate_sha": OTHER, "verdict": "PASS"})
    docket = {"entries": [
        {"case_id": "SRC01:T01", "frozen_expected": "alpha", "adjudication_status": "EXECUTED_ELSEWHERE",
         "evidence": [{"ref": "evidence/bound.json", "sha256": d1}]},
        {"case_id": "SRC01:T02", "frozen_expected": "beta", "adjudication_status": "EXECUTED_ELSEWHERE",
         "evidence": [{"ref": "evidence/other.json", "sha256": d2}]},
        {"case_id": "SRC01:T03", "frozen_expected": "WRONG", "adjudication_status": "HUMAN_REQUIRED",
         "evidence": [{"ref": "evidence/bound.json", "sha256": d1}]},
    ]}
    manifest = {"candidate_sha": SUBJECT,
                "product_subject": {"case_details": {"SRC01:T01": "ACCEPTED"}}}
    return cases, ev, docket, manifest


def test_binding_partitions_stale_and_drift(tmp_path):
    cases, ev, docket, manifest = fixture(tmp_path)
    out = case_binding.bind(docket, cases, subject=SUBJECT, run="1",
                            manifest=manifest, evidence_root=ev)
    verdicts = {r["case_id"]: r["verdict"] for r in out["rows"]}
    assert verdicts["SRC01:T01"] == "BOUND"
    assert verdicts["SRC01:T02"] == "STALE"
    assert verdicts["SRC01:T03"] == "DRIFT"
    assert out["formal"] is False and out["signed_by"] is None


def test_missing_evidence_is_named(tmp_path):
    cases, ev, docket, manifest = fixture(tmp_path)
    docket["entries"] = [{"case_id": "SRC01:T01", "frozen_expected": "alpha",
                          "adjudication_status": "EVIDENCE_AVAILABLE",
                          "evidence": [{"ref": "evidence/absent.json",
                                        "sha256": "0" * 64}]}]
    out = case_binding.bind(docket, cases, subject=SUBJECT, run="1",
                            manifest=manifest, evidence_root=ev)
    assert out["rows"][0]["verdict"] == "MISSING_EVIDENCE"


def test_rebind_overlay_can_attach_current_subject_evidence(tmp_path):
    cases, ev, docket, manifest = fixture(tmp_path)
    d1 = hashlib.sha256((ev / "bound.json").read_bytes()).hexdigest()
    rebind = {"overrides": {"SRC01:T02": {
        "evidence": [{"ref": "evidence/bound.json", "sha256": d1}]}}}
    out = case_binding.bind(docket, cases, subject=SUBJECT, run="1",
                            manifest=manifest, evidence_root=ev, rebind=rebind)
    verdicts = {r["case_id"]: r["verdict"] for r in out["rows"]}
    assert verdicts["SRC01:T02"] == "BOUND"

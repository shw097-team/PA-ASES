"""Tests for the pa-ase/qualified check contract."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import qualified_check as qc

SHA = "a" * 40
MAN = "b" * 64
GATE = {"subject": SHA, "verdict": "ADMIT", "releasable": True,
        "kind": "RELEASE_GATE_VERDICT"}
MANIFEST = {
    "kind": "QUALIFICATION_RESULT_MANIFEST",
    "verdict": "PASS",
    "candidate_sha": SHA,
    "scope": "product-thin",
    "run_id": 47958454241,
    "run_attempt": "1",
    "product_subject": {"required": True, "ok": True, "required_checks_ok": True,
                        "case_details": {f"case-{i}": {} for i in range(226)}},
}


def payload(verdict="PASS"):
    return qc.build_payload(subject=SHA, scope="product-thin", run=47958454241,
                            attempt=1, manifest_sha256=MAN, cases=226,
                            verdict=verdict, gate=GATE, manifest=MANIFEST)


def test_success_requires_gate_and_manifest():
    for gate, manifest in ((None, MANIFEST), (GATE, None), (None, None)):
        try:
            qc.build_payload(subject=SHA, scope="product-thin", run=47958454241,
                             attempt=1, manifest_sha256=MAN, cases=226,
                             verdict="PASS", gate=gate, manifest=manifest)
        except ValueError as exc:
            assert "SUCCESS_REQUIRES_GATE_AND_MANIFEST" in str(exc)
        else:
            raise AssertionError("success built without gate/manifest")


def test_success_refuses_non_admit_gate():
    try:
        qc.build_payload(subject=SHA, scope="product-thin", run=47958454241,
                         attempt=1, manifest_sha256=MAN, cases=226,
                         verdict="PASS",
                         gate={**GATE, "verdict": "REFUSE", "releasable": False},
                         manifest=MANIFEST)
    except ValueError as exc:
        assert "GATE_NOT_ADMIT_FOR_SUBJECT" in str(exc)
    else:
        raise AssertionError("refused gate produced success")


def test_success_refuses_manifest_subject_mismatch():
    bad = {**MANIFEST, "candidate_sha": "c" * 40}
    try:
        qc.build_payload(subject=SHA, scope="product-thin", run=47958454241,
                         attempt=1, manifest_sha256=MAN, cases=226,
                         verdict="PASS", gate=GATE, manifest=bad)
    except ValueError as exc:
        assert "MANIFEST_NOT_PASS_FOR_SUBJECT" in str(exc)
    else:
        raise AssertionError("mismatched manifest produced success")


def check(**over):
    c = {"name": qc.NAME, "head_sha": SHA, "status": "completed",
         "conclusion": "success", "app": {"id": qc.ACTIONS_APP_ID},
         "external_id": payload()["external_id"]}
    c.update(over)
    return c


def ruleset(integration=qc.ACTIONS_APP_ID, present=True):
    rules = []
    if present:
        rules.append({"type": "required_status_checks",
                      "parameters": {"required_status_checks": [
                          {"context": qc.NAME, "integration_id": integration}]}})
    return {"rules": rules}


def test_build_payload_binds_subject_and_manifest():
    p = payload()
    assert p["name"] == qc.NAME and p["head_sha"] == SHA
    ext = json.loads(p["external_id"])
    assert ext["manifest_sha256"] == MAN and ext["cases"] == 226


def test_verify_check_pass():
    assert qc.verify_check(check(), subject=SHA, scope="product-thin")["ok"] is True


def test_maker_check_rejected():
    out = qc.verify_check(check(app={"id": 111}), subject=SHA)
    assert "APP_NOT_TRUSTED" in out["problems"]


def test_neutral_rejected():
    out = qc.verify_check(check(conclusion="neutral"), subject=SHA)
    assert "NOT_SUCCESS" in out["problems"]


def test_wrong_subject_rejected():
    out = qc.verify_check(check(head_sha="c" * 40), subject=SHA)
    assert "SUBJECT_MISMATCH" in out["problems"]


def test_external_tamper_rejected():
    ext = json.loads(check()["external_id"])
    ext["manifest_sha256"] = "d" * 64
    out = qc.verify_check(check(external_id=json.dumps(ext)), subject=SHA,
                          manifest_sha256=MAN)
    assert "MANIFEST_MISMATCH" in out["problems"]


def test_repo_run_attempt_bound():
    out = qc.verify_check(check(), subject=SHA, repo="shw097-team/PA-ASES",
                          run=47958454241, attempt=1)
    assert out["ok"] is True, out["problems"]
    bad = qc.verify_check(check(), subject=SHA, repo="other/repo",
                          run=1, attempt=2)
    assert "REPO_MISMATCH" in bad["problems"]
    assert "RUN_MISMATCH" in bad["problems"]
    assert "ATTEMPT_MISMATCH" in bad["problems"]


def test_required_pass():
    out = qc.verify_required(ruleset(), [check()], subject=SHA, scope="product-thin")
    assert out["ok"] is True, out["problems"]


def test_missing_required_rule():
    out = qc.verify_required(ruleset(present=False), [check()], subject=SHA)
    assert "RULESET_MISSING_REQUIRED_CHECK" in out["problems"]


def test_required_source_must_be_actions():
    out = qc.verify_required(ruleset(integration=999), [check()], subject=SHA)
    assert "REQUIRED_SOURCE_NOT_ACTIONS" in out["problems"]


def test_required_source_cannot_be_empty():
    rs = {"rules": [{"type": "required_status_checks",
                     "parameters": {"required_status_checks": [
                         {"context": qc.NAME}]}}]}
    out = qc.verify_required(rs, [check()], subject=SHA)
    assert "REQUIRED_SOURCE_NOT_ACTIONS" in out["problems"]


def test_no_qualified_check():
    out = qc.verify_required(ruleset(), [check(name="other")], subject=SHA)
    assert "NO_QUALIFIED_CHECK" in out["problems"]

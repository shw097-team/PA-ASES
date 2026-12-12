"""Tests for the pa-ase/qualified check contract.

The frozen checkrun contract admits only an approved *full* PREQUAL, published
by a dedicated App for the exact subject.  A scoped 226-case run, an empty
case set and the shared GitHub Actions app (15368) must all be refused.
"""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import qualified_check as qc

SHA = "a" * 40
MAN = "b" * 64
APP = 4242
FULL = "product-r312-full"
CASE_IDS = sorted(f"case-{i}" for i in range(291))
UNION_SHA = hashlib.sha256(qc.canonical(CASE_IDS).encode("utf-8")).hexdigest()
POLICY = {
    "schema_version": 1,
    "kind": "PAASES_RELEASE_POLICY",
    "publisher_app_id": APP,
    "full_prequal_scope": FULL,
    "full_prequal_cases": 291,
    "full_prequal_case_set_sha256": UNION_SHA,
    "trusted_principals": [],
}
GATE = {"subject": SHA, "verdict": "ADMIT", "releasable": True, "phase": "PRE_CHECK",
        "kind": "RELEASE_GATE_VERDICT"}
MANIFEST = {
    "kind": "QUALIFICATION_RESULT_MANIFEST",
    "verdict": "PASS",
    "candidate_sha": SHA,
    "scope": FULL,
    "run_id": 48351005214,
    "run_attempt": "1",
    "product_subject": {"required": True, "ok": True, "required_checks_ok": True,
                        "case_details": {f"case-{i}": "ACCEPTED" for i in range(291)}},
}


def bound_gate(policy=POLICY):
    return {**GATE, "policy_sha256": qc.policy_digest(policy)}


def payload(policy=POLICY, manifest=MANIFEST, scope=FULL, cases=291, gate=None):
    return qc.build_payload(subject=SHA, scope=scope, run=48351005214,
                            attempt=1, manifest_sha256=MAN, cases=cases,
                            verdict="PASS", gate=bound_gate(policy) if gate is None else gate,
                            manifest=manifest, policy=policy)


def test_success_requires_gate_and_manifest():
    for gate, manifest in ((None, MANIFEST), (bound_gate(), None), (None, None)):
        try:
            qc.build_payload(subject=SHA, scope=FULL, run=48351005214,
                             attempt=1, manifest_sha256=MAN, cases=291,
                             verdict="PASS", gate=gate, manifest=manifest,
                             policy=POLICY)
        except ValueError as exc:
            assert "SUCCESS_REQUIRES_GATE_AND_MANIFEST" in str(exc)
        else:
            raise AssertionError("success built without gate/manifest")


def test_success_requires_trusted_policy():
    try:
        qc.build_payload(subject=SHA, scope=FULL, run=48351005214, attempt=1,
                         manifest_sha256=MAN, cases=291, verdict="PASS",
                         gate=bound_gate(), manifest=MANIFEST, policy=None)
    except ValueError as exc:
        assert "SUCCESS_REQUIRES_TRUSTED_POLICY" in str(exc)
    else:
        raise AssertionError("success built without policy")


def test_success_refuses_non_admit_gate():
    try:
        payload(gate={**bound_gate(), "verdict": "REFUSE", "releasable": False})
    except ValueError as exc:
        assert "GATE_NOT_ADMIT_FOR_SUBJECT" in str(exc)
    else:
        raise AssertionError("refused gate produced success")


def test_success_refuses_a_final_phase_gate():
    """A gate that already required this check cannot be its own precondition."""
    try:
        payload(gate={**bound_gate(), "phase": "FINAL"})
    except ValueError as exc:
        assert "GATE_NOT_PRE_CHECK_PHASE" in str(exc)
    else:
        raise AssertionError("FINAL-phase gate produced a success payload")


def test_success_refuses_an_untagged_gate():
    untagged = {k: v for k, v in bound_gate().items() if k != "phase"}
    try:
        payload(gate=untagged)
    except ValueError as exc:
        assert "GATE_NOT_PRE_CHECK_PHASE" in str(exc)
    else:
        raise AssertionError("untagged gate produced a success payload")


def test_success_refuses_manifest_subject_mismatch():
    bad = {**MANIFEST, "candidate_sha": "c" * 40}
    try:
        payload(manifest=bad)
    except ValueError as exc:
        assert "MANIFEST_NOT_PASS_FOR_SUBJECT" in str(exc)
    else:
        raise AssertionError("mismatched manifest produced success")


def test_scoped_226_case_run_never_gets_success():
    thin = {**MANIFEST, "scope": "product-thin",
            "product_subject": {**MANIFEST["product_subject"],
                                "case_details": {f"case-{i}": "ACCEPTED" for i in range(226)}}}
    try:
        payload(manifest=thin, scope="product-thin", cases=226)
    except ValueError as exc:
        assert str(exc) in ("SCOPE_NOT_FULL_PREQUAL", "CASE_COUNT_NOT_FULL_PREQUAL")
    else:
        raise AssertionError("scoped 226-case run produced a formal success")


def test_empty_case_set_never_gets_success():
    empty = {**MANIFEST, "product_subject": {**MANIFEST["product_subject"],
                                             "case_details": {}}}
    try:
        payload(manifest=empty, cases=0)
    except ValueError as exc:
        assert "CASE_COUNT_NOT_FULL_PREQUAL" in str(exc)
    else:
        raise AssertionError("empty case set produced a formal success")


def test_actions_app_is_never_a_dedicated_publisher():
    bad = {**POLICY, "publisher_app_id": qc.ACTIONS_APP_ID}
    try:
        payload(policy=bad)
    except ValueError as exc:
        assert "PUBLISHER_APP_IS_ACTIONS" in str(exc)
    else:
        raise AssertionError("GitHub Actions app accepted as publisher")


def test_template_policy_with_null_app_is_refused():
    bad = {**POLICY, "publisher_app_id": None}
    try:
        payload(policy=bad)
    except ValueError as exc:
        assert "PUBLISHER_APP_ID_MISSING" in str(exc)
    else:
        raise AssertionError("template policy produced a success payload")


def test_unpinned_case_set_is_refused():
    """A policy that never froze the exact 291-case union cannot sign a success."""
    bad = {k: v for k, v in POLICY.items() if k != "full_prequal_case_set_sha256"}
    try:
        payload(policy=bad)
    except ValueError as exc:
        assert "CASE_SET_NOT_PINNED" in str(exc)
    else:
        raise AssertionError("unpinned case set produced a formal success")


def test_null_or_malformed_case_set_pin_is_refused():
    for pin in (None, "", "0" * 63, "z" * 64):
        bad = {**POLICY, "full_prequal_case_set_sha256": pin}
        try:
            payload(policy=bad)
        except ValueError as exc:
            assert "CASE_SET_NOT_PINNED" in str(exc), pin
        else:
            raise AssertionError(f"pin {pin!r} produced a formal success")


def test_wrong_case_set_digest_is_refused():
    bad = {**POLICY, "full_prequal_case_set_sha256": "0" * 64}
    try:
        payload(policy=bad)
    except ValueError as exc:
        assert "CASE_SET_NOT_FROZEN" in str(exc)
    else:
        raise AssertionError("wrong case-set digest produced a formal success")


def test_gate_must_carry_the_same_policy_digest():
    other = {**POLICY, "full_prequal_scope": "product-other"}
    try:
        payload(gate=bound_gate(other))
    except ValueError as exc:
        assert "GATE_POLICY_MISMATCH" in str(exc)
    else:
        raise AssertionError("gate bound to a different policy was accepted")


def check(**over):
    c = {"name": qc.NAME, "head_sha": SHA, "status": "completed",
         "conclusion": "success", "app": {"id": APP},
         "external_id": payload()["external_id"]}
    c.update(over)
    return c


def ruleset(integration=APP, present=True):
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
    assert ext["manifest_sha256"] == MAN and ext["cases"] == 291
    assert ext["publisher_app_id"] == APP


def test_verify_check_pass():
    assert qc.verify_check(check(), subject=SHA, scope=FULL, app_id=APP)["ok"] is True


def test_verify_check_requires_pinned_app():
    assert "APP_NOT_PINNED" in qc.verify_check(check(), subject=SHA)["problems"]


def test_verify_check_refuses_actions_app():
    out = qc.verify_check(check(app={"id": qc.ACTIONS_APP_ID}), subject=SHA,
                          app_id=qc.ACTIONS_APP_ID)
    assert "APP_IS_ACTIONS" in out["problems"]


def test_maker_check_rejected():
    out = qc.verify_check(check(app={"id": 111}), subject=SHA, app_id=APP)
    assert "APP_NOT_TRUSTED" in out["problems"]


def test_neutral_rejected():
    out = qc.verify_check(check(conclusion="neutral"), subject=SHA, app_id=APP)
    assert "NOT_SUCCESS" in out["problems"]


def test_wrong_subject_rejected():
    out = qc.verify_check(check(head_sha="c" * 40), subject=SHA, app_id=APP)
    assert "SUBJECT_MISMATCH" in out["problems"]


def test_external_tamper_rejected():
    ext = json.loads(check()["external_id"])
    ext["manifest_sha256"] = "d" * 64
    out = qc.verify_check(check(external_id=json.dumps(ext)), subject=SHA,
                          manifest_sha256=MAN, app_id=APP)
    assert "MANIFEST_MISMATCH" in out["problems"]


def test_repo_run_attempt_bound():
    out = qc.verify_check(check(), subject=SHA, repo="shw097-team/PA-ASES",
                          run=48351005214, attempt=1, app_id=APP)
    assert out["ok"] is True, out["problems"]
    bad = qc.verify_check(check(), subject=SHA, repo="other/repo",
                          run=1, attempt=2, app_id=APP)
    assert "REPO_MISMATCH" in bad["problems"]
    assert "RUN_MISMATCH" in bad["problems"]
    assert "ATTEMPT_MISMATCH" in bad["problems"]


def bound(**over):
    args = {"subject": SHA, "scope": FULL, "cases": 291, "app_id": APP,
            "repo": "shw097-team/PA-ASES", "run": 48351005214, "attempt": 1,
            "manifest_sha256": MAN}
    args.update(over)
    return args


def test_required_pass():
    out = qc.verify_required(ruleset(), [check()], **bound())
    assert out["ok"] is True, out["problems"]


def test_missing_required_rule():
    out = qc.verify_required(ruleset(present=False), [check()], subject=SHA, app_id=APP)
    assert "RULESET_MISSING_REQUIRED_CHECK" in out["problems"]


def test_required_app_must_match_dedicated_app():
    out = qc.verify_required(ruleset(integration=999), [check()], subject=SHA, app_id=APP)
    assert "REQUIRED_APP_MISMATCH" in out["problems"]


def test_required_source_cannot_be_empty():
    rs = {"rules": [{"type": "required_status_checks",
                     "parameters": {"required_status_checks": [
                         {"context": qc.NAME}]}}]}
    out = qc.verify_required(rs, [check()], subject=SHA, app_id=APP)
    assert "REQUIRED_APP_MISMATCH" in out["problems"]


def test_required_app_must_be_pinned():
    out = qc.verify_required(ruleset(), [check(name="other")], subject=SHA)
    assert "REQUIRED_APP_NOT_PINNED" in out["problems"]


def test_no_qualified_check():
    out = qc.verify_required(ruleset(), [check(name="other")], subject=SHA, app_id=APP)
    assert "NO_QUALIFIED_CHECK" in out["problems"]


def test_latest_failure_supersedes_older_success():
    older = check(completed_at="2026-01-01T00:00:00Z")
    newer = check(completed_at="2026-02-01T00:00:00Z", conclusion="failure")
    out = qc.verify_required(ruleset(), [newer, older], subject=SHA,
                             scope=FULL, app_id=APP)
    assert out["ok"] is False
    assert "LATEST_QUALIFIED_NOT_SUCCESS" in out["problems"]


def test_latest_success_passes_even_with_older_failure():
    older = check(completed_at="2026-01-01T00:00:00Z", conclusion="failure")
    newer = check(completed_at="2026-02-01T00:00:00Z")
    out = qc.verify_required(ruleset(), [older, newer], **bound())
    assert out["ok"] is True, out["problems"]


def test_required_verification_cannot_skip_a_binding():
    """A verifier that is told less must say so, not return ok."""
    out = qc.verify_required(ruleset(), [check()], subject=SHA, app_id=APP)
    assert out["ok"] is False
    for code in ("SCOPE_NOT_CHECKED", "CASE_COUNT_NOT_CHECKED", "REPO_NOT_CHECKED",
                 "RUN_NOT_CHECKED", "ATTEMPT_NOT_CHECKED",
                 "MANIFEST_SHA256_NOT_CHECKED"):
        assert code in out["problems"], code


def test_a_thin_scope_success_cannot_satisfy_the_full_required_check():
    ext = json.loads(check()["external_id"])
    ext.update({"scope": "product-thin", "cases": 226, "run": 999, "attempt": 7,
                "repo": "evil/fork", "manifest_sha256": "0" * 64})
    thin = check(external_id=json.dumps(ext))
    out = qc.verify_required(ruleset(), [thin], **bound())
    assert out["ok"] is False
    for code in ("SCOPE_MISMATCH", "CASE_COUNT_MISMATCH", "REPO_MISMATCH",
                 "RUN_MISMATCH", "ATTEMPT_MISMATCH", "MANIFEST_MISMATCH"):
        assert code in out["problems"], code


def test_rejected_cases_cannot_produce_a_success_payload():
    bad = {**MANIFEST, "product_subject": {
        **MANIFEST["product_subject"],
        "case_details": {f"case-{i}": "REJECTED" for i in range(291)}}}
    try:
        payload(manifest=bad)
    except ValueError as exc:
        assert "CASE_NOT_ACCEPTED" in str(exc)
    else:
        raise AssertionError("all-rejected case set produced a success payload")

import copy
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import promote_safe  # noqa: E402

CAND = "a" * 40
APP = 4242
FULL = "product-r312-full"
CASE_IDS = sorted(f"c{i}" for i in range(291))
UNION_SHA = hashlib.sha256(
    json.dumps(CASE_IDS, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
).hexdigest()
POLICY = {
    "schema_version": 1,
    "kind": "PAASES_RELEASE_POLICY",
    "publisher_app_id": APP,
    "full_prequal_scope": FULL,
    "full_prequal_cases": 291,
    "full_prequal_case_set_sha256": UNION_SHA,
    "trusted_principals": [],
}
GOOD = {
    "candidate_sha": CAND,
    "run_id": 48351005214,
    "attempt": 1,
    "approved_scope": FULL,
    "qualification": {
        "verdict": "PASS",
        "scope": FULL,
        "candidate_sha": CAND,
        "run_id": 48351005214,
        "attempt": 1,
        "product_subject": {"required": True, "ok": True, "required_checks_ok": True,
                            "case_details": {f"c{i}": "ACCEPTED" for i in range(291)}},
    },
    "artifacts": {"candidate-result": "b" * 64, "product-subject": "c" * 64,
                  "attested-result": "d" * 64},
    "ruleset": {"id": 28904758, "enforcement": "active", "bypass_actors": []},
    "main": {"current_sha": "e" * 40, "ancestor": True, "default_branch": "main"},
    "required_check": {"name": "pa-ase/qualified", "enforced": True, "conclusion": "success",
                       "subject_sha": CAND, "source": "trusted", "app_id": APP},
    "method": "protected-workflow-pr-merge",
    "fresh_seconds": 3600,
}


def gate(policy=POLICY, **over):
    doc = {"subject": CAND, "verdict": "ADMIT", "releasable": True, "phase": "PRE_CHECK",
           "scope": FULL, "policy_sha256": promote_safe._policy_digest(policy)}
    doc.update(over)
    return doc


def preflight_doc(**over):
    doc = {
        "phase": "PREFLIGHT",
        "candidate_sha": CAND,
        "approved_scope": FULL,
        "expected_qualification_verdict": "PASS",
        "expected_case_details": {f"c{i}": "ACCEPTED" for i in range(291)},
        "artifacts": {"candidate-result": "b" * 64, "product-subject": "c" * 64,
                      "attested-result": "d" * 64},
        "ruleset": {"id": 28904758, "enforcement": "active", "bypass_actors": []},
        "main": {"current_sha": "e" * 40, "ancestor": True, "default_branch": "main"},
        "method": "protected-workflow-pr-merge",
        "fresh_seconds": 3600,
    }
    doc.update(over)
    return doc


def test_positive_go():
    v = promote_safe.verify(GOOD, gate(), policy=POLICY)
    assert v["verdict"] == "GO", v
    assert v["no_protection_stop"] is True
    assert v["formal"] is True and v["promotable"] is True


def test_missing_named_artifact_refuses_even_with_other_digests():
    """A record with one arbitrary digest is not bound to the run artifacts."""
    doc = copy.deepcopy(GOOD)
    doc["artifacts"] = {"whatever-any-name": "a" * 64}
    v = promote_safe.verify(doc, gate(), policy=POLICY)
    assert v["verdict"] == "NO_GO"
    assert any(r.startswith("ARTIFACT_MISSING:") for r in v["reasons"])


def test_each_frozen_artifact_is_required():
    for name in ("candidate-result", "product-subject", "attested-result"):
        doc = copy.deepcopy(GOOD)
        doc["artifacts"].pop(name)
        v = promote_safe.verify(doc, gate(), policy=POLICY)
        assert v["verdict"] == "NO_GO", name
        assert f"ARTIFACT_MISSING:{name}" in v["reasons"]


def test_policy_missing_is_refused():
    v = promote_safe.verify(GOOD, gate())
    assert "POLICY_MISSING" in v["reasons"]


def test_planning_mode_is_not_promotable():
    v = promote_safe.verify(GOOD, require_release_gate=False, policy=POLICY)
    assert v["verdict"] == "GO"
    assert v["formal"] is False and v["promotable"] is False


def test_release_gate_required_missing_rejected():
    v = promote_safe.verify(GOOD, policy=POLICY)
    assert v["verdict"] == "NO_GO"
    assert "RELEASE_GATE_MISSING" in v["reasons"]


def test_release_gate_refuse_rejected():
    v = promote_safe.verify(GOOD, gate(verdict="REFUSE", releasable=False), policy=POLICY)
    assert "RELEASE_GATE_NOT_ADMIT" in v["reasons"]


def test_release_gate_subject_mismatch_rejected():
    v = promote_safe.verify(GOOD, gate(subject="f" * 40), policy=POLICY)
    assert "RELEASE_GATE_SUBJECT" in v["reasons"]


def test_release_gate_policy_mismatch_rejected():
    other = {**POLICY, "full_prequal_scope": "product-other"}
    v = promote_safe.verify(GOOD, gate(policy=other), policy=POLICY)
    assert "RELEASE_GATE_POLICY" in v["reasons"]


def test_release_gate_admit_matching_passes():
    v = promote_safe.verify(GOOD, gate(), policy=POLICY)
    assert v["verdict"] == "GO", v


def test_thin_scope_rejected():
    d = copy.deepcopy(GOOD)
    d["qualification"]["scope"] = "r25-flat-eol"
    v = promote_safe.verify(d, policy=POLICY)
    assert v["verdict"] == "NO_GO" and "SCOPE_MISMATCH" in v["reasons"]


def test_caller_chosen_thin_approved_scope_is_not_full_prequal():
    d = copy.deepcopy(GOOD)
    d["approved_scope"] = "product-thin"
    d["qualification"]["scope"] = "product-thin"
    v = promote_safe.verify(d, policy=POLICY)
    assert "SCOPE_NOT_FULL_PREQUAL" in v["reasons"]


def test_prefix_scope_rejected():
    d = copy.deepcopy(GOOD)
    d["qualification"]["scope"] = FULL + "-extra"
    v = promote_safe.verify(d, policy=POLICY)
    assert "SCOPE_MISMATCH" in v["reasons"]


def test_wildcard_or_unfrozen_scope_rejected():
    d = copy.deepcopy(GOOD)
    d.pop("approved_scope")
    assert "SCOPE_NOT_FROZEN" in promote_safe.verify(d, policy=POLICY)["reasons"]
    d = copy.deepcopy(GOOD)
    d["approved_scope"] = "product-*"
    assert "SCOPE_NOT_FROZEN" in promote_safe.verify(d, policy=POLICY)["reasons"]


def test_partial_case_set_rejected():
    d = copy.deepcopy(GOOD)
    d["qualification"]["product_subject"]["case_details"] = {
        f"c{i}": "ACCEPTED" for i in range(226)
    }
    v = promote_safe.verify(d, policy=POLICY)
    assert "CASE_SET_NOT_FULL_PREQUAL" in v["reasons"]


def test_required_check_app_must_match_publisher_policy():
    d = copy.deepcopy(GOOD)
    d["required_check"]["app_id"] = 15368
    v = promote_safe.verify(d, gate(), policy=POLICY)
    assert "REQUIRED_CHECK_APP" in v["reasons"]


def test_product_subject_not_ok_rejected():
    d = copy.deepcopy(GOOD)
    d["qualification"]["product_subject"]["required"] = False
    v = promote_safe.verify(d, policy=POLICY)
    assert "PRODUCT_SUBJECT_NOT_OK" in v["reasons"]


def test_run_mismatch_rejected():
    d = copy.deepcopy(GOOD)
    d["run_id"] = 1
    v = promote_safe.verify(d, policy=POLICY)
    assert "RUN_ID_MISMATCH" in v["reasons"]


def test_bypass_actor_rejected():
    d = copy.deepcopy(GOOD)
    d["ruleset"]["bypass_actors"] = [{"actor_id": 1}]
    v = promote_safe.verify(d, policy=POLICY)
    assert "BYPASS_ACTORS_PRESENT" in v["reasons"]


def test_non_ancestor_rejected():
    d = copy.deepcopy(GOOD)
    d["main"]["ancestor"] = False
    v = promote_safe.verify(d, policy=POLICY)
    assert "CANDIDATE_NOT_ANCESTOR" in v["reasons"]


def test_required_check_missing_rejected():
    d = copy.deepcopy(GOOD)
    d["required_check"]["enforced"] = False
    v = promote_safe.verify(d, policy=POLICY)
    assert "REQUIRED_CHECK_NOT_ENFORCED" in v["reasons"]


def test_unsafe_method_rejected():
    d = copy.deepcopy(GOOD)
    d["method"] = "disable-ruleset"
    v = promote_safe.verify(d, policy=POLICY)
    assert "UNSAFE_METHOD" in v["reasons"]


# --- phase ordering: PREFLIGHT -> gate(PRE_CHECK) -> check -> FINAL --------

def test_preflight_ready_needs_no_gate_and_no_check():
    v = promote_safe.verify(preflight_doc(), require_release_gate=False, policy=POLICY)
    assert v["verdict"] == "PREFLIGHT_READY", v["reasons"]
    assert v["phase"] == "PREFLIGHT"
    assert v["formal"] is False and v["promotable"] is False


def test_preflight_cannot_claim_a_check_success():
    d = preflight_doc(required_check={"name": "pa-ase/qualified", "enforced": True,
                                      "conclusion": "success", "subject_sha": CAND,
                                      "source": "trusted", "app_id": APP})
    v = promote_safe.verify(d, require_release_gate=False, policy=POLICY)
    assert v["verdict"] == "NO_GO"
    assert "PREFLIGHT_CLAIMS_CHECK" in v["reasons"]


def test_preflight_cannot_take_a_gate():
    v = promote_safe.verify(preflight_doc(), gate(), policy=POLICY)
    assert v["verdict"] == "NO_GO"
    assert "PREFLIGHT_TAKES_NO_GATE" in v["reasons"]


def test_preflight_cannot_be_formal_or_promotable():
    d = preflight_doc()
    v = promote_safe.verify(d, policy=POLICY)
    assert v["verdict"] == "NO_GO"
    assert "PREFLIGHT_IS_NOT_FORMAL" in v["reasons"]


def test_preflight_scope_and_case_set_are_frozen():
    d = preflight_doc(approved_scope="product-thin")
    v = promote_safe.verify(d, require_release_gate=False, policy=POLICY)
    assert "SCOPE_NOT_FULL_PREQUAL" in v["reasons"]
    d = preflight_doc(expected_case_details={f"c{i}": "ACCEPTED" for i in range(226)})
    v = promote_safe.verify(d, require_release_gate=False, policy=POLICY)
    assert "CASE_SET_NOT_FULL_PREQUAL" in v["reasons"]


def test_final_gate_must_be_pre_check_phase():
    v = promote_safe.verify(GOOD, gate(phase="FINAL"), policy=POLICY)
    assert v["verdict"] == "NO_GO"
    assert "RELEASE_GATE_PHASE" in v["reasons"]
    v = promote_safe.verify(GOOD, gate(phase=None), policy=POLICY)
    assert "RELEASE_GATE_PHASE" in v["reasons"]


def test_final_promotion_requires_the_check():
    d = copy.deepcopy(GOOD)
    d["required_check"]["conclusion"] = "failure"
    v = promote_safe.verify(d, gate(), policy=POLICY)
    assert v["verdict"] == "NO_GO"
    assert "REQUIRED_CHECK_NOT_SUCCESS" in v["reasons"]


def test_chain_terminates_without_mutual_recursion():
    """PREFLIGHT is provable with no gate and no check; the gate needs only the
    preflight; the check needs only the gate; FINAL needs only gate+check."""
    pre = promote_safe.verify(preflight_doc(), require_release_gate=False,
                              policy=POLICY)
    assert pre["verdict"] == "PREFLIGHT_READY"
    gate_doc = {"subject": CAND, "verdict": "ADMIT", "releasable": True,
                "phase": "PRE_CHECK", "scope": FULL,
                "policy_sha256": promote_safe._policy_digest(POLICY)}
    fin = promote_safe.verify(GOOD, gate_doc, policy=POLICY)
    assert fin["verdict"] == "GO"


def test_stale_rejected():
    d = copy.deepcopy(GOOD)
    d["fresh_seconds"] = 8 * 24 * 3600
    v = promote_safe.verify(d, policy=POLICY)
    assert "STALE_OR_UNKNOWN_FRESHNESS" in v["reasons"]


# --- the 291-case set itself must be frozen, not merely counted -------------

def test_unpinned_case_set_is_refused():
    """A trusted policy that never froze the exact set cannot produce a GO."""
    p = {k: v for k, v in POLICY.items() if k != "full_prequal_case_set_sha256"}
    v = promote_safe.verify(GOOD, gate(p), policy=p)
    assert v["verdict"] == "NO_GO"
    assert "CASE_SET_NOT_PINNED" in v["reasons"]


def test_null_or_malformed_case_set_pin_is_refused():
    for pin in (None, "", "0" * 63, "z" * 64):
        p = {**POLICY, "full_prequal_case_set_sha256": pin}
        v = promote_safe.verify(GOOD, gate(p), policy=p)
        assert "CASE_SET_NOT_PINNED" in v["reasons"], pin


def test_wrong_case_set_digest_is_refused():
    p = {**POLICY, "full_prequal_case_set_sha256": "0" * 64}
    v = promote_safe.verify(GOOD, gate(p), policy=p)
    assert "CASE_SET_NOT_FROZEN" in v["reasons"]


def test_preflight_must_also_freeze_the_exact_set():
    p = {k: v for k, v in POLICY.items() if k != "full_prequal_case_set_sha256"}
    v = promote_safe.verify(preflight_doc(), require_release_gate=False, policy=p)
    assert v["verdict"] == "NO_GO"
    assert "CASE_SET_NOT_PINNED" in v["reasons"]


def test_rejected_cases_are_not_promotable():
    d = copy.deepcopy(GOOD)
    d["qualification"]["product_subject"]["case_details"] = {
        f"c{i}": "REJECTED" for i in range(291)}
    v = promote_safe.verify(d, gate(), policy=POLICY)
    assert v["verdict"] == "NO_GO"
    assert "CASE_NOT_ACCEPTED" in v["reasons"]

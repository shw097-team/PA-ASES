import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import promote_safe  # noqa: E402

CAND = "a" * 40
GOOD = {
    "candidate_sha": CAND,
    "run_id": 48105580467,
    "attempt": 1,
    "approved_scope": "product-r25-vnext",
    "qualification": {
        "verdict": "PASS",
        "scope": "product-r25-vnext",
        "candidate_sha": CAND,
        "run_id": 48105580467,
        "attempt": 1,
        "product_subject": {"required": True, "ok": True, "required_checks_ok": True},
    },
    "artifacts": {"candidate-result": "b" * 64, "product-subject": "c" * 64,
                  "attested-result": "d" * 64},
    "ruleset": {"id": 28907936, "enforcement": "active", "bypass_actors": []},
    "main": {"current_sha": "e" * 40, "ancestor": True, "default_branch": "main"},
    "required_check": {"name": "pa-ase/qualified", "enforced": True, "conclusion": "success",
                       "subject_sha": CAND, "source": "trusted"},
    "method": "protected-workflow-pr-merge",
    "fresh_seconds": 3600,
}


def test_positive_go():
    gate = {"subject": CAND, "verdict": "ADMIT", "releasable": True}
    v = promote_safe.verify(GOOD, gate)
    assert v["verdict"] == "GO", v
    assert v["no_protection_stop"] is True
    assert v["formal"] is True and v["promotable"] is True


def test_planning_mode_is_not_promotable():
    v = promote_safe.verify(GOOD, require_release_gate=False)
    assert v["verdict"] == "GO"
    assert v["formal"] is False and v["promotable"] is False


def test_release_gate_required_missing_rejected():
    v = promote_safe.verify(GOOD)
    assert v["verdict"] == "NO_GO"
    assert "RELEASE_GATE_MISSING" in v["reasons"]


def test_release_gate_refuse_rejected():
    gate = {"subject": CAND, "verdict": "REFUSE", "releasable": False}
    v = promote_safe.verify(GOOD, gate, require_release_gate=True)
    assert "RELEASE_GATE_NOT_ADMIT" in v["reasons"]


def test_release_gate_subject_mismatch_rejected():
    gate = {"subject": "f" * 40, "verdict": "ADMIT", "releasable": True}
    v = promote_safe.verify(GOOD, gate, require_release_gate=True)
    assert "RELEASE_GATE_SUBJECT" in v["reasons"]


def test_release_gate_admit_matching_passes():
    gate = {"subject": CAND, "verdict": "ADMIT", "releasable": True}
    v = promote_safe.verify(GOOD, gate, require_release_gate=True)
    assert v["verdict"] == "GO", v


def test_thin_scope_rejected():
    d = copy.deepcopy(GOOD)
    d["qualification"]["scope"] = "r25-flat-eol"
    v = promote_safe.verify(d)
    assert v["verdict"] == "NO_GO" and "SCOPE_MISMATCH" in v["reasons"]


def test_prefix_scope_rejected():
    d = copy.deepcopy(GOOD)
    d["qualification"]["scope"] = "product-r25-vnext-extra"
    v = promote_safe.verify(d)
    assert "SCOPE_MISMATCH" in v["reasons"]


def test_wildcard_or_unfrozen_scope_rejected():
    d = copy.deepcopy(GOOD)
    d.pop("approved_scope")
    assert "SCOPE_NOT_FROZEN" in promote_safe.verify(d)["reasons"]
    d = copy.deepcopy(GOOD)
    d["approved_scope"] = "product-*"
    assert "SCOPE_NOT_FROZEN" in promote_safe.verify(d)["reasons"]


def test_product_subject_not_ok_rejected():
    d = copy.deepcopy(GOOD)
    d["qualification"]["product_subject"]["required"] = False
    v = promote_safe.verify(d)
    assert "PRODUCT_SUBJECT_NOT_OK" in v["reasons"]


def test_run_mismatch_rejected():
    d = copy.deepcopy(GOOD)
    d["run_id"] = 1
    v = promote_safe.verify(d)
    assert "RUN_ID_MISMATCH" in v["reasons"]


def test_bypass_actor_rejected():
    d = copy.deepcopy(GOOD)
    d["ruleset"]["bypass_actors"] = [{"actor_id": 1}]
    v = promote_safe.verify(d)
    assert "BYPASS_ACTORS_PRESENT" in v["reasons"]


def test_non_ancestor_rejected():
    d = copy.deepcopy(GOOD)
    d["main"]["ancestor"] = False
    v = promote_safe.verify(d)
    assert "CANDIDATE_NOT_ANCESTOR" in v["reasons"]


def test_required_check_missing_rejected():
    d = copy.deepcopy(GOOD)
    d["required_check"]["enforced"] = False
    v = promote_safe.verify(d)
    assert "REQUIRED_CHECK_NOT_ENFORCED" in v["reasons"]


def test_unsafe_method_rejected():
    d = copy.deepcopy(GOOD)
    d["method"] = "disable-ruleset"
    v = promote_safe.verify(d)
    assert "UNSAFE_METHOD" in v["reasons"]


def test_stale_rejected():
    d = copy.deepcopy(GOOD)
    d["fresh_seconds"] = 8 * 24 * 3600
    v = promote_safe.verify(d)
    assert "STALE_OR_UNKNOWN_FRESHNESS" in v["reasons"]

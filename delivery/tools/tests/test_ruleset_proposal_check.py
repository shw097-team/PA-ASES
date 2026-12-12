"""The ruleset proposal must preserve every live protection and pin a dedicated App."""
import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import ruleset_proposal_check as rc
import make_ruleset_proposal as mk

PROPOSAL = json.loads((Path(__file__).resolve().parents[2]
                       / "W1-REQUIRED-CHECK-PROPOSAL.json").read_text(encoding="utf-8"))
APP = 4242

LIVE = {
    "id": 28904758,
    "enforcement": "active",
    "bypass_actors": [],
    "conditions": {"ref_name": {"include": ["~DEFAULT_BRANCH"], "exclude": []}},
    "rules": [
        {"type": "deletion"},
        {"type": "non_fast_forward"},
        {"type": "pull_request",
         "parameters": {
             "required_approving_review_count": 0,
             "dismiss_stale_reviews_on_push": False,
             "require_code_owner_review": False,
             "require_last_push_approval": False,
             "required_review_thread_resolution": False,
             "require_extra_approval_for_unattributed_changes": True,
             "allowed_merge_methods": ["merge", "squash", "rebase"],
         }},
    ],
}


def proposal(app=APP):
    doc = copy.deepcopy(PROPOSAL)
    pr = next(r for r in doc["rules"] if r["type"] == "pull_request")
    pr["parameters"]["require_extra_approval_for_unattributed_changes"] = True
    pr["parameters"]["allowed_merge_methods"] = ["merge", "squash", "rebase"]
    rule = next(r for r in doc["rules"] if r["type"] == "required_status_checks")
    rule["parameters"]["required_status_checks"][0]["integration_id"] = app
    return doc


def test_proposal_with_live_preservation_passes():
    out = rc.evaluate(proposal(), LIVE, app_id=APP)
    assert out["verdict"] == "PASS", out["problems"]


def test_generated_proposal_preserves_live_and_passes():
    generated = mk.build(LIVE, APP)
    out = rc.evaluate(generated, LIVE, app_id=APP)
    assert out["verdict"] == "PASS", out["problems"]
    assert generated["rules"][2]["parameters"][
        "require_extra_approval_for_unattributed_changes"] is True


def test_generator_refuses_actions_app():
    try:
        mk.build(LIVE, 15368)
    except ValueError as exc:
        assert "APP_ID_IS_ACTIONS" in str(exc)
    else:
        raise AssertionError("Actions app accepted as dedicated publisher")


def test_shipped_proposal_drops_live_extra_approval():
    out = rc.evaluate(PROPOSAL, LIVE, app_id=APP)
    assert out["verdict"] == "REFUSE"
    assert ("DOWNGRADES_LIVE_PARAM:pull_request."
            "require_extra_approval_for_unattributed_changes") in out["problems"]


def test_actions_app_is_refused():
    out = rc.evaluate(proposal(15368), LIVE, app_id=15368)
    assert "APP_ID_IS_ACTIONS" in out["problems"]


def test_app_must_be_pinned():
    out = rc.evaluate(proposal(), LIVE)
    assert "APP_ID_NOT_PINNED" in out["problems"]


def test_live_readback_is_required():
    out = rc.evaluate(proposal())
    assert "LIVE_NOT_CHECKED" in out["problems"]
    assert out["verdict"] == "REFUSE"


def test_an_empty_live_dump_cannot_pass():
    """No live rules means nothing to preserve; that is not a pass."""
    for live in ({}, {"rules": []}, {"rules": [{}]}, {"rules": ["deletion"]}):
        out = rc.evaluate(proposal(), live, app_id=APP)
        assert out["verdict"] == "REFUSE", live
        assert "LIVE_UNUSABLE" in out["problems"], live


def test_missing_required_rule_refused():
    bad = proposal()
    bad["rules"] = [r for r in bad["rules"] if r["type"] != "required_status_checks"]
    assert "MISSING_RULES:required_status_checks" in rc.evaluate(bad, LIVE, app_id=APP)["problems"]


def test_bypass_refused():
    bad = proposal()
    bad["bypass_actors"] = [{"actor_id": 1, "actor_type": "User",
                             "bypass_mode": "always"}]
    assert "BYPASS_ACTORS_PRESENT" in rc.evaluate(bad, LIVE, app_id=APP)["problems"]


def test_non_strict_refused():
    bad = proposal()
    rule = next(r for r in bad["rules"] if r["type"] == "required_status_checks")
    rule["parameters"]["strict_required_status_checks_policy"] = False
    assert "STRICT_POLICY_MISSING" in rc.evaluate(bad, LIVE, app_id=APP)["problems"]


def test_wrong_app_refused():
    bad = proposal()
    rule = next(r for r in bad["rules"] if r["type"] == "required_status_checks")
    rule["parameters"]["required_status_checks"][0]["integration_id"] = 999
    assert "QUALIFIED_CHECK_APP_MISMATCH" in rc.evaluate(bad, LIVE, app_id=APP)["problems"]


def test_live_downgrade_refused():
    live = copy.deepcopy(LIVE)
    live["rules"].append({"type": "update"})
    live["conditions"]["ref_name"]["include"].append("refs/heads/release")
    out = rc.evaluate(proposal(), live, app_id=APP)
    assert out["verdict"] == "REFUSE"
    assert any(p.startswith("DOWNGRADES_LIVE_RULES") for p in out["problems"])
    assert any(p.startswith("DROPS_LIVE_REFS") for p in out["problems"])

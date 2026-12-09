import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import ruleset_proposal_check as rc

PROPOSAL = json.loads((Path(__file__).resolve().parents[2]
                       / "W1-REQUIRED-CHECK-PROPOSAL.json").read_text(encoding="utf-8"))


def test_current_proposal_passes():
    out = rc.evaluate(PROPOSAL)
    assert out["verdict"] == "PASS", out["problems"]


def test_missing_required_rule_refused():
    bad = copy.deepcopy(PROPOSAL)
    bad["rules"] = [r for r in bad["rules"] if r["type"] != "required_status_checks"]
    assert "MISSING_RULES:required_status_checks" in rc.evaluate(bad)["problems"]


def test_bypass_refused():
    bad = copy.deepcopy(PROPOSAL)
    bad["bypass_actors"] = [{"actor_id": 1, "actor_type": "User",
                             "bypass_mode": "always"}]
    assert "BYPASS_ACTORS_PRESENT" in rc.evaluate(bad)["problems"]


def test_non_strict_refused():
    bad = copy.deepcopy(PROPOSAL)
    rule = next(r for r in bad["rules"] if r["type"] == "required_status_checks")
    rule["parameters"]["strict_required_status_checks_policy"] = False
    assert "STRICT_POLICY_MISSING" in rc.evaluate(bad)["problems"]


def test_wrong_app_refused():
    bad = copy.deepcopy(PROPOSAL)
    rule = next(r for r in bad["rules"] if r["type"] == "required_status_checks")
    rule["parameters"]["required_status_checks"][0]["integration_id"] = 999
    assert "QUALIFIED_CHECK_APP_MISMATCH" in rc.evaluate(bad)["problems"]


def test_live_downgrade_refused():
    live = {"rules": [{"type": "deletion"}, {"type": "update"}],
            "conditions": {"ref_name": {"include": ["~DEFAULT_BRANCH",
                                                    "refs/heads/release"]}}}
    out = rc.evaluate(PROPOSAL, live)
    assert out["verdict"] == "REFUSE"
    assert any(p.startswith("DOWNGRADES_LIVE_RULES") for p in out["problems"])
    assert any(p.startswith("DROPS_LIVE_REFS") for p in out["problems"])

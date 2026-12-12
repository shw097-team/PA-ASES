"""Shipped deployment artifacts may not contradict the enforced contract.

The retired R23 payloads pinned the required check to the shared Actions app
(15368) and dropped the live rules.  Applying them would install a gate the
current consumers refuse, so each artifact must say so explicitly instead of
looking deployable.
"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import make_ruleset_proposal as mk  # noqa: E402

DELIVERY = Path(__file__).resolve().parents[2]

LIVE = {"rules": [{"type": "deletion"}, {"type": "non_fast_forward"},
                  {"type": "pull_request"}]}


def test_retired_ruleset_payload_is_not_deployable():
    doc = json.loads((DELIVERY / "W1-ruleset-main.json").read_text(encoding="utf-8"))
    assert doc["status"] == "NOT_DEPLOYABLE"
    assert "rules" not in doc, "a deployable-looking rules array would be applied"
    assert doc["regenerate"], "must point at the only lawful generator"


def test_shared_actions_app_can_never_be_regenerated():
    try:
        mk.build(LIVE, mk.ACTIONS_APP_ID)
    except ValueError as exc:
        assert "APP_ID_IS_ACTIONS" in str(exc)
    else:
        raise AssertionError("the shared Actions app was accepted as publisher")


def test_regenerated_proposal_preserves_every_live_rule():
    doc = mk.build(LIVE, 4242)
    types = {r["type"] for r in doc["rules"]}
    assert {"deletion", "non_fast_forward", "pull_request",
            "required_status_checks"} <= types
    entry = next(c for c in doc["rules"]
                 if c["type"] == "required_status_checks")
    checks = entry["parameters"]["required_status_checks"]
    assert checks == [{"context": "pa-ase/qualified", "integration_id": 4242}]


def test_retired_check_job_says_it_is_not_deployable():
    text = (DELIVERY / "W1-qualified-check-job.yml").read_text(encoding="utf-8")
    assert "NOT_DEPLOYABLE" in text


def test_publisher_app_requests_only_the_checks_permission():
    """The App creation payload is the least-privilege contract, so lock it."""
    doc = json.loads((DELIVERY / "publisher-app-manifest.json").read_text(encoding="utf-8"))
    assert doc["default_permissions"] == {
        "checks": "write", "contents": "read", "metadata": "read"}
    assert doc["public"] is False
    assert doc["default_events"] == []


def test_full291_producer_fragment_is_wellformed_and_uses_no_shared_identity():
    yaml = pytest.importorskip("yaml")
    doc = yaml.safe_load(
        (DELIVERY / "W1-full291-producer-job.yml").read_text(encoding="utf-8"))
    job = doc["produce-full-291"]
    assert job["needs"] == ["evaluate", "attest"]
    rendered = json.dumps(job)
    assert "github.token" not in rendered and "GH_TOKEN" not in rendered
    steps = job["steps"]
    checkout = next(s for s in steps if str(s.get("uses", "")).startswith("actions/checkout"))
    assert checkout["with"]["ref"] == "trust-root"
    # The evaluate job does not export the resolved SHA, so the fragment must
    # resolve the same workflow_call input itself instead of referencing a
    # nonexistent output.
    assert "needs.evaluate.outputs.candidate" not in rendered
    assert "inputs.candidate_sha" in rendered
    resolve = next(s for s in steps if s.get("id") == "resolve")
    assert "sha=$SHA" in resolve["run"]
    assert "candidate_sha is required" in resolve["run"]
    assemble = next(s for s in steps if "producer_full291.py" in s.get("run", ""))
    assert "--contract-approval" in assemble["run"]
    assert "RUNNER_TEMP/RESULT-MANIFEST-291.json" in assemble["run"]
    bind = [s for s in steps if "manifest digest mismatch" in s.get("run", "")]
    assert bind and "manifest_sha256" in json.dumps(bind[0]["env"])
    uploads = [s["with"]["name"] for s in steps
               if str(s.get("uses", "")).startswith("actions/upload-artifact")]
    assert uploads == ["result-manifest-291"]

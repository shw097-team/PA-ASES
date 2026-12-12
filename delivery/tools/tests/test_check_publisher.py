"""Tests for the dedicated qualified-check publisher."""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import check_publisher as cp
from qualified_check import NAME, policy_digest

ROOT = Path(__file__).resolve().parents[3]


def test_policy_pin_is_canonical_json_not_the_file_hash():
    """The documented pin is canonical JSON; the file bytes hash differently.

    ``PAASES_POLICY_SHA256`` is compared to ``policy_digest(policy)`` in both
    pin consumers.  A human following a "file SHA-256" instruction would be
    refused every time, so the two must not be treated as interchangeable.
    """
    path = ROOT / "delivery" / "RELEASE-POLICY.json"
    policy = json.loads(path.read_text(encoding="utf-8"))
    assert cp.policy_digest(policy) != cp.sha256_file(path)


SHA = "a" * 40
MAN = "b" * 64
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


def gate(verdict="ADMIT", policy=POLICY):
    return {"kind": "RELEASE_GATE_VERDICT", "subject": SHA, "verdict": verdict,
            "phase": "PRE_CHECK",
            "releasable": verdict == "ADMIT", "scope": FULL,
            "policy_sha256": policy_digest(policy)}


def manifest(scope=FULL, cases=291):
    return {
        "kind": "QUALIFICATION_RESULT_MANIFEST",
        "verdict": "PASS",
        "candidate_sha": SHA,
        "scope": scope,
        "run_id": 123,
        "run_attempt": "1",
        "product_subject": {"required": True, "ok": True, "required_checks_ok": True,
                            "case_details": {f"c{i}": "ACCEPTED" for i in range(cases)}},
    }


def test_dry_run_builds_bound_payload():
    out = cp.publish(gate=gate(), manifest=manifest(), manifest_sha256=MAN,
                     repo="owner/repo", policy=POLICY, dry_run=True)
    assert out["verdict"] == "DRY_RUN"
    ext = json.loads(out["payload"]["external_id"])
    assert ext["subject"] == SHA and ext["manifest_sha256"] == MAN
    assert ext["publisher_app_id"] == APP
    assert out["payload"]["conclusion"] == "success"


def test_scoped_thin_run_is_refused():
    out = cp.publish(gate=gate(), manifest=manifest("product-thin", 226),
                     manifest_sha256=MAN, repo="owner/repo", policy=POLICY,
                     dry_run=True)
    assert out["verdict"] == "REFUSED"
    assert out["reason"] in ("SCOPE_NOT_FULL_PREQUAL", "CASE_COUNT_NOT_FULL_PREQUAL")


def test_refuse_gate_does_not_publish():
    out = cp.publish(gate=gate("REFUSE"), manifest=manifest(), manifest_sha256=MAN,
                     repo="owner/repo", policy=POLICY, dry_run=True)
    assert out["verdict"] == "REFUSED" and out["reason"] == "GATE_NOT_ADMIT_FOR_SUBJECT"


def test_missing_policy_is_refused():
    out = cp.publish(gate=gate(), manifest=manifest(), manifest_sha256=MAN,
                     repo="owner/repo", dry_run=True)
    assert out["verdict"] == "REFUSED" and out["reason"] == "POLICY_MISSING"


def test_actions_app_is_refused():
    bad = {**POLICY, "publisher_app_id": 15368}
    out = cp.publish(gate=gate(policy=bad), manifest=manifest(), manifest_sha256=MAN,
                     repo="owner/repo", policy=bad, dry_run=True)
    assert out["verdict"] == "REFUSED" and out["reason"] == "PUBLISHER_APP_IS_ACTIONS"


def test_live_requires_publisher_token():
    out = cp.publish(gate=gate(), manifest=manifest(), manifest_sha256=MAN,
                     repo="owner/repo", policy=POLICY, token="", dry_run=False,
                     policy_pin=policy_digest(POLICY))
    assert out["verdict"] == "REFUSED" and out["reason"] == "PUBLISHER_TOKEN_MISSING"


def test_live_requires_policy_pin():
    out = cp.publish(gate=gate(), manifest=manifest(), manifest_sha256=MAN,
                     repo="owner/repo", policy=POLICY, token="t", dry_run=False,
                     client=Fake())
    assert out["verdict"] == "REFUSED" and out["reason"] == "POLICY_PIN_MISSING"
    bad = cp.publish(gate=gate(), manifest=manifest(), manifest_sha256=MAN,
                     repo="owner/repo", policy=POLICY, token="t", dry_run=False,
                     client=Fake(), policy_pin="0" * 64)
    assert bad["verdict"] == "REFUSED" and bad["reason"] == "POLICY_PIN_MISMATCH"


class Fake:
    def __init__(self, app_id=APP, conclusion="success"):
        self.payload = None
        self.app_id = app_id
        self.conclusion = conclusion

    def post_check_run(self, payload):
        self.payload = payload
        return {"id": 7}

    def get_check_run(self, check_id):
        return {"id": check_id, "name": NAME, "head_sha": SHA,
                "status": "completed", "conclusion": self.conclusion,
                "app": {"id": self.app_id},
                "external_id": self.payload["external_id"]}


def test_live_publish_reads_back_exact_check():
    fake = Fake()
    out = cp.publish(gate=gate(), manifest=manifest(), manifest_sha256=MAN,
                     repo="owner/repo", policy=POLICY, token="t", dry_run=False,
                     client=fake, policy_pin=policy_digest(POLICY))
    assert out["verdict"] == "PUBLISHED"
    assert out["check_id"] == 7 and out["check"]["app_id"] == APP


def test_readback_from_wrong_app_is_refused():
    fake = Fake(app_id=999)
    out = cp.publish(gate=gate(), manifest=manifest(), manifest_sha256=MAN,
                     repo="owner/repo", policy=POLICY, token="t", dry_run=False,
                     client=fake, policy_pin=policy_digest(POLICY))
    assert out["verdict"] == "REFUSED"
    assert "APP_NOT_TRUSTED" in out["problems"]

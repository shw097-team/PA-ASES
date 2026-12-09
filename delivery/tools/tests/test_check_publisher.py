"""Tests for the dedicated qualified-check publisher."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import check_publisher as cp
from qualified_check import ACTIONS_APP_ID, NAME

SHA = "a" * 40
MAN = "b" * 64


def gate(verdict="ADMIT"):
    return {"kind": "RELEASE_GATE_VERDICT", "subject": SHA, "verdict": verdict,
            "releasable": verdict == "ADMIT"}


def manifest():
    return {
        "kind": "QUALIFICATION_RESULT_MANIFEST",
        "verdict": "PASS",
        "candidate_sha": SHA,
        "scope": "product-thin",
        "run_id": 123,
        "run_attempt": "1",
        "product_subject": {"required": True, "ok": True, "required_checks_ok": True,
                            "case_details": {f"c{i}": {} for i in range(226)}},
    }


def test_dry_run_builds_bound_payload():
    out = cp.publish(gate=gate(), manifest=manifest(), manifest_sha256=MAN,
                     repo="owner/repo", dry_run=True)
    assert out["verdict"] == "DRY_RUN"
    ext = json.loads(out["payload"]["external_id"])
    assert ext["subject"] == SHA and ext["manifest_sha256"] == MAN
    assert out["payload"]["conclusion"] == "success"


def test_refuse_gate_does_not_publish():
    out = cp.publish(gate=gate("REFUSE"), manifest=manifest(), manifest_sha256=MAN,
                     repo="owner/repo", dry_run=True)
    assert out["verdict"] == "REFUSED" and out["reason"] == "GATE_NOT_ADMIT_FOR_SUBJECT"


def test_live_requires_publisher_token():
    out = cp.publish(gate=gate(), manifest=manifest(), manifest_sha256=MAN,
                     repo="owner/repo", token="", dry_run=False)
    assert out["verdict"] == "REFUSED" and out["reason"] == "PUBLISHER_TOKEN_MISSING"


class Fake:
    def __init__(self, app_id=ACTIONS_APP_ID, conclusion="success"):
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
                     repo="owner/repo", token="t", dry_run=False, client=fake)
    assert out["verdict"] == "PUBLISHED"
    assert out["check_id"] == 7 and out["check"]["app_id"] == ACTIONS_APP_ID


def test_readback_from_wrong_app_is_refused():
    fake = Fake(app_id=999)
    out = cp.publish(gate=gate(), manifest=manifest(), manifest_sha256=MAN,
                     repo="owner/repo", token="t", dry_run=False, client=fake)
    assert out["verdict"] == "REFUSED"
    assert "APP_NOT_TRUSTED" in out["problems"]


def test_dedicated_app_id_is_pinned_not_hardcoded():
    fake = Fake(app_id=4242)
    out = cp.publish(gate=gate(), manifest=manifest(), manifest_sha256=MAN,
                     repo="owner/repo", token="t", dry_run=False, client=fake,
                     app_id=4242)
    assert out["verdict"] == "PUBLISHED" and out["check"]["app_id"] == 4242
    default = cp.publish(gate=gate(), manifest=manifest(), manifest_sha256=MAN,
                         repo="owner/repo", token="t", dry_run=False, client=fake)
    assert default["verdict"] == "REFUSED"

"""Fail-closed tests for the promotion executor (fake client, no network)."""
import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from promote_apply import apply  # noqa: E402

CAND = "3743fc746123deb536827c1307eb228a85b9d02b"
MAIN = "4652d8dd7031fcf6ce9c62fa814868107aa91444"


def record():
    return {
        "candidate_sha": CAND,
        "run_id": 48127261693,
        "attempt": 1,
        "qualification": {
            "verdict": "PASS", "scope": "product-r25-mainline", "run_id": 48127261693,
            "attempt": 1, "candidate_sha": CAND,
            "product_subject": {"required": True, "ok": True, "required_checks_ok": True},
        },
        "artifacts": {k: "a" * 64 for k in ("candidate-result", "attested-result", "product-subject")},
        "ruleset": {"id": 28907936, "enforcement": "active", "bypass_actors": []},
        "main": {"current_sha": MAIN, "ancestor": True, "default_branch": "main"},
        "required_check": {"name": "pa-ase/qualified", "enforced": True, "conclusion": "success",
                           "subject_sha": CAND, "source": "trusted"},
        "method": "approved-fast-forward",
        "fresh_seconds": 60,
    }


class Fake:
    def __init__(self, ref=MAIN, ruleset=None, ancestor=True, fail_update=False, lost_update=False):
        self.ref = ref
        self.ruleset = ruleset or {"enforcement": "active", "bypass_actors": []}
        self.ancestor = ancestor
        self.fail_update = fail_update
        self.lost_update = lost_update
        self.updated = []

    def get_ref(self, name):
        return self.ref

    def get_ruleset(self, rid):
        return self.ruleset

    def is_ancestor(self, base, head):
        return self.ancestor

    def update_ref(self, name, sha, force=False):
        if force:
            raise AssertionError("force push attempted")
        if self.fail_update:
            raise RuntimeError("denied")
        self.updated.append(sha)
        if not self.lost_update:
            self.ref = sha


def test_applies_fast_forward():
    c = Fake()
    res = apply(record(), c, now="t")
    assert res["verdict"] == "APPLIED"
    assert c.updated == [CAND]
    assert res["forced"] is False


def test_refuses_when_verify_fails():
    bad = record()
    bad["required_check"]["enforced"] = False
    assert apply(bad, Fake())["stage"] == "verify"


def test_refuses_if_main_moved():
    assert apply(record(), Fake(ref="b" * 40))["stage"] == "live_main"


def test_refuses_live_bypass_actors():
    c = Fake(ruleset={"enforcement": "active", "bypass_actors": [{"actor_id": 1}]})
    assert apply(record(), c)["stage"] == "ruleset"
    assert not c.updated


def test_refuses_non_fast_forward():
    c = Fake(ancestor=False)
    assert apply(record(), c)["stage"] == "ancestry"
    assert not c.updated


def test_refuses_update_failure():
    c = Fake(fail_update=True)
    assert apply(record(), c)["stage"] == "update"


def test_refuses_readback_mismatch():
    c = Fake(lost_update=True)
    assert apply(record(), c)["stage"] == "readback"

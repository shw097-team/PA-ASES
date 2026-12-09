"""Tests for the PR-merge promotion executor (fake client, no network)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from promote_apply import apply  # noqa: E402

CAND = "3743fc746123deb536827c1307eb228a85b9d02b"
MAIN = "4652d8dd7031fcf6ce9c62fa814868107aa91444"
TREE = "a19c5438bedc54a4191604c4f1f229f6e00e6fb0"
MERGE = "c" * 40


def record():
    return {
        "candidate_sha": CAND, "branch": "candidate-r25-mainline", "expected_tree": TREE,
        "run_id": 48127261693, "attempt": 1,
        "qualification": {"verdict": "PASS", "scope": "product-r25-mainline", "run_id": 48127261693,
                          "attempt": 1, "candidate_sha": CAND,
                          "product_subject": {"required": True, "ok": True, "required_checks_ok": True}},
        "artifacts": {k: "a" * 64 for k in ("candidate-result", "attested-result", "product-subject")},
        "ruleset": {"id": 28904758, "enforcement": "active", "bypass_actors": []},
        "main": {"current_sha": MAIN, "ancestor": True, "default_branch": "main"},
        "required_check": {"name": "pa-ase/qualified", "enforced": True, "conclusion": "success",
                           "subject_sha": CAND, "source": "trusted"},
        "method": "approved-fast-forward",
        "fresh_seconds": 60,
    }


class Fake:
    def __init__(self, main=MAIN, ruleset=None, ancestor=True, pr_number=42, head=CAND,
                 mergeable=True, merge_sha=MERGE, tree=TREE, main_after=None):
        self.main = main
        self.ruleset = ruleset or {"enforcement": "active", "bypass_actors": [],
                                   "rules": [{"type": "pull_request"}, {"type": "non_fast_forward"}]}
        self.ancestor = ancestor
        self.pr_number = pr_number
        self.head = head
        self.mergeable = mergeable
        self.merge_sha = merge_sha
        self.tree = tree
        self.main_after = main_after
        self.created = False
        self.merged = None

    def get_ref(self, name):
        return self.main
    def get_ruleset(self, rid):
        return self.ruleset

    def is_ancestor(self, base, head):
        return self.ancestor

    def find_pr(self, head, base):
        return self.pr_number

    def create_pr(self, head, base, title):
        self.created = True
        self.pr_number = 7
        return 7

    def get_pr(self, number):
        return {"head_sha": self.head, "mergeable": self.mergeable, "state": "open"}

    def merge_pr(self, number, method, expected_head):
        assert method == "merge"
        self.merged = number
        self.main = self.main_after or self.merge_sha
        return self.merge_sha

    def get_tree(self, sha):
        return self.tree


def test_pr_merge_success():
    c = Fake()
    res = apply(record(), c, now="t")
    assert res["verdict"] == "APPLIED" and res["strategy"] == "pull_request_merge"
    assert c.merged == 42 and res["forced"] is False


def test_creates_pr_when_absent():
    c = Fake(pr_number=None)
    res = apply(record(), c, now="t")
    assert res["verdict"] == "APPLIED" and res["pr_created"] is True


def test_refuses_when_verify_fails():
    bad = record()
    bad["required_check"]["source"] = "none"
    assert apply(bad, Fake())["stage"] == "verify"


def test_refuses_missing_branch_or_tree():
    bad = record()
    bad.pop("expected_tree")
    assert apply(bad, Fake())["stage"] == "record"


def test_refuses_main_moved():
    assert apply(record(), Fake(main="b" * 40))["stage"] == "live_main"


def test_refuses_without_pr_rule():
    c = Fake(ruleset={"enforcement": "active", "bypass_actors": [], "rules": [{"type": "deletion"}]})
    assert apply(record(), c)["stage"] == "ruleset"


def test_refuses_bypass_actors():
    c = Fake(ruleset={"enforcement": "active", "bypass_actors": [{"id": 1}], "rules": [{"type": "pull_request"}]})
    assert apply(record(), c)["stage"] == "ruleset"


def test_refuses_non_fast_forward():
    assert apply(record(), Fake(ancestor=False))["stage"] == "ancestry"


def test_refuses_pr_head_mismatch():
    assert apply(record(), Fake(head="d" * 40))["stage"] == "pr_head"


def test_refuses_tree_mismatch():
    assert apply(record(), Fake(tree="e" * 40))["stage"] == "tree"


def test_refuses_main_not_merge_commit():
    assert apply(record(), Fake(main_after="f" * 40))["stage"] == "readback"


def test_require_release_gate_blocks_missing_gate():
    result = apply(record(), Fake(), require_release_gate=True)
    assert result["verdict"] == "REFUSED"
    assert result["stage"] == "verify"
    assert "RELEASE_GATE_MISSING" in result["reasons"]

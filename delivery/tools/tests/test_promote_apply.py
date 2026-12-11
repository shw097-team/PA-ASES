"""Tests for the PR-merge promotion executor (fake client, no network)."""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from promote_apply import apply  # noqa: E402
import promote_safe  # noqa: E402

CAND = "3743fc746123deb536827c1307eb228a85b9d02b"
MAIN = "4652d8dd7031fcf6ce9c62fa814868107aa91444"
TREE = "a19c5438bedc54a4191604c4f1f229f6e00e6fb0"
MERGE = "c" * 40
APP_ID = 424242
FULL = "product-r25-mainline"
CASE_IDS = sorted(f"c{i}" for i in range(291))
UNION_SHA = hashlib.sha256(
    json.dumps(CASE_IDS, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
).hexdigest()
POLICY = {
    "schema_version": 1, "kind": "PAASES_RELEASE_POLICY",
    "publisher_app_id": APP_ID, "full_prequal_scope": FULL,
    "full_prequal_cases": 291, "full_prequal_case_set_sha256": UNION_SHA,
    "trusted_principals": [],
}


def gate():
    return {"subject": CAND, "verdict": "ADMIT", "releasable": True, "phase": "PRE_CHECK",
            "scope": FULL, "policy_sha256": promote_safe._policy_digest(POLICY)}


def record():
    return {
        "candidate_sha": CAND, "branch": "candidate-r25-mainline", "expected_tree": TREE,
        "run_id": 48127261693, "attempt": 1,
        "approved_scope": "product-r25-mainline",
        "qualification": {"verdict": "PASS", "scope": "product-r25-mainline",
                          "run_id": 48127261693, "attempt": 1, "candidate_sha": CAND,
                          "product_subject": {"required": True, "ok": True,
                                              "required_checks_ok": True,
                                              "case_details": {f"c{i}": "ACCEPTED"
                                                               for i in range(291)}}},
        "artifacts": {k: "a" * 64 for k in ("candidate-result", "attested-result", "product-subject")},
        "ruleset": {"id": 28904758, "enforcement": "active", "bypass_actors": []},
        "main": {"current_sha": MAIN, "ancestor": True, "default_branch": "main"},
        "required_check": {"name": "pa-ase/qualified", "enforced": True,
                           "conclusion": "success", "subject_sha": CAND,
                           "source": "trusted", "app_id": APP_ID},
        "method": "approved-fast-forward",
        "fresh_seconds": 60,
    }


def default_ruleset():
    return {
        "id": 28904758, "enforcement": "active", "bypass_actors": [],
        "target": "branch",
        "conditions": {"ref_name": {"include": ["~DEFAULT_BRANCH"], "exclude": []}},
        "rules": [
            {"type": "pull_request"},
            {"type": "non_fast_forward"},
            {"type": "required_status_checks",
             "parameters": {"required_status_checks": [
                 {"context": "pa-ase/qualified", "integration_id": APP_ID}]}},
        ],
    }


def external(scope=FULL, cases=291, subject=CAND):
    return json.dumps({"repo": "shw097-team/PA-ASES", "subject": subject,
                       "scope": scope, "run": 48127261693, "attempt": 1,
                       "manifest_sha256": "a" * 64, "cases": cases,
                       "verdict": "PASS"})


def default_checks():
    return [{"name": "pa-ase/qualified", "head_sha": CAND, "status": "completed",
             "conclusion": "success", "app": {"id": APP_ID},
             "external_id": external(), "id": 1,
             "started_at": "2026-12-10T00:00:00Z"}]


class Fake:
    def __init__(self, main=MAIN, ruleset=None, ancestor=True, pr_number=42, head=CAND,
                 base="main",
                 mergeable=True, merge_sha=MERGE, tree=TREE, candidate_tree=TREE,
                 checks=None, main_after=None, merge_raises=False,
                 readback_raises=False):
        self.main = main
        self.ruleset = ruleset or default_ruleset()
        self.ancestor = ancestor
        self.pr_number = pr_number
        self.head = head
        self.base = base
        self.mergeable = mergeable
        self.merge_sha = merge_sha
        self.tree = tree
        self.candidate_tree = candidate_tree
        self.checks = default_checks() if checks is None else checks
        self.main_after = main_after
        self.merge_raises = merge_raises
        self.readback_raises = readback_raises
        self.created = False
        self.merged = None

    def get_ref(self, name):
        if self.readback_raises and self.merged is not None:
            raise RuntimeError("readback unavailable")
        return self.main

    def get_ruleset(self, rid):
        return self.ruleset

    def get_check_runs(self, sha):
        return self.checks

    def is_ancestor(self, base, head):
        return self.ancestor

    def find_pr(self, head, base):
        return self.pr_number

    def create_pr(self, head, base, title):
        self.created = True
        self.pr_number = 7
        return 7

    def get_pr(self, number):
        return {"head_sha": self.head, "base": self.base,
                "mergeable": self.mergeable, "state": "open"}

    def merge_pr(self, number, method, expected_head):
        assert method == "merge"
        if self.merge_raises:
            raise RuntimeError("read timed out")
        self.merged = number
        self.main = self.main_after or self.merge_sha
        return self.merge_sha

    def get_tree(self, sha):
        return self.candidate_tree if sha == CAND else self.tree


def run(rec=None, client=None, **kw):
    return apply(rec or record(), client or Fake(), release_gate=gate(),
                 now="t", policy=POLICY,
                 policy_pin=promote_safe._policy_digest(POLICY), **kw)


def test_pr_merge_success():
    c = Fake()
    res = run(client=c)
    assert res["verdict"] == "APPLIED" and res["strategy"] == "pull_request_merge"
    assert c.merged == 42 and res["forced"] is False


def test_creates_pr_when_absent():
    c = Fake(pr_number=None)
    res = run(client=c)
    assert res["verdict"] == "APPLIED" and res["pr_created"] is True


def test_refuses_when_verify_fails():
    bad = record()
    bad["required_check"]["source"] = "none"
    assert apply(bad, Fake(), release_gate=gate(), policy=POLICY,
                 policy_pin=promote_safe._policy_digest(POLICY))["stage"] == "verify"


def test_refuses_scope_not_frozen_or_mismatched():
    bad = record()
    bad["approved_scope"] = "product-r25-mainline-extra"
    assert apply(bad, Fake(), release_gate=gate(), policy=POLICY,
                 policy_pin=promote_safe._policy_digest(POLICY))["stage"] == "verify"
    bad = record()
    bad.pop("approved_scope")
    out = apply(bad, Fake(), release_gate=gate(), policy=POLICY,
                policy_pin=promote_safe._policy_digest(POLICY))
    assert out["stage"] == "verify" and "SCOPE_NOT_FROZEN" in out["reasons"]


def test_refuses_missing_branch_or_tree():
    bad = record()
    bad.pop("expected_tree")
    assert run(rec=bad)["stage"] == "record"


def test_refuses_main_moved():
    assert run(client=Fake(main="b" * 40))["stage"] == "live_main"


def test_refuses_without_pr_rule():
    c = Fake(ruleset={"id": 28904758, "enforcement": "active", "bypass_actors": [],
                      "rules": [{"type": "deletion"}]})
    assert run(client=c)["stage"] == "ruleset"


def test_refuses_bypass_actors():
    c = Fake(ruleset={"id": 28904758, "enforcement": "active",
                      "bypass_actors": [{"id": 1}], "rules": [{"type": "pull_request"}]})
    assert run(client=c)["stage"] == "ruleset"


def test_refuses_non_matching_ruleset_id():
    c = Fake(ruleset={**default_ruleset(), "id": 1})
    out = run(client=c)
    assert out["stage"] == "ruleset" and "RULESET_ID_MISMATCH_LIVE" in out["reasons"]


def test_refuses_missing_live_required_check_rule():
    rs = default_ruleset()
    rs["rules"] = [r for r in rs["rules"] if r["type"] != "required_status_checks"]
    out = run(client=Fake(ruleset=rs))
    assert out["stage"] == "ruleset"
    assert "REQUIRED_CHECK_RULE_NOT_ENFORCED_LIVE" in out["reasons"]


def test_refuses_unpinned_check_app():
    rec = record()
    rec["required_check"].pop("app_id")
    out = apply(rec, Fake(), release_gate=gate(), policy=POLICY,
                policy_pin=promote_safe._policy_digest(POLICY))
    assert "REQUIRED_CHECK_APP" in out["reasons"]


def test_refuses_missing_live_check_run():
    out = run(client=Fake(checks=[]))
    assert out["stage"] == "required_check"
    assert "LIVE_REQUIRED_CHECK_MISSING" in out["reasons"]


def test_refuses_live_check_from_wrong_app():
    wrong = [{"name": "pa-ase/qualified", "head_sha": CAND, "status": "completed",
              "conclusion": "success", "app": {"id": 999}}]
    out = run(client=Fake(checks=wrong))
    assert "LIVE_REQUIRED_CHECK_MISSING" in out["reasons"]


def test_refuses_live_check_not_success():
    pending = [{"name": "pa-ase/qualified", "head_sha": CAND, "status": "completed",
                "conclusion": "failure", "app": {"id": APP_ID}}]
    out = run(client=Fake(checks=pending))
    assert "LIVE_REQUIRED_CHECK_NOT_SUCCESS" in out["reasons"]


def test_refuses_live_check_not_bound_to_full_prequal():
    thin = [{"name": "pa-ase/qualified", "head_sha": CAND, "status": "completed",
             "conclusion": "success", "app": {"id": APP_ID},
             "external_id": external("product-thin", 226)}]
    out = run(client=Fake(checks=thin))
    assert out["stage"] == "required_check"
    assert "LIVE_REQUIRED_CHECK_NOT_BOUND" in out["reasons"]


# --- the live check must be the newest, and must be this run (F06) ----------

def test_newer_failure_is_not_masked_by_an_older_success():
    old_ok = dict(default_checks()[0], id=1, started_at="2026-12-10T00:00:00Z")
    new_bad = dict(default_checks()[0], id=2, conclusion="failure",
                   started_at="2026-12-11T00:00:00Z")
    res = run(client=Fake(checks=[old_ok, new_bad]))
    assert res["verdict"] == "REFUSED"
    assert res["stage"] == "required_check"
    assert "LIVE_REQUIRED_CHECK_NOT_SUCCESS" in res["reasons"]


def test_order_of_the_check_list_does_not_change_the_answer():
    old_ok = dict(default_checks()[0], id=1, started_at="2026-12-10T00:00:00Z")
    new_bad = dict(default_checks()[0], id=2, conclusion="timed_out",
                   started_at="2026-12-11T00:00:00Z")
    for checks in ([old_ok, new_bad], [new_bad, old_ok]):
        assert run(client=Fake(checks=checks))["verdict"] == "REFUSED"


def test_a_green_check_from_an_older_run_is_stale():
    ext = json.loads(external())
    ext["run"] = 1
    check = dict(default_checks()[0], external_id=json.dumps(ext))
    res = run(client=Fake(checks=[check]))
    assert res["verdict"] == "REFUSED"
    assert "LIVE_REQUIRED_CHECK_STALE_RUN" in res["reasons"]


def test_a_green_check_from_a_different_attempt_is_stale():
    ext = json.loads(external())
    ext["attempt"] = 9
    check = dict(default_checks()[0], external_id=json.dumps(ext))
    res = run(client=Fake(checks=[check]))
    assert res["verdict"] == "REFUSED"
    assert "LIVE_REQUIRED_CHECK_STALE_ATTEMPT" in res["reasons"]


def test_merge_exception_is_unknown_not_a_safe_retry():
    res = run(client=Fake(merge_raises=True))
    assert res["verdict"] == "UNKNOWN"
    assert res["effect"] == "UNKNOWN"


def test_readback_failure_is_unknown_not_applied():
    res = run(client=Fake(readback_raises=True))
    assert res["verdict"] == "UNKNOWN"
    assert res["effect"] == "UNKNOWN"


def test_tree_mismatch_says_the_merge_already_applied():
    res = run(client=Fake(tree="b" * 40))
    assert res["verdict"] == "REFUSED"
    assert res["stage"] == "tree"
    assert res["effect"] == "APPLIED_TREE_MISMATCH"


def test_refuses_non_fast_forward():
    assert run(client=Fake(ancestor=False))["stage"] == "ancestry"


def test_refuses_candidate_tree_mismatch():
    out = run(client=Fake(candidate_tree="e" * 40))
    assert out["stage"] == "candidate_tree"


def test_refuses_pr_head_mismatch():
    assert run(client=Fake(head="d" * 40))["stage"] == "pr_head"


def test_refuses_tree_mismatch_after_merge():
    out = run(client=Fake(tree="e" * 40))
    assert out["stage"] == "tree"


def test_refuses_main_not_merge_commit():
    assert run(client=Fake(main_after="f" * 40))["stage"] == "readback"


def test_require_release_gate_blocks_missing_gate():
    result = apply(record(), Fake(), policy=POLICY,
                   policy_pin=promote_safe._policy_digest(POLICY))
    assert result["verdict"] == "REFUSED"
    assert result["stage"] == "verify"
    assert "RELEASE_GATE_MISSING" in result["reasons"]


def test_refuses_missing_or_wrong_policy_pin():
    missing = apply(record(), Fake(), release_gate=gate(), policy=POLICY)
    assert missing["verdict"] == "REFUSED"
    assert "POLICY_PIN_MISSING" in missing["reasons"]
    wrong = apply(record(), Fake(), release_gate=gate(), policy=POLICY,
                  policy_pin="0" * 64)
    assert wrong["verdict"] == "REFUSED"
    assert "POLICY_PIN_MISMATCH" in wrong["reasons"]


def test_pr_retargeted_away_from_main_is_refused():
    res = run(client=Fake(base="release"))
    assert res["verdict"] == "REFUSED"
    assert res["stage"] == "pr_base"
    assert "PR_BASE_NOT_MAIN" in res["reasons"]


def test_ruleset_that_does_not_cover_main_is_refused():
    rs = default_ruleset()
    rs["conditions"] = {"ref_name": {"include": ["refs/heads/candidate-*"],
                                     "exclude": []}}
    res = run(client=Fake(ruleset=rs))
    assert res["verdict"] == "REFUSED"
    assert res["stage"] == "ruleset"
    assert "RULESET_NOT_APPLICABLE_TO_MAIN" in res["reasons"]

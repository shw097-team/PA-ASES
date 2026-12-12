import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import prequal  # noqa: E402

CAND = "78f34ea75fd05ef6dbeccc5710338e05d7fbbca6"
FULL = "product-full"
POLICY = {
    "schema_version": 1, "kind": "PAASES_RELEASE_POLICY",
    "publisher_app_id": 4242, "full_prequal_scope": FULL,
    "full_prequal_cases": 291, "trusted_principals": ["independent-reviewer"],
    "trust_root_sha256": "fb7c1a6c18c3cd5935067404e375d32cc0eecdbd",
}
GOOD = {
    "QUALIFICATION-V34B-R23.json": {
        "candidate_sha": CAND, "scope": FULL,
        "run": {"conclusion": "success"},
        "manifest": {"verdict": "PASS", "cases": 291,
                     "required_checks": {name: True for name in prequal.REQUIRED_CHECKS}}},
    "RAW-RECOMPARE-R23.json": {"verdict": "MATCH"},
    "candidate-v34b/RAW-RECOMPARE.json": {"verdict": "MATCH", "compared": 291},
    "REBUILD-V34B.json": {"rebuild_equal": True, "pytest": {"verdict": "PASS"},
                          "chain": {"status": "COMPLETE"}, "install_verify": {"verdict": "PASS"},
                          "doc_exec": {"verdict": "PASS"}},
    "STATUS-DRIFT-R23-POST.json": {"verdict": "CONSISTENT"},
    "VERIFY-ALL-R23.json": {"verdict": "PASS"},
    "JQ-PACKET-CHECK-R23.json": {"verdict": "PASS"},
    "BX10-EVIDENCE.json": {"verdict": "PASS_LOCAL", "shipped_code_scan": {"counts": {"a": 0, "b": 0}}},
    "W1-READY-V34B.json": {"verdict": "WIRING_READY"},
    "RULESET-UPDATE-PLAN-28907936.json": {"verdict": "PAYLOAD_VALIDATED"},
    "PROMOTION-CANDIDATE-V34B.json": {"dry_run": {"verdict": "DRY_RUN_OK"},
        "expected_old": "fb7c1a6c18c3cd5935067404e375d32cc0eecdbd",
        "target": "82afacac4c0e8a097738fb64b159565d1f9751dc",
        "candidate": CAND},
}


def write(root, docs):
    for name, doc in docs.items():
        p = Path(root) / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(doc), encoding="utf-8")


def test_go(tmp_path):
    write(tmp_path, GOOD)
    out = prequal.evaluate(tmp_path, POLICY, CAND, allow_legacy=True)
    assert out["verdict"] == "GO_PENDING_OWNER"
    assert out["failed"] == []


def test_legacy_route_is_off_by_default(tmp_path):
    write(tmp_path, GOOD)
    out = prequal.evaluate(tmp_path, POLICY, CAND)
    assert out["verdict"] == "NO_GO"
    assert "legacy_route" in out["failed"]


def test_missing_candidate_is_not_bound(tmp_path):
    write(tmp_path, GOOD)
    out = prequal.evaluate(tmp_path, POLICY, None, allow_legacy=True)
    assert out["verdict"] == "NO_GO"
    assert "candidate_bound" in out["failed"]


def test_artifact_from_another_subject_is_refused(tmp_path):
    docs = json.loads(json.dumps(GOOD))
    docs["PROMOTION-CANDIDATE-V34B.json"]["candidate"] = "c" * 40
    write(tmp_path, docs)
    out = prequal.evaluate(tmp_path, POLICY, CAND, allow_legacy=True)
    assert out["verdict"] == "NO_GO"
    assert "subject_binding" in out["failed"]


def test_unfrozen_trust_root_is_refused(tmp_path):
    write(tmp_path, GOOD)
    policy = {k: v for k, v in POLICY.items() if k != "trust_root_sha256"}
    out = prequal.evaluate(tmp_path, policy, CAND, allow_legacy=True)
    assert out["verdict"] == "NO_GO"
    assert "promotion_dry_run" in out["failed"]


def test_missing_file_is_no_go(tmp_path):
    docs = dict(GOOD)
    docs.pop("BX10-EVIDENCE.json")
    write(tmp_path, docs)
    assert prequal.evaluate(tmp_path, POLICY, CAND, allow_legacy=True)["verdict"] == "NO_GO"


def test_scoped_226_is_no_go(tmp_path):
    docs = json.loads(json.dumps(GOOD))
    docs["QUALIFICATION-V34B-R23.json"]["manifest"]["cases"] = 226
    write(tmp_path, docs)
    out = prequal.evaluate(tmp_path, POLICY, CAND, allow_legacy=True)
    assert out["verdict"] == "NO_GO"
    assert "qualification" in out["failed"]


def test_empty_required_checks_is_no_go(tmp_path):
    docs = json.loads(json.dumps(GOOD))
    docs["QUALIFICATION-V34B-R23.json"]["manifest"]["required_checks"] = {}
    write(tmp_path, docs)
    assert prequal.evaluate(tmp_path, POLICY, CAND, allow_legacy=True)["verdict"] == "NO_GO"


def test_policy_missing_is_no_go(tmp_path):
    write(tmp_path, GOOD)
    assert prequal.evaluate(tmp_path, None, CAND)["verdict"] == "NO_GO"

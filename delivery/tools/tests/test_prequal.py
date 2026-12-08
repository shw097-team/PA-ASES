import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import prequal  # noqa: E402

GOOD = {
    "QUALIFICATION-V34B-R23.json": {"run": {"conclusion": "success"},
        "manifest": {"verdict": "PASS", "cases": 226,
                     "required_checks": {"a": True, "b": True}}},
    "RAW-RECOMPARE-R23.json": {"verdict": "MATCH"},
    "candidate-v34b/RAW-RECOMPARE.json": {"verdict": "MATCH", "compared": 226},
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
        "candidate": "78f34ea75fd05ef6dbeccc5710338e05d7fbbca6"},
}


def write(root, docs):
    for name, doc in docs.items():
        p = Path(root) / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(doc), encoding="utf-8")


def test_go(tmp_path):
    write(tmp_path, GOOD)
    out = prequal.evaluate(tmp_path)
    assert out["verdict"] == "GO_PENDING_OWNER"
    assert out["failed"] == []


def test_missing_file_is_no_go(tmp_path):
    docs = dict(GOOD)
    docs.pop("BX10-EVIDENCE.json")
    write(tmp_path, docs)
    assert prequal.evaluate(tmp_path)["verdict"] == "NO_GO"


def test_wrong_required_check_is_no_go(tmp_path):
    docs = json.loads(json.dumps(GOOD))
    docs["QUALIFICATION-V34B-R23.json"]["manifest"]["required_checks"]["b"] = False
    write(tmp_path, docs)
    assert prequal.evaluate(tmp_path)["verdict"] == "NO_GO"

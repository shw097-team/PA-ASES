"""Negative/positive tests for the R20 delivery tools (no network)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import guard_public
import promotion_bindings
import status_consistency as sc

A = "a" * 40
C = "c" * 40
DOCS = sc.DOCS + sc.HISTORICAL_DOCS


def _truth():
    return {
        "adjudication": {"denominator": 291, "executed": 2, "remaining": 1,
                         "cases": [{"case_id": "SRC11:T99", "status": "HOST_REQUIRED"}]},
        "qualification": {"trust_root": {"commit": A},
                          "run": {"id": 111},
                          "product_subject": {"checks": 4},
                          "candidate_sha": C},
        "receipt": {"plan": {"new": A}},
        "manifest": {"run_id": 111, "run_attempt": 1, "candidate_sha": C,
                     "product_subject": {"case_details": {"SRC01:T01": "ACCEPTED",
                                                          "SRC01:T02": "ACCEPTED"},
                                         "checks": {k: True for k in "abcd"}}},
    }


def _write_docs(root: Path, *, checklist=None):
    root.mkdir(parents=True, exist_ok=True)
    for name in DOCS:
        body = "現況：2/291，run 111，trust-root " + A + "\n"
        if name == "CLOSED-CHECKLIST.md":
            body = checklist if checklist is not None else (
                "## 0. 現況\n2/291\n\n## 3. 真宿主（1）\n"
                "- `SRC11:T99` — host\n")
        if name == "SESSION-REPORT.md":
            body = "歷史：195/291（舊）run 47882943051\n"
        if name == "CLOSEOUT.md":
            body = "PARTIAL\n"
        if name == "JQ-5D.json":
            body = json.dumps({"snapshot": {"exact_set": 2, "remaining": 1,
                                            "formal_run": "111", "trust_root": A,
                                            "candidate": C}})
        (root / name).write_text(body, encoding="utf-8")


def _evaluate(tmp_path, checklist=None):
    t = _truth()
    _write_docs(tmp_path, checklist=checklist)
    return sc.evaluate(tmp_path, t["adjudication"], t["qualification"],
                       t["receipt"], t["manifest"])


def test_status_consistent(tmp_path):
    out = _evaluate(tmp_path)
    assert out["verdict"] == "CONSISTENT", out["findings"]


def test_stale_count_hidden_on_evidence_line(tmp_path):
    checklist = ("## 4. 證據在手、待正式裁決（1）\n"
                 "- `SRC11:T99` — host（證據：195/291 executed）\n")
    out = _evaluate(tmp_path, checklist)
    assert out["verdict"] == "DRIFT"
    assert any(f["issue"] == "EXECUTED_COUNT" for f in out["findings"])


def test_executed_case_still_listed_as_remaining(tmp_path):
    checklist = ("## 3. 真宿主（2）\n"
                 "- `SRC11:T99` — host\n"
                 "- `SRC01:T01` — already executed\n")
    out = _evaluate(tmp_path, checklist)
    assert out["verdict"] == "DRIFT"
    assert any(f["issue"] == "STALE_CASE_LISTED" for f in out["findings"])


def test_section_mismatch(tmp_path):
    checklist = "## 2. 人工見證（1）\n- `SRC11:T99` — host\n"
    out = _evaluate(tmp_path, checklist)
    assert out["verdict"] == "DRIFT"
    assert any(f["issue"] == "CASE_SECTION_MISMATCH" for f in out["findings"])


def test_missing_remaining_case(tmp_path):
    out = _evaluate(tmp_path, checklist="## 0. 現況\n2/291\n")
    assert out["verdict"] == "DRIFT"
    assert any(f["issue"] == "CASE_NOT_LISTED" for f in out["findings"])


def test_checks_arithmetic_and_run_binding(tmp_path):
    t = _truth()
    t["manifest"]["product_subject"]["checks"] = {"a": True}
    _write_docs(tmp_path)
    out = sc.evaluate(tmp_path, t["adjudication"], t["qualification"],
                      t["receipt"], t["manifest"])
    assert out["verdict"] == "DRIFT"
    assert any(f["issue"] == "MANIFEST_CHECKS" for f in out["findings"])


def test_historical_run_in_evidence_allowed_but_stale_protection_flagged(tmp_path):
    checklist = ("## 4. 證據在手、待正式裁決（1）\n"
                 "- `SRC11:T99` — host（證據：tamper negatives (run 47882943051); "
                 "trust-root unchanged at bbbbbbbbbbbb）\n")
    out = _evaluate(tmp_path, checklist)
    issues = [f["issue"] for f in out["findings"]]
    assert "RUN_ID" not in issues
    assert "STALE_PROTECTION_CLAIM" in issues


def test_json_snapshot_fields_bound(tmp_path):
    out = _evaluate(tmp_path)
    assert out["verdict"] == "CONSISTENT"
    (tmp_path / "JQ-5D.json").write_text(json.dumps({
        "snapshot": {"exact_set": 221, "remaining": 70, "formal_run": "111",
                     "trust_root": A, "candidate": C}}), encoding="utf-8")
    t = _truth()
    out = sc.evaluate(tmp_path, t["adjudication"], t["qualification"],
                      t["receipt"], t["manifest"])
    assert any(f["issue"] == "JSON_FIELD" and f.get("field") == "snapshot.exact_set"
               for f in out["findings"])
    assert any(f.get("field") == "snapshot.remaining" for f in out["findings"])


def test_remaining_count_in_markdown(tmp_path):
    out = _evaluate(tmp_path, checklist="## 0. 現況\n剩餘 70 案\n")
    assert any(f["issue"] == "REMAINING_COUNT" for f in out["findings"])


def test_case_count_claim(tmp_path):
    out = _evaluate(tmp_path, checklist="## 0. 現況\n正式 214 案：已升格\n")
    assert any(f["issue"] == "CASE_COUNT" for f in out["findings"])


def _ruleset(**over):
    base = {"id": 28907936, "enforcement": "active",
            "rules": [{"type": "deletion"}, {"type": "non_fast_forward"},
                      {"type": "update"}],
            "conditions": {"ref_name": {"include": ["refs/heads/trust-root"],
                                        "exclude": []}},
            "bypass_actors": []}
    base.update(over)
    return base


def _run(**over):
    base = {"id": 111, "run_attempt": 1, "event": "workflow_dispatch",
            "name": "protected-qualification", "status": "completed",
            "conclusion": "success", "head_sha": A, "head_branch": "trust-root",
            "path": ".github/workflows/qualification.yml"}
    base.update(over)
    return base


def test_guard_public_pass():
    out = guard_public.evaluate(_ruleset(), A, _run(), expect_sha=A,
                                ruleset_id=28907936, expect_attempt=1,
                                expect_event="workflow_dispatch",
                                expect_name="protected-qualification",
                                expect_path=".github/workflows/qualification.yml")
    assert out["verdict"] == "PASS", out["checks"]


def test_guard_public_flags_bypass_and_ruleset_off():
    out = guard_public.evaluate(_ruleset(enforcement="disabled",
                                         bypass_actors=[{"actor_id": 1}]),
                                A, _run(), expect_sha=A, ruleset_id=28907936)
    assert out["verdict"] == "FAIL"
    assert out["checks"]["no_bypass"] is False
    assert out["checks"]["ruleset_active"] is False


def test_guard_public_flags_run_head_and_attempt():
    out = guard_public.evaluate(_ruleset(), A, _run(head_sha="b" * 40),
                                expect_sha=A, ruleset_id=28907936,
                                expect_attempt=2)
    assert out["checks"]["run_head_is_protected"] is False
    assert out["checks"]["run_attempt"] is False
    assert out["verdict"] == "FAIL"


def _manifest_doc(**over):
    base = {"run_id": 111, "run_attempt": 1, "candidate_sha": C,
            "scope": "product-thin", "verdict": "PASS",
            "required_checks": {"a": True},
            "raw_evidence": {"receipt": "x"},
            "product_subject": {"ok": True, "case_details": {"X": "ACCEPTED"},
                                "checks": {"a": True, "b": True, "c": True}}}
    base.update(over)
    return base


def _bind(manifest_doc, verified=True):
    return promotion_bindings.evaluate(
        manifest_doc, exact_size=1, run=_run(), jobs=[{"conclusion": "success"}],
        head=A, ruleset=_ruleset(), expect_trust_root=A,
        artifact_meta={"id": 1, "digest": "sha256:" + "d" * 64},
        artifact_bytes_verified=verified)


def test_bindings_pass():
    out = _bind(_manifest_doc())
    assert all(out["checks"].values()), [k for k, v in out["checks"].items() if not v]
    assert out["verdict"] == "PASS"


def test_bindings_metadata_only_is_partial():
    out = _bind(_manifest_doc(), verified=False)
    assert out["checks"]["artifact_bytes_verified"] is False
    assert out["verdict"] == "PARTIAL"


def test_bindings_reject_inferred_exact_set():
    doc = _manifest_doc()
    doc["product_subject"].pop("case_details")
    out = _bind(doc)
    assert out["checks"]["exact_set_explicit"] is False
    assert any(not v for v in out["checks"].values())


def test_bindings_reject_checks_arithmetic():
    doc = _manifest_doc()
    doc["product_subject"]["checks"] = {"a": True, "b": True}
    out = _bind(doc)
    assert out["checks"]["checks_arithmetic"] is False


def test_bindings_reject_run_attempt_and_name():
    out = promotion_bindings.evaluate(
        _manifest_doc(), exact_size=1, run=_run(run_attempt=3, name="other"),
        jobs=[{"conclusion": "success"}], head=A, ruleset=_ruleset(),
        expect_trust_root=A)
    assert out["checks"]["run_attempt_bound"] is False
    assert out["checks"]["run_name_expected"] is False


def test_bindings_treat_a_missing_attempt_as_unbound():
    """Absence is not agreement: attempt 1 must not bind to attempt 2."""
    doc = _manifest_doc()
    doc.pop("run_attempt")
    out = promotion_bindings.evaluate(
        doc, exact_size=1, run=_run(run_attempt=2),
        jobs=[{"conclusion": "success"}], head=A, ruleset=_ruleset(),
        expect_trust_root=A)
    assert out["checks"]["run_attempt_bound"] is False
    assert out["verdict"] == "FAIL"


def test_bindings_artifact_digest_must_match_meta():
    meta={"id":1,"digest":"sha256:"+"d"*64}
    good=promotion_bindings.evaluate(
        _manifest_doc(), exact_size=1, run=_run(), jobs=[{"conclusion":"success"}],
        head=A, ruleset=_ruleset(), expect_trust_root=A, artifact_meta=meta,
        artifact_bytes_verified=True, artifact_zip_sha256="d"*64)
    assert good["checks"]["artifact_bytes_match_api_digest"] is True
    bad=promotion_bindings.evaluate(
        _manifest_doc(), exact_size=1, run=_run(), jobs=[{"conclusion":"success"}],
        head=A, ruleset=_ruleset(), expect_trust_root=A, artifact_meta=meta,
        artifact_bytes_verified=True, artifact_zip_sha256="e"*64)
    assert bad["checks"]["artifact_bytes_match_api_digest"] is False


def test_bindings_check_the_target_tree_head_and_cleanliness():
    doc = _manifest_doc()
    cand = doc.get("candidate_sha")
    good = promotion_bindings.evaluate(
        doc, exact_size=1, run=_run(), jobs=[{"conclusion": "success"}],
        head=A, ruleset=_ruleset(), expect_trust_root=A,
        target_head=cand, target_dirty=False)
    assert good["checks"]["target_head_matches_candidate"] is True
    assert good["checks"]["target_clean"] is True
    bad = promotion_bindings.evaluate(
        doc, exact_size=1, run=_run(), jobs=[{"conclusion": "success"}],
        head=A, ruleset=_ruleset(), expect_trust_root=A,
        target_head="b" * 40, target_dirty=True)
    assert bad["checks"]["target_head_matches_candidate"] is False
    assert bad["checks"]["target_clean"] is False

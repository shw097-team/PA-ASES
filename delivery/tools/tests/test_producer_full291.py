"""The full-291 producer must refuse anything short of the approved exact set."""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import adjudication_merge  # noqa: E402
import adjudication_record  # noqa: E402
import producer_full291 as prod  # noqa: E402
import qualified_check as qc  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]
SHA = "a" * 40
TREE = "b" * 40
SCOPE = "product-fixture-full"
NOW = datetime(2026, 12, 11, 2, 0, 0, tzinfo=timezone.utc)

EXPECTED = {"A1": "e1", "A2": "e2", "A3": "e3", "B1": "e4", "B2": "e5"}
HARNESS = ["A1", "A2", "A3"]
ADJUDICATED = ["B1", "B2"]


def contract(harness=None, adjudicated=None, union=None, approved=True, problems=None):
    harness = HARNESS if harness is None else harness
    adjudicated = ADJUDICATED if adjudicated is None else adjudicated
    all_ids = sorted(harness) + sorted(adjudicated)
    return {
        "schema_version": 1, "kind": "QUALIFICATION_PHASE_CONTRACT",
        "case_count": len(all_ids), "problems": problems or [],
        "harness": {"count": len(harness),
                    "case_set_sha256": adjudication_merge.set_digest(harness),
                    "case_ids": sorted(harness)},
        "adjudicated": {"count": len(adjudicated),
                        "case_set_sha256": adjudication_merge.set_digest(adjudicated),
                        "case_ids": sorted(adjudicated)},
        "union": union or {"count": len(EXPECTED),
                           "case_set_sha256": adjudication_merge.set_digest(EXPECTED)},
        "approved": approved, "verdict": "APPROVED" if approved else "NOT_APPROVED",
    }


_UNSET = object()


def policy(pin=_UNSET, cases=5, principals=("reviewer",), **over):
    doc = {
        "schema_version": 1, "kind": "PAASES_RELEASE_POLICY",
        "maker": "maker-pa-ases", "max_age_hours": 72,
        "trusted_principals": list(principals),
        "publisher_app_id": 4242,
        "full_prequal_scope": SCOPE, "full_prequal_cases": cases,
        "full_prequal_case_set_sha256":
            adjudication_merge.set_digest(EXPECTED) if pin is _UNSET else pin,
    }
    doc.update(over)
    return doc


def harness_manifest(run=123, attempt="1", subject=SHA, cases=None):
    return {
        "schema_version": 1, "kind": "QUALIFICATION_RESULT_MANIFEST",
        "verdict": "PASS", "candidate_sha": subject, "scope": SCOPE,
        "run_id": run, "run_attempt": attempt,
        "product_subject": {"required": True, "ok": True, "required_checks_ok": True,
                            "case_details": cases or {c: "ACCEPTED" for c in HARNESS}},
    }


@pytest.fixture()
def obs(tmp_path):
    root = tmp_path / "obs"
    root.mkdir()
    for cid in ADJUDICATED:
        (root / f"{cid}.json").write_text(json.dumps({"case": cid}), encoding="utf-8")
    return root


def records(obs, expected=EXPECTED, ids=ADJUDICATED, signer="reviewer", verdict="PASS"):
    out = []
    for cid in ids:
        out.append(adjudication_record.build_record(
            expected=expected, case_id=cid, subject=SHA, tree=TREE,
            observation=obs / f"{cid}.json", procedure="fixture procedure",
            verdict=verdict, signer=signer, signed_at=NOW.isoformat(),
            observation_root=obs))
    return out


def run(obs, records_=None, pol=None, ct=None, harness=None, **over):
    kw = dict(expected=EXPECTED, harness_manifest=harness or harness_manifest(),
              adjudications=records(obs) if records_ is None else records_,
              policy=policy() if pol is None else pol,
              phase_contract=contract() if ct is None else ct,
              subject=SHA, tree=TREE, run=123, attempt=1, scope=SCOPE,
              observation_root=obs, now=NOW)
    kw.update(over)
    return prod.assemble(**kw)


def codes(out):
    return {p["code"] for p in out["problems"]}


def test_positive_builds_the_publication_manifest(obs):
    out = run(obs)
    assert out["verdict"] == "PASS", out["problems"]
    assert out["kind"] == "QUALIFICATION_RESULT_MANIFEST"
    assert out["cases"] == 5
    assert sorted(out["product_subject"]["case_details"]) == sorted(EXPECTED)
    assert out["producer"]["harness_case_set_sha256"] == \
        adjudication_merge.set_digest(HARNESS)
    assert out["producer"]["observation_root_verified"] is True
    assert out["formal"] is False


def test_publication_manifest_is_accepted_by_qualified_check(obs, tmp_path):
    out = run(obs)
    path = tmp_path / "manifest.json"
    path.write_text(json.dumps(out), encoding="utf-8")
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    pol = policy()
    gate = {"kind": "RELEASE_GATE_VERDICT", "subject": SHA, "verdict": "ADMIT",
            "releasable": True, "phase": "PRE_CHECK", "scope": SCOPE,
            "policy_sha256": qc.policy_digest(pol)}
    payload = qc.build_payload(subject=SHA, scope=SCOPE, run=123, attempt=1,
                               manifest_sha256=digest, cases=5, verdict="PASS",
                               gate=gate, manifest=out, policy=pol)
    assert payload["conclusion"] == "success"


def test_missing_pin_is_refused(obs):
    pol = policy()
    pol.pop("full_prequal_case_set_sha256")
    out = run(obs, pol=pol)
    assert out["verdict"] == "FAIL"
    assert "POLICY_UNION_NOT_PINNED" in codes(out)


def test_null_pin_is_refused(obs):
    out = run(obs, pol=policy(pin=None))
    assert out["verdict"] == "FAIL"
    assert "POLICY_UNION_NOT_PINNED" in codes(out)


def test_wrong_pin_is_refused(obs):
    out = run(obs, pol=policy(pin="0" * 64))
    assert out["verdict"] == "FAIL"
    assert "POLICY_UNION_MISMATCH" in codes(out)


def test_wrong_denominator_is_refused(obs):
    out = run(obs, pol=policy(cases=291))
    assert out["verdict"] == "FAIL"
    assert "FULL_PREQUAL_CASES_MISMATCH" in codes(out)


def test_observation_root_is_mandatory(obs):
    out = run(obs, observation_root="")
    assert out["verdict"] == "FAIL"
    assert "OBSERVATION_ROOT_REQUIRED" in codes(out)


def test_tampered_observation_is_refused(obs):
    recs = records(obs)
    # Same length, different bytes: the size check passes and the digest must
    # be what refuses it.
    (obs / "B1.json").write_text(json.dumps({"case": "B2"}), encoding="utf-8")
    out = run(obs, records_=recs)
    assert out["verdict"] == "FAIL"
    assert "OBSERVATION_DIGEST_MISMATCH" in codes(out)


def test_harness_run_or_attempt_must_match(obs):
    out = run(obs, harness=harness_manifest(run=999))
    assert "HARNESS_RUN_MISMATCH" in codes(out)
    out = run(obs, harness=harness_manifest(attempt="2"))
    assert "HARNESS_ATTEMPT_MISMATCH" in codes(out)


def test_receipt_must_match_the_subject_and_run(obs):
    out = run(obs, harness_receipt={"candidate_sha": "c" * 40,
                                    "run_id": "123", "run_attempt": "1"})
    assert "RECEIPT_SUBJECT_MISMATCH" in codes(out)
    out = run(obs, harness_receipt={"candidate_sha": SHA,
                                    "run_id": "999", "run_attempt": "1"})
    assert "RECEIPT_RUN_MISMATCH" in codes(out)


def test_missing_adjudication_is_a_missing_case(obs):
    out = run(obs, records_=records(obs, ids=["B1"]))
    assert out["verdict"] == "FAIL"
    assert "CASE_MISSING" in codes(out)
    assert out["cases"] == 4


def test_rejected_harness_case_makes_the_whole_manifest_fail(obs):
    harness = harness_manifest(cases={"A1": "REJECTED", "A2": "ACCEPTED",
                                      "A3": "ACCEPTED"})
    out = run(obs, harness=harness)
    assert out["verdict"] == "FAIL"
    assert out["product_subject"]["ok"] is False
    pol = policy()
    gate = {"kind": "RELEASE_GATE_VERDICT", "subject": SHA, "verdict": "ADMIT",
            "releasable": True, "phase": "PRE_CHECK", "scope": SCOPE,
            "policy_sha256": qc.policy_digest(pol)}
    try:
        qc.build_payload(subject=SHA, scope=SCOPE, run=123, attempt=1,
                         manifest_sha256="b" * 64, cases=5, verdict="PASS",
                         gate=gate, manifest=out, policy=pol)
    except ValueError as exc:
        assert "MANIFEST_NOT_PASS_FOR_SUBJECT" in str(exc)
    else:
        raise AssertionError("a rejected case still produced a success payload")


def test_duplicate_record_is_refused(obs):
    recs = records(obs)
    out = run(obs, records_=recs + [recs[0]])
    assert out["verdict"] == "FAIL"
    assert "DUPLICATE_CASE" in codes(out)


def test_record_for_the_wrong_partition_is_refused(obs):
    extra = adjudication_record.build_record(
        expected=EXPECTED, case_id="A1", subject=SHA, tree=TREE,
        observation=obs / "B1.json", procedure="fixture",
        verdict="PASS", signer="reviewer", signed_at=NOW.isoformat(),
        observation_root=obs)
    out = run(obs, records_=records(obs) + [extra])
    assert out["verdict"] == "FAIL"
    assert "PARTITION_MISMATCH" in codes(out)


def test_unapproved_contract_is_refused(obs):
    out = run(obs, ct=contract(approved=False))
    assert out["verdict"] == "FAIL"
    assert "PHASE_CONTRACT_NOT_APPROVED" in codes(out)


def test_tampered_contract_digest_is_refused(obs):
    ct = contract(union={"count": 5, "case_set_sha256": "0" * 64})
    out = run(obs, ct=ct)
    assert out["verdict"] == "FAIL"
    assert "UNION_DIGEST_MISMATCH" in codes(out)


def test_the_scoped_226_result_alone_can_never_publish(obs):
    """The exact F04 failure mode: a green scoped run is not a 291 manifest."""
    expected = adjudication_record.read_expected(ROOT / "acceptance" / "cases.tsv")
    ct = json.loads((ROOT / "delivery" / "PHASE-CONTRACT-R312.json")
                    .read_text(encoding="utf-8"))
    harness_ids = (ct.get("harness") or {}).get("case_ids") or []
    pol = {
        "schema_version": 1, "kind": "PAASES_RELEASE_POLICY",
        "maker": "maker-pa-ases", "max_age_hours": 72,
        "trusted_principals": ["reviewer"], "publisher_app_id": 4242,
        "full_prequal_scope": "product-r312-full",
        "full_prequal_cases": 291,
        "full_prequal_case_set_sha256": (ct.get("union") or {}).get("case_set_sha256"),
    }
    out = prod.assemble(
        expected=expected,
        harness_manifest=harness_manifest(
            cases={cid: "ACCEPTED" for cid in harness_ids}),
        adjudications=[], policy=pol, phase_contract=ct,
        subject=SHA, tree=TREE, run=123, attempt=1, scope="product-r312-full",
        observation_root=obs, now=NOW)
    assert out["verdict"] == "FAIL"
    assert out["cases"] == 226
    assert "CASE_MISSING" in codes(out)
    assert "ADJUDICATED_PARTITION_INCOMPLETE" in codes(out)
    assert "CASE_COUNT_NOT_FULL_PREQUAL" in codes(out)


def test_real_291_denominator_merges_only_when_all_65_exist(tmp_path):
    """The producer at the real denominator: 226 harness + 65 adjudications.

    Uses the approved contract and ``acceptance/cases.tsv`` verbatim; the 65
    observations and signatures are fixtures.  It proves the exact-count path,
    not that any real case is decided.
    """
    expected = adjudication_record.read_expected(ROOT / "acceptance" / "cases.tsv")
    ct = json.loads((ROOT / "delivery" / "PHASE-CONTRACT-R312.json")
                    .read_text(encoding="utf-8"))
    harness_ids = (ct.get("harness") or {}).get("case_ids") or []
    adj_ids = (ct.get("adjudicated") or {}).get("case_ids") or []
    assert (len(harness_ids), len(adj_ids)) == (226, 65)
    root = tmp_path / "obs291"
    root.mkdir()
    records_ = []
    for index, cid in enumerate(adj_ids):
        path = root / f"{index:03d}.json"
        path.write_text(json.dumps({"case": cid, "n": index}), encoding="utf-8")
        records_.append(adjudication_record.build_record(
            expected=expected, case_id=cid, subject=SHA, tree=TREE,
            observation=path, procedure="fixture procedure", verdict="PASS",
            signer="reviewer", signed_at=NOW.isoformat(), observation_root=root))
    union = (ct.get("union") or {}).get("case_set_sha256")
    pol = {
        "schema_version": 1, "kind": "PAASES_RELEASE_POLICY",
        "maker": "maker-pa-ases", "max_age_hours": 72,
        "trusted_principals": ["reviewer"], "publisher_app_id": 4242,
        "full_prequal_scope": "product-r312-full", "full_prequal_cases": 291,
        "full_prequal_case_set_sha256": union,
    }
    out = prod.assemble(
        expected=expected,
        harness_manifest=harness_manifest(
            cases={cid: "ACCEPTED" for cid in harness_ids}),
        adjudications=records_, policy=pol, phase_contract=ct,
        subject=SHA, tree=TREE, run=123, attempt=1, scope="product-r312-full",
        observation_root=root, now=NOW)
    assert out["verdict"] == "PASS", [p["code"] for p in out["problems"]]
    assert out["cases"] == 291
    assert len(out["product_subject"]["case_details"]) == 291
    gate = {"kind": "RELEASE_GATE_VERDICT", "subject": SHA, "verdict": "ADMIT",
            "releasable": True, "phase": "PRE_CHECK", "scope": "product-r312-full",
            "policy_sha256": qc.policy_digest(pol)}
    payload = qc.build_payload(subject=SHA, scope="product-r312-full", run=123,
                               attempt=1, manifest_sha256="b" * 64, cases=291,
                               verdict="PASS", gate=gate, manifest=out, policy=pol)
    assert payload["conclusion"] == "success"

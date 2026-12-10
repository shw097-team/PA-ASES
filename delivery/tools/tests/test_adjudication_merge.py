"""Negative-first tests for the harness+adjudication merge (291-case denominator)."""
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import adjudication_merge as am  # noqa: E402

NOW = datetime(2026, 12, 10, 12, 0, 0, tzinfo=timezone.utc)
SUBJECT = "9c54cdf3d8a61fdc2c3117399e3a933308180ff1"
TREE = "73e2f9aa1836e52dac2c93d734e43ed61a3c9d3e"
REVIEWER = "independent-reviewer-01"
CASES = {f"C{i:03d}": f"expected-{i}" for i in range(10)}
HARNESS_IDS = list(CASES)[:7]
ADJ_IDS = list(CASES)[7:]
POLICY = {"kind": "PAASES_RELEASE_POLICY", "maker": "maker-pa-ases",
          "max_age_hours": 72, "trusted_principals": [REVIEWER]}


def harness(**over):
    doc = {"verdict": "PASS", "candidate_sha": SUBJECT,
           "case_details": {cid: "ACCEPTED" for cid in HARNESS_IDS}}
    doc.update(over)
    return doc


def record(cid, **over):
    doc = {"case_id": cid, "subject": SUBJECT, "tree": TREE,
           "expected_digest": am.expected_digest(CASES[cid]),
           "verdict": "PASS", "signer": REVIEWER,
           "signed_at": (NOW - timedelta(hours=1)).isoformat(),
           "procedure": "host-trigger:run", "observation_sha256": "a" * 64}
    doc.update(over)
    return doc


def merge(records=None, h=None, **over):
    args = {"expected": CASES, "harness_manifest": h or harness(),
            "adjudications": records if records is not None
            else [record(c) for c in ADJ_IDS],
            "policy": POLICY, "subject": SUBJECT, "tree": TREE, "now": NOW}
    args.update(over)
    return am.merge(**args)


def codes(out):
    return {p["code"] for p in out["problems"]}


def test_union_is_complete_and_passes():
    out = merge()
    assert out["verdict"] == "PASS", out["problems"]
    assert out["cases"] == 10
    assert out["inputs"] == {"harness_cases": 7, "adjudicated_cases": 3}
    assert out["formal"] is False


def test_empty_denominator_is_never_a_pass():
    out = am.merge(expected={}, harness_manifest={"verdict": "PASS"},
                   adjudications=[], policy=POLICY, subject=SUBJECT,
                   tree=TREE, now=NOW)
    assert out["verdict"] == "FAIL"
    assert "CASE_SET_EMPTY" in {p["code"] for p in out["problems"]}


def test_missing_adjudication_is_a_missing_case_not_a_smaller_denominator():
    out = merge(records=[record(ADJ_IDS[0])])
    assert out["verdict"] == "FAIL"
    assert "CASE_MISSING" in codes(out)
    missing = [p["detail"] for p in out["problems"] if p["code"] == "CASE_MISSING"]
    assert missing == sorted(ADJ_IDS[1:])


def test_a_fail_verdict_makes_the_manifest_fail_not_pass():
    records = [record(c) for c in ADJ_IDS]
    records[0]["verdict"] = "FAIL"
    out = merge(records=records)
    assert out["cases"] == 10
    assert out["verdict"] == "FAIL"
    assert not out["problems"]


def test_undecided_verdict_is_refused():
    out = merge(records=[record(c) for c in ADJ_IDS[:2]] + [record(ADJ_IDS[2], verdict="HOLD")])
    assert "VERDICT_NOT_DECIDED" in codes(out)
    assert "CASE_MISSING" in codes(out)


def test_foreign_case_is_refused():
    out = merge(records=[record(c) for c in ADJ_IDS]
                + [record(ADJ_IDS[0], case_id="NOT-A-CASE")])
    assert "FOREIGN_CASE" in codes(out)


def test_duplicate_decision_is_refused():
    out = merge(records=[record(c) for c in ADJ_IDS] + [record(ADJ_IDS[0])])
    assert "DUPLICATE_CASE" in codes(out)


def test_expected_drift_is_refused():
    out = merge(records=[record(c) for c in ADJ_IDS[:-1]]
                + [record(ADJ_IDS[-1], expected_digest="0" * 64)])
    assert "FROZEN_EXPECTATION_DRIFT" in codes(out)


def test_subject_and_tree_must_match():
    out = merge(records=[record(c) for c in ADJ_IDS[:-1]]
                + [record(ADJ_IDS[-1], subject="b" * 40)])
    assert "CASE_SUBJECT_MISMATCH" in codes(out)
    out = merge(records=[record(c) for c in ADJ_IDS[:-1]]
                + [record(ADJ_IDS[-1], tree="c" * 40)])
    assert "CASE_TREE_MISMATCH" in codes(out)


def test_maker_signature_is_not_independent():
    out = merge(records=[record(c) for c in ADJ_IDS[:-1]]
                + [record(ADJ_IDS[-1], signer="maker-pa-ases")])
    assert "SIGNER_NOT_INDEPENDENT" in codes(out)


def test_unadmitted_signer_is_refused():
    out = merge(records=[record(c) for c in ADJ_IDS[:-1]]
                + [record(ADJ_IDS[-1], signer="stranger")])
    assert "SIGNER_NOT_ADMITTED" in codes(out)


def test_stale_record_is_refused():
    old = (NOW - timedelta(hours=100)).isoformat()
    out = merge(records=[record(c) for c in ADJ_IDS[:-1]]
                + [record(ADJ_IDS[-1], signed_at=old)])
    assert "RECORD_STALE" in codes(out)


def test_observation_must_exist():
    out = merge(records=[record(c) for c in ADJ_IDS[:-1]]
                + [record(ADJ_IDS[-1], observation_sha256="")])
    assert "OBSERVATION_MISSING" in codes(out)


def test_harness_subject_must_match():
    out = merge(h=harness(candidate_sha="d" * 40))
    assert "HARNESS_SUBJECT_MISMATCH" in codes(out)


def test_empty_principal_list_is_refused():
    out = merge(policy={**POLICY, "trusted_principals": []})
    assert "NO_TRUSTED_PRINCIPAL" in codes(out)


def test_cli_exit_codes(tmp_path):
    cases = tmp_path / "cases.tsv"
    cases.write_text("case_id\texpected\n" + "".join(f"{c}\t{v}\n" for c, v in CASES.items()),
                     encoding="utf-8")
    hm = tmp_path / "harness.json"
    hm.write_text(json.dumps(harness()), encoding="utf-8")
    pol = tmp_path / "policy.json"
    pol.write_text(json.dumps(POLICY), encoding="utf-8")
    adj = tmp_path / "adj.json"
    adj.write_text(json.dumps([record(c) for c in ADJ_IDS]), encoding="utf-8")
    out = tmp_path / "out.json"
    assert am.main(["merge", "--cases", str(cases), "--harness-manifest", str(hm),
                    "--adjudications", str(adj), "--policy", str(pol),
                    "--subject", SUBJECT, "--tree", TREE, "--out", str(out)]) in (0, 1)
    assert json.loads(out.read_text(encoding="utf-8"))["cases"] == 10

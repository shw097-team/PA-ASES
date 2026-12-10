"""Negative-first tests for the qualification phase contract (291 exact set)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import phase_contract as pc  # noqa: E402

CASES = [f"C{i:03d}" for i in range(10)]
HARNESS = CASES[:7]


def cr(**over):
    doc = {
        "kind": pc.CR_KIND,
        "status": "APPROVED",
        "approved_by": "owner",
        "approved_at": "2026-12-10T12:00:00+08:00",
        "case_count": len(CASES),
        "case_set_sha256": pc.set_digest(CASES),
        "harness_case_set_sha256": pc.set_digest(HARNESS),
        "adjudicated_case_set_sha256": pc.set_digest(CASES[7:]),
    }
    doc.update(over)
    return doc


def derive(harness=HARNESS, cases=CASES, cr_doc=None, **over):
    return pc.derive(cases_ids=list(cases), harness_ids=list(harness),
                     cr=cr() if cr_doc is None else cr_doc, **over)


def test_partition_is_derived_and_approved():
    out = derive()
    assert out["verdict"] == "APPROVED", (out["problems"], out["cr_problems"])
    assert out["harness"]["count"] == 7
    assert out["adjudicated"]["count"] == 3
    assert out["union"]["count"] == 10
    assert out["harness"]["case_ids"] and out["adjudicated"]["case_ids"]


def test_missing_cr_is_not_approved():
    out = derive(cr_doc=None)
    out = pc.derive(cases_ids=list(CASES), harness_ids=list(HARNESS), cr=None)
    assert out["verdict"] == "NOT_APPROVED"
    assert "CR_MISSING" in out["cr_problems"]


def test_unapproved_cr_is_not_approved():
    out = derive(cr_doc=cr(status="DRAFT"))
    assert out["verdict"] == "NOT_APPROVED"
    assert "CR_NOT_APPROVED" in out["cr_problems"]


def test_cr_digest_must_match_the_derived_sets():
    out = derive(cr_doc=cr(harness_case_set_sha256="0" * 64))
    assert out["verdict"] == "NOT_APPROVED"
    assert "CR_HARNESS_CASE_SET_SHA256_MISMATCH" in out["cr_problems"]


def test_harness_case_outside_authority_is_refused():
    out = pc.derive(cases_ids=list(CASES), harness_ids=list(HARNESS) + ["FOREIGN"],
                    cr=cr())
    assert out["verdict"] == "NOT_APPROVED"
    assert any(p["code"] == "HARNESS_FOREIGN_CASE" for p in out["problems"])


def test_empty_harness_set_is_refused():
    out = pc.derive(cases_ids=list(CASES), harness_ids=[], cr=cr())
    assert out["verdict"] == "NOT_APPROVED"
    assert any(p["code"] == "HARNESS_SET_EMPTY" for p in out["problems"])


def test_duplicate_case_is_refused():
    out = pc.derive(cases_ids=list(CASES) + ["C000"], harness_ids=list(HARNESS), cr=cr())
    assert out["verdict"] == "NOT_APPROVED"
    assert any(p["code"] == "CASE_DUPLICATE" for p in out["problems"])


def test_union_is_the_whole_denominator():
    """No case may be dropped: the union digest covers every authoritative id."""
    out = derive()
    assert out["union"]["case_set_sha256"] == pc.set_digest(CASES)
    assert sorted(out["harness"]["case_ids"] + out["adjudicated"]["case_ids"]) == sorted(CASES)


def test_cli_exit_codes(tmp_path):
    cases = tmp_path / "cases.tsv"
    cases.write_text("case_id\texpected\n" + "".join(f"{c}\tok\n" for c in CASES),
                     encoding="utf-8")
    oracle = tmp_path / "oracle.json"
    oracle.write_text(json.dumps({h: "ok" for h in HARNESS}), encoding="utf-8")
    out = tmp_path / "out.json"
    assert pc.main(["derive", "--cases", str(cases),
                    "--harness-oracle", str(oracle), "--out", str(out)]) == 1
    assert json.loads(out.read_text(encoding="utf-8"))["verdict"] == "NOT_APPROVED"
    cr_path = tmp_path / "cr.json"
    cr_path.write_text(json.dumps(cr()), encoding="utf-8")
    assert pc.main(["derive", "--cases", str(cases), "--harness-oracle", str(oracle),
                    "--cr", str(cr_path), "--out", str(out)]) == 0

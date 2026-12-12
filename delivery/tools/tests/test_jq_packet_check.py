"""Tests for the JQ packet binder."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import jq_packet_check as jq

A = "a" * 40
C = "c" * 40
D = "d" * 40
E = "e" * 40
F = "f" * 40

NAMES = ["control_accepted", "co_tampered_oracle_known_good_manifest_rejected",
         "fixture_missing_rejected", "fixture_artifact_path_mismatch_rejected",
         "freeze_digest_mismatch_rejected", "tampered_cases_tsv_rejected",
         "tampered_exact_set_rejected", "tampered_spec_rejected"]


def packet(**over):
    rows = {
        "Trust-root commit": f"`{A}`",
        "Protected run": "`111`，attempt `1`，conclusion `success`",
        "Product candidate": f"`{C}`",
        "Exact set": "**2**（分母 291）",
        "product_subject checks": "**4**（= 2 + 2）",
        "RESULT-MANIFEST sha256": f"`{D}`",
        "trusted harness sha256": f"`{E}`",
        "trusted workflow sha256": f"`{F}`",
    }
    rows.update(over)
    table = "\n".join(f"| {k} | {v} |" for k, v in rows.items())
    names = "、".join(f"`{n}`" for n in NAMES)
    return (f"# packet\n\n| 欄位 | 值 |\n|---|---|\n{table}\n\n"
            f"8 項：{names}\n\nExact set：2   checks：4\n")


def qual():
    return {"trust_root": {"commit": A}, "run": {"id": 111},
            "candidate_sha": C, "manifest_sha256": D}


def manifest():
    return {"product_subject": {"case_details": {"X": "ACCEPTED", "Y": "ACCEPTED"},
                                "checks": {k: True for k in "abcd"}},
            "metamorphic_negatives": {"ok": True,
                                      "checks": {n: {"ok": True} for n in NAMES}},
            "trusted_harness_sha256": E, "trusted_workflow_sha256": F}


def test_good_packet_passes():
    out = jq.evaluate(packet(), qual(), manifest())
    assert out["verdict"] == "PASS", [k for k, v in out["checks"].items() if not v]


def test_stale_exact_set_fails():
    out = jq.evaluate(packet(**{"Exact set": "**215**（分母 291）"}),
                      qual(), manifest())
    assert out["verdict"] == "FAIL"
    assert out["checks"]["row:exact set"] is False
    assert out["checks"]["no_stale_values"] is False


def test_stale_trust_root_fails():
    out = jq.evaluate(packet(**{"Trust-root commit": "`" + "b" * 40 + "`"}),
                      qual(), manifest())
    assert out["checks"]["row:trust-root commit"] is False


def test_missing_row_fails():
    text = packet().replace("| Exact set | **2**（分母 291） |\n", "")
    out = jq.evaluate(text, qual(), manifest())
    assert out["checks"]["row:exact set"] is False


def test_template_numbers_must_match():
    out = jq.evaluate(packet().replace("Exact set：2", "Exact set：3"),
                      qual(), manifest())
    assert out["checks"]["template_exact_set"] is False


def test_metamorphic_names_must_be_listed():
    out = jq.evaluate(packet().replace("`tampered_spec_rejected`", ""),
                      qual(), manifest())
    assert out["checks"]["metamorphic_names"] is False


def test_manifest_sha_must_match_qualification():
    out = jq.evaluate(packet(), qual(), manifest(), manifest_file_sha="9" * 64)
    assert out["checks"]["manifest_file_sha_matches_qualification"] is False


def test_a_matching_prefix_is_not_a_matching_digest():
    """12 shared hex characters used to bind the packet; it is 48 bits."""
    forged = D[:12] + "9" * 52
    out = jq.evaluate(packet(**{"RESULT-MANIFEST sha256": f"`{forged}`"}),
                      qual(), manifest())
    assert out["checks"]["row:result-manifest sha256"] is False
    assert out["verdict"] == "FAIL"

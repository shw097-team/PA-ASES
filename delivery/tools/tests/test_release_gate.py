"""Negative-first tests for the executable release gate (SRC04:T22 / SRC05:G8)."""
import atexit
import hashlib
import json
import shutil
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import release_gate  # noqa: E402

# Real evidence bytes: an ADMIT is only meaningful once the signed refs have
# been opened and hashed, so the default record points at a real file (by
# absolute path, which needs no --evidence-root) instead of a fictional name.
_EV_DIR = Path(tempfile.mkdtemp(prefix="release-gate-evidence-"))
(_EV_DIR / "RAW.json").write_text("{}", encoding="utf-8")
_EV_SHA = hashlib.sha256((_EV_DIR / "RAW.json").read_bytes()).hexdigest()
atexit.register(shutil.rmtree, _EV_DIR, True)
EVIDENCE = [{"ref": "RAW.json", "abs": str(_EV_DIR / "RAW.json"), "sha256": _EV_SHA}]

NOW = datetime(2026, 12, 9, 12, 0, 0, tzinfo=timezone.utc)
SUBJECT = "9cdf10a0ad7705671bf6417bafaf0e89b22a71e2"
MAKER = "maker-pa-ases"
REVIEWER = "reviewer-independent-01"
POLICY = {
    "schema_version": 1,
    "kind": "PAASES_RELEASE_POLICY",
    "maker": MAKER,
    "max_age_hours": 72,
    "trusted_principals": [REVIEWER],
    "required_gates": ["SRC04:T22"],
}


def gate(gid="SRC04:T22"):
    return {"gate": gid, "class": "GOVERNANCE", "frozen_expected": "unresolved finding not masked"}


def signoff(entry=None, **kw):
    base = {
        "verdict": "PASS",
        "signer": REVIEWER,
        "signed_at": (NOW - timedelta(hours=1)).isoformat(),
        "subject": SUBJECT,
        "evidence": list(EVIDENCE),
    }
    gate_id = kw.pop("gate_id", "SRC04:T22")
    base.update(kw)
    return {"gates": {gate_id: (entry or base)}}


def go(**over):
    import hashlib
    pin = hashlib.sha256(json.dumps(POLICY, ensure_ascii=False, sort_keys=True,
                                    separators=(",", ":")).encode("utf-8")).hexdigest()
    doc = {"phase": "FINAL", "verdict": "GO", "formal": True, "promotable": True,
           "candidate_sha": SUBJECT, "scope": None, "policy_sha256": pin,
           "run_id": 1, "attempt": 1}
    doc.update(over)
    return doc


def evaluate(**over):
    args = {
        "gates_doc": {"gates": [gate()]},
        "subject": SUBJECT,
        "signoff": signoff(),
        "findings_doc": {"rows": [{"id": "F-1", "status": "FIXED"}], "open": []},
        "jq_doc": {"conjunction": "PASS"},
        "promotion_doc": go(),
        "now": NOW,
        "evidence_root": None,
        "policy": POLICY,
    }
    args.update(over)
    return release_gate.evaluate(**args)


def test_complete_record_admits():
    res = evaluate()
    assert res["verdict"] == "ADMIT", res["reasons"]
    assert res["releasable"] is True


def test_empty_gates_refuse():
    res = evaluate(gates_doc={"gates": []})
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "GATES_EMPTY" for r in res["reasons"])


def test_gate_mapping_is_evaluated_not_skipped():
    res = evaluate(gates_doc={"gates": {gate()["gate"]: gate()}})
    assert res["verdict"] == "ADMIT", res["reasons"]
    assert res["gates_evaluated"] == 1
    res = evaluate(gates_doc={"gates": {gate()["gate"]: gate()}}, signoff=None)
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "NO_ADJUDICATION" for r in res["reasons"])


def test_no_adjudication_refuses():
    res = evaluate(signoff=None)
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "NO_ADJUDICATION" for r in res["reasons"])


def test_pending_state_refuses():
    res = evaluate(signoff=signoff(verdict="HOLD"))
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "GATE_NOT_PASS" for r in res["reasons"])


def test_success_word_is_not_pass():
    res = evaluate(signoff=signoff(verdict="SUCCESS"))
    assert res["verdict"] == "REFUSE"


def test_self_signature_refuses():
    res = evaluate(signoff=signoff(signer=MAKER),
                   policy={**POLICY, "trusted_principals": [MAKER, REVIEWER]})
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "GATE_SELF_SIGNED" for r in res["reasons"])


def test_untrusted_signer_refuses():
    res = evaluate(signoff=signoff(signer="someone-else"))
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "GATE_UNTRUSTED_SIGNER" for r in res["reasons"])


def test_missing_allowlist_refuses():
    res = evaluate(policy={**POLICY, "trusted_principals": []})
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "NO_TRUSTED_PRINCIPAL" for r in res["reasons"])


def test_policy_missing_refuses():
    res = evaluate(policy=None)
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "POLICY_MISSING" for r in res["reasons"])


def test_required_gate_set_must_match_exactly():
    res = evaluate(policy={**POLICY, "required_gates": ["SRC04:T22", "SRC04:T20"]})
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "REQUIRED_GATES_MISSING" for r in res["reasons"])
    res = evaluate(gates_doc={"gates": [gate(), gate("SRC04:T20")]})
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "GATE_SET_EXTRA" for r in res["reasons"])


def test_subject_mismatch_refuses():
    res = evaluate(signoff=signoff(subject="4765ad129dfc34542bda19543abd944c478f2670"))
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "GATE_SUBJECT_MISMATCH" for r in res["reasons"])


def test_stale_signature_refuses():
    old = (NOW - timedelta(hours=200)).isoformat()
    res = evaluate(signoff=signoff(signed_at=old))
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "GATE_STALE" for r in res["reasons"])


def test_undated_signature_refuses():
    res = evaluate(signoff=signoff(signed_at="yesterday"))
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "GATE_UNDATED" for r in res["reasons"])


def test_unsigned_gate_refuses():
    entry = signoff()["gates"]["SRC04:T22"]
    entry.pop("signer")
    res = evaluate(signoff={"gates": {"SRC04:T22": entry}})
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "GATE_UNSIGNED" for r in res["reasons"])


def test_open_finding_blocks_even_when_every_gate_passes():
    findings = {"rows": [{"id": "F-R20-07", "status": "OPEN"},
                         {"id": "F-OK", "status": "FIXED"}], "open": ["F-R20-07"]}
    res = evaluate(findings_doc=findings)
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "OPEN_FINDING" and "F-R20-07" in r["detail"]
               for r in res["reasons"])


def test_board_with_incomplete_evidence_refuses_even_when_signed():
    g = gate()
    g["evidence_complete"] = False
    res = evaluate(gates_doc={"gates": [g]})
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "GATE_EVIDENCE_INCOMPLETE" for r in res["reasons"])


def test_missing_findings_register_refuses():
    res = evaluate(findings_doc=None)
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "FINDINGS_MISSING" for r in res["reasons"])


def test_jq_not_pass_refuses():
    res = evaluate(jq_doc={"conjunction": "NOT_PASS"})
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "JQ_NOT_PASS" for r in res["reasons"])


def test_promotion_not_go_refuses():
    res = evaluate(promotion_doc={"verdict": "NO_GO"})
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "PROMOTION_NOT_GO" for r in res["reasons"])


def test_missing_evidence_file_refuses(tmp_path):
    entry = signoff()["gates"]["SRC04:T22"]
    entry["evidence"] = [{"ref": "evidence/RAW.json", "sha256": "0" * 64}]
    res = evaluate(signoff={"gates": {"SRC04:T22": entry}}, evidence_root=tmp_path)
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "GATE_EVIDENCE_MISSING" for r in res["reasons"])


def test_relative_evidence_without_a_root_refuses(tmp_path):
    """Omitting --evidence-root is not "no opinion"; it is unverified evidence."""
    entry = signoff()["gates"]["SRC04:T22"]
    entry["evidence"] = [{"ref": "evidence/RAW.json", "sha256": "0" * 64}]
    res = evaluate(signoff={"gates": {"SRC04:T22": entry}}, evidence_root=None)
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "GATE_EVIDENCE_UNVERIFIED" for r in res["reasons"])


def test_evidence_ref_without_a_digest_refuses(tmp_path):
    (tmp_path / "evidence").mkdir()
    (tmp_path / "evidence" / "RAW.json").write_text("{}", encoding="utf-8")
    entry = signoff()["gates"]["SRC04:T22"]
    entry["evidence"] = ["evidence/RAW.json"]
    res = evaluate(signoff={"gates": {"SRC04:T22": entry}}, evidence_root=tmp_path)
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "GATE_EVIDENCE_UNDIGESTED" for r in res["reasons"])


def test_open_finding_without_a_string_id_still_blocks():
    for row in ({"id": 7, "status": "OPEN"}, {"status": "OPEN"},
                {"id": None, "status": "OPEN"}, {"id": ["F-1"], "status": "OPEN"},
                {"current": {"status": "OPEN"}}):
        res = evaluate(findings_doc={"rows": [row], "open": []})
        assert res["verdict"] == "REFUSE", row
        assert any(r["code"] == "OPEN_FINDING" for r in res["reasons"]), row


def test_malformed_findings_row_refuses():
    res = evaluate(findings_doc={"rows": ["F-1 OPEN"], "open": []})
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "FINDINGS_ROW_MALFORMED" for r in res["reasons"])


def test_evidence_digest_mismatch_refuses(tmp_path):
    (tmp_path / "evidence").mkdir()
    (tmp_path / "evidence" / "RAW.json").write_text("{}", encoding="utf-8")
    entry = signoff()["gates"]["SRC04:T22"]
    entry["evidence"] = [{"ref": "evidence/RAW.json", "sha256": "0" * 64}]
    res = evaluate(signoff={"gates": {"SRC04:T22": entry}}, evidence_root=tmp_path)
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "GATE_EVIDENCE_DIGEST_MISMATCH" for r in res["reasons"])


def test_evidence_path_escape_refuses(tmp_path):
    entry = signoff()["gates"]["SRC04:T22"]
    entry["evidence"] = [{"ref": "../outside.json", "sha256": "0" * 64}]
    res = evaluate(signoff={"gates": {"SRC04:T22": entry}}, evidence_root=tmp_path)
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "GATE_EVIDENCE_ESCAPES_ROOT" for r in res["reasons"])


def test_absolute_evidence_ref_with_matching_digest_admits(tmp_path):
    raw = tmp_path / "RAW.json"
    raw.write_text("{}", encoding="utf-8")
    import hashlib
    digest = hashlib.sha256(raw.read_bytes()).hexdigest()
    entry = signoff()["gates"]["SRC04:T22"]
    entry["evidence"] = [{"ref": "AMBP/RAW.json", "abs": str(raw), "sha256": digest}]
    res = evaluate(signoff={"gates": {"SRC04:T22": entry}}, evidence_root=tmp_path)
    assert res["verdict"] == "ADMIT", res["reasons"]


def test_cli_exit_codes_and_output(tmp_path):
    gates = tmp_path / "gates.json"
    gates.write_text(json.dumps({"gates": [gate()]}), encoding="utf-8")
    policy = tmp_path / "policy.json"
    policy.write_text(json.dumps(POLICY), encoding="utf-8")
    out = tmp_path / "out.json"
    code = release_gate.main(["--gates", str(gates), "--subject", SUBJECT,
                              "--policy", str(policy),
                              "--findings", str(tmp_path / "missing.json"),
                              "--out", str(out)])
    assert code == 1
    doc = json.loads(out.read_text(encoding="utf-8"))
    assert doc["verdict"] == "REFUSE"


# --- phased promotion input (CR-QUALIFICATION-PHASE-CONTRACT) --------------

FULL_SCOPE = "product-r312-full"
PHASE_POLICY = {
    **POLICY,
    "full_prequal_scope": FULL_SCOPE,
    "full_prequal_cases": 291,
}


def _digest(policy):
    import hashlib
    return hashlib.sha256(json.dumps(
        policy, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")).hexdigest()


def preflight(**over):
    doc = {
        "phase": "PREFLIGHT",
        "verdict": "PREFLIGHT_READY",
        "formal": False,
        "promotable": False,
        "candidate_sha": SUBJECT,
        "approved_scope": FULL_SCOPE,
        "policy_sha256": _digest(PHASE_POLICY),
    }
    doc.update(over)
    return doc


def test_preflight_input_makes_a_pre_check_gate():
    res = evaluate(policy=PHASE_POLICY, promotion_doc=preflight())
    assert res["verdict"] == "ADMIT", res["reasons"]
    assert res["phase"] == "PRE_CHECK"


def test_go_input_makes_a_final_gate():
    res = evaluate(promotion_doc=go())
    assert res["verdict"] == "ADMIT", res["reasons"]
    assert res["phase"] == "FINAL"


def test_bare_go_word_is_not_a_final_gate():
    res = evaluate(promotion_doc={"verdict": "GO"})
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "PROMOTION_NOT_FORMAL" for r in res["reasons"])


def test_preflight_must_not_claim_a_check():
    res = evaluate(policy=PHASE_POLICY,
                   promotion_doc=preflight(required_check={"conclusion": "success",
                                                           "enforced": True}))
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "PROMOTION_PREFLIGHT_CLAIMS_CHECK" for r in res["reasons"])


def test_preflight_must_be_phase_tagged():
    doc = preflight()
    doc.pop("phase")
    res = evaluate(policy=PHASE_POLICY, promotion_doc=doc)
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "PROMOTION_PHASE_MISSING" for r in res["reasons"])


def test_preflight_must_bind_subject_and_policy():
    res = evaluate(policy=PHASE_POLICY,
                   promotion_doc=preflight(candidate_sha="b" * 40))
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "PROMOTION_PREFLIGHT_SUBJECT" for r in res["reasons"])
    res = evaluate(policy=PHASE_POLICY,
                   promotion_doc=preflight(policy_sha256="0" * 64))
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "PROMOTION_PREFLIGHT_POLICY" for r in res["reasons"])


def test_preflight_must_use_the_frozen_full_scope():
    res = evaluate(policy=PHASE_POLICY,
                   promotion_doc=preflight(approved_scope="product-thin"))
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "PROMOTION_PREFLIGHT_SCOPE" for r in res["reasons"])


def test_preflight_cannot_be_marked_formal():
    res = evaluate(policy=PHASE_POLICY, promotion_doc=preflight(formal=True))
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "PROMOTION_PREFLIGHT_CLAIMS_FORMAL" for r in res["reasons"])


def test_planning_go_cannot_stand_in_for_readiness():
    res = evaluate(promotion_doc={"verdict": "GO", "formal": False})
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "PROMOTION_NOT_FORMAL" for r in res["reasons"])


# --- the frozen 291-case set must come from an approved contract -----------

UNION_SHA = "f8847e42896aa183e2ed5673de7884f15bd272579aea3dd1169ae832ebb6bbe5"
SET_POLICY = {**PHASE_POLICY, "full_prequal_case_set_sha256": UNION_SHA}


def contract(**over):
    doc = {"kind": "QUALIFICATION_PHASE_CONTRACT", "approved": True,
           "verdict": "APPROVED",
           "union": {"count": 291, "case_set_sha256": UNION_SHA}}
    doc.update(over)
    return doc


def test_frozen_set_without_contract_is_refused():
    res = evaluate(policy=SET_POLICY, promotion_doc=preflight(
        policy_sha256=_digest(SET_POLICY)))
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "PHASE_CONTRACT_MISSING" for r in res["reasons"])


def test_unapproved_contract_is_refused():
    res = evaluate(policy=SET_POLICY,
                   promotion_doc=preflight(policy_sha256=_digest(SET_POLICY)),
                   phase_contract=contract(approved=False, verdict="NOT_APPROVED"))
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "PHASE_CONTRACT_NOT_APPROVED" for r in res["reasons"])


def test_contract_digest_must_equal_the_policy_digest():
    res = evaluate(policy=SET_POLICY,
                   promotion_doc=preflight(policy_sha256=_digest(SET_POLICY)),
                   phase_contract=contract(union={"count": 291,
                                                  "case_set_sha256": "0" * 64}))
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "PHASE_CONTRACT_DIGEST_MISMATCH" for r in res["reasons"])


def test_contract_count_must_equal_the_policy_denominator():
    res = evaluate(policy=SET_POLICY,
                   promotion_doc=preflight(policy_sha256=_digest(SET_POLICY)),
                   phase_contract=contract(union={"count": 226,
                                                  "case_set_sha256": UNION_SHA}))
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "PHASE_CONTRACT_COUNT_MISMATCH" for r in res["reasons"])


def test_approved_matching_contract_admits():
    res = evaluate(policy=SET_POLICY,
                   promotion_doc=preflight(policy_sha256=_digest(SET_POLICY)),
                   phase_contract=contract())
    assert res["verdict"] == "ADMIT", res["reasons"]


def test_duplicate_adjudications_are_refused():
    base = signoff()["gates"]["SRC04:T22"]
    dup = {"gates": [dict(base, gate="SRC04:T22", verdict="FAIL"),
                     dict(base, gate="SRC04:T22", verdict="PASS")]}
    res = evaluate(signoff=dup)
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "DUPLICATE_ADJUDICATION" for r in res["reasons"])


def test_final_go_requires_run_and_attempt():
    res = evaluate(promotion_doc=go(run_id=None, attempt=None))
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "PROMOTION_RUN_MISSING" for r in res["reasons"])


def test_truncated_empty_findings_register_refuses():
    res = evaluate(findings_doc={})
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "FINDINGS_SCHEMA_UNSUPPORTED" for r in res["reasons"])


# --- the delivered verdict must state its own release class (R38) ----------

def test_full_go_pins_the_full_release_class():
    res = evaluate(policy=SET_POLICY,
                   promotion_doc=go(scope=FULL_SCOPE, policy_sha256=_digest(SET_POLICY)),
                   phase_contract=contract(), dist_digest="a" * 64)
    assert res["verdict"] == "ADMIT", res["reasons"]
    assert res["release_class"] == "full"
    assert res["full_prequal"] == {"cases": 291, "case_set_sha256": UNION_SHA}
    assert res["dist_digest"] == "a" * 64


def test_a_thin_go_is_only_scoped():
    """No pinned 291 family means the gate may never claim full."""
    res = evaluate(policy=POLICY, promotion_doc=go(scope="thin-226"))
    assert res["verdict"] == "ADMIT", res["reasons"]
    assert res["release_class"] == "scoped"
    assert res["full_prequal"] is None


def test_go_without_any_scope_has_no_class():
    res = evaluate(promotion_doc=go())
    assert res["release_class"] is None


def test_verdict_is_sealed_and_an_edit_breaks_the_seal():
    res = evaluate()
    seal = res["gate_digest"]
    body = {k: v for k, v in res.items() if k != "gate_digest"}
    assert seal == _digest(body)
    res["scope"] = "rewritten"
    body = {k: v for k, v in res.items() if k != "gate_digest"}
    assert seal != _digest(body)


def test_malformed_dist_digest_refuses():
    res = evaluate(dist_digest="not-a-digest")
    assert res["verdict"] == "REFUSE"
    assert any(r["code"] == "DIST_DIGEST_MALFORMED" for r in res["reasons"])

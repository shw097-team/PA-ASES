#!/usr/bin/env python3
"""Trusted qualification entry.

Runs from the protected ref. Treats the candidate as data only.

Pipeline (fail-closed):
  1. verify every candidate artifact against the frozen baseline on the trusted ref
     (a consistent rewrite of oracle + known-good + manifest still fails because the
     baseline digests are trusted);
  2. run four *metamorphic* negative checks: mutate the verified file map and require
     the same verifier to reject each mutation, after proving the unmutated control
     is accepted;
  3. execute the structural runner, the synthetic behaviour probe and the extended
     calibration;
  4. bind all results in one RESULT-MANIFEST.json.
"""
import argparse, hashlib, json, os, subprocess, sys
from pathlib import Path

B2 = Path(__file__).resolve().parent.parent
ROOT = B2.parent
BASELINE = json.loads((B2/"qualification-baseline.json").read_text(encoding="utf-8"))

REQUIRED = [("b2/exact-set.tsv","exact_set_sha256"),("b2/oracle/expected.json","oracle_sha256"),
            ("acceptance/cases.tsv","cases_tsv_sha256"),("b2/fixtures/fixture-manifest.json","fixture_manifest_sha256"),
            ("b2/manifest.json","manifest_sha256"),("b2/synthetic/known-good.json","known_good_sha256"),
            ("b2/synthetic/known-bad.json","known_bad_sha256"),
            ("openspec/changes/build-private-ase-stack/specs/private-engineering/spec.md","spec_sha256")]

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def dsha(b): return hashlib.sha256(b).hexdigest()
def jload_bytes(b):
    try: return json.loads(b.decode("utf-8"))
    except Exception: return None


PRODUCT_THIN = ["SRC06:T-E2E", "SRC06:T-NEG", "SRC06:T-RAW",
                "SRC04:P0-01", "SRC04:P0-04", "SRC04:P0-24",
                "SRC04:P0-31", "SRC04:P0-32", "SRC04:P0-48",
                "SRC04:P0-02", "SRC04:P0-03", "SRC04:P0-05",
                "SRC04:P0-06", "SRC04:P0-07", "SRC04:P0-11",
                "SRC04:P0-13", "SRC04:P0-15", "SRC04:P0-16",
                "SRC04:P0-17", "SRC04:P0-22",
                "SRC04:P0-08", "SRC04:P0-09", "SRC04:P0-10",
                "SRC04:P0-12", "SRC04:P0-14", "SRC04:P0-18",
                "SRC04:P0-19", "SRC04:P0-21", "SRC04:P0-23",
                "SRC04:P0-25", "SRC04:P0-27", "SRC04:P0-28",
                "SRC04:P0-29", "SRC04:P0-30",
                "SRC04:P0-20", "SRC04:P0-26", "SRC04:P0-33",
                "SRC04:P0-34", "SRC04:P0-35", "SRC04:P0-36",
                "SRC04:P0-37", "SRC04:P0-38", "SRC04:P0-39",
                "SRC04:P0-40", "SRC04:P0-41", "SRC04:P0-42",
                "SRC04:P0-43", "SRC04:P0-44", "SRC04:P0-45",
                "SRC04:P0-46", "SRC04:P0-47", "SRC04:P0-49",
                "SRC04:P0-50",
                "SRC05:T01", "SRC05:T02", "SRC05:T03", "SRC05:T04",
                "SRC05:T05", "SRC05:T06", "SRC05:T07",
                "SRC05:AC-Q01", "SRC05:AC-Q03", "SRC05:AC-Q04",
                "SRC05:AC-Q06", "SRC05:AC-Q07", "SRC05:AC-Q08",
                "SRC05:AC-Q11",
                "SRC05:AC-S01", "SRC05:AC-S02", "SRC05:AC-S04",
                "SRC05:AC-S07", "SRC05:AC-S08", "SRC05:AC-S11",
                "SRC05:AC-019", "SRC05:AC-020", "SRC05:AC-022",
                "CTRL01:AC13", "CTRL01:AC06",
                "CTRL01:AC01", "CTRL01:AC02", "CTRL01:AC05", "CTRL01:AC12",
                "SRC05:AC-005", "SRC05:AC-007", "SRC05:AC-011", "SRC05:AC-014",
                "SRC04:Q01", "SRC04:Q05", "SRC04:Q10", "SRC04:Q11", "SRC04:Q12",
                "SRC04:semantic:S03", "SRC04:semantic:S05", "SRC04:semantic:S06",
                "SRC04:semantic:S09", "SRC04:semantic:S10",
                "SRC04:T14", "SRC04:T26", "SRC05:AC-012", "SRC05:T22",
                "SRC04:semantic:S01", "SRC04:semantic:S02", "SRC04:semantic:S04",
                "SRC04:semantic:S11", "SRC04:semantic:S12",
                "SRC04:Q03", "SRC04:Q04", "SRC04:Q07", "SRC04:Q08", "SRC04:Q09",
                "SRC04:T02", "SRC04:T03", "SRC04:T04", "SRC04:T05", "SRC04:T06",
                "SRC04:T09", "SRC04:T11", "SRC04:T12", "SRC04:T13", "SRC04:T15",
                "SRC05:AC-001", "SRC05:AC-002", "SRC05:AC-003", "SRC05:AC-004",
                "SRC05:AC-006", "SRC05:AC-008", "SRC05:AC-009", "SRC05:AC-010",
                "SRC05:AC-013", "SRC05:AC-015", "SRC05:AC-021",
                "SRC05:AC-Q05", "SRC05:AC-Q10", "SRC05:AC-S03", "SRC05:AC-S05",
                "SRC05:AC-S06", "SRC05:AC-S09", "SRC05:AC-S10",
                "SRC04:T01", "SRC04:T23", "SRC04:T30", "AMBP:COMP-REVISE",
                "SRC04:T16", "SRC04:T17", "SRC04:T18", "SRC04:T24",
                "SRC05:T09", "SRC05:T15", "SRC05:T19", "SRC05:T20",
                "CTRL01:AC10", "CTRL01:AC11", "CTRL01:AC14", "CTRL01:AC15",
                "CTRL01:AC16", "CTRL01:AC17", "CTRL01:AC18",
                "CTRL01:PB-N01", "CTRL01:PB-N05", "CTRL01:PB-N09", "CTRL01:PB-N10",
                "CTRL01:G08", "CTRL01:G09",
                "SRC06:T-SET", "SRC06:T-SKIP", "SRC06:T-STALE", "SRC06:T-EMPTY",
                "SRC06:T-Q-TIME", "SRC06:T-Q-SCI", "SRC06:T-Q-RISK",
                "SRC06:T-Q-IDEM", "SRC06:T-Q-RECON",
                "SRC06:T-S-FACT", "SRC06:T-S-TIME", "SRC06:T-S-INJECT",
                "SRC06:T-S-POLICY", "SRC06:T-S-RECEIPT", "SRC06:T-CROSS", "SRC06:T-OPS",
                "SRC04:T08", "SRC04:T10", "SRC04:T25",
                "SRC04:semantic:S07", "SRC04:semantic:S08", "SRC04:Q06",
                "SRC06:T-RERUN", "CTRL01:AC08", "CTRL01:PB-N02", "CTRL01:PB-N04",
                "SRC05:G5", "SRC05:G6", "SRC05:G7",
                "SRC05:AC-Q02", "SRC05:AC-Q09", "SRC04:Q02",
                "SRC04:T19", "SRC05:T12", "CTRL01:PB-N03", "CTRL01:PB-N06",
                "SRC06:T-ROUTE", "SRC06:T-REVIEW", "SRC06:T-ASSET", "SRC06:T-TRACE",
                "CTRL01:PB-N07", "CTRL01:PB-N08",
                "CTRL01:BX04", "CTRL01:BX05", "CTRL01:BX10",
                "SRC05:T11", "SRC05:T21", "SRC05:T18", "SRC05:T14",
                "SRC05:G2", "CTRL01:BX06",
                "SRC05:AC-018", "SRC05:T08", "SRC05:T13", "SRC05:T16", "SRC04:T27", "SRC04:T28", "CTRL01:PB-G06", "SRC04:T29", "CTRL01:AC09", "SRC04:T21", "CTRL01:PB-G08", "SRC05:G0"]


def verify_product_subject(base, cand, scope):
    """Re-adjudicate the unprivileged product-subject artifact.

    The artifact is data: every case must carry a raw file whose digest,
    subject binding, frozen expected text and exit code are re-checked here.
    """
    required = str(scope).startswith("product")
    out = {"required": required, "ok": False, "checks": {}, "reason": ""}
    summary_path = Path(base) / "summary.json"
    if not summary_path.is_file():
        out["reason"] = "SUMMARY_MISSING"
        return out
    try:
        summary = json.loads(summary_path.read_text(encoding="utf-8"))
        oracle = json.loads((ROOT / "qualification/product/oracle.json").read_text(encoding="utf-8"))
        observed_frozen = json.loads(
            (ROOT / "qualification/product/observed.json").read_text(encoding="utf-8"))
        observed_expected = observed_frozen["cases"]
        harness_sha = sha(ROOT / "qualification/product/harness.py")
    except Exception as exc:
        out["reason"] = "SUMMARY_UNREADABLE: " + str(exc)
        return out
    cases = summary.get("cases") or []
    ids = [c.get("case_id") for c in cases]
    raws = [c.get("raw") for c in cases]
    identity = (summary.get("schema_version") == 1
                and summary.get("kind") == "PRODUCT_SUBJECT_SUMMARY"
                and summary.get("exact_set") == PRODUCT_THIN
                and summary.get("subject_sha") == cand
                and summary.get("verdict") == "PASS"
                and ids == PRODUCT_THIN
                and len(set(ids)) == len(ids)
                and len(set(raws)) == len(raws))
    harness_binding = summary.get("harness_sha256") == harness_sha
    out["checks"]["identity"] = identity
    out["checks"]["trusted_harness"] = harness_binding
    out["case_details"] = {}
    ok = identity and harness_binding
    for case in cases:
        cid = case.get("case_id")
        rel = str(case.get("raw") or "")
        parts = Path(rel).parts
        good = False
        detail = "NOT_CHECKED"
        if (cid in oracle and cid in observed_expected and rel
                and not Path(rel).is_absolute() and ".." not in parts):
            raw = Path(base) / rel
            if raw.is_file():
                data = raw.read_bytes()
                if dsha(data) != case.get("raw_sha256"):
                    detail = "RAW_DIGEST_MISMATCH"
                elif case.get("exit") != 0:
                    detail = "SUMMARY_EXIT_NONZERO"
                else:
                    try:
                        doc = json.loads(data.decode("utf-8"))
                    except Exception:
                        doc = {}
                    if doc.get("case_id") != cid:
                        detail = "RAW_CASE_MISMATCH"
                    elif doc.get("expected") != oracle[cid]:
                        detail = "EXPECTED_NOT_FROZEN"
                    elif doc.get("exit") != 0:
                        detail = "RAW_SELF_REPORTED_FAIL"
                    elif doc.get("subject_sha") != cand:
                        detail = "SUBJECT_MISMATCH"
                    elif doc.get("observed") != observed_expected[cid]:
                        detail = "OBSERVED_REJECTED"
                    elif not isinstance(doc.get("detail"), str):
                        detail = "DETAIL_MISSING"
                    else:
                        good = True
                        detail = "ACCEPTED"
            else:
                detail = "RAW_MISSING"
        out["checks"][cid or "?"] = good
        out["case_details"][cid or "?"] = detail
        ok = ok and good
    expected_checks = ["identity", "trusted_harness"] + PRODUCT_THIN
    closure = (sorted(out["checks"]) == sorted(expected_checks)
               and len(out["checks"]) == len(expected_checks)
               and all(out["checks"].values()))
    out["required_checks_ok"] = closure
    ok = ok and closure
    out["ok"] = ok
    if not ok:
        out["reason"] = "PRODUCT_SUBJECT_FAILED"
    return out

def verify_map(files):
    """files: dict relpath -> bytes|None. Returns (ok, checks)."""
    checks, ok = {}, True
    for rel, key in REQUIRED:
        b = files.get(rel)
        actual = dsha(b) if b is not None else None
        good = actual == BASELINE.get(key)
        checks[rel] = {"expected": BASELINE.get(key), "actual": actual, "ok": good}
        ok = ok and good
    fr = jload_bytes(files.get("b2/b2-freeze.json") or b"") or {}
    for field, key in (("subject_spec_sha256","spec_sha256"),("exact_set_sha256","exact_set_sha256"),("oracle_sha256","oracle_sha256")):
        good = fr.get(field) == BASELINE.get(key)
        checks["freeze:"+field] = {"expected": BASELINE.get(key), "actual": fr.get(field), "ok": good}
        ok = ok and good
    fm = jload_bytes(files.get("b2/fixtures/fixture-manifest.json") or b"") or {}
    for f in fm.get("fixtures", []):
        art = f.get("artifact")
        if art:
            inside = art.startswith("b2/fixtures/") and ".." not in Path(art).parts
            exists = files.get(art) is not None
            good = inside and exists
            checks["fixture:"+str(f.get("fixture_id"))] = {"artifact": art, "inside": inside, "exists": exists, "ok": good}
            ok = ok and good
    return ok, checks

def candidate_map(c):
    files = {}
    for rel, _ in REQUIRED:
        p = c/rel
        files[rel] = p.read_bytes() if p.is_file() else None
    p = c/"b2/b2-freeze.json"
    files["b2/b2-freeze.json"] = p.read_bytes() if p.is_file() else None
    fx = c/"b2/fixtures"
    if fx.is_dir():
        for f in fx.rglob("*"):
            if f.is_file():
                files[f.relative_to(c).as_posix()] = f.read_bytes()
    return files


def verify_trace(c):
    """Protected trace-integrity check over the frozen acceptance tables."""
    import csv

    acc = Path(c) / "acceptance"
    try:
        cases = list(csv.DictReader((acc / "cases.tsv").open(encoding="utf-8-sig"), delimiter="\t"))
        links = list(csv.DictReader((acc / "links.tsv").open(encoding="utf-8-sig"), delimiter="\t"))
        phases = list(csv.DictReader((acc / "phase-case-bindings.tsv").open(encoding="utf-8-sig"),
                                     delimiter="\t"))
    except Exception as exc:
        return {"ok": False, "reason": type(exc).__name__ + ": " + str(exc)[:200]}
    ids = [r.get("case_id") for r in cases]
    idset = set(ids)
    checks = {
        "count_291": len(cases) == 291,
        "unique": len(idset) == len(ids) == 291,
        "required_columns": all(
            str(r.get("case_id") or "").strip() and str(r.get("expected") or "").strip()
            for r in cases),
        "links_resolve": all((not r.get("case_id")) or r["case_id"] in idset for r in links),
        "phases_resolve": all((not r.get("case_id")) or r["case_id"] in idset for r in phases),
    }
    # The trusted expected text must be byte-for-byte the frozen acceptance text.
    # Both sources are baseline-pinned: acceptance/cases.tsv and b2/oracle/expected.json.
    # A drift here would silently relax a qualified expectation.
    drift = []
    try:
        trusted = json.loads((ROOT / "qualification/product/oracle.json").read_text(encoding="utf-8"))
        cand_oracle = json.loads((Path(c) / "b2/oracle/expected.json").read_text(encoding="utf-8"))
        by_id = {r.get("case_id"): r.get("expected") for r in cases}
        for cid in PRODUCT_THIN:
            want = (trusted.get(cid) or "").strip()
            if not want or want != (by_id.get(cid) or "").strip() \
                    or want != (cand_oracle.get(cid) or "").strip():
                drift.append(cid)
        checks["expected_matches_frozen"] = not drift
    except Exception:
        checks["expected_matches_frozen"] = False
        drift = ["<unreadable>"]
    return {"ok": all(checks.values()), "checks": checks, "cases": len(cases),
            "links": len(links), "phases": len(phases), "drift": drift[:10]}


def metamorphic_negatives(cand_map):
    """Each mutation must be rejected by the very same verifier."""
    out = {}
    base_ok, _ = verify_map(cand_map)
    out["control_accepted"] = {"ok": base_ok, "detail": "unmutated candidate map passes the verifier"}
    # 1) oracle + known-good + manifest rewritten consistently
    o = json.loads((cand_map["b2/oracle/expected.json"] or b"{}").decode("utf-8"))
    k0 = next(iter(o))
    o2 = dict(o); o2[k0] = str(o2[k0]) + " TAMPER"
    ob = json.dumps(o2, ensure_ascii=False).encode()
    kg = json.loads((cand_map["b2/synthetic/known-good.json"] or b"{}").decode("utf-8"))
    kg2 = dict(kg); kg2[k0] = str(kg2.get(k0, "")) + " TAMPER"
    m = json.loads((cand_map["b2/manifest.json"] or b"{}").decode("utf-8"))
    m2 = dict(m); m2["oracle_sha256"] = dsha(ob)
    files1 = dict(cand_map)
    files1["b2/oracle/expected.json"] = ob
    files1["b2/synthetic/known-good.json"] = json.dumps(kg2, ensure_ascii=False).encode()
    files1["b2/manifest.json"] = json.dumps(m2, ensure_ascii=False).encode()
    ok1, _ = verify_map(files1)
    out["co_tampered_oracle_known_good_manifest_rejected"] = {"ok": base_ok and not ok1}
    # 2) fixture artifact declared but missing from the tree
    fm = json.loads((cand_map["b2/fixtures/fixture-manifest.json"] or b"{}").decode("utf-8"))
    fm1 = dict(fm); fm1["fixtures"] = [dict(fm["fixtures"][0], artifact="b2/fixtures/materialized/absent.json")] + fm["fixtures"][1:]
    files2 = dict(cand_map); files2["b2/fixtures/fixture-manifest.json"] = json.dumps(fm1, ensure_ascii=False).encode()
    ok2, _ = verify_map(files2)
    out["fixture_missing_rejected"] = {"ok": base_ok and not ok2}
    # 3) fixture artifact path outside b2/fixtures (with the file present)
    fm2 = dict(fm); fm2["fixtures"] = [dict(fm["fixtures"][0], artifact="../escape.json")] + fm["fixtures"][1:]
    files3 = dict(cand_map); files3["b2/fixtures/fixture-manifest.json"] = json.dumps(fm2, ensure_ascii=False).encode()
    files3["escape.json"] = b"{}"
    ok3, _ = verify_map(files3)
    out["fixture_artifact_path_mismatch_rejected"] = {"ok": base_ok and not ok3}
    # 4) freeze digest disagrees with the baseline
    fr = json.loads((cand_map["b2/b2-freeze.json"] or b"{}").decode("utf-8"))
    fr1 = dict(fr); fr1["oracle_sha256"] = "0"*64
    files4 = dict(cand_map); files4["b2/b2-freeze.json"] = json.dumps(fr1, ensure_ascii=False).encode()
    ok4, _ = verify_map(files4)
    out["freeze_digest_mismatch_rejected"] = {"ok": base_ok and not ok4}
    # 5) frozen acceptance table tampered in place
    files5 = dict(cand_map)
    files5["acceptance/cases.tsv"] = (cand_map["acceptance/cases.tsv"] or b"") + b"\nSRC99:TAMPER\tx\n"
    ok5, _ = verify_map(files5)
    out["tampered_cases_tsv_rejected"] = {"ok": base_ok and not ok5}
    # 6) frozen exact-set table tampered in place
    files6 = dict(cand_map)
    files6["b2/exact-set.tsv"] = (cand_map["b2/exact-set.tsv"] or b"") + b"\nSRC99:TAMPER\n"
    ok6, _ = verify_map(files6)
    out["tampered_exact_set_rejected"] = {"ok": base_ok and not ok6}
    # 7) frozen spec tampered in place
    spec_rel = "openspec/changes/build-private-ase-stack/specs/private-engineering/spec.md"
    files7 = dict(cand_map)
    files7[spec_rel] = (cand_map.get(spec_rel) or b"") + b"\nTAMPER\n"
    ok7, _ = verify_map(files7)
    out["tampered_spec_rejected"] = {"ok": base_ok and not ok7}
    return out

def run_json(cmd, label):
    r = subprocess.run(cmd, capture_output=True, text=True)
    data = None
    try: data = json.loads(r.stdout.strip().splitlines()[-1])
    except Exception: pass
    return {"label": label, "exit": r.returncode, "json": data,
            "stderr_tail": r.stderr[-400:] if r.stderr else ""}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--candidate", required=True)
    ap.add_argument("--receipt", default="protected-receipt.json")
    ap.add_argument("--result-manifest", default="RESULT-MANIFEST.json")
    a = ap.parse_args()
    c = Path(a.candidate).resolve()
    run_id = os.environ.get("GITHUB_RUN_ID", "")
    run_attempt = os.environ.get("GITHUB_RUN_ATTEMPT", "")
    cand = os.environ.get("CANDIDATE_SHA", "")
    if not (os.environ.get("GITHUB_ACTIONS") and run_id and cand):
        raise SystemExit("protected context missing")

    cmap = candidate_map(c)
    cand_ok, cand_checks = verify_map(cmap)
    negatives = metamorphic_negatives(cmap)
    neg_ok = all(v["ok"] for v in negatives.values())
    trace = verify_trace(c)

    tmp = Path("trusted-untrusted-receipt.json")
    structural = run_json([sys.executable, "-B", str(B2/"runner/run_acceptance.py"), "--self-check",
        "--receipt", str(tmp),
        "--exact", str(c/"b2/exact-set.tsv"), "--oracle", str(c/"b2/oracle/expected.json"),
        "--cases", str(c/"acceptance/cases.tsv"), "--fixtures", str(c/"b2/fixtures/fixture-manifest.json"),
        "--manifest", str(c/"b2/manifest.json"), "--freeze", str(c/"b2/b2-freeze.json"),
        "--known", str(B2/"synthetic/known-good.json"), "--known-bad", str(B2/"synthetic/known-bad.json")], "structural")
    receipt = jload_bytes(tmp.read_bytes()) if tmp.exists() else {"structural_errors": ["RUNNER_RECEIPT_MISSING"]}

    behaviour = run_json([sys.executable, "-B", str(B2/"runner/behavior_probe.py"),
        "--fixtures", str(B2/"fixtures/materialized")], "behaviour")

    ext_path = Path("CALIBRATION-EXTENDED.json")
    ext = run_json([sys.executable, "-B", str(B2/"calibrate-extended.py"), "--receipt", str(ext_path)], "extended_calibration")

    scope = os.environ.get("AMBP_SCOPE", "public-candidate")
    product = verify_product_subject(Path("product-subject"), cand, scope)

    mutants = receipt.get("mutants") or {}
    MUTANT_KEYS = ("missing_case", "duplicate_case", "changed_expected", "empty_set",
                   "unknown_case", "false_status", "wrong_digest")
    exact_rows = len((ROOT / "b2/exact-set.tsv").read_text(encoding="utf-8").splitlines()) - 1
    structural_ok = (structural["exit"] == 0
                     and receipt.get("structural_errors") == []
                     and bool(receipt.get("known_bad_errors"))
                     and sorted(mutants) == sorted(MUTANT_KEYS)
                     and all(mutants.get(k) is True for k in MUTANT_KEYS)
                     and receipt.get("checked_count") == receipt.get("expected_count")
                     and receipt.get("checked_count") == exact_rows
                     and exact_rows == 291)

    bjson = behaviour["json"] or {}
    fixture_manifest = json.loads(
        (ROOT / "b2/fixtures/materialized/MANIFEST.json").read_text(encoding="utf-8"))
    behaviour_total = len(fixture_manifest.get("files") or {})
    behaviour_ok = (behaviour["exit"] == 0 and bjson.get("verdict") == "PASS"
                    and behaviour_total > 0 and bjson.get("total") == behaviour_total
                    and bjson.get("good_fail_cases") == []
                    and bjson.get("bad_mismatch_cases") == [bjson.get("expected_bad_case")]
                    and all((bjson.get("gate") or {}).values()))
    ext_ok = ext["exit"] == 0 and (ext["json"] or {}).get("passed") is True
    product_ok = product["ok"] if product["required"] else True
    required_checks = {"candidate_map": cand_ok, "metamorphic": neg_ok,
                       "trace_integrity": trace["ok"],
                       "structural": structural_ok, "behaviour": behaviour_ok,
                       "extended_calibration": ext_ok, "product_subject": product_ok}
    ok = all(required_checks.values())

    jq = {
        "J1_exact_set": bool((product.get("checks") or {}).get("identity")),
        "J2_oracle_immutable": bool(cand_ok and negatives.get(
            "co_tampered_oracle_known_good_manifest_rejected", {}).get("ok")),
        "J3_raw_adjudication": bool((product.get("case_details") or {})
                                    and all(v == "ACCEPTED"
                                            for v in product["case_details"].values())),
        "J4_required_checks": bool(all(required_checks.values())),
        "J5_independent_authority": "PENDING_INDEPENDENT_SIGNOFF",
    }

    out = dict(receipt)
    out.update({
        "trust_state": "GITHUB_HOSTED_UNPROTECTED",
        "status": "ATTESTED_STRUCTURAL" if ok else "FAIL",
        "repository": os.environ.get("GITHUB_REPOSITORY", ""),
        "run_id": run_id, "run_attempt": run_attempt, "candidate_sha": cand,
        "workflow_ref": os.environ.get("GITHUB_WORKFLOW_REF", ""),
        "trusted_runner_sha256": sha(B2/"runner/run_acceptance.py"),
        "trusted_entry_sha256": sha(Path(__file__)),
        "trusted_cases_sha256": sha(ROOT/"acceptance/cases.tsv"),
        "trusted_harness_sha256": sha(ROOT/"qualification/product/harness.py"),
        "trusted_observed_sha256": sha(ROOT/"qualification/product/observed.json"),
        "trusted_workflow_sha256": (sha(ROOT/".github/workflows/qualification.yml")
                                    if (ROOT/".github/workflows/qualification.yml").is_file() else None),
        "trace_integrity": trace,
        "required_checks": required_checks,
        "jq": jq,
        "product_claim": None, "protected_context": False,
        "note": "Baseline verification plus four metamorphic negatives, structural, behavioural and extended calibration.",
    })
    Path(a.receipt).write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    manifest = {
        "schema_version": 1, "kind": "QUALIFICATION_RESULT_MANIFEST",
        "repository": os.environ.get("GITHUB_REPOSITORY", ""),
        "run_id": run_id, "run_attempt": run_attempt, "candidate_sha": cand,
        "scope": scope,
        "trusted_ref": os.environ.get("GITHUB_WORKFLOW_REF", ""),
        "trusted_entry_sha256": sha(Path(__file__)),
        "trusted_runner_sha256": sha(B2/"runner/run_acceptance.py"),
        "trusted_harness_sha256": sha(ROOT/"qualification/product/harness.py"),
        "trusted_observed_sha256": sha(ROOT/"qualification/product/observed.json"),
        "baseline_sha256": sha(B2/"qualification-baseline.json"),
        "trusted_workflow_sha256": (sha(ROOT/".github/workflows/qualification.yml")
                                    if (ROOT/".github/workflows/qualification.yml").is_file() else None),
        "trace_integrity": trace,
        "required_checks": required_checks,
        "jq": jq,
        "candidate_verification": {"ok": cand_ok, "checks": cand_checks},
        "metamorphic_negatives": {"ok": neg_ok, "checks": negatives},
        "structural": {"exit": structural["exit"], "receipt_sha256": sha(tmp) if tmp.exists() else None,
                       "structural_errors": receipt.get("structural_errors"),
                       "known_bad_errors": receipt.get("known_bad_errors"),
                       "mutants": receipt.get("mutants")},
        "behaviour": {"exit": behaviour["exit"], "verdict": (behaviour["json"] or {}).get("verdict"),
                      "good_fail_cases": (behaviour["json"] or {}).get("good_fail_cases"),
                      "bad_mismatch_cases": (behaviour["json"] or {}).get("bad_mismatch_cases"),
                      "total": (behaviour["json"] or {}).get("total")},
        "extended_calibration": {"exit": ext["exit"], "passed": (ext["json"] or {}).get("passed"),
                                 "sha256": sha(ext_path) if ext_path.exists() else None},
        "product_subject": product,
        "raw_evidence": {"receipt": a.receipt, "extended": str(ext_path)},
        "verdict": "PASS" if ok else "FAIL",
        "product_claim": None, "b3_started": False,
    }
    Path(a.result_manifest).write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"verdict": manifest["verdict"], "candidate_ok": cand_ok, "negatives_ok": neg_ok,
                      "structural": structural["exit"], "behaviour": (behaviour["json"] or {}).get("verdict"),
                      "extended": (ext["json"] or {}).get("passed"),
                      "product_subject": product["ok"]}, ensure_ascii=False))
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())

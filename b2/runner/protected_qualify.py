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
            ("b2/synthetic/known-bad.json","known_bad_sha256")]

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def dsha(b): return hashlib.sha256(b).hexdigest()
def jload_bytes(b):
    try: return json.loads(b.decode("utf-8"))
    except Exception: return None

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

    ok = (cand_ok and neg_ok
          and structural["exit"] == 0 and not receipt.get("structural_errors")
          and bool(receipt.get("known_bad_errors")) and all(receipt.get("mutants", {}).values())
          and behaviour["exit"] == 0 and (behaviour["json"] or {}).get("verdict") == "PASS"
          and ext["exit"] == 0 and (ext["json"] or {}).get("passed") is True)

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
        "product_claim": None, "protected_context": False,
        "note": "Baseline verification plus four metamorphic negatives, structural, behavioural and extended calibration.",
    })
    Path(a.receipt).write_text(json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    manifest = {
        "schema_version": 1, "kind": "QUALIFICATION_RESULT_MANIFEST",
        "repository": os.environ.get("GITHUB_REPOSITORY", ""),
        "run_id": run_id, "run_attempt": run_attempt, "candidate_sha": cand,
        "scope": os.environ.get("AMBP_SCOPE", "public-candidate"),
        "trusted_ref": os.environ.get("GITHUB_WORKFLOW_REF", ""),
        "trusted_entry_sha256": sha(Path(__file__)),
        "trusted_runner_sha256": sha(B2/"runner/run_acceptance.py"),
        "baseline_sha256": sha(B2/"qualification-baseline.json"),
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
        "raw_evidence": {"receipt": a.receipt, "extended": str(ext_path)},
        "verdict": "PASS" if ok else "FAIL",
        "product_claim": None, "b3_started": False,
    }
    Path(a.result_manifest).write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"verdict": manifest["verdict"], "candidate_ok": cand_ok, "negatives_ok": neg_ok,
                      "structural": structural["exit"], "behaviour": (behaviour["json"] or {}).get("verdict"),
                      "extended": (ext["json"] or {}).get("passed")}, ensure_ascii=False))
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())

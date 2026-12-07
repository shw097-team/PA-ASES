import json, hashlib, pathlib, datetime
t = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\sim\trusted")
def h(rel): return hashlib.sha256((t/rel).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
ev = {
 "schema_version": 1,
 "kind": "CANDIDATE_COVERAGE_CALIBRATION",
 "generated_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
 "status": "LOCAL_CALIBRATED_PENDING_TRUST_ROOT",
 "trust_root_current": {"commit": "e15c28432887607878e10ef1fea9e37f8f758422",
                        "exact_set": 86,
                        "formal_run": 47834842228,
                        "formal_verdict": "PASS"},
 "candidate_trust_root": {"branch": "tr-product-subject-b5",
                          "commit": "cb52d44553dd2abf8a7265494cde63cadd129100",
                          "exact_set": 150,
                          "parent": "e15c28432887607878e10ef1fea9e37f8f758422"},
 "candidate_product": {"branch": "session-2026-12-07-flat-v7",
                       "commit": "d3462b8de369a52a2303e08bb022cb99517bbb4a"},
 "sha256_lf": {"qualification/product/harness.py": h("qualification/product/harness.py"),
               "qualification/product/oracle.json": h("qualification/product/oracle.json"),
               "qualification/product/observed.json": h("qualification/product/observed.json"),
               "b2/runner/protected_qualify.py": h("b2/runner/protected_qualify.py")},
 "harness": {"cases": 150,
             "local_full_runs": 4,
             "verdicts": ["PASS 150/150", "PASS 150/150", "PASS 150/150", "PASS 150/150"],
             "observed_reproducibility": "0 differences across independent full runs"},
 "flat_candidate_simulation": {"harness": "PASS 150",
                               "protected": "PASS",
                               "required_checks": {"candidate_map": True, "metamorphic": True,
                                                   "structural": True, "behaviour": True,
                                                   "extended_calibration": True,
                                                   "product_subject": True}},
 "product_fixes": [
   "assure.consume rejects an empty expected exact set (EXPECTED_EXACT_EMPTY) instead of accepting an empty receipt",
   "assure.run_exact_set writes raw evidence under raw/<run_id>/ so a later run cannot overwrite an earlier (possibly failed) raw record"
 ],
 "product_tests": "pytest: 59 passed, 2 skipped",
 "coverage": {"executed": 150, "denominator": 291, "remaining": 141},
 "promotion": {"performed": False,
               "reason": "no genuinely isolated administrative surface is available to this unattended session; the standing pre-authorisation forbids self-promoting trust-root without one",
               "required_action": "ACTION-REQUIRED-trust-root-b6.md"},
 "limits": ["141 cases remain unexecuted (gates, live/paper, vendor parity); they are not claimed PASS",
            "the candidate trust-root commit is not effective until a controlled fast-forward"]
}
p = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\CANDIDATE-150-CALIBRATION.json")
p.write_text(json.dumps(ev, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
print(p.stat().st_size)

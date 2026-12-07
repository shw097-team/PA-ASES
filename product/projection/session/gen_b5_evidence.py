import json, pathlib, datetime
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
ev = {
 "schema_version": 1,
 "kind": "VERIFIER_HARDENING_EVIDENCE",
 "created_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
 "status": "LOCAL_CALIBRATED_PENDING_TRUST_ROOT",
 "trust_root_old": "2eb1f2dfdcd5129d02a4a0a2db0645bfa21cd03d",
 "trust_root_candidate": "e15c28432887607878e10ef1fea9e37f8f758422",
 "candidate_branch": "tr-product-subject-b4",
 "changed_files": [
   "qualification/product/harness.py",
   "qualification/product/oracle.json",
   "qualification/product/observed.json",
   "b2/runner/protected_qualify.py"
 ],
 "sha256_lf": {
   "qualification/product/harness.py": "373e060757c3cb4965576cb39063e06782d894b9b7bc7eb31f7ab3e336107454",
   "qualification/product/oracle.json": "e3b6074f6fd9f0f4d3505ad225afccade5cc993e915c1c85a1c0a49d8710d70d",
   "qualification/product/observed.json": "0e376a47160c4603c5e79292af31b8051c3b52fe7c5f2e245834a833ad881d6e",
   "b2/runner/protected_qualify.py": "e91f0f198b112b38d60645a63bec3b63f1f1128ddffde12a0dd3be9cb0babab0"
 },
 "harness": {
   "exact_set_size": 86,
   "new_cases": ["CTRL01:AC01","CTRL01:AC02","CTRL01:AC05","CTRL01:AC12",
                 "SRC05:AC-005","SRC05:AC-007","SRC05:AC-011","SRC05:AC-014"],
   "local_full_runs": 3,
   "local_verdicts": ["PASS 86/86","PASS 86/86","PASS 86/86"],
   "observed_reproducibility": "two independent full runs produced identical observed values for all 86 cases (0 differences)"
 },
 "flat_candidate_simulation": {
   "note": "candidate tree assembled from the product payload plus the trusted b2/acceptance files, line endings normalised to LF; harness and protected entry run from a normalised copy of the trust-root tree",
   "harness_verdict": "PASS",
   "harness_cases": 86,
   "protected_verdict": "PASS",
   "checks": {"candidate_ok": True, "negatives_ok": True, "structural": 0,
              "behaviour": "PASS", "extended": True, "product_subject": True},
   "required_checks": {"candidate_map": True, "metamorphic": True, "structural": True,
                       "behaviour": True, "extended_calibration": True, "product_subject": True}
 },
 "verifier_metamorphic_negatives": {
   "control_accepted": True,
   "missing_case_rejected": True,
   "duplicate_case_rejected": True,
   "observed_rejected": True,
   "harness_binding_rejected": True,
   "raw_exit_rejected": True,
   "raw_digest_rejected": True,
   "expected_tamper_rejected": True,
   "subject_binding_rejected": True,
   "missing_raw_rejected": True,
   "detail_codes_observed": ["RAW_MISSING","RAW_DIGEST_MISMATCH","SUMMARY_EXIT_NONZERO",
                             "RAW_CASE_MISMATCH","EXPECTED_NOT_FROZEN","RAW_SELF_REPORTED_FAIL",
                             "SUBJECT_MISMATCH","OBSERVED_REJECTED","DETAIL_MISSING"]
 },
 "closed_gaps": [
   "identity now requires the exact ordered 86-element case list with no duplicates and unique raw paths (previously a duplicate could hide a skipped case while the declared exact_set stayed intact)",
   "the summary harness_sha256 must equal the trusted qualification/product/harness.py bytes, so a candidate-shipped harness cannot self-certify",
   "every raw observed object is compared with the frozen observed.json table (independent re-adjudication, not just the harness exit code)",
   "required-check closure: checks must be exactly {identity, trusted_harness} plus the 86 case ids, all true",
   "structural required checks now demand all seven mutants (missing/duplicate/changed_expected/empty_set/unknown_case/false_status/wrong_digest), non-empty known_bad_errors, and checked_count == expected_count == 291 derived from the trusted exact-set",
   "behaviour required checks now demand total == fixture count, empty good_fail_cases, and bad_mismatch_cases == [expected_bad_case] with every gate true"
 ],
 "not_changed": [
   "no product source change in this batch",
   "no oracle relaxation; oracle text is the frozen acceptance expected text",
   "trust-root has not been modified; the candidate is a normal branch"
 ],
 "limitations": [
   "the workflow assertion for observed.json is prepared as a patch but not pushed: the Maker token lacks the workflow scope",
   "coverage remains 86/291; the remaining 205 cases are not claimed as executed",
   "local verification ran on Windows; CI runs on ubuntu-latest with LF line endings, which is the configuration simulated here"
 ]
}
p = ws/"b5-verifier-hardening.json"
p.write_text(json.dumps(ev, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
print(p, p.stat().st_size)

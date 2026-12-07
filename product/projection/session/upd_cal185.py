import json, pathlib
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
cal = json.loads((ws/"CANDIDATE-150-CALIBRATION.json").read_text(encoding="utf-8"))
cal["kind"] = "CANDIDATE_COVERAGE_CALIBRATION"
cal["candidate_trust_root"] = {"branch": "tr-product-subject-b5",
  "commit": "ea7f9a9dec776bdfdcd20c8655ef00cd2d4609b6", "exact_set": 185,
  "parent": "67a5b516c35ed0ab6a70d8c8d9ca1d1ad31384fa"}
cal["harness"] = {"cases": 185, "local_full_runs": 2,
  "verdicts": ["PASS 185/185", "PASS 185/185"],
  "observed_reproducibility": "0 differences across the two full runs"}
cal["flat_candidate_simulation"] = {"target": "session-2026-12-07-flat-v11 (HEAD recorded in run manifest)",
  "harness_runs": 1, "harness_verdicts": ["PASS 185/185"],
  "protected": "PASS",
  "required_checks": {"candidate_map": True, "metamorphic": True, "structural": True,
                      "behaviour": True, "extended_calibration": True, "product_subject": True}}
cal["product_fixes"] = [
  "assure.consume rejects an empty expected exact set (EXPECTED_EXACT_EMPTY)",
  "assure.run_exact_set writes raw evidence under raw/<run_id>/ so a later run cannot overwrite an earlier (possibly failed) raw record",
  "deliver directory swaps retry briefly on transient Windows handle locks (install/rollback robustness)"]
cal["coverage"] = {"executed": 185, "denominator": 291, "remaining": 106}
cal["candidate_product"] = {"branch": "session-2026-12-07-flat-v11", "commit": "HEAD recorded in run manifest"}
(ws/"CANDIDATE-185-CALIBRATION.json").write_text(json.dumps(cal, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
(ws/"CANDIDATE-150-CALIBRATION.json").unlink(missing_ok=True)
print("cal updated")

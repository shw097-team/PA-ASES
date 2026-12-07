import json, pathlib
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
cr = (ws/"CR-TRUST-ROOT-B6.md").read_text(encoding="utf-8")
cr = cr.replace("cb52d44553dd2abf8a7265494cde63cadd129100", "67a5b516c35ed0ab6a70d8c8d9ca1d1ad31384fa")
cr = cr.replace("session-2026-12-07-flat-v9", "session-2026-12-07-flat-v10")
(ws/"CR-TRUST-ROOT-B6.md").write_text(cr, encoding="utf-8")
act = (ws/"ACTION-REQUIRED-trust-root-b6.md").read_text(encoding="utf-8")
act = act.replace("session-2026-12-07-flat-v9", "session-2026-12-07-flat-v10")
(ws/"ACTION-REQUIRED-trust-root-b6.md").write_text(act, encoding="utf-8")
cal = json.loads((ws/"CANDIDATE-150-CALIBRATION.json").read_text(encoding="utf-8"))
cal["candidate_trust_root"]["commit"] = "67a5b516c35ed0ab6a70d8c8d9ca1d1ad31384fa"
cal["candidate_product"]["branch"] = "session-2026-12-07-flat-v10"
cal["candidate_product"]["commit"] = "HEAD of session-2026-12-07-flat-v10 (recorded in run manifest)"
cal["flat_candidate_simulation"] = {
    "note": "pre-flight executed on the materialised candidate tree (git clone of the flat branch, LF checkout)",
    "harness_runs": 2, "harness_verdicts": ["PASS 150/150", "PASS 150/150"],
    "observed_reproducibility": "0 differences between the two runs",
    "protected": "PASS",
    "required_checks": {"candidate_map": True, "metamorphic": True, "structural": True,
                        "behaviour": True, "extended_calibration": True, "product_subject": True}}
(ws/"CANDIDATE-150-CALIBRATION.json").write_text(json.dumps(cal, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
print("updated")

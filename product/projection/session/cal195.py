import json, pathlib
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
cal = {
 "schema_version":1,
 "kind":"CANDIDATE_COVERAGE_CALIBRATION",
 "status":"LOCAL_CALIBRATED_PENDING_PROMOTION",
 "trust_root_current":{"commit":"e15c28432887607878e10ef1fea9e37f8f758422","exact_set":86,"formal_run":47834842228,"formal_verdict":"PASS"},
 "candidate_trust_root":{"branch":"tr-product-subject-b5","commit":"5ac74720ea9a8756930685ee50dc635169679c1f","exact_set":195},
 "candidate_product":{"branch":"session-2026-12-07-flat-v15","commit":"be9e304fccfdb7ac95a107ec8b82893388a56cb7"},
 "harness":{"cases":195,"local_full_runs":4,"verdicts":["PASS 195/195"],"observed_reproducibility":"0 differences"},
 "flat_candidate_preflight":{"target":"be9e304fccfdb7ac95a107ec8b82893388a56cb7","harness":"PASS 195","protected":"PASS","required_checks_all_true":True},
 "promotion_seam":{"entry":"b2/promotion/promote.py","workflow_template":"qualification/promotion/promotion.workflow.yml","manifest":"qualification/promotion/MANIFEST.json","dry_run":"DRY_RUN_OK","negative_tests":{"observed_tamper":"TRUSTED_FILE_MISMATCH","calibration":"CALIBRATION_NOT_PASSED","cr_digest":"CR_DIGEST_MISMATCH","expected_old":"CR_OLD_SHA_MISSING","target_current":"rejected"},"single_owner_action":"copy workflow to .github/workflows/, create environment promotion + PAASES_ADMIN_TOKEN, dispatch once"},
 "product_fixes":["consume rejects empty exact set","per-run raw evidence dirs","deliver rename retries","quant universe_asof and PaperSession"],
 "coverage":{"executed":195,"denominator":291,"remaining":96},
 "limits":["96 cases remain unexecuted and are not claimed PASS","promotion not executed in this session (workflow file needs workflow-scope delivery)"]
}
(ws/"CANDIDATE-195-CALIBRATION.json").write_text(json.dumps(cal,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
(base/"evidence"/"CANDIDATE-195-CALIBRATION.json").write_text(json.dumps(cal,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("cal written")

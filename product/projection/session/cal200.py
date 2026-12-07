import json, pathlib, datetime
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
cal = {
 "schema_version":1,"kind":"CANDIDATE_COVERAGE_CALIBRATION","status":"PASS_LOCAL",
 "generated_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
 "trust_root_current":{"commit":"f96456caa46ba2a9fcbb0aca3313110114cc5491","exact_set":195},
 "candidate_trust_root":{"branch":"tr-product-subject-b5","commit":"4044d54b06ce1cc7c885d0091b12e120f9a38a9a","exact_set":200},
 "candidate_product":{"branch":"session-2026-12-07-flat-v17","commit":"de4965d3a0c7b4e3fb7456556b3f95f8b232111c"},
 "harness":{"cases":200,"local_full_runs":2,"verdicts":["PASS 200/200","PASS 200/200"],"observed_reproducibility":"0 differences"},
 "product_fixes":["consume rejects empty exact set","per-run raw evidence","deliver rename retries","quant universe_asof/PaperSession","consume --max-age freshness"],
 "coverage":{"executed":200,"denominator":291,"remaining":91},
 "note":"Formal promotion performed via b2/promotion/promote.py; this file is the manifest evidence pointer."
}
for p in (ws/"CANDIDATE-200-CALIBRATION.json", base/"evidence"/"CANDIDATE-200-CALIBRATION.json"):
    p.write_text(json.dumps(cal,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("cal200")

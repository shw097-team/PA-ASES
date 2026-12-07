import json, hashlib, pathlib, datetime
ev = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION\evidence")
mp = next((ev/"promotion-195").rglob("RESULT-MANIFEST.json"))
m = json.loads(mp.read_text(encoding="utf-8-sig"))
ps = m["product_subject"]
out = {
 "schema_version":1,"kind":"QUALIFICATION_PRODUCT_SUBJECT_FORMAL",
 "generated_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
 "verdict": m["verdict"], "scope": m["scope"], "candidate_sha": m["candidate_sha"],
 "run": {"id": m["run_id"], "url": f"https://github.com/shw097-team/PA-ASES/actions/runs/{m['run_id']}"},
 "promotion": {"old": "e15c28432887607878e10ef1fea9e37f8f758422",
               "new": "f96456caa46ba2a9fcbb0aca3313110114cc5491",
               "receipt": "evidence/PROMOTION-RECEIPT-195.json",
               "second_run": 47859532263},
 "trust_root": {"commit": "f96456caa46ba2a9fcbb0aca3313110114cc5491", "exact_set": 195,
                "trusted_harness_sha256": m.get("trusted_harness_sha256"),
                "trusted_observed_sha256": m.get("trusted_observed_sha256")},
 "product_subject": {"ok": ps["ok"], "checks": len(ps["checks"]),
                     "all_true": all(v is True for v in ps["checks"].values())},
 "required_checks": m.get("required_checks"),
 "structural": {"exit": m["structural"]["exit"], "errors": m["structural"]["structural_errors"],
                "mutants": m["structural"]["mutants"]},
 "manifest_sha256": hashlib.sha256(mp.read_bytes()).hexdigest(),
}
p = ev/"QUALIFICATION-B6-FORMAL-195.json"
p.write_text(json.dumps(out, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
print("checks", len(ps["checks"]), "all_true", out["product_subject"]["all_true"])

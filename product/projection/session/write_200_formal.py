import json, hashlib, pathlib, datetime
ev = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION\evidence")
mp = ev/"promotion-200"/"RESULT-MANIFEST.json"
m = json.loads(mp.read_text(encoding="utf-8-sig"))
ps = m["product_subject"]
out = {"schema_version":1,"kind":"QUALIFICATION_PRODUCT_SUBJECT_FORMAL",
 "generated_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
 "verdict": m["verdict"], "scope": m["scope"], "candidate_sha": m["candidate_sha"],
 "run": {"id": m["run_id"], "url": f"https://github.com/shw097-team/PA-ASES/actions/runs/{m['run_id']}"},
 "trust_root": {"commit":"4044d54b06ce1cc7c885d0091b12e120f9a38a9a","exact_set":200,
                "trusted_harness_sha256": m.get("trusted_harness_sha256"),
                "trusted_observed_sha256": m.get("trusted_observed_sha256")},
 "product_subject": {"ok": ps["ok"], "checks": len(ps["checks"]),
                     "all_true": all(v is True for v in ps["checks"].values())},
 "required_checks": m.get("required_checks"),
 "structural": {"exit": m["structural"]["exit"], "errors": m["structural"]["structural_errors"],
                "mutants": m["structural"]["mutants"]},
 "manifest_sha256": hashlib.sha256(mp.read_bytes()).hexdigest(),
 "promotion": {"old":"f96456caa46ba2a9fcbb0aca3313110114cc5491","new":"4044d54b06ce1cc7c885d0091b12e120f9a38a9a",
               "receipt":"evidence/PROMOTION-RECEIPT-200.json"}}
p = ev/"QUALIFICATION-B7-FORMAL-200.json"
p.write_text(json.dumps(out, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
print("checks", len(ps["checks"]), "all_true", out["product_subject"]["all_true"], "verdict", out["verdict"])

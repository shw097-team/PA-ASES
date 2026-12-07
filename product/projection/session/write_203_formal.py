import json, hashlib, pathlib, datetime
ev = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION\evidence")
mp = ev/"promotion-203"/"RESULT-MANIFEST.json"
m = json.loads(mp.read_text(encoding="utf-8-sig"))
ps = m["product_subject"]
out = {"schema_version":1,"kind":"QUALIFICATION_PRODUCT_SUBJECT_FORMAL",
 "generated_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
 "verdict": m["verdict"], "scope": m["scope"], "candidate_sha": m["candidate_sha"],
 "run": {"id": m["run_id"], "url": f"https://github.com/shw097-team/PA-ASES/actions/runs/{m['run_id']}"},
 "trust_root": {"commit":"4acf97adcd1056fb459d531ba570be14e0bbc031","exact_set":203},
 "product_subject": {"ok": ps["ok"], "checks": len(ps["checks"]),
                     "all_true": all(v is True for v in ps["checks"].values())},
 "required_checks": m.get("required_checks"),
 "manifest_sha256": hashlib.sha256(mp.read_bytes()).hexdigest(),
 "promotion": {"old":"b1146f6f35c19b4c35d1e12d95f127022fe85f16","new":"4acf97adcd1056fb459d531ba570be14e0bbc031",
               "receipt":"evidence/PROMOTION-RECEIPT-203.json",
               "note":"first attempt at b1146f6 failed the verifier because PRODUCT_THIN still listed 200 ids; it was fail-closed and immediately corrected by 4acf97ad."}}
p = ev/"QUALIFICATION-B7-FORMAL-203.json"
p.write_text(json.dumps(out, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
print("checks", len(ps["checks"]), "all_true", out["product_subject"]["all_true"])

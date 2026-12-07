import json, hashlib, pathlib, datetime
ev = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION\evidence")
mp = ev/"promotion-212-r2"/"RESULT-MANIFEST.json"
m = json.loads(mp.read_text(encoding="utf-8-sig"))
ps = m["product_subject"]
out = {"schema_version":1,"kind":"QUALIFICATION_PRODUCT_SUBJECT_FORMAL",
 "generated_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
 "verdict": m["verdict"], "scope": m["scope"], "candidate_sha": m["candidate_sha"],
 "run": {"id": m["run_id"], "url": f"https://github.com/shw097-team/PA-ASES/actions/runs/{m['run_id']}"},
 "trust_root": {"commit":"5e4d36868c4337ea66540d9c94f11fb30e8249fd","exact_set":212},
 "product_subject": {"ok": ps["ok"], "checks": len(ps["checks"]),
                     "all_true": all(v is True for v in ps["checks"].values())},
 "required_checks": m.get("required_checks"), "jq": m.get("jq"),
 "metamorphic_negatives": sorted((m.get("metamorphic_negatives") or {}).get("checks", {}).keys()),
 "manifest_sha256": hashlib.sha256(mp.read_bytes()).hexdigest(),
 "promotion": {"old":"dfd3f06230d5c6984c41c2c0eaf6f18ad2816b0f","new":"5e4d36868c4337ea66540d9c94f11fb30e8249fd",
               "receipt":"evidence/PROMOTION-RECEIPT-212-R2.json"}}
(ev/"QUALIFICATION-B7-FORMAL-212-R2.json").write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("checks", len(ps["checks"]), "negatives", len(out["metamorphic_negatives"]))

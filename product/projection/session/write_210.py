import json, hashlib, pathlib, datetime
ev = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION\evidence")
mp = ev/"promotion-210"/"RESULT-MANIFEST.json"
m = json.loads(mp.read_text(encoding="utf-8-sig"))
ps = m["product_subject"]
out = {"schema_version":1,"kind":"QUALIFICATION_PRODUCT_SUBJECT_FORMAL",
 "generated_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
 "verdict": m["verdict"], "scope": m["scope"], "candidate_sha": m["candidate_sha"],
 "run": {"id": m["run_id"], "url": f"https://github.com/shw097-team/PA-ASES/actions/runs/{m['run_id']}"},
 "trust_root": {"commit":"63666ac7dadcebb1d172fd91711cd9ae1d4b5100","exact_set":210},
 "product_subject": {"ok": ps["ok"], "checks": len(ps["checks"]),
                     "all_true": all(v is True for v in ps["checks"].values())},
 "required_checks": m.get("required_checks"), "jq": m.get("jq"),
 "manifest_sha256": hashlib.sha256(mp.read_bytes()).hexdigest(),
 "promotion": {"old":"8be7e81d65e436137cb60dc65a1ca2c98e751bbe","new":"63666ac7dadcebb1d172fd91711cd9ae1d4b5100",
               "receipt":"evidence/PROMOTION-RECEIPT-210.json"}}
(ev/"QUALIFICATION-B7-FORMAL-210.json").write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("checks", len(ps["checks"]), "jq", out["jq"])

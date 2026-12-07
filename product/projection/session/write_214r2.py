import json, hashlib, pathlib, datetime
ev = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION\evidence")
mp = ev/"promotion-214-r2"/"RESULT-MANIFEST.json"
m = json.loads(mp.read_text(encoding="utf-8-sig"))
ps = m["product_subject"]
out = {"schema_version":1,"kind":"QUALIFICATION_PRODUCT_SUBJECT_FORMAL",
 "generated_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
 "verdict": m["verdict"], "scope": m["scope"], "candidate_sha": m["candidate_sha"],
 "run": {"id": m["run_id"], "url": f"https://github.com/shw097-team/PA-ASES/actions/runs/{m['run_id']}"},
 "trust_root": {"commit":"2695eb896ccf010c77ca8e980302619e8587eae0","exact_set":214},
 "product_subject": {"ok": ps["ok"], "checks": len(ps["checks"]),
                     "all_true": all(v is True for v in ps["checks"].values())},
 "required_checks": m.get("required_checks"), "jq": m.get("jq"),
 "metamorphic_negatives": sorted((m.get("metamorphic_negatives") or {}).get("checks", {}).keys()),
 "spec_binding": (m.get("candidate_verification",{}).get("checks",{}).get("openspec/changes/build-private-ase-stack/specs/private-engineering/spec.md")),
 "manifest_sha256": hashlib.sha256(mp.read_bytes()).hexdigest(),
 "promotion": {"old":"eda1b49ca43397c3903c0a136eb038fbe6efde27","new":"2695eb896ccf010c77ca8e980302619e8587eae0",
               "receipt":"evidence/PROMOTION-RECEIPT-214-R2.json"}}
(ev/"QUALIFICATION-B7-FORMAL-214-R2.json").write_text(json.dumps(out,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("checks", len(ps["checks"]), "negatives", len(out["metamorphic_negatives"]))

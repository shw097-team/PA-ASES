import json, hashlib, pathlib, datetime
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
ev = base/"evidence"
m_path = ev/"RESULT-MANIFEST-V16-86.json"
m = json.loads(m_path.read_text(encoding="utf-8-sig"))
ps = m["product_subject"]
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
receipt = next((ev/"qualification-v16-86").rglob("protected-receipt.json"), None)
out = {
 "schema_version": 1,
 "kind": "QUALIFICATION_PRODUCT_SUBJECT_FORMAL",
 "generated_at": datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
 "verdict": m["verdict"], "scope": m["scope"], "candidate_sha": m["candidate_sha"],
 "run": {"id": m["run_id"], "attempt": m["run_attempt"],
         "url": "https://github.com/shw097-team/PA-ASES/actions/runs/" + str(m["run_id"])},
 "trust_root": {"commit": "e15c28432887607878e10ef1fea9e37f8f758422", "exact_set": 86,
                "trusted_harness_sha256": m.get("trusted_harness_sha256"),
                "trusted_observed_sha256": m.get("trusted_observed_sha256")},
 "product_subject": {"ok": ps["ok"], "checks": len(ps["checks"]),
                     "all_true": all(v is True for v in ps["checks"].values())},
 "required_checks": m.get("required_checks"),
 "structural": {"exit": m["structural"]["exit"],
                "errors": m["structural"]["structural_errors"],
                "mutants": m["structural"]["mutants"]},
 "manifest_sha256": sha(m_path),
 "receipt_sha256": sha(receipt) if receipt else None,
 "note": "Regression qualification of the 195-case candidate product against the frozen 86-case trust-root oracle (same-oracle vN+1 evidence).",
}
p = ev/"QUALIFICATION-V16-86-FORMAL.json"
p.write_text(json.dumps(out, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
print(json.dumps({"verdict": out["verdict"], "checks": out["product_subject"]["checks"],
                  "all_true": out["product_subject"]["all_true"], "run": out["run"]["id"]}, ensure_ascii=False))

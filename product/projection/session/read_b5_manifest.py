import json, pathlib
p = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION\evidence\RESULT-MANIFEST-B5.json")
m = json.loads(p.read_text(encoding="utf-8-sig"))
ps = m["product_subject"]
checks = ps["checks"]
true_n = sum(1 for v in checks.values() if v is True)
print("verdict", m["verdict"], "candidate", m["candidate_sha"], "run", m["run_id"], m["run_attempt"])
print("product_subject ok", ps["ok"], "required", ps["required"], "checks", len(checks), "true", true_n)
print("identity", checks.get("identity"), "harness", checks.get("trusted_harness"))
print("required_checks", m.get("required_checks"))
print("structural", m["structural"]["exit"], "errors", m["structural"]["structural_errors"], "known_bad", len(m["structural"]["known_bad_errors"] or []), "mutants", m["structural"]["mutants"])
print("behaviour", m["behaviour"])
print("extended", m["extended_calibration"])
print("trusted_observed_sha256", m.get("trusted_observed_sha256"))
print("detail codes", sorted(set((ps.get("case_details") or {}).values())))

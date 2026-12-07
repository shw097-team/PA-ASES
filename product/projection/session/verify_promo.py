import json, pathlib, hashlib
d = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION\evidence\promotion-195")
mp = next(d.rglob("RESULT-MANIFEST.json"))
m = json.loads(mp.read_text(encoding="utf-8-sig"))
ps = m["product_subject"]; checks = ps["checks"]
print("verdict", m["verdict"], "candidate", m["candidate_sha"], "run", m["run_id"])
print("checks", len(checks), "all_true", all(v is True for v in checks.values()))
print("required", m.get("required_checks"))
print("structural", m["structural"]["exit"], m["structural"]["structural_errors"], "mutants", all(m["structural"]["mutants"].values()))
print("behaviour", m["behaviour"]["verdict"], m["behaviour"]["total"])
print("extended", m["extended_calibration"]["passed"])
print("trusted_observed", m.get("trusted_observed_sha256"))
print("manifest_sha256", hashlib.sha256(mp.read_bytes()).hexdigest())

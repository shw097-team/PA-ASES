import json, pathlib
r=json.loads(pathlib.Path("PROMOTION-RECEIPT.json").read_text(encoding="utf-8-sig"))
m=json.loads(pathlib.Path("promotion-out/RESULT-MANIFEST.json").read_text(encoding="utf-8-sig"))
print("verdict", r["verdict"], "run", r["run"]["id"], "checks", r["result"]["checks"], "ruleset", r["ruleset"])
print("jobs", json.dumps(r.get("jobs"), ensure_ascii=False))
print("negatives", sorted(m.get("metamorphic_negatives",{}).get("checks",{}).keys()))

import json, pathlib
r=json.loads(pathlib.Path("PROMOTION-RECEIPT.json").read_text(encoding="utf-8-sig"))
m=json.loads(pathlib.Path("promotion-out/RESULT-MANIFEST.json").read_text(encoding="utf-8-sig"))
print("verdict", r["verdict"], "run", r["run"]["id"], "checks", r["result"]["checks"], "ruleset", r["ruleset"])
print("negatives", sorted((m.get("metamorphic_negatives") or {}).get("checks", {}).keys()))
print("spec_check", (m.get("candidate_verification",{}).get("checks",{}).get("openspec/changes/build-private-ase-stack/specs/private-engineering/spec.md")))

import json, pathlib
r=json.loads(pathlib.Path("PROMOTION-RECEIPT.json").read_text(encoding="utf-8-sig"))
print(r["verdict"], r["plan"]["old"][:8], "->", r["plan"]["new"][:8], "run", r["run"]["id"], "checks", r["result"]["checks"], "ruleset", r["ruleset"])

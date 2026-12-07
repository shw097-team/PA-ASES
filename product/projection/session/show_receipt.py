import json, pathlib
r = json.loads(pathlib.Path("PROMOTION-RECEIPT.json").read_text(encoding="utf-8-sig"))
print("verdict", r["verdict"], "old", r["plan"]["old"][:8], "new", r["plan"]["new"][:8])
print("run", r["run"], "checks", r["result"]["checks"], "required", r["result"]["required_checks"])
print("ruleset", r["ruleset"], "readback", r["readback"][:8])

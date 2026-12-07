import json, pathlib
p = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\sim\trusted\v9-manifest.json")
m = json.loads(p.read_text(encoding="utf-8"))
ps = m["product_subject"]
print("required", ps.get("required"), "ok", ps.get("ok"), "reason", ps.get("reason"))
print("identity", ps["checks"].get("identity"), "harness", ps["checks"].get("trusted_harness"))
print("closure", ps.get("required_checks_ok"))
bad = [k for k,v in ps["checks"].items() if v is not True]
print("bad checks", bad[:5], "count", len(bad))
for k in bad[:3]:
    print(k, ps["case_details"].get(k))
print("n checks", len(ps["checks"]))

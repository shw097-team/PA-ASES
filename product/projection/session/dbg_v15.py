import json, pathlib
t = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\sim\trusted")
m = json.loads((t/"v15-manifest.json").read_text(encoding="utf-8"))
ps = m["product_subject"]
print("ok", ps["ok"], "identity", ps["checks"].get("identity"), "closure", ps.get("required_checks_ok"))
bad = [k for k,v in ps["checks"].items() if v is not True]
print("bad", bad[:5], len(bad))
for k in bad[:3]:
    print(k, ps["case_details"].get(k))

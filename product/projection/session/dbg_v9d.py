import json, pathlib
t = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\sim\trusted")
m = json.loads((t/"v9-manifest3.json").read_text(encoding="utf-8"))
ps = m["product_subject"]
print("ok", ps["ok"], "identity", ps["checks"].get("identity"), "harness", ps["checks"].get("trusted_harness"))
print("closure", ps.get("required_checks_ok"))
bad = [k for k,v in ps["checks"].items() if v is not True]
print("bad", len(bad), bad[:5])
for k in bad[:2]: print(k, ps["case_details"].get(k))
s = json.loads((t/"product-subject"/"summary.json").read_text(encoding="utf-8"))
print("summary subject", repr(s.get("subject_sha")), "manifest cand", m.get("candidate_sha"))
print("kinds", s.get("kind"), s.get("schema_version"), s.get("verdict"))

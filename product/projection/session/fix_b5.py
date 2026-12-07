import json, pathlib
p = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\b5-verifier-hardening.json")
d = json.loads(p.read_text(encoding="utf-8"))
d["trust_root_old"] = "2eb1f2d1d9fa5aa0b9f73b3520dbf6632a142f86"
d["fast_forward"] = True
d["ruleset"] = {"id": 28907936, "procedure": "disable -> push trust-root -> re-enable -> read back active"}
p.write_text(json.dumps(d, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
print("ok")

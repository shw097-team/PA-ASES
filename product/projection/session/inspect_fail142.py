import json, pathlib
out = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\full142-a")
s = json.loads((out/"summary.json").read_text(encoding="utf-8"))
bad = [c for c in s["cases"] if c["exit"] != 0]
print("bad", len(bad))
for c in bad:
    d = json.loads((out/c["raw"]).read_text(encoding="utf-8"))
    print("--", c["case_id"], json.dumps(d["observed"], ensure_ascii=False)[:800])

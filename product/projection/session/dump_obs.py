import json, pathlib
raw = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\tree-out\raw")
for p in sorted(raw.glob("*.json")):
    d=json.loads(p.read_text(encoding="utf-8"))
    print(d["case_id"], "|", json.dumps(d["observed"], ensure_ascii=False)[:400])

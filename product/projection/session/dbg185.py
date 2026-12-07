import json, pathlib
out = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\full185-a")
for cid in ("SRC06:T-OPS","SRC04:T25"):
    p = out/"raw"/(cid.replace(":","_")+".json")
    d = json.loads(p.read_text(encoding="utf-8"))
    print(cid, d["exit"], json.dumps(d["observed"], ensure_ascii=False)[:600])

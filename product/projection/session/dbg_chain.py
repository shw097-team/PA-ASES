import json, pathlib, sys
from pa_ases.chain import run_thin_chain
root = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\tmpchain-b16")
r = run_thin_chain(root, pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\v22-tree\sources.json"))
print(json.dumps(r)[:500])
for p in sorted((root/"exec"/"state").glob("task-*.json")):
    d=json.loads(p.read_text(encoding="utf-8"))
    if d.get("status")!="APPLIED": print(p.name, d.get("status"), d.get("error"))

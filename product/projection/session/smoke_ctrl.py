import json, sys, pathlib
sys.path.insert(0, r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product")
import harness
base = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product")
oracle = json.loads((base/"oracle.json").read_text(encoding="utf-8"))
out = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\smoke-ctrl")
h = harness.Harness(pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\product"), out, oracle, "smoke")
try:
    h.case_ctrl_batch()
finally:
    for cid, rec in h.results.items():
        print(cid, rec["exit"])
    for p in sorted((out/"raw").glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        print("-", d["case_id"], d["exit"], json.dumps(d["observed"], ensure_ascii=False)[:600])

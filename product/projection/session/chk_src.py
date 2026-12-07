import json
d=json.load(open(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\v22-tree\sources.json",encoding="utf-8"))
print([t["task_id"] for t in d.get("dag",[])])
print("turns", len(d.get("turns",[])), "reqs", len(d.get("requirements",[])))

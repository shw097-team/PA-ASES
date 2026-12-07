import json, pathlib
a = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\obs120-a\raw")
b = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\tree-out\raw")
diff=0
for p in sorted(a.glob("*.json")):
    da=json.loads(p.read_text(encoding="utf-8"))["observed"]
    db=json.loads((b/p.name).read_text(encoding="utf-8"))["observed"]
    if da!=db:
        diff+=1
        print("DIFF", p.name)
        print(" A", json.dumps(da,ensure_ascii=False)[:400])
        print(" B", json.dumps(db,ensure_ascii=False)[:400])
print("diffs", diff)

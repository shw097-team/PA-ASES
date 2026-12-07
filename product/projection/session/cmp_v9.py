import json, pathlib
a = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\sim\trusted\product-subject\raw")
b = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\sim\trusted\v9-out2\raw")
diff=[p.name for p in sorted(a.glob("*.json")) if json.loads(p.read_text(encoding="utf-8"))["observed"] != json.loads((b/p.name).read_text(encoding="utf-8"))["observed"]]
print("diffs", diff)

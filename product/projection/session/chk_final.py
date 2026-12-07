import json, pathlib
r = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo")
o = json.loads((r/"qualification/product/observed.json").read_text(encoding="utf-8"))
print("observed", len(o["cases"]))

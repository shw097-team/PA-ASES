import json, pathlib
d=json.loads(pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\REMAINING-ADJUDICATION.json").read_text(encoding="utf-8"))
for c in d["cases"]:
    if "PB-G09" in c["case_id"] or "PB-G10" in c["case_id"]:
        print(c["case_id"], c["status"], c["blocker"][:50])
print("total", len(d["cases"]))

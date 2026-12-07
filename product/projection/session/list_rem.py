import json, pathlib
p = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\REMAINING-ADJUDICATION.json")
d = json.loads(p.read_text(encoding="utf-8"))
for c in d["cases"]:
    print(c["status"], c["case_id"], "|", c["blocker"][:60])

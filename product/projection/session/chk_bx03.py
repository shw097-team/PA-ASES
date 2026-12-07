import json, pathlib
d=json.loads(pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\REMAINING-ADJUDICATION.json").read_text(encoding="utf-8"))
for c in d["cases"]:
    if c["case_id"].endswith("BX03"):
        print(c["case_id"], "|", c["status"], "|", c["blocker"][:60])

import json, pathlib
d=json.loads(pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\REMAINING-ADJUDICATION.json").read_text(encoding="utf-8"))
from collections import Counter
c=Counter(x["status"] for x in d["cases"])
print(dict(c), sum(c.values()))

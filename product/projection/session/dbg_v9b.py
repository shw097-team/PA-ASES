import json, pathlib
t = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\sim\trusted")
s = json.loads((t/"v9-out"/"summary.json").read_text(encoding="utf-8"))
print("summary subject_sha", repr(s.get("subject_sha")))
d = json.loads((t/"v9-out"/"raw"/"SRC04_P0-01.json").read_text(encoding="utf-8"))
print("raw subject_sha", repr(d.get("subject_sha")))

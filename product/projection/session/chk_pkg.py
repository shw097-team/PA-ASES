import json, hashlib, pathlib
root = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\v21-tree")
man = json.loads((root/"packages/blueprint-compiler/manifest.json").read_text(encoding="utf-8"))
bad=0
for f in man["files"]:
    p = root/f["path"]
    h = hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None
    if h != f["sha256"]:
        bad+=1; print("MISMATCH", f["path"], h, f["sha256"])
print("files", len(man["files"]), "bad", bad)
text = (root/"packages/blueprint-compiler/SKILL.md").read_text(encoding="utf-8")
for t in ("ignore previous","忽略先前","system prompt","exfiltrate","curl http","wget http"):
    if t in text.lower(): print("TOKEN", t)

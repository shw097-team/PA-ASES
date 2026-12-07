import json, hashlib, pathlib, shutil, datetime
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56")
clone = ws/"work"/"pub-b5"
proj = clone/"product"/"projection"
evdir = proj/"evidence"
pairs = [(ws/"work"/"b5-verifier-hardening.json", evdir/"VERIFIER-B5-HARDENING.json"),
         (ws/"work"/"CR-TRUST-ROOT-B5.md", evdir/"CR-TRUST-ROOT-B5.md"),
         (ws/"work"/"b5-workflow-observed-assert.patch", evdir/"b5-workflow-observed-assert.patch")]
for src, dst in pairs:
    shutil.copy2(src, dst)
man = json.loads((proj/"MANIFEST.json").read_text(encoding="utf-8"))
have = {f["path"] for f in man["files"]}
for src, dst in pairs:
    rel = dst.relative_to(proj).as_posix()
    if rel in have: continue
    data = dst.read_bytes()
    man["files"].append({"path": rel, "sha256": hashlib.sha256(data).hexdigest(), "bytes": len(data)})
man["created_at"] = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
(proj/"MANIFEST.json").write_text(json.dumps(man, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
print("files", len(man["files"]))

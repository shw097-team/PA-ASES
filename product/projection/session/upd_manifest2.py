import json, hashlib, pathlib
repo = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo")
def h(p): return hashlib.sha256(pathlib.Path(p).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
p = repo/"qualification/promotion/MANIFEST.json"
m = json.loads(p.read_text(encoding="utf-8"))
m["observed_sha256"] = h(repo/"qualification/product/observed.json")
m["oracle_sha256"] = h(repo/"qualification/product/oracle.json")
m["harness_sha256"] = h(repo/"qualification/product/harness.py")
m["cr_sha256"] = h(repo/"qualification/promotion/CR-TRUST-ROOT.md")
p.write_text(json.dumps(m, ensure_ascii=False, indent=2)+"\n", encoding="utf-8", newline="\n")
print(json.dumps(m, indent=2))

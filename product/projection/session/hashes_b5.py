import hashlib, json, pathlib
t = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\sim\trusted")
def h(rel): return hashlib.sha256((t/rel).read_bytes().replace(b"\r\n",b"\n")).hexdigest()
out = {
 "protected_qualify": h("b2/runner/protected_qualify.py"),
 "harness": h("qualification/product/harness.py"),
 "oracle": h("qualification/product/oracle.json"),
 "observed": h("qualification/product/observed.json"),
 "workflow": h(".github/workflows/qualification.yml"),
}
print(json.dumps(out, indent=2))

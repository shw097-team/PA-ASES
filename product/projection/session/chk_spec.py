import hashlib, json, pathlib
c = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\v22-tree")
p = c/"openspec/changes/build-private-ase-stack/specs/private-engineering/spec.md"
print("exists", p.is_file())
if p.is_file():
    h = hashlib.sha256(p.read_bytes()).hexdigest()
    base = json.loads((c/"b2/qualification-baseline.json").read_text(encoding="utf-8"))
    print("match", h == base["spec_sha256"], h[:16], base["spec_sha256"][:16])

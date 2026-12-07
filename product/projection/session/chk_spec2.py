import hashlib, json, pathlib
c = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\v22-tree")
r = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo")
p = c/"openspec/changes/build-private-ase-stack/specs/private-engineering/spec.md"
h = hashlib.sha256(p.read_bytes()).hexdigest()
base = json.loads((r/"b2/qualification-baseline.json").read_text(encoding="utf-8"))
print("match", h == base["spec_sha256"], h[:16], base["spec_sha256"][:16])
print("candidate has b2 exact-set:", (c/"b2/exact-set.tsv").is_file())

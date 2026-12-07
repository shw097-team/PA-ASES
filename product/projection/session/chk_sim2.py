import json, hashlib, pathlib
t = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\sim\trusted")
base = json.loads((t/"b2/qualification-baseline.json").read_text(encoding="utf-8"))
pairs = [("b2/exact-set.tsv","exact_set_sha256"),("b2/oracle/expected.json","oracle_sha256"),
         ("acceptance/cases.tsv","cases_tsv_sha256"),("b2/fixtures/fixture-manifest.json","fixture_manifest_sha256"),
         ("b2/manifest.json","manifest_sha256"),("b2/synthetic/known-good.json","known_good_sha256"),
         ("b2/synthetic/known-bad.json","known_bad_sha256"),("b2/runner/run_acceptance.py","runner_sha256")]
for rel,key in pairs:
    h=hashlib.sha256((t/rel).read_bytes()).hexdigest()
    print(rel, "OK" if h==base.get(key) else "MISMATCH")
spec = t/"openspec/changes/build-private-ase-stack/specs/private-engineering/spec.md"
print("spec", hashlib.sha256(spec.read_bytes()).hexdigest()[:16], "manifest", json.loads((t/"b2/manifest.json").read_text(encoding="utf-8")).get("subject_spec_sha256","")[:16])

import json, hashlib, pathlib
repo = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo")
base = json.loads((repo/"b2/qualification-baseline.json").read_text(encoding="utf-8"))
pairs = [("b2/exact-set.tsv","exact_set_sha256"),("b2/oracle/expected.json","oracle_sha256"),
         ("acceptance/cases.tsv","cases_tsv_sha256"),("b2/fixtures/fixture-manifest.json","fixture_manifest_sha256"),
         ("b2/manifest.json","manifest_sha256"),("b2/synthetic/known-good.json","known_good_sha256"),
         ("b2/synthetic/known-bad.json","known_bad_sha256"),("b2/runner/run_acceptance.py","runner_sha256")]
for rel,key in pairs:
    p=repo/rel
    h=hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None
    print(rel, "OK" if h==base.get(key) else "MISMATCH", h, base.get(key))

import json, hashlib, pathlib
cand = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\sim\candidate")
base = json.loads((cand/"b2/qualification-baseline.json").read_text(encoding="utf-8"))
pairs = [("b2/exact-set.tsv","exact_set_sha256"),("b2/oracle/expected.json","oracle_sha256"),
         ("acceptance/cases.tsv","cases_tsv_sha256"),("b2/fixtures/fixture-manifest.json","fixture_manifest_sha256"),
         ("b2/manifest.json","manifest_sha256"),("b2/synthetic/known-good.json","known_good_sha256"),
         ("b2/synthetic/known-bad.json","known_bad_sha256")]
for rel,key in pairs:
    h=hashlib.sha256((cand/rel).read_bytes()).hexdigest()
    print(rel, "OK" if h==base.get(key) else "MISMATCH")

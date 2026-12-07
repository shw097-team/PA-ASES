import json, hashlib, pathlib
repo = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo")
def h(p): return hashlib.sha256(pathlib.Path(p).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
cr = """# CR · Trust-root verifier hardening (expected old dfd3f06230d5c6984c41c2c0eaf6f18ad2816b0f)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch
- Two additional metamorphic negatives: in-place tamper of `acceptance/cases.tsv`
  and of `b2/exact-set.tsv` must both be rejected by the same verifier.
- Promotion entry now requires every qualification job to conclude `success`
  (a skipped or cancelled job fails the promotion even if the run is "success").
- No oracle, harness, observed or acceptance change (212 cases).

## Mechanism
verify manifest + evidence files -> legal fast-forward -> disable ruleset -> push ->
restore ruleset in `finally` -> readback -> dispatch -> verify jobs and result manifest.

## Rollback
Restore `trust-root` to dfd3f06230d5c6984c41c2c0eaf6f18ad2816b0f.
"""
crp = repo/"qualification/promotion/CR-TRUST-ROOT.md"
crp.write_text(cr, encoding="utf-8", newline="\n")
mp = repo/"qualification/promotion/MANIFEST.json"
m = json.loads(mp.read_text(encoding="utf-8"))
m.update({"expected_old": "dfd3f06230d5c6984c41c2c0eaf6f18ad2816b0f",
          "harness_cases": 212,
          "observed_sha256": h(repo/"qualification/product/observed.json"),
          "oracle_sha256": h(repo/"qualification/product/oracle.json"),
          "harness_sha256": h(repo/"qualification/product/harness.py"),
          "cr_sha256": h(crp)})
mp.write_text(json.dumps(m, ensure_ascii=False, indent=2)+"\n", encoding="utf-8", newline="\n")
print("manifest ok")

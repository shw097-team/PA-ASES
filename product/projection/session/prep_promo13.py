import json, hashlib, pathlib
repo = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo")
def h(p): return hashlib.sha256(pathlib.Path(p).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
cr = """# CR · Trust-root promotion (expected old eda1b49ca43397c3903c0a136eb038fbe6efde27)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch
- The candidate's approved spec (`openspec/.../spec.md`) is now a REQUIRED file
  and must hash to the frozen baseline `spec_sha256`.
- A seventh metamorphic negative tampers that spec in place and must be rejected.
- No oracle, harness, observed or acceptance change (214 cases).

## Mechanism
verify manifest + evidence files + candidate spec -> legal fast-forward ->
disable ruleset -> push -> restore ruleset in `finally` -> readback -> dispatch ->
verify jobs and result manifest.

## Rollback
Restore `trust-root` to eda1b49ca43397c3903c0a136eb038fbe6efde27.
"""
crp = repo/"qualification/promotion/CR-TRUST-ROOT.md"
crp.write_text(cr, encoding="utf-8", newline="\n")
mp = repo/"qualification/promotion/MANIFEST.json"
m = json.loads(mp.read_text(encoding="utf-8"))
m.update({"expected_old": "eda1b49ca43397c3903c0a136eb038fbe6efde27",
          "harness_cases": 214,
          "observed_sha256": h(repo/"qualification/product/observed.json"),
          "oracle_sha256": h(repo/"qualification/product/oracle.json"),
          "harness_sha256": h(repo/"qualification/product/harness.py"),
          "cr_sha256": h(crp)})
mp.write_text(json.dumps(m, ensure_ascii=False, indent=2)+"\n", encoding="utf-8", newline="\n")
print("ok")

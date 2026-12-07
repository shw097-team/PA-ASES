import json, hashlib, pathlib
repo = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo")
cr = """# CR · Trust-root promotion (expected old f96456caa46ba2a9fcbb0aca3313110114cc5491)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch
- Product-subject acceptance 195 -> 200: freshness (`--max-age`), lowered-acceptance
  rejection, invalid-configuration refusal, HOLD never bootstrap-ready, profile routing.
- Product: `assure-consume --max-age` freshness gate.
- Calibration: 200/200 PASS twice on the candidate tree, 0 observed differences.

## Mechanism
verify manifest -> legal fast-forward -> disable ruleset -> push -> restore ruleset in
`finally` -> readback -> dispatch -> verify result manifest.

## Rollback
Restore `trust-root` to f96456caa46ba2a9fcbb0aca3313110114cc5491.
"""
crp = repo/"qualification/promotion/CR-TRUST-ROOT.md"
crp.write_text(cr, encoding="utf-8", newline="\n")
def h(p): return hashlib.sha256(pathlib.Path(p).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
mp = repo/"qualification/promotion/MANIFEST.json"
m = json.loads(mp.read_text(encoding="utf-8"))
m.update({"expected_old": "f96456caa46ba2a9fcbb0aca3313110114cc5491",
          "candidate_sha": "de4965d3a0c7b4e3fb7456556b3f95f8b232111c",
          "harness_cases": 200,
          "observed_sha256": h(repo/"qualification/product/observed.json"),
          "oracle_sha256": h(repo/"qualification/product/oracle.json"),
          "harness_sha256": h(repo/"qualification/product/harness.py"),
          "cr_sha256": h(crp)})
mp.write_text(json.dumps(m, ensure_ascii=False, indent=2)+"\n", encoding="utf-8", newline="\n")
print(json.dumps(m, indent=2))

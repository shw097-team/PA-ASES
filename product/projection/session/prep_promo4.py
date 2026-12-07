import json, hashlib, pathlib
repo = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo")
def h(p): return hashlib.sha256(pathlib.Path(p).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
cr = """# CR · Trust-root promotion (expected old 4044d54b06ce1cc7c885d0091b12e120f9a38a9a)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch
- Product-subject acceptance 200 -> 203: review scope check, asset-change
  invalidation, chained intent trace.
- Product: `assure-consume --expect-scope`.
- Evidence binding: the promotion manifest now pins the hashes of the formal
  200-case verdict, its promotion receipt, the B7 closing package and the 91-case
  adjudication, all committed under `qualification/evidence/`.

## Mechanism
verify manifest + evidence files -> legal fast-forward -> disable ruleset -> push ->
restore ruleset in `finally` -> readback -> dispatch -> verify result manifest.

## Rollback
Restore `trust-root` to 4044d54b06ce1cc7c885d0091b12e120f9a38a9a.
"""
crp = repo/"qualification/promotion/CR-TRUST-ROOT.md"
crp.write_text(cr, encoding="utf-8", newline="\n")
evdir = repo/"qualification/evidence"
ev_files = {f"qualification/evidence/{p.name}": h(p) for p in sorted(evdir.glob("*.json"))}
mp = repo/"qualification/promotion/MANIFEST.json"
m = json.loads(mp.read_text(encoding="utf-8"))
m.update({"expected_old": "4044d54b06ce1cc7c885d0091b12e120f9a38a9a",
          "candidate_sha": "e53b355ee6a93b3d350df9b0e2d9982d2829bb45",
          "harness_cases": 203,
          "observed_sha256": h(repo/"qualification/product/observed.json"),
          "oracle_sha256": h(repo/"qualification/product/oracle.json"),
          "harness_sha256": h(repo/"qualification/product/harness.py"),
          "cr_sha256": h(crp),
          "evidence_files": ev_files,
          "evidence": "qualification/evidence/QUALIFICATION-B7-FORMAL-200.json"})
mp.write_text(json.dumps(m, ensure_ascii=False, indent=2)+"\n", encoding="utf-8", newline="\n")
print(json.dumps(m, indent=2)[:600])

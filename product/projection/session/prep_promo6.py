import json, hashlib, pathlib
repo = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo")
def h(p): return hashlib.sha256(pathlib.Path(p).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
cr = """# CR · Trust-root promotion (expected old 04433e1e538853a10626b884616f2b04907c11f0)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch
- Product-subject acceptance 205 -> 208: bootstrap pins (dist digest + spec pin),
  no seed prompt/workspace wiring, no hidden absolute host paths.
- Protected entry now records JQ dimensions J1-J4 (mechanically derived) and J5 as
  PENDING_INDEPENDENT_SIGNOFF in both the receipt and the result manifest.
- Evidence binding refreshed with the latest formal verdict and 83-case adjudication.

## Mechanism
verify manifest + evidence files -> legal fast-forward -> disable ruleset -> push ->
restore ruleset in `finally` -> readback -> dispatch -> verify result manifest.

## Rollback
Restore `trust-root` to 04433e1e538853a10626b884616f2b04907c11f0.
"""
crp = repo/"qualification/promotion/CR-TRUST-ROOT.md"
crp.write_text(cr, encoding="utf-8", newline="\n")
evdir = repo/"qualification/evidence"
ev_files = {f"qualification/evidence/{p.name}": h(p) for p in sorted(evdir.glob("*.json"))}
mp = repo/"qualification/promotion/MANIFEST.json"
m = json.loads(mp.read_text(encoding="utf-8"))
m.update({"expected_old": "04433e1e538853a10626b884616f2b04907c11f0",
          "candidate_sha": "e53b355ee6a93b3d350df9b0e2d9982d2829bb45",
          "harness_cases": 208,
          "observed_sha256": h(repo/"qualification/product/observed.json"),
          "oracle_sha256": h(repo/"qualification/product/oracle.json"),
          "harness_sha256": h(repo/"qualification/product/harness.py"),
          "cr_sha256": h(crp),
          "evidence_files": ev_files,
          "evidence": "qualification/evidence/QUALIFICATION-B7-FORMAL-205.json"})
mp.write_text(json.dumps(m, ensure_ascii=False, indent=2)+"\n", encoding="utf-8", newline="\n")
print("evidence files", len(ev_files))

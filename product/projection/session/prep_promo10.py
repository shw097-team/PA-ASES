import json, hashlib, pathlib
repo = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo")
def h(p): return hashlib.sha256(pathlib.Path(p).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
cr = """# CR · Trust-root promotion (expected old d637d99628832ebed0a8cab83f65e543aa8c0e53)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch
- Product: `admission.check_plugin` enforces file locks (sha256), dependency
  allowlist, prompt-injection scan and suspicious-script scan.
- Acceptance 211 -> 212: `SRC05:T14` (lock/injection/unapproved-dependency refusal).
- Evidence binding refreshed.

## Mechanism
verify manifest + evidence files -> legal fast-forward -> disable ruleset -> push ->
restore ruleset in `finally` -> readback -> dispatch -> verify result manifest.

## Rollback
Restore `trust-root` to d637d99628832ebed0a8cab83f65e543aa8c0e53.
"""
crp = repo/"qualification/promotion/CR-TRUST-ROOT.md"
crp.write_text(cr, encoding="utf-8", newline="\n")
evdir = repo/"qualification/evidence"
ev_files = {f"qualification/evidence/{p.name}": h(p) for p in sorted(evdir.glob("*.json"))}
mp = repo/"qualification/promotion/MANIFEST.json"
m = json.loads(mp.read_text(encoding="utf-8"))
m.update({"expected_old": "d637d99628832ebed0a8cab83f65e543aa8c0e53",
          "candidate_sha": "8aedcdd6cb448d77f48daf88a4ca855aaaed2819",
          "harness_cases": 212,
          "observed_sha256": h(repo/"qualification/product/observed.json"),
          "oracle_sha256": h(repo/"qualification/product/oracle.json"),
          "harness_sha256": h(repo/"qualification/product/harness.py"),
          "cr_sha256": h(crp),
          "evidence_files": ev_files,
          "evidence": "qualification/evidence/QUALIFICATION-B7-FORMAL-211.json"})
mp.write_text(json.dumps(m, ensure_ascii=False, indent=2)+"\n", encoding="utf-8", newline="\n")
print("evidence files", len(ev_files))

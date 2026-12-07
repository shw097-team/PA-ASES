import json, hashlib, pathlib
repo = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo")
def h(p): return hashlib.sha256(pathlib.Path(p).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
cr = """# CR · Trust-root promotion (expected old 5e4d36868c4337ea66540d9c94f11fb30e8249fd)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch
- Acceptance 212 -> 214: `SRC05:G2` and `CTRL01:BX06` executed as a clean-room
  copy (version + full chain in the copy, copy tree unchanged, bytecode disabled).
- Evidence binding refreshed with the hardened-verifier verdict and 77-case
  adjudication.

## Mechanism
verify manifest + evidence files -> legal fast-forward -> disable ruleset -> push ->
restore ruleset in `finally` -> readback -> dispatch -> verify jobs and result manifest.

## Rollback
Restore `trust-root` to 5e4d36868c4337ea66540d9c94f11fb30e8249fd.
"""
crp = repo/"qualification/promotion/CR-TRUST-ROOT.md"
crp.write_text(cr, encoding="utf-8", newline="\n")
evdir = repo/"qualification/evidence"
ev_files = {f"qualification/evidence/{p.name}": h(p) for p in sorted(evdir.glob("*.json"))}
mp = repo/"qualification/promotion/MANIFEST.json"
m = json.loads(mp.read_text(encoding="utf-8"))
m.update({"expected_old": "5e4d36868c4337ea66540d9c94f11fb30e8249fd",
          "harness_cases": 214,
          "observed_sha256": h(repo/"qualification/product/observed.json"),
          "oracle_sha256": h(repo/"qualification/product/oracle.json"),
          "harness_sha256": h(repo/"qualification/product/harness.py"),
          "cr_sha256": h(crp),
          "evidence_files": ev_files,
          "evidence": "qualification/evidence/QUALIFICATION-B7-FORMAL-212-R2.json"})
mp.write_text(json.dumps(m, ensure_ascii=False, indent=2)+"\n", encoding="utf-8", newline="\n")
print("evidence files", len(ev_files))

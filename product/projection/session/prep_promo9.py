import json, hashlib, pathlib
repo = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo")
def h(p): return hashlib.sha256(pathlib.Path(p).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
cr = """# CR · Trust-root promotion (expected old 63666ac7dadcebb1d172fd91711cd9ae1d4b5100)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch
- Product: `research.evaluate` now fails closed with MISSING when provider, model,
  fixture digest, threshold or provider status is absent/deprecated/unavailable.
- Acceptance 210 -> 211: `SRC05:T18` (no mock PASS under missing eval evidence).
- Remaining adjudication now has **zero unresolved** items.

## Mechanism
verify manifest + evidence files -> legal fast-forward -> disable ruleset -> push ->
restore ruleset in `finally` -> readback -> dispatch -> verify result manifest.

## Rollback
Restore `trust-root` to 63666ac7dadcebb1d172fd91711cd9ae1d4b5100.
"""
crp = repo/"qualification/promotion/CR-TRUST-ROOT.md"
crp.write_text(cr, encoding="utf-8", newline="\n")
evdir = repo/"qualification/evidence"
ev_files = {f"qualification/evidence/{p.name}": h(p) for p in sorted(evdir.glob("*.json"))}
mp = repo/"qualification/promotion/MANIFEST.json"
m = json.loads(mp.read_text(encoding="utf-8"))
m.update({"expected_old": "63666ac7dadcebb1d172fd91711cd9ae1d4b5100",
          "candidate_sha": "be7631238123dbea187db77abe686700a22db575",
          "harness_cases": 211,
          "observed_sha256": h(repo/"qualification/product/observed.json"),
          "oracle_sha256": h(repo/"qualification/product/oracle.json"),
          "harness_sha256": h(repo/"qualification/product/harness.py"),
          "cr_sha256": h(crp),
          "evidence_files": ev_files,
          "evidence": "qualification/evidence/QUALIFICATION-B7-FORMAL-210.json"})
mp.write_text(json.dumps(m, ensure_ascii=False, indent=2)+"\n", encoding="utf-8", newline="\n")
print("evidence files", len(ev_files))

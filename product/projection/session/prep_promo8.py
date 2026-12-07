import json, hashlib, pathlib
repo = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo")
def h(p): return hashlib.sha256(pathlib.Path(p).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
cr = """# CR · Trust-root promotion (expected old 8be7e81d65e436137cb60dc65a1ca2c98e751bbe)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch
- Product: single-controller guard (`controller.py`) and fenced document parser
  (`docparse.py`, JSON/TSV/TOML plus a documented minimal YAML subset).
- Product-subject acceptance 208 -> 210: `SRC05:T11` (dual-controller refusal) and
  `SRC05:T21` (one Markdown file, four fence languages, stable/deterministic manifest).
- Evidence binding refreshed (latest formal verdict, promotion receipts, B7 package,
  81-case adjudication with only one unresolved item).

## Mechanism
verify manifest + evidence files -> legal fast-forward -> disable ruleset -> push ->
restore ruleset in `finally` -> readback -> dispatch -> verify result manifest.

## Rollback
Restore `trust-root` to 8be7e81d65e436137cb60dc65a1ca2c98e751bbe.
"""
crp = repo/"qualification/promotion/CR-TRUST-ROOT.md"
crp.write_text(cr, encoding="utf-8", newline="\n")
evdir = repo/"qualification/evidence"
ev_files = {f"qualification/evidence/{p.name}": h(p) for p in sorted(evdir.glob("*.json"))}
mp = repo/"qualification/promotion/MANIFEST.json"
m = json.loads(mp.read_text(encoding="utf-8"))
m.update({"expected_old": "8be7e81d65e436137cb60dc65a1ca2c98e751bbe",
          "candidate_sha": "39c8c6fd841acdc5a73e80a76a5abd37e034e44a",
          "harness_cases": 210,
          "observed_sha256": h(repo/"qualification/product/observed.json"),
          "oracle_sha256": h(repo/"qualification/product/oracle.json"),
          "harness_sha256": h(repo/"qualification/product/harness.py"),
          "cr_sha256": h(crp),
          "evidence_files": ev_files,
          "evidence": "qualification/evidence/QUALIFICATION-B7-FORMAL-208.json"})
mp.write_text(json.dumps(m, ensure_ascii=False, indent=2)+"\n", encoding="utf-8", newline="\n")
print("evidence files", len(ev_files))

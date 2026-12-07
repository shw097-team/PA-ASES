import json, hashlib, pathlib
repo = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo")
def h(p): return hashlib.sha256(pathlib.Path(p).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
cr = """# CR · Trust-root evidence refresh (expected old 41602331619f10986fa2c91f5ce036d45fc4e20b)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch
- No oracle, harness, observed or acceptance change (still 208 cases).
- Binds the latest formal verdict (208 cases, 210 checks, JQ J1-J4 true) and its
  promotion receipt into `qualification/evidence/`.

## Mechanism
verify manifest + evidence files -> legal fast-forward -> disable ruleset -> push ->
restore ruleset in `finally` -> readback -> dispatch -> verify result manifest.

## Rollback
Restore `trust-root` to 41602331619f10986fa2c91f5ce036d45fc4e20b.
"""
crp = repo/"qualification/promotion/CR-TRUST-ROOT.md"
crp.write_text(cr, encoding="utf-8", newline="\n")
evdir = repo/"qualification/evidence"
ev_files = {f"qualification/evidence/{p.name}": h(p) for p in sorted(evdir.glob("*.json"))}
mp = repo/"qualification/promotion/MANIFEST.json"
m = json.loads(mp.read_text(encoding="utf-8"))
m.update({"expected_old": "41602331619f10986fa2c91f5ce036d45fc4e20b",
          "harness_cases": 208,
          "observed_sha256": h(repo/"qualification/product/observed.json"),
          "oracle_sha256": h(repo/"qualification/product/oracle.json"),
          "harness_sha256": h(repo/"qualification/product/harness.py"),
          "cr_sha256": h(crp),
          "evidence_files": ev_files,
          "evidence": "qualification/evidence/QUALIFICATION-B7-FORMAL-208.json"})
mp.write_text(json.dumps(m, ensure_ascii=False, indent=2)+"\n", encoding="utf-8", newline="\n")
print("evidence files", len(ev_files))

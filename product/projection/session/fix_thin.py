import sys, importlib.util, json, hashlib, pathlib
sys.path.insert(0, r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product")
import harness
repo = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo")
spec = importlib.util.spec_from_file_location("pq", str(repo/"b2/runner/protected_qualify.py"))
pq = importlib.util.module_from_spec(spec); spec.loader.exec_module(pq)
print("equal", harness.THIN == pq.PRODUCT_THIN, len(pq.PRODUCT_THIN))
cr = """# CR · Trust-root promotion (expected old b1146f6f35c19b4c35d1e12d95f127022fe85f16)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch
- Fix the required exact set: `PRODUCT_THIN` must list the same 203 ids as the
  harness (review/asset/trace were added to the harness but not to the verifier).
- No oracle, observed table, acceptance text or product change.
- Evidence binding remains: formal 200 verdict, promotion receipt, B7 package and
  91-case adjudication are hashed in the manifest.

## Mechanism
verify manifest + evidence files -> legal fast-forward -> disable ruleset -> push ->
restore ruleset in `finally` -> readback -> dispatch -> verify result manifest.

## Rollback
Restore `trust-root` to b1146f6f35c19b4c35d1e12d95f127022fe85f16.
"""
crp = repo/"qualification/promotion/CR-TRUST-ROOT.md"
crp.write_text(cr, encoding="utf-8", newline="\n")
mp = repo/"qualification/promotion/MANIFEST.json"
m = json.loads(mp.read_text(encoding="utf-8"))
m["expected_old"] = "b1146f6f35c19b4c35d1e12d95f127022fe85f16"
m["cr_sha256"] = hashlib.sha256(crp.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
mp.write_text(json.dumps(m, ensure_ascii=False, indent=2)+"\n", encoding="utf-8", newline="\n")
print("manifest updated")

import json, hashlib, pathlib
repo = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo")
cr = """# CR · Trust-root promotion (expected old 032378efdf9e5a2e1445921b89052fbd80936120)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch
- Applies the promotion-entry fix: artifact download follows the signed redirect
  without forwarding the bearer token (GitHub returns 401 otherwise).
- No oracle, harness, observed table or acceptance text changes.
- The 195-case formal verdict (run 47858687780) remains bound to candidate
  2128bed29531cb6a0a76ade2f60094d14c70267a.

## Mechanism
Unchanged: verify manifest -> legal fast-forward -> disable ruleset -> push ->
restore ruleset in `finally` -> readback -> dispatch -> verify result manifest.

## Rollback
Restore `trust-root` to 032378efdf9e5a2e1445921b89052fbd80936120.
"""
crp = repo/"qualification/promotion/CR-TRUST-ROOT.md"
crp.write_text(cr, encoding="utf-8", newline="\n")
def h(p): return hashlib.sha256(pathlib.Path(p).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
mp = repo/"qualification/promotion/MANIFEST.json"
m = json.loads(mp.read_text(encoding="utf-8"))
m["expected_old"] = "032378efdf9e5a2e1445921b89052fbd80936120"
m["cr_sha256"] = h(crp)
m["observed_sha256"] = h(repo/"qualification/product/observed.json")
m["oracle_sha256"] = h(repo/"qualification/product/oracle.json")
m["harness_sha256"] = h(repo/"qualification/product/harness.py")
mp.write_text(json.dumps(m, ensure_ascii=False, indent=2)+"\n", encoding="utf-8", newline="\n")
print("manifest expected_old", m["expected_old"], "cr", m["cr_sha256"][:12])

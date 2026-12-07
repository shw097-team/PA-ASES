import hashlib, json, pathlib
repo = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo")
cr = """# CR · Trust-root controlled promotion (expected old e15c28432887607878e10ef1fea9e37f8f758422)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch
- Product-subject acceptance expanded to 195 cases with frozen `observed`.
- Verifier: exact-set identity/uniqueness, frozen observed re-adjudication,
  trusted-harness binding, required-check closure (7 mutants, 291 denominator).
- Product: empty exact set refused; per-run raw evidence; deliver rename retries;
  quantitative survivorship universe and synthetic paper session.
- Calibration: 195/195 PASS twice, 0 observed differences, local protected dry-run PASS.

## Mechanism
`b2/promotion/promote.py` + `.github/workflows/promotion.yml` perform controlled
promotion inside the protected `promotion` environment: verify the frozen
manifest, require a legal fast-forward, disable the ruleset, push, restore the
ruleset in `finally`, read back the ref, dispatch the protected qualification and
verify the bound result manifest.

## Rollback
Restore `trust-root` to `e15c28432887607878e10ef1fea9e37f8f758422`; the candidate
commit and all evidence remain available.
"""
cr_path = repo/"qualification"/"promotion"/"CR-TRUST-ROOT.md"
cr_path.write_text(cr, encoding="utf-8", newline="\n")
def h(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
manifest = {
 "schema_version": 1,
 "kind": "PROMOTION_MANIFEST",
 "expected_old": "e15c28432887607878e10ef1fea9e37f8f758422",
 "candidate_sha": "629dcef8256540d5784f59b2a4c50d5d3a8cf8ee",
 "harness_cases": 195,
 "observed_sha256": h(repo/"qualification/product/observed.json"),
 "oracle_sha256": h(repo/"qualification/product/oracle.json"),
 "harness_sha256": h(repo/"qualification/product/harness.py"),
 "cr_sha256": h(cr_path),
 "calibration": "PASS_LOCAL",
 "evidence": "evidence/CANDIDATE-195-CALIBRATION.json",
}
mp = repo/"qualification"/"promotion"/"MANIFEST.json"
mp.write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+"\n", encoding="utf-8", newline="\n")
print(json.dumps(manifest, indent=2))

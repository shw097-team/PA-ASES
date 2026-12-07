# CR · Trust-root controlled promotion (expected old e15c28432887607878e10ef1fea9e37f8f758422)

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

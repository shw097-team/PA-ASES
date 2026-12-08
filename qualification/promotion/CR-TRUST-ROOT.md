# CR · Trust-root promotion (expected old 7d717fbbf03c441a9a0378ad43c652e58f3abc6f)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch (R15 · exact set 222 -> 223)

1. The trusted harness gains `CTRL01:AC09` (THIN and `PRODUCT_THIN` both 223): a seeded
   defect in a copy of the candidate turns `SRC04:P0-01` RED; copying the pristine file
   back repairs the copy and the same case turns GREEN under the same oracle.
2. `qualification/product/observed.json` gains the observed record from the trusted
   harness, re-adjudicated by the runner (`verify_product_subject`: ok, 225 checks).
3. The product candidate is unchanged (`62bdca1ec814d63e4eb716f8d488d72ab60ca153`);
   this batch only adds verification of an existing behaviour.
4. No change to the other 222 expectations, the frozen table, the spec, the fixtures or
   the metamorphic negatives.

## Mechanism

verify manifest + evidence files + CR digest -> legal fast-forward (7d717fb is an
ancestor of the target) -> disable ruleset 28907936 -> push -> restore the ruleset in
`finally` -> authoritative readback -> dispatch the trusted workflow at `trust-root`
-> every job must be success -> verify RESULT-MANIFEST (223 cases, 225 checks) ->
guard -> receipt.

## Rollback

Restore `trust-root` to 7d717fbbf03c441a9a0378ad43c652e58f3abc6f and keep the
qualified candidate at 62bdca1ec814d63e4eb716f8d488d72ab60ca153 (222 cases).

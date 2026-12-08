# CR · Trust-root promotion (expected old f997d9cd46671d4b7b7d885366374c3c4ad20848)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch (R17 · exact set 224 -> 225)

1. The trusted harness gains `CTRL01:PB-G08` (THIN and `PRODUCT_THIN` both 225): a
   bundle built from four packs and twelve slices validates; the profile table holds the
   seven routes; no Hermes entry leaks into the profile boundary; original source IDs
   survive; deleting one pack member makes validation fail with `MISSING_MEMBER`.
2. `qualification/product/observed.json` gains the observed record, re-adjudicated by
   the runner (`verify_product_subject`: ok, 227 checks).
3. The product candidate is unchanged (`63432c5ae982f137129459d59905b30521a8ef46`).
4. No change to the other 224 expectations, the frozen table, the spec, the fixtures or
   the metamorphic negatives.

## Mechanism

verify manifest + evidence files + CR digest -> legal fast-forward (f997d9c is an
ancestor of the target) -> disable ruleset 28907936 -> push -> restore the ruleset in
`finally` -> authoritative readback -> dispatch the trusted workflow at `trust-root`
-> every job must be success -> verify RESULT-MANIFEST (225 cases, 227 checks) ->
guard -> receipt.

## Rollback

Restore `trust-root` to f997d9cd46671d4b7b7d885366374c3c4ad20848 and keep the
qualified candidate at 63432c5ae982f137129459d59905b30521a8ef46 (224 cases).

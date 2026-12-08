# CR · Trust-root promotion (expected old 3f1d447845ec88b4c9d4a8efe9b9b0e7ce42a0d5)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch (R16 · exact set 223 -> 224)

1. New product candidate `63432c5ae982f137129459d59905b30521a8ef46` (vN+31) adds
   `verify_producer()` to `src/pa_ases/assure.py`: a receipt must name the expected
   producer, carry enforcement `independent-verifier`, match the subject digest and
   scope, and must not contain a self-issued product claim.
2. The trusted harness gains `SRC04:T21` (THIN and `PRODUCT_THIN` both 224): a good
   record passes; a self claim, a foreign producer, `self-reported` enforcement, a
   foreign subject and a foreign scope are each refused with the exact problem code.
3. `qualification/product/observed.json` gains the observed record, re-adjudicated by
   the runner (`verify_product_subject`: ok, 226 checks).
4. No change to the other 223 expectations, the frozen table, the spec, the fixtures or
   the metamorphic negatives.

## Mechanism

verify manifest + evidence files + CR digest -> legal fast-forward (3f1d447 is an
ancestor of the target) -> disable ruleset 28907936 -> push -> restore the ruleset in
`finally` -> authoritative readback -> dispatch the trusted workflow at `trust-root`
-> every job must be success -> verify RESULT-MANIFEST (224 cases, 226 checks) ->
guard -> receipt.

## Rollback

Restore `trust-root` to 3f1d447845ec88b4c9d4a8efe9b9b0e7ce42a0d5 and keep the
qualified candidate at 62bdca1ec814d63e4eb716f8d488d72ab60ca153 (223 cases).

# CR · Trust-root promotion (expected old 1c5944e18799fe4c0efaaca4be0138889c80e747)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch (R18 · exact set 225 -> 226)

1. New product candidate `59a685cb851b15474ceb4f9aa5ca5bcd833e662b` (vN+32) adds
   `src/pa_ases/capabilities.py`: every required capability must be backed by two
   supports of different kinds (implementation plus an independent test file); declared
   gaps, a failed surface probe and unadmitted tools all make the matrix MISSING.
2. The trusted harness gains `SRC05:G0` (THIN and `PRODUCT_THIN` both 226): the real
   matrix is READY with seven capabilities and a real store round-trip probe; a
   one-support matrix, a failed probe and an unadmitted tool each return MISSING with
   the exact reason.
3. `qualification/product/observed.json` gains the observed record, re-adjudicated by
   the runner (`verify_product_subject`: ok, 228 checks).
4. No change to the other 225 expectations, the frozen table, the spec, the fixtures or
   the metamorphic negatives.

## Mechanism

verify manifest + evidence files + CR digest -> legal fast-forward (1c5944e is an
ancestor of the target) -> disable ruleset 28907936 -> push -> restore the ruleset in
`finally` -> authoritative readback -> dispatch the trusted workflow at `trust-root`
-> every job must be success -> verify RESULT-MANIFEST (226 cases, 228 checks) ->
guard -> receipt.

## Rollback

Restore `trust-root` to 1c5944e18799fe4c0efaaca4be0138889c80e747 and keep the
qualified candidate at 63432c5ae982f137129459d59905b30521a8ef46 (225 cases).

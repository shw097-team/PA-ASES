# CR · Trust-root promotion (expected old b1146f6f35c19b4c35d1e12d95f127022fe85f16)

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

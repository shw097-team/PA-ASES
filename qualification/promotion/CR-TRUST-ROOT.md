# CR · Trust-root verifier hardening (expected old dfd3f06230d5c6984c41c2c0eaf6f18ad2816b0f)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch
- Two additional metamorphic negatives: in-place tamper of `acceptance/cases.tsv`
  and of `b2/exact-set.tsv` must both be rejected by the same verifier.
- Promotion entry now requires every qualification job to conclude `success`
  (a skipped or cancelled job fails the promotion even if the run is "success").
- No oracle, harness, observed or acceptance change (212 cases).

## Mechanism
verify manifest + evidence files -> legal fast-forward -> disable ruleset -> push ->
restore ruleset in `finally` -> readback -> dispatch -> verify jobs and result manifest.

## Rollback
Restore `trust-root` to dfd3f06230d5c6984c41c2c0eaf6f18ad2816b0f.

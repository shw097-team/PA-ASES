# CR · Trust-root promotion (expected old eda1b49ca43397c3903c0a136eb038fbe6efde27)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch
- The candidate's approved spec (`openspec/.../spec.md`) is now a REQUIRED file
  and must hash to the frozen baseline `spec_sha256`.
- A seventh metamorphic negative tampers that spec in place and must be rejected.
- No oracle, harness, observed or acceptance change (214 cases).

## Mechanism
verify manifest + evidence files + candidate spec -> legal fast-forward ->
disable ruleset -> push -> restore ruleset in `finally` -> readback -> dispatch ->
verify jobs and result manifest.

## Rollback
Restore `trust-root` to eda1b49ca43397c3903c0a136eb038fbe6efde27.

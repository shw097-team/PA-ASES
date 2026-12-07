# CR · Trust-root promotion (expected old 032378efdf9e5a2e1445921b89052fbd80936120)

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

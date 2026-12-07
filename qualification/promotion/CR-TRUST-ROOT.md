# CR · Trust-root evidence refresh (expected old 41602331619f10986fa2c91f5ce036d45fc4e20b)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch
- No oracle, harness, observed or acceptance change (still 208 cases).
- Binds the latest formal verdict (208 cases, 210 checks, JQ J1-J4 true) and its
  promotion receipt into `qualification/evidence/`.

## Mechanism
verify manifest + evidence files -> legal fast-forward -> disable ruleset -> push ->
restore ruleset in `finally` -> readback -> dispatch -> verify result manifest.

## Rollback
Restore `trust-root` to 41602331619f10986fa2c91f5ce036d45fc4e20b.

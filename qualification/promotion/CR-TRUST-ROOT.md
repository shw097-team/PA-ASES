# CR · Trust-root promotion (expected old 04433e1e538853a10626b884616f2b04907c11f0)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch
- Product-subject acceptance 205 -> 208: bootstrap pins (dist digest + spec pin),
  no seed prompt/workspace wiring, no hidden absolute host paths.
- Protected entry now records JQ dimensions J1-J4 (mechanically derived) and J5 as
  PENDING_INDEPENDENT_SIGNOFF in both the receipt and the result manifest.
- Evidence binding refreshed with the latest formal verdict and 83-case adjudication.

## Mechanism
verify manifest + evidence files -> legal fast-forward -> disable ruleset -> push ->
restore ruleset in `finally` -> readback -> dispatch -> verify result manifest.

## Rollback
Restore `trust-root` to 04433e1e538853a10626b884616f2b04907c11f0.

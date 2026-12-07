# CR · Trust-root promotion (expected old 63666ac7dadcebb1d172fd91711cd9ae1d4b5100)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch
- Product: `research.evaluate` now fails closed with MISSING when provider, model,
  fixture digest, threshold or provider status is absent/deprecated/unavailable.
- Acceptance 210 -> 211: `SRC05:T18` (no mock PASS under missing eval evidence).
- Remaining adjudication now has **zero unresolved** items.

## Mechanism
verify manifest + evidence files -> legal fast-forward -> disable ruleset -> push ->
restore ruleset in `finally` -> readback -> dispatch -> verify result manifest.

## Rollback
Restore `trust-root` to 63666ac7dadcebb1d172fd91711cd9ae1d4b5100.

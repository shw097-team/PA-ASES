# CR · Trust-root promotion (expected old f96456caa46ba2a9fcbb0aca3313110114cc5491)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch
- Product-subject acceptance 195 -> 200: freshness (`--max-age`), lowered-acceptance
  rejection, invalid-configuration refusal, HOLD never bootstrap-ready, profile routing.
- Product: `assure-consume --max-age` freshness gate.
- Calibration: 200/200 PASS twice on the candidate tree, 0 observed differences.

## Mechanism
verify manifest -> legal fast-forward -> disable ruleset -> push -> restore ruleset in
`finally` -> readback -> dispatch -> verify result manifest.

## Rollback
Restore `trust-root` to f96456caa46ba2a9fcbb0aca3313110114cc5491.

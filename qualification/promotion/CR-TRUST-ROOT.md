# CR · Trust-root promotion (expected old d2dce0e15d7187d057a94209d0366a05f391234b)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch (R7 · evidence only)

1. Bind the formal 215-case evidence into the protected tree:
   `QUALIFICATION-B7-FORMAL-215.json`, `PROMOTION-RECEIPT-215.json`,
   `promotion-215/{RESULT-MANIFEST,protected-receipt,CALIBRATION-EXTENDED}.json`,
   `CALIBRATION-215-LOCAL.json`.
2. Refresh `REMAINING-ADJUDICATION.json` (215 executed, 76 remaining),
   `CLOSED-CHECKLIST.md` and `JQ-J5-PACKET.md` to the 215-case verdict.
3. No change to the harness, oracle, observed data, exact set (215) or candidate
   `e39a75075d00d658ce7556fcb6f51b0843467366`.

## Mechanism

verify manifest + evidence files + CR digest -> legal fast-forward (d2dce0e is an
ancestor of the target) -> disable ruleset 28907936 -> push -> restore the ruleset in
`finally` -> authoritative readback -> dispatch `ambp-qualify` -> every job must be
success -> verify RESULT-MANIFEST (verdict, candidate, 217 checks, required checks,
trace integrity, 8 negatives) -> receipt.

## Rollback

Restore `trust-root` to d2dce0e15d7187d057a94209d0366a05f391234b.

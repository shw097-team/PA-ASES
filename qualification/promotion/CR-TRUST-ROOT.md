# CR · Trust-root promotion (expected old 7fff1d5f1259f979f0a9092cc2cc9f4648618050)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch (R19 · candidate refresh, exact set unchanged at 226)

1. New product candidate `79850e1ecb96fc270e0a7a1943a74a8954001c34` (vN+33) carries the
   synchronised OpenSpec `tasks.md` merged on main (PR #9): nine of the twelve slices are
   ticked because their listed exit observables are formal; S04, S05 and S12 stay
   unchecked with their exact gap (HOST_REQUIRED surface cases, AC07 only cross-covered,
   BX07 pending re-install readback).
2. No harness, oracle, observed, expectation, spec or fixture change: the exact set stays
   226 and the twelve metrics are unchanged.

## Mechanism

verify manifest + evidence files + CR digest -> legal fast-forward (7fff1d5 is an
ancestor of the target) -> disable ruleset 28907936 -> push -> restore the ruleset in
`finally` -> authoritative readback -> dispatch the trusted workflow at `trust-root`
-> every job must be success -> verify RESULT-MANIFEST (226 cases, 228 checks) ->
guard -> receipt.

## Rollback

Restore `trust-root` to 7fff1d5f1259f979f0a9092cc2cc9f4648618050 and keep the
qualified candidate at 59a685cb851b15474ceb4f9aa5ca5bcd833e662b (226 cases).

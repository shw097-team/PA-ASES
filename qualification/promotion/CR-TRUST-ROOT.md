# CR · Trust-root promotion (expected old c44da8395d055b1d5aa92746b08c91c1600512b8)

This change request is a fast-forward of the protected 	rust-root branch.

## Batch (214-R4)

1. Remove the redundant push: branches: [trust-root] trigger from
   protected-qualification. Every trust-root push produced a duplicate run that
   resolved the candidate to main HEAD and failed closed (18 consecutive failing
   push runs); the authoritative run is the dispatched mbp-qualify run carrying
   candidate_sha, and it is unchanged.
2. Bind the final evidence of the 214-case verdict into the protected tree:
   QUALIFICATION-B7-FORMAL-214-R3.json, PROMOTION-RECEIPT-214-R3.json,
   promotion-214-r3/{RESULT-MANIFEST,protected-receipt,CALIBRATION-EXTENDED}.json,
   ADMIN-BYPASS-PROBE.json, REMAINING-ADJUDICATION.json, CLOSED-CHECKLIST.md,
   JQ-J5-PACKET.md.
3. No change to qualification/product/{harness.py,oracle.json,observed.json}:
   the exact set stays 214, the oracle and expected text stay frozen, and the
   qualified candidate stays 8aedcdd6cb448d77f48daf88a4ca855aaaed2819.

## Mechanism

verify manifest + evidence files + CR digest -> legal fast-forward (c44da83 is an
ancestor of the target) -> disable ruleset 28907936 -> push -> restore the ruleset in
inally -> authoritative readback -> dispatch mbp-qualify -> every job must be
success -> verify RESULT-MANIFEST (verdict, candidate, 216 checks, 7 required checks,
8 metamorphic negatives) -> receipt.

## Rollback

Restore 	rust-root to c44da8395d055b1d5aa92746b08c91c1600512b8 and re-run the
dispatched qualification for the same candidate; the ruleset is restored in every
path by promote.py.

# CR · Trust-root promotion (expected old 564762952bb6c2ff047d714eec3ac83450e87acf)

This change request is a fast-forward of the protected 	rust-root branch.

## Finding

The trusted oracle text had drifted from the frozen acceptance table for six cases
(SRC06:T-E2E, SRC04:P0-50, SRC05:T01, SRC05:AC-019, SRC05:AC-020,
SRC05:AC-022). SRC04:P0-50 was materially weakened
(實體 artifact、guide、version、備份還原證據 -> 同版交付可復原). Nothing in the
pipeline compared the trusted oracle with the frozen table, so a relaxed expectation
could have been adjudicated silently.

## Batch (214-R5)

1. Restore all six entries of qualification/product/oracle.json to the exact text of
   the frozen cceptance/cases.tsv (the candidate's 2/oracle/expected.json already
   matched; only the trusted copy had drifted).
2. Add xpected_matches_frozen to 	race_integrity: every product-thin case must have
   identical expected text in (a) the trusted oracle, (b) the baseline-pinned
   cceptance/cases.tsv, and (c) the baseline-pinned 2/oracle/expected.json.
   Any drift fails the run (fail-closed).
3. Bind the 214-R4 evidence (QUALIFICATION-B7-FORMAL-214-R4.json,
   PROMOTION-RECEIPT-214-R4.json, promotion-214-r4/*) into the protected tree.
4. No change to the harness, the observed data, the exact set (214) or the candidate
   8aedcdd6cb448d77f48daf88a4ca855aaaed2819.

## Mechanism

verify manifest + evidence files + CR digest -> legal fast-forward (5647629 is an
ancestor of the target) -> disable ruleset 28907936 -> push -> restore the ruleset in
inally -> authoritative readback -> dispatch mbp-qualify -> every job must be
success -> verify RESULT-MANIFEST (verdict, candidate, 216 checks, 7 required checks,
trace integrity incl. expected_matches_frozen, 8 metamorphic negatives) -> receipt.

## Rollback

Restore 	rust-root to 564762952bb6c2ff047d714eec3ac83450e87acf and re-dispatch the
qualification for the same candidate.

## Note

The negative case for this check is covered by the existing metamorphic set plus the
local drill: mutating 2/oracle/expected.json in a candidate copy flips
xpected_matches_frozen to false (recorded in delivery/probes/).

# CR · Trust-root promotion (expected old ad7826ad4ad7607dace06c11a09d697d3ccf393f)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch (R11b · exact set 218 -> 220 + dispatch recovery)

1. New product candidate `1e67c1995a615aa7b24f9ea88691a0c5a0f40979` (vN+27) adds
   `src/pa_ases/compare.py`: runs are comparable only when dataset, run and version
   match; a judge cannot mask a hard-gate failure; a soft metric without a real
   baseline stays `NOT_MEASURED` with no delta.
2. The trusted harness gains `SRC04:T27` and `SRC04:T28` (THIN and `PRODUCT_THIN`
   both 220).
3. Dispatch recovery: the workflow concurrency key now includes
   `${{ github.run_id }}`.  The previous key
   (`qualification-<workflow>-refs/heads/trust-root`) became wedged after a platform
   `startup_failure` (run 47899750696): two workflow_dispatch runs stayed queued for
   over 35 minutes and could not be cancelled (HTTP 409), while an identical dispatch
   at another ref started immediately.  The key change restores scheduling; it does
   not change any verification step.
4. No change to the 218 existing expectations, the frozen table, the spec, the
   fixtures or the metamorphic negatives.

## Mechanism

verify manifest + evidence files + CR digest -> legal fast-forward (ad7826a is an
ancestor of the target) -> disable ruleset 28907936 -> push -> restore the ruleset in
`finally` -> authoritative readback -> dispatch the trusted workflow at `trust-root`
-> every job must be success -> verify RESULT-MANIFEST (verdict, candidate, 222
checks, required checks, trace integrity, 8 negatives) -> receipt.

## Rollback

Restore `trust-root` to ad7826ad4ad7607dace06c11a09d697d3ccf393f and keep the
qualified candidate at d0db3f5fedea447e7723a65d6d626d5b6a771323 (218 cases).

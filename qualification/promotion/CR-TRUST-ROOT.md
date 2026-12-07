# CR · Trust-root promotion (expected old ad7826ad4ad7607dace06c11a09d697d3ccf393f)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch (R11 · exact set 218 -> 220)

1. New product candidate `1e67c1995a615aa7b24f9ea88691a0c5a0f40979` (vN+27) adds
   `src/pa_ases/compare.py`: two runs are comparable only when dataset, run and
   version match; a judge verdict cannot turn a hard-gate failure into a pass; a soft
   metric without a real baseline is reported `NOT_MEASURED` with no delta.
2. The trusted harness gains `SRC04:T27` and `SRC04:T28` (THIN and `PRODUCT_THIN`
   both 220): the matched comparison yields the expected deltas; a different run is
   NOT_COMPARABLE; a hard failure stays HARD_FAIL despite `judge: pass`; the baseline
   metric is MEASURED while the unmeasured one stays NOT_MEASURED.
3. `qualification/product/observed.json` gains both observed records, re-adjudicated
   by the runner (`verify_product_subject`: ok, 222 checks).
4. No change to the other 218 expectations, the frozen table, the spec, the fixtures or
   the metamorphic negatives.

## Mechanism

verify manifest + evidence files + CR digest -> legal fast-forward (ad7826a is an
ancestor of the target) -> disable ruleset 28907936 -> push -> restore the ruleset in
`finally` -> authoritative readback -> dispatch `ambp-qualify` -> every job must be
success -> verify RESULT-MANIFEST (verdict, candidate, 222 checks, required checks,
trace integrity, 8 negatives) -> receipt.

## Rollback

Restore `trust-root` to ad7826ad4ad7607dace06c11a09d697d3ccf393f and keep the
qualified candidate at d0db3f5fedea447e7723a65d6d626d5b6a771323 (218 cases).

# CR · Trust-root promotion (expected old 11b40980b1f08b63c4474f66f9ef6526546477dc)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch (R10 · exact set 217 -> 218)

1. New product candidate `d0db3f5fedea447e7723a65d6d626d5b6a771323` (vN+26) adds
   `gate_run()` to `src/pa_ases/assure.py`: a fail-closed CI gate where a path/branch
   skip, a skipped or cancelled job, a needs-fail dependent and a missing required check
   all block; a task tick can never replace job conclusions.
2. The trusted harness gains `SRC05:T16` (THIN and `PRODUCT_THIN` both 218): a green
   run passes; skipped, cancelled, needs-fail, missing-check and empty runs each block
   with the expected codes.
3. `qualification/product/observed.json` gains the observed record from the trusted
   harness, re-adjudicated by the runner (`verify_product_subject`: ok, 220 checks).
4. No change to the other 217 expectations, the frozen table, the spec, the fixtures or
   the metamorphic negatives.

## Mechanism

verify manifest + evidence files + CR digest -> legal fast-forward (11b40980 is an
ancestor of the target) -> disable ruleset 28907936 -> push -> restore the ruleset in
`finally` -> authoritative readback -> dispatch `ambp-qualify` -> every job must be
success -> verify RESULT-MANIFEST (verdict, candidate, 220 checks, required checks,
trace integrity, 8 negatives) -> receipt.

## Rollback

Restore `trust-root` to 11b40980b1f08b63c4474f66f9ef6526546477dc and keep the
qualified candidate at 3abad76cf3080e9a723071604adbe586f98919d5 (217 cases).

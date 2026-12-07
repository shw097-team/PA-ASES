# CR · Trust-root promotion (expected old a38b71c490cc1130c5b8667f922cc1a86433abc6)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch (R8 · exact set 215 -> 216)

1. New product candidate `6fa308c810647eb5a1a18de7c0ac3ed2ad4a444f` (vN+24) adds
   `RetryPolicy` to `src/pa_ases/execution.py`: bounded attempts, and two consecutive
   failures with the same root cause stop the task with `DIAGNOSIS_STALE` instead of
   retrying; exceeding the attempt cap yields `RETRY_EXHAUSTED`. Neither state can ever
   report the task as done. The default (no policy) path is byte-identical in behaviour.
2. The trusted harness gains `SRC05:T08` (THIN and `PRODUCT_THIN` both 216): same cause
   twice -> DIAGNOSIS_STALE after two calls; distinct causes -> RETRY_EXHAUSTED at the
   cap; a repaired task -> COMPLETE; the default executor -> a single FAILED attempt.
3. `qualification/product/observed.json` gains the observed record from the trusted
   harness, re-adjudicated by the runner (`verify_product_subject`: ok, 218 checks).
4. No change to the other 215 expectations, the frozen table, the spec, the fixtures or
   the metamorphic negatives.

## Mechanism

verify manifest + evidence files + CR digest -> legal fast-forward (a38b71c is an
ancestor of the target) -> disable ruleset 28907936 -> push -> restore the ruleset in
`finally` -> authoritative readback -> dispatch `ambp-qualify` -> every job must be
success -> verify RESULT-MANIFEST (verdict, candidate, 218 checks, required checks,
trace integrity, 8 negatives) -> receipt.

## Rollback

Restore `trust-root` to a38b71c490cc1130c5b8667f922cc1a86433abc6 and keep the
qualified candidate at e39a75075d00d658ce7556fcb6f51b0843467366 (215 cases).

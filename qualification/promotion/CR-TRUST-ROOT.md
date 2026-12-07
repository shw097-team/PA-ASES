# CR · Trust-root promotion (expected old b528c42c41c5218e7327dd8254390385db53a585)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch (R6 · exact set 214 -> 215)

1. New product candidate `e39a75075d00d658ce7556fcb6f51b0843467366` (vN+23) adds
   `src/pa_ases/bench.py`: a paired trial of the two representative PoCs that records
   twelve metrics per PoC across time/cost/quality/subjective under matched
   conditions, and returns `NOT_MEASURED` when the conditions differ or the trial is
   not reproducible. It never claims PASS.
2. The trusted harness gains `SRC05:AC-018` (THIN and `PRODUCT_THIN` both 215): the
   positive run must be COMPARED with twelve metrics, matched conditions and eight
   deltas; a mismatched second seed must be NOT_MEASURED; a supplied subjective rating
   must be recorded. The expected text is the frozen table text, checked by
   `trace_integrity.expected_matches_frozen`.
3. `qualification/product/observed.json` gains the observed record produced by the
   trusted harness on the new candidate and re-adjudicated by the runner
   (`verify_product_subject`: ok, 217 checks).
4. No change to the 214 existing case expectations, to `acceptance/cases.tsv`, to the
   spec, to the fixtures, or to the metamorphic negatives.

## Mechanism

verify manifest + evidence files + CR digest -> legal fast-forward (b528c42 is an
ancestor of the target) -> disable ruleset 28907936 -> push -> restore the ruleset in
`finally` -> authoritative readback -> dispatch `ambp-qualify` -> every job must be
success -> verify RESULT-MANIFEST (verdict, candidate, 217 checks, required checks,
trace integrity, 8 negatives) -> receipt.

## Rollback

Restore `trust-root` to b528c42c41c5218e7327dd8254390385db53a585 and keep the
qualified candidate at 8aedcdd6cb448d77f48daf88a4ca855aaaed2819 (214 cases).

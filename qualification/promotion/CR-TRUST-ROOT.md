# CR · Trust-root promotion (expected old a6d2de9df3f0846f2cffe10011d724a1cd7192f3)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch (R9 · exact set 216 -> 217)

1. New product candidate `3abad76cf3080e9a723071604adbe586f98919d5` (vN+25) adds
   `documents_for()` to `src/pa_ases/profiles.py`: documentation grows with risk
   (lite -> standard -> assured), a small tool is never forced to carry the
   ontology/ADR/evidence set, and an undefined profile still raises
   `SCHEMA_UNSUPPORTED` instead of downgrading.
2. The trusted harness gains `SRC05:T13` (THIN and `PRODUCT_THIN` both 217): the three
   levels must be strictly increasing document sets, ontology only appears at the
   assured level, an unknown profile is rejected, and a small slice still runs.
3. `qualification/product/observed.json` gains the observed record from the trusted
   harness, re-adjudicated by the runner (`verify_product_subject`: ok, 219 checks).
4. No change to the other 216 expectations, the frozen table, the spec, the fixtures or
   the metamorphic negatives.

## Mechanism

verify manifest + evidence files + CR digest -> legal fast-forward (a6d2de9 is an
ancestor of the target) -> disable ruleset 28907936 -> push -> restore the ruleset in
`finally` -> authoritative readback -> dispatch `ambp-qualify` -> every job must be
success -> verify RESULT-MANIFEST (verdict, candidate, 219 checks, required checks,
trace integrity, 8 negatives) -> receipt.

## Rollback

Restore `trust-root` to a6d2de9df3f0846f2cffe10011d724a1cd7192f3 and keep the
qualified candidate at 6fa308c810647eb5a1a18de7c0ac3ed2ad4a444f (216 cases).

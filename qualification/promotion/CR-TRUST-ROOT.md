# CR · Trust-root promotion (expected old 1a1a090a4b56ca3d341b7598b85305f2141713cf)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch (R12 · exact set 220 -> 221)

1. New product candidate `22aa32e86e81b3c35eb27b5b121a3dc93d60f582` (vN+28) adds
   `verify_install()` to `src/pa_ases/deliver.py`: re-adjudicate an installed tree
   against its own manifest (manifest digest plus every member digest) and report the
   actual version.
2. The trusted harness gains `CTRL01:PB-G06` (THIN and `PRODUCT_THIN` both 221): build
   and install report the version; the installed copy imports and reports the same
   version; a corrupted member is detected as `FILE_DIGEST`; rollback restores the
   previous version and it imports again; reinstalling repairs the tree.
3. `qualification/product/observed.json` gains the observed record from the trusted
   harness, re-adjudicated by the runner (`verify_product_subject`: ok, 223 checks).
4. No change to the other 220 expectations, the frozen table, the spec, the fixtures or
   the metamorphic negatives.

## Mechanism

verify manifest + evidence files + CR digest -> legal fast-forward (1a1a090 is an
ancestor of the target) -> disable ruleset 28907936 -> push -> restore the ruleset in
`finally` -> authoritative readback -> dispatch the trusted workflow at `trust-root`
-> every job must be success -> verify RESULT-MANIFEST (verdict, candidate, 223
checks, required checks, trace integrity, 8 negatives) -> receipt.

## Rollback

Restore `trust-root` to 1a1a090a4b56ca3d341b7598b85305f2141713cf and keep the
qualified candidate at 1e67c1995a615aa7b24f9ea88691a0c5a0f40979 (220 cases).

# CR · Trust-root promotion (expected old 5e4d36868c4337ea66540d9c94f11fb30e8249fd)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch
- Acceptance 212 -> 214: `SRC05:G2` and `CTRL01:BX06` executed as a clean-room
  copy (version + full chain in the copy, copy tree unchanged, bytecode disabled).
- Evidence binding refreshed with the hardened-verifier verdict and 77-case
  adjudication.

## Mechanism
verify manifest + evidence files -> legal fast-forward -> disable ruleset -> push ->
restore ruleset in `finally` -> readback -> dispatch -> verify jobs and result manifest.

## Rollback
Restore `trust-root` to 5e4d36868c4337ea66540d9c94f11fb30e8249fd.

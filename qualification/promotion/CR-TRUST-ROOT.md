# CR · Trust-root promotion (expected old d637d99628832ebed0a8cab83f65e543aa8c0e53)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch
- Product: `admission.check_plugin` enforces file locks (sha256), dependency
  allowlist, prompt-injection scan and suspicious-script scan.
- Acceptance 211 -> 212: `SRC05:T14` (lock/injection/unapproved-dependency refusal).
- Evidence binding refreshed.

## Mechanism
verify manifest + evidence files -> legal fast-forward -> disable ruleset -> push ->
restore ruleset in `finally` -> readback -> dispatch -> verify result manifest.

## Rollback
Restore `trust-root` to d637d99628832ebed0a8cab83f65e543aa8c0e53.

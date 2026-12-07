# CR · Trust-root promotion (expected old 4acf97adcd1056fb459d531ba570be14e0bbc031)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch
- Product-subject acceptance 203 -> 205: forged-PASS refusal and denominator-shrink
  refusal (291 expected vs 290 supplied).
- Evidence binding updated: latest formal verdict, promotion receipts, B7 closing
  package and the 86-case adjudication under `qualification/evidence/`.

## Mechanism
verify manifest + evidence files -> legal fast-forward -> disable ruleset -> push ->
restore ruleset in `finally` -> readback -> dispatch -> verify result manifest.

## Rollback
Restore `trust-root` to 4acf97adcd1056fb459d531ba570be14e0bbc031.

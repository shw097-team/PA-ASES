# CR · Trust-root promotion (expected old 4044d54b06ce1cc7c885d0091b12e120f9a38a9a)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch
- Product-subject acceptance 200 -> 203: review scope check, asset-change
  invalidation, chained intent trace.
- Product: `assure-consume --expect-scope`.
- Evidence binding: the promotion manifest now pins the hashes of the formal
  200-case verdict, its promotion receipt, the B7 closing package and the 91-case
  adjudication, all committed under `qualification/evidence/`.

## Mechanism
verify manifest + evidence files -> legal fast-forward -> disable ruleset -> push ->
restore ruleset in `finally` -> readback -> dispatch -> verify result manifest.

## Rollback
Restore `trust-root` to 4044d54b06ce1cc7c885d0091b12e120f9a38a9a.

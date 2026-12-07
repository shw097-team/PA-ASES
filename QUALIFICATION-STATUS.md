# Qualification status

- Repository: `shw097-team/PA-ASES` (public).
- Trust root: `refs/heads/trust-root`, protected by ruleset `28907936` (restrict updates, restrict deletions, block force pushes) with an **empty bypass list**.
- Environment: `qualification` accepts deployments only from `trust-root`; no required reviewers.
- Run: **47748606029** (workflow_dispatch, ref `trust-root`, success).
- Receipt SHA-256: `58a0ccde41a953de74cc542f8b8dcdb0f14673c606add437fc7b7824a6d00cb7`.
- Attestation: readback 200; DSSE signature verified with the leaf certificate; certificate carries `environment:qualification` and the workflow ref `@refs/heads/trust-root`.
- Freeze: **B2 FROZEN (ATTESTED_STRUCTURAL)** — see `qualification/FREEZE.json`.

## Maker isolation (measured)

| Action | Result |
|---|---|
| push branch / commit | ALLOWED |
| update `trust-root` | DENIED 422 (Cannot update this protected ref) |
| delete `trust-root` | DENIED 422 (Cannot delete this branch) |
| edit workflow file | DENIED 403 |
| create ruleset / change environment | DENIED 403 |
| dispatch workflow / delete run | DENIED 403 (Actions is read-only) |

A user-level bypass was tried first and proved unsafe: because the Maker token belongs to the same user, it inherited the bypass. The list was emptied and the tests repeated.

## Not claimed

All 291 cases remain `NOT_EXECUTED`; `product_claim` is `null`; B3–B7 have not started.

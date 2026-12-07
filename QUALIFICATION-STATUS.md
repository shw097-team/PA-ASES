# Qualification status

- Repository: `shw097-team/PA-ASES` (public).
- Trust root: `refs/heads/trust-root`, ruleset `28907936` (restrict updates/deletions, block force pushes), **empty bypass list**.
- Trigger: Maker sends `repository_dispatch` (`ambp-qualify`) with contents-write only; the executed workflow is the reusable one pinned on `trust-root`, so the attestation identity is `@refs/heads/trust-root`.
- Run: **47759314085** (repository_dispatch, success).
- Receipt SHA-256: `6b58b075e856df27746fb74dbe6482438a140631a36c8e251e7417701ba06106`.
- Verification: DSSE signature OK; certificate chain to the Fulcio v1 root OK; Rekor SET and checkpoint OK. Known platform defect: Rekor inclusion proof index does not match the entry index, so Merkle inclusion cannot be positively verified from the response.
- Freeze: **B2 FROZEN (ATTESTED_STRUCTURAL)** — see `qualification/FREEZE.json`.

## Maker isolation (measured)

| Action | Result |
|---|---|
| push branch / commit | ALLOWED |
| update / delete `trust-root` | DENIED 422 |
| edit workflow / ruleset / environment | DENIED 403 |
| delete workflow run | DENIED 403 |
| repository_dispatch | ALLOWED (starts the pinned trust-root workflow) |

All 291 cases remain `NOT_EXECUTED`; `product_claim` is `null`; B3–B7 have not started.

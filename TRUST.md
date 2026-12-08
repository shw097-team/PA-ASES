# Trust boundary

- Trust root: `refs/heads/trust-root`, ruleset `28907936` — restrict updates, restrict deletions, block force pushes, **empty bypass list**.
- Environment: `qualification` deploys only from `trust-root`; required reviewers 0; administrators may bypass environment protection (Owner only).
- The Maker identity is a fine-grained token with Contents/PR write and **Actions read-only**; it cannot edit workflows, rulesets or environments.
- Measured: Maker update/delete of `trust-root` -> 422; workflow/ruleset/environment changes -> 403; dispatch or run deletion -> 403.
- Trust evidence is the platform attestation certificate (environment binding + workflow ref) and a DSSE signature verified against the leaf key — never flags inside the workflow or receipt.
- A user-level bypass was tried and rejected: the Maker token belongs to the same user and inherited it.
- Any missing attestation, digest mismatch or unreadable readback is a HOLD.

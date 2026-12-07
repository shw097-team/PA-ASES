# Trust boundary

- Maker pushes and opens pull requests with a restricted credential and can read public results.
- Protection: `main` ruleset `28904758` (no deletion, no force-push, pull request required, empty bypass) and `qualification` environment `29804955229` (deployments from `main` only).
- The trusted workflow lives on `main`; candidate files are input data only, materialized with `git archive` and never executed.
- The restricted Maker credential has no administration, environment, or ruleset permission; admin endpoints return `403`.
- There is no second human. The Owner is the only human principal; everyday runs need no approval click, and the environment is bound to `main` by policy.
- Trust evidence is the **platform attestation certificate** (`actions/attest-build-provenance`), which binds the receipt digest to the workflow ref, commit, event, runner environment, and `environment:qualification`.
- Receipt flags such as `trust_state`/`protected_context` are produced inside the tested workflow and are not trust evidence; a candidate cannot assert its own protection.
- Any missing attestation, digest mismatch, or unreadable readback is a HOLD — never a PASS.

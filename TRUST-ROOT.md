# Trust root

`refs/heads/trust-root` is the protected reference that carries the trusted qualification
workflow, exact set, oracle, fixtures, runner and synthetic calibration. Qualification runs
from this ref, inside the `qualification` environment.

## Protection

- Repository ruleset restricts deletion, force-push and updates of this branch.
- The bypass list contains only the Owner account; the Maker identity cannot push, merge
  into, or delete this branch, and cannot change the ruleset or the environment.
- The `qualification` environment accepts deployments only from `trust-root`.
- The Maker token has no `Workflows` permission, so it cannot edit workflow files
  on any branch.

## What it proves

A valid attestation means: this receipt digest was produced by the workflow file at this
commit of `trust-root`, inside `environment: qualification`, on a GitHub-hosted runner.
Candidate content is untrusted input; it can only be evaluated, never trusted.

## How to verify

```bash
gh attestation verify qualification/receipts/<run_id>.json --repo shw097-team/PA-ASES
```

or `GET /repos/shw097-team/PA-ASES/attestations/sha256:<receipt sha256>` and check the
certificate SAN for `environment:qualification` and `refs/heads/trust-root`.

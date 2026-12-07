# Trust boundary

- Maker may push/PR via a restricted credential and read public results.
- **Current state: `PROTECTION_PENDING`.** Bootstrap token lacks administration/environment scopes; ruleset and `qualification` environment are not yet provisioned. Do not claim protected status.
- Once provisioned, the trusted workflow should live on `main`; rulesets should block deletion/force-push and require PRs.
- The workflow invokes `b2/runner/protected_qualify.py` from `main`; candidate files are input data only.
- Environment approval is performed by the Owner; no second human is required.
- A protected artifact must record candidate SHA, run ID/attempt, runner/Oracle/exact-set digests, scope and verdict.
- No secrets are available to the workflow; public content only.

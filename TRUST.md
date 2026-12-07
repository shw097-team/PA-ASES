# Trust boundary

- Maker may push/PR via a restricted credential and read public results.
- The trusted qualification workflow lives on `main`; rulesets block deletion/force-push and require PRs.
- The workflow invokes `b2/runner/protected_qualify.py` from `main`; candidate files are input data only.
- Required environment approval is performed by the Owner; no second human is required.
- The protected artifact records candidate SHA, run ID/attempt, runner/Oracle/exact-set digests, scope and verdict.
- No secrets are available to the workflow; public content only.

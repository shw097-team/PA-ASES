# PA-ASES public engineering baseline

This repository contains only public engineering material for the PA-ASES AMBP design and synthetic qualification harness. It does not contain private sources, personal data, secrets, holdouts, product code, or a claim of product qualification.

## Contents

- `openspec/` — canonical AMBP requirements/design/tasks candidate.
- `acceptance/cases.tsv` — public case/expected index (derived).
- `b2/` — exact set, candidate oracle, fixture plan, synthetic known-good/bad, structural runner.
- `.github/workflows/qualification.yml` — trusted GitHub-hosted qualification workflow.

## Protected workflow

The workflow runs from the default branch, treats the candidate commit as data, and invokes the trusted runner from the default branch. It does not execute candidate-provided scripts, use secrets, or run in `pull_request_target`/privileged `workflow_run` context. The environment requires Owner approval; the artifact is a protected receipt, not a product PASS.

`b2/b2-freeze.json` is `PUBLIC_CANDIDATE_UNTRUSTED` until a protected receipt is bound. Do not change it to FROZEN based on local self-check.

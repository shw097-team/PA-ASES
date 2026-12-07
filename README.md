# PA-ASES public engineering baseline

This repository contains only public engineering material for the PA-ASES AMBP design and synthetic qualification harness. It does not contain private sources, personal data, secrets, holdouts, product code, or a claim of product qualification.

## Contents

- `openspec/` — canonical AMBP requirements/design/tasks candidate.
- `acceptance/cases.tsv` — public case/expected index (derived).
- `b2/` — exact set, candidate oracle, fixture plan, synthetic known-good/bad, structural runner.
- `qualification/` — the attested freeze record and per-run receipts.
- `.github/workflows/qualification.yml` — trusted GitHub-hosted qualification workflow.

## Protected workflow

The workflow runs from the default branch, treats the candidate commit as data only (`git archive`), and invokes the trusted runner from the default branch. It does not execute candidate-provided scripts, uses no secrets, and never runs in `pull_request_target`/privileged `workflow_run` context.

The `main` ruleset blocks deletion and force-push and requires a pull request; the `qualification` environment deploys only from `main`. Runs are attested with `actions/attest-build-provenance`, so the receipt is bound to the environment and workflow ref by the platform itself.

## Freeze state

`qualification/FREEZE.json` is the external freeze authority and records `B2_FROZEN_ATTESTED_STRUCTURAL` for run `47739564906`. `b2/manifest.json` deliberately stays `PUBLIC_CANDIDATE_UNTRUSTED`: a candidate never self-declares trust. Do not change candidate files to claim FROZEN; the freeze lives in the attested record.

This is a **structural** baseline, not a product qualification. All 291 cases remain `NOT_EXECUTED`.

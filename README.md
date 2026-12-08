# PA-ASES public engineering baseline

This repository contains only public engineering material for the PA-ASES AMBP design and synthetic qualification harness. It does not contain private sources, personal data, secrets, holdouts, product code, or a claim of product qualification.

## Contents

- `openspec/` — canonical AMBP requirements/design/tasks candidate.
- `acceptance/cases.tsv` — public case/expected index (derived).
- `b2/` — exact set, candidate oracle, fixture plan, synthetic known-good/bad, structural runner.
- `qualification/` — the attested freeze record and per-run receipts.
- `.github/workflows/qualification.yml` — trusted GitHub-hosted qualification workflow (authoritative copy lives on `trust-root`).

## Trust root

Qualification runs from `refs/heads/trust-root`, protected by a ruleset with an empty bypass list, inside the `qualification` environment. The workflow is pinned to commit SHAs, validates the candidate SHA before use, and separates evaluation from attestation.

## Freeze state

`qualification/FREEZE.json` records **B2 FROZEN (ATTESTED_STRUCTURAL)** for run `47748606029`. `b2/manifest.json` deliberately stays `PUBLIC_CANDIDATE_UNTRUSTED`: a candidate never self-declares trust.

This is a **structural** baseline, not a product qualification. All 291 cases remain `NOT_EXECUTED`.

# Qualification

This directory is the external freeze authority for the B2 acceptance baseline.

- `FREEZE.json` — the attested freeze record (run, commit, environment binding, frozen input digests).
- `receipts/<run_id>.json` — the receipt emitted by the protected workflow for that run.

The candidate's own `b2/manifest.json` stays `PUBLIC_CANDIDATE_UNTRUSTED` on purpose: a candidate never self-declares trust. Read the freeze state here, and verify it against the GitHub attestation for `receipts/<run_id>.json`.

Verify the attestation:

```bash
gh attestation verify qualification/receipts/47739564906.json --repo shw097-team/PA-ASES
```

or `GET /repos/shw097-team/PA-ASES/attestations/sha256:<receipt sha256>`.

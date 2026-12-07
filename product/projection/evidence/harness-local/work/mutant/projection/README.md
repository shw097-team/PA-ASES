# PA-ASES · session projection (2026-12-07)

This folder is the public projection of one construction session: the product code,
the local acceptance suites, the raw evidence and the orchestration scripts.

## What is here
- `src/`, `core/`, `packages/`, `scripts/`, `tests/`: the product and Portable Core.
- `delivery/`: Chinese entry, user guide, acceptance and closure reports, rollback, CR.
- `projection/evidence/`: raw receipts, per-case raw files, candidate manifest, gap matrix.
- `projection/session/`: the PowerShell/Python scripts used to run the session.

## Verify
```
python -m pytest tests -q
python -m pa_ases chain --root <out> --sources sources.json
python -m pa_ases poc0-accept --root <out> --oracle <oracle.json>
```

## Honest status
All results are `TEST_ENV_ONLY`: the protected trust-root qualification still has no
product-subject job, so no formal product verdict exists. See
`delivery/KNOWN-LIMITATIONS.md` and `projection/evidence/GAP-MATRIX.json`.

Credentials are not included. `MANIFEST.json` records a SHA256 for every file.

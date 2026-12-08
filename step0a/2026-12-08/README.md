# PA-ASES STEP 0A repair deliverables · 2026-12-08

Status: **PROPOSED** — not adopted; AMBP candidate is not active; product is not qualified.

Base:

- AMBP `2026.12.05-local.4`, canonical spec `7e6478148e22c85668b54757c127175940950e3c7b4f5121fd4e7a9af42bf15c`
- construction control pack `2026.12.08-r2` (being replaced by `r2.1` candidate)

Contents:

- `control-pack/` — full replacement control pack `r2.1`, unique GOAL, continuation thin prompt
- `ambp/` — A01–A08 design/contract candidate files, candidate CR, delta manifest, unified diff
- `ADOPTION-SUMMARY.md` — adoption/verification summary, exact hashes, HOLDs, rollback
- `W0-HANDOFF.md` / `ACTION-REQUIRED-public-push.md` / `VERIFICATION.json` — W0 takeover, push hold, machine-readable evidence
- `PUBLIC-PUSH-STATUS.md` — public push and readback status

This public projection is sanitized: local credential paths are replaced with
`<R>` / `<LOCAL-CREDENTIAL-STORE>`. The exact private originals remain in the
PA-ASES workspace. No token, secret, holdout, private artifact bytes or
`ADJUDICATION-BINDINGS-R24.json` is included.

Verification performed in STEP 0A: source hashes; 27 REQ / 156 scenarios /
291 cases / 291 bindings / 12 slices; OpenSpec 2.0.0 `validate --strict` PASS
on local.4 and the candidate `design.md`; `b2/manifest.json` 51/52 members
matching; no product test executed.

Do not treat this repository projection as product qualification or delivery.

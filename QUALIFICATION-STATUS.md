# Qualification status

- Trust root: `refs/heads/trust-root` (ruleset `28907936`, empty bypass).
- Trigger: Maker `repository_dispatch`; executed workflow pinned on `trust-root`.
- Run: **47762244680** (success).
- Attested subject: `RESULT-MANIFEST.json` (sha256 `d16dfca99b3c75d42252b4219106495d8b05333371c549cdcad0204b2a72e556`).
- The entry executes: baseline verification, four metamorphic negatives, the structural runner, a real good/bad behaviour probe (9 cases) and the extended calibration (13/13).
- Verification: DSSE + Fulcio chain + Rekor SET + checkpoint OK. Known platform defect: Rekor inclusion proof index differs from the entry index.
- Freeze: **B2 FROZEN (ATTESTED_STRUCTURAL)**.

All 291 cases remain `NOT_EXECUTED`; `product_claim` is `null`; B3–B7 have not started.

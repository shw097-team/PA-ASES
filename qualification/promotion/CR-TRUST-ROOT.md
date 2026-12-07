# CR · Trust-root promotion (expected old 2695eb896ccf010c77ca8e980302619e8587eae0)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch
- Protected trace-integrity check: 291 unique case ids, non-empty expected text,
  and every link/phase row resolving to a frozen case id. A failure blocks the verdict.
- The trusted qualification workflow hash is recorded in the receipt and manifest.
- `required_checks` gains `trace_integrity` (now seven checks).

## Mechanism
verify manifest + evidence files + candidate spec + trace -> legal fast-forward ->
disable ruleset -> push -> restore ruleset in `finally` -> readback -> dispatch ->
verify jobs and result manifest.

## Rollback
Restore `trust-root` to 2695eb896ccf010c77ca8e980302619e8587eae0.

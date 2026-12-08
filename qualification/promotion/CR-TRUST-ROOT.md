# CR · Trust-root promotion (expected old e3523629514d0d958c31fb875e1f04e669b50437)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch (R14 · AC-018 realignment to AMBP 04.6; exact set stays 222)

1. New product candidate `62bdca1ec814d63e4eb716f8d488d72ab60ca153` (vN+30) rewrites
   `src/pa_ases/bench.py` to record exactly the twelve AMBP comparison metrics:
   outcome_success_rate, false_completion_rate, intent_drift, first_pass_acceptance,
   self_repair_success, human_interventions, context_recovery, regression_rate,
   execution_cost, wall_clock_duration, integration_overhead, evidence_completeness.
   `regression_rate` has no baseline in this trial, so it is `null` and listed in
   `not_measured`; `evidence_completeness` is computed from the measured fraction.
2. The harness case `SRC05:AC-018` now asserts the exact twelve names, the three
   families, determinism via context_recovery, the NOT_MEASURED regression_rate,
   evidence_completeness 0.909091 and the mismatched-seed NOT_MEASURED verdict.
3. `qualification/product/observed.json` is updated with the realigned observed record
   (runner re-adjudication: ok, 224 checks).
4. No change to the other 221 expectations, the exact set (222), the spec, the fixtures
   or the metamorphic negatives.

## Mechanism

verify manifest + evidence files + CR digest -> legal fast-forward (e352362 is an
ancestor of the target) -> disable ruleset 28907936 -> push -> restore the ruleset in
`finally` -> authoritative readback -> dispatch the trusted workflow at `trust-root`
-> every job must be success -> verify RESULT-MANIFEST (222 cases, 224 checks) ->
guard -> receipt.

## Rollback

Restore `trust-root` to e3523629514d0d958c31fb875e1f04e669b50437 and keep the
qualified candidate at 5ea515463f2015ffa433809d59f5544d0696005c (222 cases, old metric set).

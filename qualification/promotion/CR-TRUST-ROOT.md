# CR · Trust-root promotion (expected old ead6f802d1198294fca76a2cb54f88726d0bac2a)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch (R13 · exact set 221 -> 222 + promotion hardening)

1. New product candidate `5ea515463f2015ffa433809d59f5544d0696005c` (vN+29) adds
   `check_aggregate()` to `src/pa_ases/assure.py`: every required check must bind an
   exact SHA and a source into an aggregate digest; any missing binding is a HOLD, an
   empty set is a HOLD.
2. The trusted harness gains `SRC04:T29` (THIN and `PRODUCT_THIN` both 222): a complete
   set passes with a stable 64-hex aggregate; a missing SHA, a missing source and an
   empty set each HOLD with the exact missing entry.
3. Promotion hardening (AUDIT-PROMOTION-PRIVILEGE F3/F4/F5):
   - `b2/promotion/promote.py` requires `PAASES_ALLOW_BOOTSTRAP=1` for non-trust-root
     entries, rejects a run that is not a new `qualification-trigger` dispatch, and
     performs a post-run authoritative readback;
   - `b2/promotion/guard.py` re-checks ruleset state, remote SHA and (optionally) the
     bound run, writing `GUARD.json`.
4. Bind `AUDIT-PROMOTION-PRIVILEGE.json` and `JQ-5D.json/md` into the protected tree.
5. No change to the other 221 expectations, the frozen table, the spec, the fixtures or
   the metamorphic negatives.

## Mechanism

verify manifest + evidence files + CR digest -> legal fast-forward (ead6f80 is an
ancestor of the target) -> disable ruleset 28907936 -> push -> restore the ruleset in
`finally` -> authoritative readback -> dispatch the trusted workflow at `trust-root`
-> every job must be success -> verify RESULT-MANIFEST (222 cases, 224 checks) ->
guard -> receipt.

## Rollback

Restore `trust-root` to ead6f802d1198294fca76a2cb54f88726d0bac2a and keep the
qualified candidate at 22aa32e86e81b3c35eb27b5b121a3dc93d60f582 (221 cases).

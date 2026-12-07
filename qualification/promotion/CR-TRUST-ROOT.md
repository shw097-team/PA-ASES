# CR · Trust-root promotion (expected old 8be7e81d65e436137cb60dc65a1ca2c98e751bbe)

This change request is a fast-forward of the protected `trust-root` branch.

## Batch
- Product: single-controller guard (`controller.py`) and fenced document parser
  (`docparse.py`, JSON/TSV/TOML plus a documented minimal YAML subset).
- Product-subject acceptance 208 -> 210: `SRC05:T11` (dual-controller refusal) and
  `SRC05:T21` (one Markdown file, four fence languages, stable/deterministic manifest).
- Evidence binding refreshed (latest formal verdict, promotion receipts, B7 package,
  81-case adjudication with only one unresolved item).

## Mechanism
verify manifest + evidence files -> legal fast-forward -> disable ruleset -> push ->
restore ruleset in `finally` -> readback -> dispatch -> verify result manifest.

## Rollback
Restore `trust-root` to 8be7e81d65e436137cb60dc65a1ca2c98e751bbe.

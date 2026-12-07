# 剩餘 96 案裁定（R8）

本檔逐案裁定剩餘責任；不是 PASS。`EVIDENCE_AVAILABLE` 表示已有可用證據但尚未完成正式裁決。

## AGGREGATE_PENDING（2）

- `SRC05:G3` — depends on remaining domain cases（證據：195/291 executed）
- `SRC05:G8` — depends on all gates and zero blocking CR（證據：—）

## EVIDENCE_AVAILABLE（31）

- `SRC05:G2` — formal gate adjudication pending（證據：B4 clean rebuild (pytest+chain)）
- `SRC05:T12` — README-declared completion not modelled（證據：changed expected rejected (AC-012/T15)）
- `SRC06:G-BASELINE` — formal gate adjudication pending（證據：single-writer/AC06）
- `SRC06:G-INDEPENDENCE` — fresh independent review pending（證據：trust-root verifier + protected run）
- `SRC06:G-EVIDENCE` — open findings closure pending（證據：manifest bindings + raw）
- `SRC06:G-RECOVERY` — formal gate adjudication pending（證據：AC12/T09）
- `SRC06:G-UX` — owner walkthrough not witnessed（證據：T14/AC17 docs+serve）
- `SRC06:T-SOURCE` — formal adjudication pending（證據：missing attachment HOLD (T02)）
- `SRC06:T-WRITER` — co-change negative pending（證據：PathGuard/digest rejection）
- `SRC06:T-REVIEW` — supersession authority not modelled（證據：consume rejections (T15)）
- `SRC06:T-DENY` — host-level publish denial not exercised（證據：path/network/secret denial）
- `SRC06:T-INDEP` — independent principal evidence session-level（證據：trust-root separation）
- `SRC06:T-ASSET` — asset invalidation matrix not enumerated（證據：revise affected_cases (AC14)）
- `SRC06:T-RECOVERY` — formal adjudication pending（證據：AC12/T15/T09）
- `SRC06:T-UX` — owner walkthrough pending（證據：T14/AC17）
- `CTRL01:PB-G07` — formal adjudication pending（證據：AC06 single writer）
- `CTRL01:BX01` — formal gate adjudication pending（證據：formal 86 PASS）
- `CTRL01:BX02` — formal adjudication pending（證據：vN->vN+1 selfhost）
- `CTRL01:BX04` — adjudication pending（證據：core manifest/pins）
- `CTRL01:BX05` — adjudication pending（證據：bx-check BX05）
- `CTRL01:BX06` — adjudication pending（證據：clean rebuild）
- `CTRL01:BX08` — adjudication pending（證據：T-NEG/AC12）
- `CTRL01:BX09` — adjudication pending（證據：P0-50/T22）
- `CTRL01:BX10` — adjudication pending（證據：clean rebuild + seam）
- `CTRL01:G02` — formal adjudication pending（證據：single writer/frozen set）
- `CTRL01:AC03` — formal host readback pending（證據：CHAT-WORK-INSTALL.json）
- `CTRL01:AC09` — RCA narrative pending（證據：SRC06:T-NEG）
- `CTRL01:PB-N03` — formal adjudication pending（證據：invalid role rejected (AC01)）
- `CTRL01:PB-N06` — formal adjudication pending（證據：HOLD not executable (T02)）
- `CTRL01:PB-N07` — formal adjudication pending（證據：forged PASS rejected (T-RAW)）
- `CTRL01:PB-N08` — formal adjudication pending（證據：T-RERUN/T23）

## EXCLUDED_SCOPE（2）

- `SRC06:G-LIVE` — live trading is outside the frozen scope（證據：—）
- `SRC06:T-Q-PAPER` — paper credentials/market data outside scope（證據：—）

## EXECUTED_ELSEWHERE（5）

- `SRC06:G-QUANT` — responsibility covered by executed aggregate（證據：T19 aggregate）
- `SRC06:G-SEM` — responsibility covered by executed aggregate（證據：T20 aggregate）
- `SRC06:G-CROSS` — responsibility covered by executed case（證據：SRC06:T-CROSS）
- `SRC06:G-OPS` — responsibility covered by executed case（證據：SRC06:T-OPS）
- `CTRL01:AC07` — responsibility covered by executed E2E（證據：SRC06:T-E2E）

## HOST_REQUIRED（6）

- `SRC05:T10` — native vs admitted skill comparison needs live hosts（證據：—）
- `SRC06:T-SURFACE` — per-host install/invoke/uninstall needs live hosts（證據：—）
- `CTRL01:PB-G04` — Work/Chat capability probe needs live hosts（證據：probe）
- `CTRL01:G03` — per-host private install/trigger（證據：—）
- `CTRL01:G06` — private install on same candidate（證據：—）
- `CTRL01:AC04` — per-host trigger needs live hosts（證據：—）

## HUMAN_REQUIRED（18）

- `SRC04:T07` — owner intervention count is not instrumented; needs a measured run（證據：—）
- `SRC04:T22` — open-finding closure is an independent review act（證據：—）
- `SRC04:T27` — comparison metrics not measured in this scope（證據：—）
- `SRC04:T28` — soft metrics are NOT_MEASURED（證據：—）
- `SRC05:T08` — diagnosis-change policy is procedural（證據：—）
- `SRC06:G-PROVIDER` — provider locks/rights parity not adjudicated（證據：LICENSE/NOTICE）
- `SRC06:G-PILOTS` — legacy pilot mapping is an evidence audit（證據：—）
- `SRC06:G-RELEASE` — JQ five-dimension conjunction requires closed review（證據：—）
- `SRC06:T-JQ` — JQ conjunction is a review act（證據：—）
- `SRC06:T-PIN` — provider locks/rights not adjudicated（證據：—）
- `SRC06:T-LEGACY` — legacy ID mapping audit（證據：—）
- `SRC06:T-PILOTS` — legacy pilot receipts（證據：—）
- `CTRL01:PB-G01` — 11-MD byte/version audit is a review act（證據：bundle files）
- `CTRL01:PB-G03` — disposition of EP/D/ADR/CR is document review（證據：—）
- `CTRL01:PB-G05` — version/license/dependency provenance audit（證據：—）
- `CTRL01:G01` — independent intent review（證據：—）
- `CTRL01:G05` — independent trust domain/JQ（證據：—）
- `CTRL01:G07` — matched A/B measurement（證據：—）

## PARTIAL_EVIDENCE（29）

- `SRC04:T19` — freshness/expiry re-verification not exposed（證據：assure.consume exact/refs; no CLI max_age）
- `SRC04:T20` — negative co-change-of-oracle test not executed（證據：trust-root branch + protected verifier）
- `SRC04:T21` — trusted producer chain not independently adjudicated（證據：manifest scope/subject bindings）
- `SRC04:T29` — aggregate SHA/source adjudication not performed（證據：workflow required checks）
- `SRC05:AC-018` — two-PoC comparison and twelve metrics not recorded（證據：PoC0+Poc1+Poc2）
- `SRC05:G0` — two-independent-support matrix incomplete（證據：probe VERIFIED_LOCAL）
- `SRC05:G1` — REQ->AC->VER chain not fully adjudicated（證據：291 tables, AC-020 zero dangling）
- `SRC05:G4` — incremental benefit/cost not measured（證據：single current pointer; skill manifests）
- `SRC05:GQ` — paper/live evidence out of scope（證據：Q01-Q12 executed）
- `SRC05:GS` — identity/ontology/policy/restore covered; formal adjudication pending（證據：S01-S11 executed）
- `SRC05:T13` — risk-scaled documentation not implemented（證據：small-task path (T25)）
- `SRC05:T14` — lock/dependency admission not implemented（證據：path/secret denial (AC-014)）
- `SRC05:T16` — skip/cancel/needs-fail semantics not exercised（證據：required checks in workflow）
- `SRC05:T17` — admin-bypass probe not run（證據：trusted verifier blocks tamper）
- `SRC06:G-INTENT` — independent RDR review not performed（證據：discovery trace (AC01/T01)）
- `SRC06:G-HOST` — per-host install/trigger evidence is session-level（證據：probe T06/AC-003）
- `SRC06:G-VERIFY` — 195-case formal run pending promotion（證據：formal 86/88 run）
- `SRC06:T-TRACE` — multi-round exception trace partially covered（證據：AC01/T01）
- `SRC06:T-ROUTE` — profile selection not implemented（證據：micro path (T25)）
- `SRC06:T-CI` — cancel/skip/fake-check scenarios not exercised（證據：dispatch runs）
- `CTRL01:PB-G02` — reviewer independent reverse-check pending（證據：AC01 trace）
- `CTRL01:PB-G06` — native artifact roundtrip pending（證據：T14/AC16）
- `CTRL01:PB-G08` — A0-A6/profile boundary audit pending（證據：four packs/AC01）
- `CTRL01:PB-G09` — target preflight pending promotion（證據：manifest/frozen exact set）
- `CTRL01:PB-G10` — environment/authority audited at promotion（證據：raw refs/bindings）
- `CTRL01:BX03` — vN+1 protected run for this batch pending（證據：protected runs）
- `CTRL01:BX07` — re-install readback pending（證據：Chat/Work install evidence）
- `CTRL01:G04` — eight-self narrative pending（證據：concurrency (AC08)）
- `CTRL01:G10` — full grant/run binding at promotion（證據：manifest bindings）

## UNRESOLVED（3）

- `SRC05:T11` — dual-controller refusal is not implemented as a product check（證據：—）
- `SRC05:T18` — eval provider unavailability not modelled（證據：—）
- `SRC05:T21` — fenced document parser is not part of the product（證據：—）

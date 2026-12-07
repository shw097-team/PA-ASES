# 剩餘 83 案裁定（R8）

本檔逐案裁定剩餘責任；不是 PASS。`EXECUTED_ELSEWHERE` 表示責任已由列出的已執行案例/正式 run 覆蓋。

## AGGREGATE_PENDING（2）

- `SRC05:G3` — depends on remaining domain cases（證據：195/291 executed）
- `SRC05:G8` — depends on all gates and zero blocking CR（證據：—）

## EVIDENCE_AVAILABLE（11）

- `SRC05:G2` — formal gate adjudication pending（證據：B4 clean rebuild (pytest+chain)）
- `SRC06:G-INDEPENDENCE` — fresh independent review pending（證據：trust-root verifier + protected run）
- `SRC06:G-EVIDENCE` — open findings closure pending（證據：manifest bindings + raw）
- `SRC06:G-UX` — owner walkthrough not witnessed（證據：T14/AC17 docs+serve）
- `SRC06:T-WRITER` — co-change negative pending（證據：PathGuard/digest rejection）
- `SRC06:T-DENY` — host-level publish denial not exercised（證據：path/network/secret denial）
- `SRC06:T-INDEP` — independent principal evidence session-level（證據：trust-root separation）
- `SRC06:T-UX` — owner walkthrough pending（證據：T14/AC17）
- `CTRL01:BX06` — adjudication pending（證據：clean rebuild）
- `CTRL01:AC03` — formal host readback pending（證據：CHAT-WORK-INSTALL.json）
- `CTRL01:AC09` — RCA narrative pending（證據：SRC06:T-NEG）

## EXCLUDED_SCOPE（2）

- `SRC06:G-LIVE` — live trading is outside the frozen scope（證據：—）
- `SRC06:T-Q-PAPER` — paper credentials/market data outside scope（證據：—）

## EXECUTED_ELSEWHERE（19）

- `SRC06:G-BASELINE` — single writer and frozen set covered（證據：CTRL01:AC06）
- `SRC06:G-VERIFY` — responsibility covered by the formal protected run（證據：run 47869380839 (208 cases, 210 checks)）
- `SRC06:G-RECOVERY` — checkpoint recovery and failed-history retention covered（證據：CTRL01:AC12 / SRC05:T09 / SRC06:T-RERUN）
- `SRC06:G-QUANT` — responsibility covered by executed aggregate（證據：T19 aggregate）
- `SRC06:G-SEM` — responsibility covered by executed aggregate（證據：T20 aggregate）
- `SRC06:G-CROSS` — responsibility covered by executed case（證據：SRC06:T-CROSS）
- `SRC06:G-OPS` — responsibility covered by executed case（證據：SRC06:T-OPS）
- `SRC06:T-SOURCE` — missing evidence held, not promoted（證據：SRC04:T02 / SRC05:AC-019）
- `SRC06:T-RECOVERY` — resume, quota stop and reconcile covered（證據：CTRL01:AC12 / SRC04:T15 / SRC06:T-RERUN）
- `CTRL01:PB-G07` — one writer/controller/state covered（證據：CTRL01:AC06）
- `CTRL01:PB-G09` — target preflight and frozen state covered（證據：PROMOTION-RECEIPT-208 / manifest preflight）
- `CTRL01:PB-G10` — authority and raw bindings covered（證據：PROMOTION-RECEIPT-208 / RESULT-MANIFEST）
- `CTRL01:BX01` — scoped qualification obtained（證據：run 47869380839）
- `CTRL01:BX02` — vN->vN+1 change executed and qualified（證據：CTRL01:AC14 + formal run）
- `CTRL01:BX03` — vN+1 independently qualified under the same oracle（證據：run 47869380839 on v18）
- `CTRL01:BX08` — fault, repair, interrupt and resume covered（證據：SRC06:T-NEG / CTRL01:AC12 / SRC06:T-RERUN）
- `CTRL01:BX09` — same-version delivery and LKG rollback covered（證據：SRC05:T22 / CTRL01:AC18 / SRC04:P0-50）
- `CTRL01:G02` — one writer/frozen exact set covered（證據：CTRL01:AC06）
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

## PARTIAL_EVIDENCE（22）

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
- `SRC06:T-CI` — cancel/skip/fake-check scenarios not exercised（證據：dispatch runs）
- `CTRL01:PB-G02` — reviewer independent reverse-check pending（證據：AC01 trace）
- `CTRL01:PB-G06` — native artifact roundtrip pending（證據：T14/AC16）
- `CTRL01:PB-G08` — A0-A6/profile boundary audit pending（證據：four packs/AC01）
- `CTRL01:BX07` — re-install readback pending（證據：Chat/Work install evidence）
- `CTRL01:G04` — eight-self narrative pending（證據：concurrency (AC08)）
- `CTRL01:G10` — full grant/run binding at promotion（證據：manifest bindings）

## UNRESOLVED（3）

- `SRC05:T11` — dual-controller refusal is not implemented as a product check（證據：—）
- `SRC05:T18` — eval provider unavailability not modelled（證據：—）
- `SRC05:T21` — fenced document parser is not part of the product（證據：—）

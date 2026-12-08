# CLOSED 檢查清單（最後一哩）

## 0. 現況（權威）
- trust-root `7d717fbbf03c441a9a0378ad43c652e58f3abc6f`，**222/291** 正式 PASS
- run `47950972675`，224/224 checks，jobs 全 success，ruleset 28907936 active
- JQ J1–J4 true；J5 **待獨立簽署**
- **HOLD-R11**：SRC04:T27/T28（222 案）已在本機全綠並於 `tr-r11-pending` 備妥，但 GitHub Actions dispatch 停滯（startup_failure＋queued>12min），trust-root 已 fail-closed 回復 `7d717fb`（218 正式），待平台恢復即重試。
- **FINDING-EXPECTED-DRIFT（已修）**：6 案 trusted oracle 文字偏離凍結表（`SRC04:P0-50` 被弱化）；已還原並加 `expected_matches_frozen`
- 剩餘 69 案：AGGREGATE_PENDING 2、EVIDENCE_AVAILABLE 12、EXCLUDED_SCOPE 2、EXECUTED_ELSEWHERE 20、HOST_REQUIRED 6、HUMAN_REQUIRED 15、PARTIAL_EVIDENCE 12

## 1. JQ 五維合取（OVE／RCV／IAQA／GACA／EIFS）— 唯一不可自核項
簽署者需與 Maker 分離。五維定義與缺口見 \delivery/JQ-5D.md\；J1–J5 僅為驗收器自檢，不得取代產品資格。輸入：
1. `evidence/QUALIFICATION-B7-FORMAL-222-R2.json`（run 47950972675）
2. `evidence/PROMOTION-RECEIPT-222-R2.json`（old d2dce0e → new a38b71c；ruleset active）
3. `evidence/promotion-222-r2/RESULT-MANIFEST.json`（required_checks、jq、negatives）
4. `evidence/ADMIN-BYPASS-PROBE.json`（Maker 直推與 force-push 皆被拒絕）
5. `evidence/CALIBRATION-215-LOCAL.json`（本機 222 案重跑與 runner 重判）
6. 291 分母與 observed/oracle/harness 雜湊（manifest 內）
- 簽署包：`delivery/JQ-J5-PACKET.md`（固定值、gh 讀取指令、簽署模板）

簽署內容：確認 exact-set=215、raw 重判一致、8 個攻擊負測全拒、required_checks 全 true、JQ J1–J4 成立，且 Maker 未能寫入受保護 oracle/validator 或 trust-root。

## 2. 人工見證（18）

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

## 3. 真宿主（6）

- `SRC05:T10` — native vs admitted skill comparison needs live hosts（證據：—）
- `SRC06:T-SURFACE` — per-host install/invoke/uninstall needs live hosts（證據：—）
- `CTRL01:PB-G04` — Work/Chat capability probe needs live hosts（證據：probe）
- `CTRL01:G03` — per-host private install/trigger（證據：—）
- `CTRL01:G06` — private install on same candidate（證據：—）
- `CTRL01:AC04` — per-host trigger needs live hosts（證據：—）

## 4. 證據在手、待正式裁決（12）

- `SRC04:T20` — 未來正式裁決需 JQ J5 獨立確認（證據：8 metamorphic negatives incl. tampered_spec_rejected and co_tampered_oracle_known_good_manifest_rejected (run 47882943051); ADMIN-BYPASS-PROBE.json: Maker direct push of verifier tamper and force-push rewind both rejected (GH013), trust-root unchanged at c44da83, ruleset 28907936 active）
- `SRC05:G1` — REQ->AC->VER 鏈已由 protected trace_integrity 驗證，待獨立裁決（證據：trace_integrity in the protected run: 291 unique cases, 324 links and 291 phases resolve, expected text equals the frozen table (6/6 checks, run 47888290470)）
- `SRC05:T17` — 未來正式裁決需 JQ J5 獨立確認（證據：ADMIN-BYPASS-PROBE.json: Maker direct push of verifier tamper and force-push rewind both rejected (GH013), trust-root unchanged at c44da83, ruleset 28907936 active）
- `SRC06:G-INDEPENDENCE` — fresh independent review pending（證據：trust-root verifier + protected run）
- `SRC06:G-EVIDENCE` — open findings closure pending（證據：manifest bindings + raw）
- `SRC06:G-UX` — owner walkthrough not witnessed（證據：T14/AC17 docs+serve）
- `SRC06:T-DENY` — host-level publish denial not exercised（證據：path/network/secret denial）
- `SRC06:T-INDEP` — independent principal evidence session-level（證據：trust-root separation）
- `SRC06:T-UX` — owner walkthrough pending（證據：T14/AC17）
- `SRC06:T-CI` — 未來正式裁決需 JQ J5 獨立確認（證據：ADMIN-BYPASS-PROBE.json: Maker direct push of verifier tamper and force-push rewind both rejected (GH013), trust-root unchanged at c44da83, ruleset 28907936 active; promotion requires run success AND every job success (run 47882943051)）
- `CTRL01:AC03` — formal host readback pending（證據：CHAT-WORK-INSTALL.json）
- `CTRL01:AC09` — RCA narrative pending（證據：SRC06:T-NEG）

## 5. 部分證據（16）

- `SRC04:T21` — trusted producer chain not independently adjudicated（證據：manifest scope/subject bindings）
- `SRC04:T29` — aggregate SHA/source adjudication not performed（證據：workflow required checks）
- `SRC05:G0` — two-independent-support matrix incomplete（證據：probe VERIFIED_LOCAL）
- `SRC05:G4` — incremental benefit/cost not measured（證據：single current pointer; skill manifests）
- `SRC05:GQ` — paper/live evidence out of scope（證據：Q01-Q12 executed）
- `SRC05:GS` — identity/ontology/policy/restore covered; formal adjudication pending（證據：S01-S11 executed）
- `SRC05:T13` — risk-scaled documentation not implemented（證據：small-task path (T25)）
- `SRC05:T16` — skip/cancel/needs-fail semantics not exercised（證據：required checks in workflow）
- `SRC06:G-INTENT` — independent RDR review not performed（證據：discovery trace (AC01/T01)）
- `SRC06:G-HOST` — per-host install/trigger evidence is session-level（證據：probe T06/AC-003）
- `CTRL01:PB-G02` — reviewer independent reverse-check pending（證據：AC01 trace）
- `CTRL01:PB-G06` — native artifact roundtrip pending（證據：T14/AC16）
- `CTRL01:PB-G08` — A0-A6/profile boundary audit pending（證據：four packs/AC01）
- `CTRL01:BX07` — re-install readback pending（證據：Chat/Work install evidence）
- `CTRL01:G04` — eight-self narrative pending（證據：concurrency (AC08)）
- `CTRL01:G10` — full grant/run binding at promotion（證據：manifest bindings）

## 6. 已交叉覆蓋（20）

- `SRC06:G-BASELINE` — single writer and frozen set covered（證據：CTRL01:AC06）
- `SRC06:G-VERIFY` — responsibility covered by the formal protected run（證據：run 47869380839 (208 cases, 210 checks)）
- `SRC06:G-RECOVERY` — checkpoint recovery and failed-history retention covered（證據：CTRL01:AC12 / SRC05:T09 / SRC06:T-RERUN）
- `SRC06:G-QUANT` — responsibility covered by executed aggregate（證據：T19 aggregate）
- `SRC06:G-SEM` — responsibility covered by executed aggregate（證據：T20 aggregate）
- `SRC06:G-CROSS` — responsibility covered by executed case（證據：SRC06:T-CROSS）
- `SRC06:G-OPS` — responsibility covered by executed case（證據：SRC06:T-OPS）
- `SRC06:T-SOURCE` — missing evidence held, not promoted（證據：SRC04:T02 / SRC05:AC-019）
- `SRC06:T-WRITER` — candidate tamper is rejected; legitimate change requires the protected promotion（證據：tamper negatives for spec/oracle/manifest/cases/exact-set (run 47882943051); ADMIN-BYPASS-PROBE.json: Maker direct push of verifier tamper and force-push rewind both rejected (GH013), trust-root unchanged at c44da83, ruleset 28907936 active）
- `SRC06:T-RECOVERY` — resume, quota stop and reconcile covered（證據：CTRL01:AC12 / SRC04:T15 / SRC06:T-RERUN）
- `CTRL01:PB-G07` — one writer/controller/state covered（證據：CTRL01:AC06）
- `CTRL01:PB-G09` — target preflight, frozen state and authorization covered by controlled promotion（證據：PROMOTION-RECEIPT-212 / manifest preflight）
- `CTRL01:PB-G10` — candidate/oracle/authority/raw bindings covered by the promotion receipt（證據：PROMOTION-RECEIPT-212 / RESULT-MANIFEST-212）
- `CTRL01:BX01` — scoped qualification obtained（證據：run 47869380839）
- `CTRL01:BX02` — vN->vN+1 change executed and qualified（證據：CTRL01:AC14 + formal run）
- `CTRL01:BX03` — vN+1 independently qualified under the frozen 214-case oracle（證據：run 47880741417 on candidate v22 (same oracle, vN+1 regression)）
- `CTRL01:BX08` — fault, repair, interrupt and resume covered（證據：SRC06:T-NEG / CTRL01:AC12 / SRC06:T-RERUN）
- `CTRL01:BX09` — same-version delivery and LKG rollback covered（證據：SRC05:T22 / CTRL01:AC18 / SRC04:P0-50）
- `CTRL01:G02` — one writer/frozen exact set covered（證據：CTRL01:AC06）
- `CTRL01:AC07` — responsibility covered by executed E2E（證據：SRC06:T-E2E）

## 7. 聚合待決（2）

- `SRC05:G3` — depends on remaining domain cases（證據：195/291 executed）
- `SRC05:G8` — depends on all gates and zero blocking CR（證據：—）

## 8. 範圍外（凍結 scope 已排除）（2）

- `SRC06:G-LIVE` — live trading is outside the frozen scope（證據：—）
- `SRC06:T-Q-PAPER` — paper credentials/market data outside scope（證據：—）

## 9. 其他外部項
- environment `promotion` secret `PAASES_ADMIN_TOKEN`（僅為未來全自動升格）
- D10：真資料另行 qualification，或明示 no-qualification

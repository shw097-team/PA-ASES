# CLOSED 檢查清單（最後一哩）

## 0. 現況（權威）
- trust-root `eda1b49ca43397c3903c0a136eb038fbe6efde27`，214/291 正式 PASS
- run `47880741417`，216/216 checks，jobs 全 success
- JQ J1–J4 true；J5 **待獨立簽署**
- 剩餘 77 案：EXEC_ELSEWHERE 19、EVIDENCE_AVAILABLE 8、PARTIAL_EVIDENCE 22、HUMAN_REQUIRED 18、HOST_REQUIRED 6、AGGREGATE_PENDING 2、EXCLUDED_SCOPE 2

## 1. JQ J5 獨立簽署（唯一不可自核項）
簽署者需與 Maker 分離。輸入：
1. `evidence/QUALIFICATION-B7-FORMAL-214.json`（run 47880741417）
2. `evidence/PROMOTION-RECEIPT-214.json`（old 5e4d368 → new eda1b49；ruleset active）
3. `evidence/promotion-214/RESULT-MANIFEST.json`（required_checks、jq、negatives）
4. 291 分母與 observed/oracle/harness 雜湊（manifest 內）

簽署內容：確認 exact-set=214、raw 重判一致、6 個攻擊負測全拒、required_checks 全 true、JQ J1–J4 成立，且 Maker 未能寫入受保護 oracle/validator。

## 2. 人工見證（18 案）
- `SRC04:T07` — 需人工觀察/量測（owner intervention count is not instrumented; needs a measured run；證據：—）
- `SRC04:T22` — 需人工觀察/量測（open-finding closure is an independent review act；證據：—）
- `SRC04:T27` — 需人工觀察/量測（comparison metrics not measured in this scope；證據：—）
- `SRC04:T28` — 需人工觀察/量測（soft metrics are NOT_MEASURED；證據：—）
- `SRC05:T08` — 需人工觀察/量測（diagnosis-change policy is procedural；證據：—）
- `SRC06:G-PROVIDER` — 需人工觀察/量測（provider locks/rights parity not adjudicated；證據：LICENSE/NOTICE）
- `SRC06:G-PILOTS` — 需人工觀察/量測（legacy pilot mapping is an evidence audit；證據：—）
- `SRC06:G-RELEASE` — 需人工觀察/量測（JQ five-dimension conjunction requires closed review；證據：—）
- `SRC06:T-JQ` — 需人工觀察/量測（JQ conjunction is a review act；證據：—）
- `SRC06:T-PIN` — 需人工觀察/量測（provider locks/rights not adjudicated；證據：—）
- `SRC06:T-LEGACY` — 需人工觀察/量測（legacy ID mapping audit；證據：—）
- `SRC06:T-PILOTS` — 需人工觀察/量測（legacy pilot receipts；證據：—）
- `CTRL01:PB-G01` — 需人工觀察/量測（11-MD byte/version audit is a review act；證據：bundle files）
- `CTRL01:PB-G03` — 需人工觀察/量測（disposition of EP/D/ADR/CR is document review；證據：—）
- `CTRL01:PB-G05` — 需人工觀察/量測（version/license/dependency provenance audit；證據：—）
- `CTRL01:G01` — 需人工觀察/量測（independent intent review；證據：—）
- `CTRL01:G05` — 需人工觀察/量測（independent trust domain/JQ；證據：—）
- `CTRL01:G07` — 需人工觀察/量測（matched A/B measurement；證據：—）

## 3. 真宿主（6 案）
- `SRC05:T10` — 需 Chat/Work/Codex 實機 install/trigger/readback（native vs admitted skill comparison needs live hosts；證據：—）
- `SRC06:T-SURFACE` — 需 Chat/Work/Codex 實機 install/trigger/readback（per-host install/invoke/uninstall needs live hosts；證據：—）
- `CTRL01:PB-G04` — 需 Chat/Work/Codex 實機 install/trigger/readback（Work/Chat capability probe needs live hosts；證據：probe）
- `CTRL01:G03` — 需 Chat/Work/Codex 實機 install/trigger/readback（per-host private install/trigger；證據：—）
- `CTRL01:G06` — 需 Chat/Work/Codex 實機 install/trigger/readback（private install on same candidate；證據：—）
- `CTRL01:AC04` — 需 Chat/Work/Codex 實機 install/trigger/readback（per-host trigger needs live hosts；證據：—）

## 4. 證據在手、待裁決（8 案）
- `SRC06:G-INDEPENDENCE` — 證據已在手，需正式裁決（fresh independent review pending；證據：trust-root verifier + protected run）
- `SRC06:G-EVIDENCE` — 證據已在手，需正式裁決（open findings closure pending；證據：manifest bindings + raw）
- `SRC06:G-UX` — 證據已在手，需正式裁決（owner walkthrough not witnessed；證據：T14/AC17 docs+serve）
- `SRC06:T-DENY` — 證據已在手，需正式裁決（host-level publish denial not exercised；證據：path/network/secret denial）
- `SRC06:T-INDEP` — 證據已在手，需正式裁決（independent principal evidence session-level；證據：trust-root separation）
- `SRC06:T-UX` — 證據已在手，需正式裁決（owner walkthrough pending；證據：T14/AC17）
- `CTRL01:AC03` — 證據已在手，需正式裁決（formal host readback pending；證據：CHAT-WORK-INSTALL.json）
- `CTRL01:AC09` — 證據已在手，需正式裁決（RCA narrative pending；證據：SRC06:T-NEG）

## 5. 部分證據（22 案）
- `SRC04:T20` — 僅部分成立（protected-ref co-change of the spec file is not yet in the negative set；證據：metamorphic negatives: oracle+known-good+manifest, cases.tsv, exact-set; run 47877742201）
- `SRC04:T21` — 僅部分成立（trusted producer chain not independently adjudicated；證據：manifest scope/subject bindings）
- `SRC04:T29` — 僅部分成立（aggregate SHA/source adjudication not performed；證據：workflow required checks）
- `SRC05:AC-018` — 僅部分成立（two-PoC comparison and twelve metrics not recorded；證據：PoC0+Poc1+Poc2）
- `SRC05:G0` — 僅部分成立（two-independent-support matrix incomplete；證據：probe VERIFIED_LOCAL）
- `SRC05:G1` — 僅部分成立（REQ->AC->VER chain not fully adjudicated；證據：291 tables, AC-020 zero dangling）
- `SRC05:G4` — 僅部分成立（incremental benefit/cost not measured；證據：single current pointer; skill manifests）
- `SRC05:GQ` — 僅部分成立（paper/live evidence out of scope；證據：Q01-Q12 executed）
- `SRC05:GS` — 僅部分成立（identity/ontology/policy/restore covered; formal adjudication pending；證據：S01-S11 executed）
- `SRC05:T13` — 僅部分成立（risk-scaled documentation not implemented；證據：small-task path (T25)）
- `SRC05:T16` — 僅部分成立（skip/cancel/needs-fail semantics not exercised；證據：required checks in workflow）
- `SRC05:T17` — 僅部分成立（admin-bypass probe not run；證據：trusted verifier blocks tamper）
- `SRC06:G-INTENT` — 僅部分成立（independent RDR review not performed；證據：discovery trace (AC01/T01)）
- `SRC06:G-HOST` — 僅部分成立（per-host install/trigger evidence is session-level；證據：probe T06/AC-003）
- `SRC06:T-WRITER` — 僅部分成立（frozen spec file negative still pending；證據：co-change negatives for oracle/manifest/cases/exact-set (run 47877742201)）
- `SRC06:T-CI` — 僅部分成立（admin-bypass probe not run；證據：promotion requires run success AND every job success (run 47877742201)）
- `CTRL01:PB-G02` — 僅部分成立（reviewer independent reverse-check pending；證據：AC01 trace）
- `CTRL01:PB-G06` — 僅部分成立（native artifact roundtrip pending；證據：T14/AC16）
- `CTRL01:PB-G08` — 僅部分成立（A0-A6/profile boundary audit pending；證據：four packs/AC01）
- `CTRL01:BX07` — 僅部分成立（re-install readback pending；證據：Chat/Work install evidence）
- `CTRL01:G04` — 僅部分成立（eight-self narrative pending；證據：concurrency (AC08)）
- `CTRL01:G10` — 僅部分成立（full grant/run binding at promotion；證據：manifest bindings）

## 6. 已交叉覆蓋（19 案）
- `SRC06:G-BASELINE` — 由已執行案例/正式 run 覆蓋（single writer and frozen set covered；證據：CTRL01:AC06）
- `SRC06:G-VERIFY` — 由已執行案例/正式 run 覆蓋（responsibility covered by the formal protected run；證據：run 47869380839 (208 cases, 210 checks)）
- `SRC06:G-RECOVERY` — 由已執行案例/正式 run 覆蓋（checkpoint recovery and failed-history retention covered；證據：CTRL01:AC12 / SRC05:T09 / SRC06:T-RERUN）
- `SRC06:G-QUANT` — 由已執行案例/正式 run 覆蓋（responsibility covered by executed aggregate；證據：T19 aggregate）
- `SRC06:G-SEM` — 由已執行案例/正式 run 覆蓋（responsibility covered by executed aggregate；證據：T20 aggregate）
- `SRC06:G-CROSS` — 由已執行案例/正式 run 覆蓋（responsibility covered by executed case；證據：SRC06:T-CROSS）
- `SRC06:G-OPS` — 由已執行案例/正式 run 覆蓋（responsibility covered by executed case；證據：SRC06:T-OPS）
- `SRC06:T-SOURCE` — 由已執行案例/正式 run 覆蓋（missing evidence held, not promoted；證據：SRC04:T02 / SRC05:AC-019）
- `SRC06:T-RECOVERY` — 由已執行案例/正式 run 覆蓋（resume, quota stop and reconcile covered；證據：CTRL01:AC12 / SRC04:T15 / SRC06:T-RERUN）
- `CTRL01:PB-G07` — 由已執行案例/正式 run 覆蓋（one writer/controller/state covered；證據：CTRL01:AC06）
- `CTRL01:PB-G09` — 由已執行案例/正式 run 覆蓋（target preflight, frozen state and authorization covered by controlled promotion；證據：PROMOTION-RECEIPT-212 / manifest preflight）
- `CTRL01:PB-G10` — 由已執行案例/正式 run 覆蓋（candidate/oracle/authority/raw bindings covered by the promotion receipt；證據：PROMOTION-RECEIPT-212 / RESULT-MANIFEST-212）
- `CTRL01:BX01` — 由已執行案例/正式 run 覆蓋（scoped qualification obtained；證據：run 47869380839）
- `CTRL01:BX02` — 由已執行案例/正式 run 覆蓋（vN->vN+1 change executed and qualified；證據：CTRL01:AC14 + formal run）
- `CTRL01:BX03` — 由已執行案例/正式 run 覆蓋（vN+1 independently qualified under the frozen 214-case oracle；證據：run 47880741417 on candidate v22 (same oracle, vN+1 regression)）
- `CTRL01:BX08` — 由已執行案例/正式 run 覆蓋（fault, repair, interrupt and resume covered；證據：SRC06:T-NEG / CTRL01:AC12 / SRC06:T-RERUN）
- `CTRL01:BX09` — 由已執行案例/正式 run 覆蓋（same-version delivery and LKG rollback covered；證據：SRC05:T22 / CTRL01:AC18 / SRC04:P0-50）
- `CTRL01:G02` — 由已執行案例/正式 run 覆蓋（one writer/frozen exact set covered；證據：CTRL01:AC06）
- `CTRL01:AC07` — 由已執行案例/正式 run 覆蓋（responsibility covered by executed E2E；證據：SRC06:T-E2E）

## 7. 聚合（2 案）
- `SRC05:G3` — 取決於上述完成（depends on remaining domain cases；證據：195/291 executed）
- `SRC05:G8` — 取決於上述完成（depends on all gates and zero blocking CR；證據：—）

## 8. 排除（2 案）
- `SRC06:G-LIVE` — scope 外（live trading is outside the frozen scope；證據：—）
- `SRC06:T-Q-PAPER` — scope 外（paper credentials/market data outside scope；證據：—）

## 9. D10 決策
合成 PoC1/PoC2 已合格；真資料版本可選：
- (a) 提供真資料版本並另行 qualification；或
- (b) 明示 `no-qualification for real-data variants`，D10 以 synthetic 定案。

## 10. 最終收件
1. 完成 J5 與見證後，將結果寫入 `delivery/CLOSURE-REPORT.md`（CLOSED 判定、簽署者、日期、run id）。
2. 若期間有任何變更，重新 promotion 並綁定最新 evidence 後再簽署。
3. 保持 ruleset `28907936` active；不得以 bypass 取代簽署。

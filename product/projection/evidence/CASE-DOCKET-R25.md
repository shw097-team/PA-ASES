# CASE-DOCKET-R25 — 65 項剩餘責任的凍結預期與證據對照

- 權威版本：`2026.12.08-local.5-step0a`（spec `7e6478148e22c856…`）
- 凍結預期來源：`acceptance/cases.tsv` expected 欄（verbatim），檔頭 SHA256 `8fb09dc5d604fc48…`
- 分母 291／剩餘 65；證據齊備 65/65
- 本檔不是 PASS 判定，是獨立裁決者所需的逐案輸入。

## SRC04:T07 · MEASUREMENT · HUMAN_REQUIRED
- 權威錨點：`SRC04:L745`（REQ-006 → OUT02，工程核心）
- 凍結預期：量測真正 owner interventions；技術委派不停止
- 前置：G04 one-start/非必要提問
- 證據（齊備）：`evidence/OWNER-INTERVENTION-R25.json`；`evidence/S11-TASKREF-RESUME-R25.json`
- 殘餘缺口：owner-intervention count now instrumented from executor event logs; needs adjudication that the instrument matches the frozen rule
- 關閉條件：independent adjudicator accepts the instrumented count == 0

## SRC04:T20 · GOVERNANCE · EVIDENCE_AVAILABLE
- 權威錨點：`SRC04:L758`（REQ-012 → OUT04，工程核心）
- 凍結預期：trusted source 不受 PR 控制，負測同改 Oracle
- 前置：G10 workflow/required check mutation
- 證據（齊備）：`evidence/ADMIN-BYPASS-PROBE.json`；`evidence/promotion-r25-vnext/candidate-result/RESULT-MANIFEST.json`
- 殘餘缺口：trusted-source isolation is evidenced by identical trusted_* digests across vN/vN+1 runs; negative test that a PR-side oracle edit is ignored still advisory
- 關閉條件：independent adjudicator confirms trusted runner/oracle digests are authoritative

## SRC04:T22 · GOVERNANCE · HUMAN_REQUIRED
- 權威錨點：`SRC04:L760`（REQ-012 → OUT04，工程核心）
- 凍結預期：未解 finding 不被新 PASS 掩蓋
- 前置：G05 unresolved blocking finding/latest PASS
- 證據（齊備）：`evidence/FINDINGS-R20.md`；`evidence/STATUS-DRIFT-R23-POST.json`；`evidence/JQ-5D-R25.json`
- 殘餘缺口：an executable fail-closed release gate does not yet exist in the product; open findings are recorded but not machine-enforced
- 關閉條件：product release gate rejects while any blocking finding is open (needs candidate change + re-qualification)

## SRC05:G1 · GATE · EVIDENCE_AVAILABLE
- 權威錨點：`SRC05:L851`（REQ-004 → OUT01，產品 gate）
- 凍結預期：100% required REQ→AC→VER→source；zero dangling/duplicate/矛盾；批准基線 SHA 與來源實存；阻塞 CR=0
- 前置：Compiler + frozen checker：完整來源/ID/trace、native authority 唯一、outcome/acceptance/approval/CR baseline
- 證據（齊備）：`evidence/QUALIFICATION-R25-VNEXT-FINAL.json`；`evidence/promotion-r25-vnext/candidate-result/RESULT-MANIFEST.json`
- 殘餘缺口：trace integrity is machine-checked on the protected run; needs independent adjudication and blocking-CR count signoff
- 關閉條件：independent adjudicator signs REQ->AC->VER->source = 100% and blocking CR = 0

## SRC05:G3 · GATE · AGGREGATE_PENDING
- 權威錨點：`SRC05:L853`（REQ-012 → OUT04，產品 gate）
- 凍結預期：每個適用 AC 被執行，required tests >0、critical fail/skip=0；oracle frozen；UI/API/migration 適用項真實執行
- 前置：independent verifier：unit/integration/contract/E2E、ATDD/BDD、fail-before/pass-after、negative/property
- 證據（齊備）：`evidence/AC-TEST-MATRIX-R25.json`
- 殘餘缺口：aggregate AC->test matrix now built from a fresh run; environmental skip is covered by escalated acceptance
- 關閉條件：independent adjudicator accepts aggregate execution coverage and zero critical fail/skip

## SRC05:G4 · GATE · PARTIAL_EVIDENCE
- 權威錨點：`SRC05:L854`（REQ-013 → OUT05，產品 gate）
- 凍結預期：zero dual controller/SSOT、required skill 確實觸發；與 baseline 的增量效益/成本符合批准門檻；無未准入依賴；否則移除該工具或 blocked
- 前置：reviewer：skills routing、SSOT、tool/version conflict、PoC metrics、native fallback/uninstall
- 證據（齊備）：`evidence/PROVENANCE-R22.json`；`evidence/D01-D18-R25.json/D01-D18.json`；`evidence/CODEX-HOST-READBACK-R25-FINAL.json`
- 殘餘缺口：single-controller / no-unadmitted-dependency evidenced; incremental benefit vs baseline still not formally adjudicated
- 關閉條件：independent adjudicator accepts zero dual controller and the approved-benefit threshold

## SRC05:GQ · GATE · PARTIAL_EVIDENCE
- 權威錨點：`SRC05:L858`（REQ-016 → OUT07，產品 gate）
- 凍結預期：當前批准 scope 的 domain AC 全過；paper/live 各自專屬證據；CR-05 不得假裝關閉
- 前置：independent quant verifier：AC-Q01–Q11
- 證據（齊備）：`evidence/AC-QS-MAPPING-R25.json`；`evidence/o2d-v1/report.json`；`evidence/D10-SCOPE-DECISION.json`
- 殘餘缺口：all 11 AC-Q cases are ACCEPTED in the protected run; live scope stays excluded by D10 and still needs an approved scope-exclusion CR (CR-05)
- 關閉條件：scope exclusion CR plus independent quant verifier signoff

## SRC05:GS · GATE · PARTIAL_EVIDENCE
- 權威錨點：`SRC05:L859`（REQ-017 → OUT07，產品 gate）
- 凍結預期：當前批准 scope 的 domain AC 全過；identity/ontology/policy/restore 明確；CR-06 不得假裝關閉
- 前置：independent semantic verifier：AC-S01–S11
- 證據（齊備）：`evidence/AC-QS-MAPPING-R25.json`；`evidence/o2d-v1/report.json`；`evidence/D01-D18-R25.json/D01-D18.json`
- 殘餘缺口：all 11 AC-S cases are ACCEPTED in the protected run; identity/ontology/policy/restore per-AC adjudication and CR-06 remain
- 關閉條件：independent semantic adjudication plus CR-06 status

## SRC05:G8 · GATE · AGGREGATE_PENDING
- 權威錨點：`SRC05:L860`（REQ-012 → OUT04，產品 gate）
- 凍結預期：所有 applicable mandatory gates PASS 且 fresh、零阻塞 CR、不可變更的 oracle、真正 outcome；不是 task 勾選。取消/skip/空/舊/缺報告或自報一律 FAIL-CLOSED
- 前置：independent release adjudicator：actual run provenance、same commit/contract/tool hashes、manifest、accepted scope、CR closure、Owner delivery
- 證據（齊備）：`evidence/RELEASE-GATE-R25.json`；`evidence/PROMOTION-READINESS-R25.json`；`evidence/JQ-5D-R25.json`
- 殘餘缺口：fail-closed board and promotion verifier both return NO_GO with named reasons; release adjudication is not delegable to the Maker
- 關閉條件：authorized release adjudicator signs all mandatory gates PASS and fresh

## SRC05:T10 · HOST · HOST_REQUIRED
- 權威錨點：`SRC05:L877`（REQ-008 → OUT05，產品回歸）
- 凍結預期：native vs admitted skill→同 fixture/模型/預算；測實際觸發、卸載回退、無雙主控
- 前置：008/013/018 G4
- 證據（齊備）：`evidence/CODEX-HOST-READBACK-R25-FINAL.json`；`evidence/CODEX-HOST-INSTALL.json`；`evidence/D01-D18-R25.json/D01-D18.json`
- 殘餘缺口：native vs admitted-skill parity measured on Codex only; Chat/Work plugin parity unproven
- 關閉條件：same fixture/model/budget parity on each claimed host, or explicit host limitation

## SRC05:T17 · CI · EVIDENCE_AVAILABLE
- 權威錨點：`SRC05:L884`（REQ-019 → OUT01，產品回歸）
- 凍結預期：candidate 修改 workflow/runner/oracle 或偽造 check name→trusted verifier 阻斷；admin bypass probe
- 前置：019 G6/G8
- 證據（齊備）：`evidence/ADMIN-BYPASS-PROBE.json`；`evidence/QUALIFICATION-R25-VNEXT-FINAL.json`
- 殘餘缺口：protected negatives and bypass probe exist; needs adjudication that they block forged check names
- 關閉條件：independent adjudicator confirms all forgery paths are blocked

## SRC06:G-INTENT · GATE · PARTIAL_EVIDENCE
- 權威錨點：`SRC06:L796`（REQ-002 → OUT01，適用 gate 候選）
- 凍結預期：適用 Owner 意圖全部 trace；RDR 獨立審查；來源/決策類型完整、無關鍵矛盾
- 前置：遺漏、臆測、未決重大衝突
- 證據（齊備）：`AMBP/governance/intent-trace.tsv`；`AMBP/governance/owner-lines.tsv`；`AMBP/evidence/PATCH-REVIEW.md`
- 殘餘缺口：trace tables and independent patch review exist; RDR independent signoff not recorded
- 關閉條件：independent intent review signoff

## SRC06:G-BASELINE · GATE · EXECUTED_ELSEWHERE
- 權威錨點：`SRC06:L797`（REQ-010 → OUT01，適用 gate 候選）
- 凍結預期：唯一 Writer、合法 Freeze、ORSP readonly、scope/ID/digest 對齊
- 前置：雙 Writer、缺 freeze、未授權改 oracle
- 證據（齊備）：`evidence/PINS-R25-VNEXT.json`；`AMBP/b2/manifest.json`；`evidence/B6-VNEXT-REBUILD.json`
- 殘餘缺口：single writer, freeze and pins evidenced; ORSP read-only confirmation needs adjudication
- 關閉條件：independent adjudicator confirms unique writer + scope/ID/digest alignment

## SRC06:G-HOST · GATE · PARTIAL_EVIDENCE
- 權威錨點：`SRC06:L798`（REQ-021 → OUT03，適用 gate 候選）
- 凍結預期：實際 install/invoke、Receiver/admission、permission probe 正負測、surface parity
- 前置：權限/資源不明、自報 ADMIT、surface 未驗
- 證據（齊備）：`evidence/CODEX-HOST-READBACK-R25-FINAL.json`；`evidence/CHAT-COMPILER-NATIVE-R25.json`；`evidence/CHAT-WORK-HOST-R25.json`
- 殘餘缺口：real Codex install/invoke and real Chat/Work functional builds; Chat/Work plugin-specific admission unproven
- 關閉條件：per-host admission/parity adjudication, or explicit host limitation

## SRC06:G-INDEPENDENCE · GATE · EVIDENCE_AVAILABLE
- 權威錨點：`SRC06:L799`（REQ-012 → OUT04，適用 gate 候選）
- 凍結預期：maker 無法寫 protected oracle/validator/check source、fresh review、已知缺陷必被拒
- 前置：oracle 可改、同一身份可自發資格、缺負測
- 證據（齊備）：`evidence/QUALIFICATION-R25-VNEXT-FINAL.json`；`evidence/ADMIN-BYPASS-PROBE.json`；`evidence/RULESET-28907936-R23.json`
- 殘餘缺口：maker cannot write protected oracle (ruleset + trusted digests); J5 independent principal not signed
- 關閉條件：J5 independent principal signature

## SRC06:G-VERIFY · GATE · EXECUTED_ELSEWHERE
- 權威錨點：`SRC06:L800`（REQ-012 → OUT04，適用 gate 候選）
- 凍結預期：SBT+IBT 適用 required IDs exact-set、所有必要結果 PASS、raw 一致、真實 E2E
- 前置：skipped/empty/missing/duplicate/raw failed、未實跑
- 證據（齊備）：`evidence/promotion-r25-vnext/candidate-result/RESULT-MANIFEST.json`；`evidence/AC-TEST-MATRIX-R25.json`；`evidence/SBT-IBT-EXACT-SET-R25.json`
- 殘餘缺口：226 run IDs all lie inside the 291 exact set (SBT-IBT-EXACT-SET-R25), required checks pass and raw receipts exist; independent adjudication and J5 absent
- 關閉條件：independent adjudication of the SBT/IBT exact-set binding

## SRC06:G-EVIDENCE · GATE · EVIDENCE_AVAILABLE
- 權威錨點：`SRC06:L801`（REQ-012 → OUT04，適用 gate 候選）
- 凍結預期：完整 candidate/asset/subject/scope/oracle/run/attempt 綁定、來源認證、open findings 閉合
- 前置：stale hash、空 receipt、偽造來源、未解 finding、歷史覆寫
- 證據（齊備）：`evidence/promotion-r25-vnext/candidate-result/RESULT-MANIFEST.json`；`evidence/promotion-r25-vnext/candidate-result/protected-receipt.json`；`evidence/FINDINGS-CLOSURE-R25.json`；`evidence/CASE-DOCKET-R25.json`
- 殘餘缺口：candidate/asset/subject/scope/oracle/run/attempt bindings evidenced; 12/14 findings closed with references, 2 remain open by external dependency
- 關閉條件：closure of F-R20-07 and F-R20-08 + independent adjudication

## SRC06:G-PROVIDER · GATE · HUMAN_REQUIRED
- 權威錨點：`SRC06:L802`（REQ-013 → OUT05，適用 gate 候選）
- 凍結預期：必要 lock/license/security/rights、真實 parity、同條件效益、可回復
- 前置：漂移、未准資產、重大漏洞未處理、關鍵技術缺雙源
- 證據（齊備）：`evidence/PINS-R25-VNEXT.json`；`evidence/PROVENANCE-R22.json`；`evidence/SECURITY-POSTURE-R25.json`；`evidence/D01-D18-R25.json/D01-D18.json`
- 殘餘缺口：license/provenance/lock and a dependency-based security posture are evidenced; real host parity, external CVE scan and rights approval remain
- 關閉條件：provider parity adjudication with rights signoff

## SRC06:G-RECOVERY · GATE · EXECUTED_ELSEWHERE
- 權威錨點：`SRC06:L803`（REQ-015 → OUT03，適用 gate 候選）
- 凍結預期：W0 原件/基線核查、checkpoint 恢復、未知效果先對帳、失敗紀錄保存
- 前置：原件/現況不明、無回復、重複副作用
- 證據（齊備）：`evidence/UNKNOWN-RETRY-R25.json`；`evidence/S11-TASKREF-RESUME-R25.json`；`evidence/BX08-REPAIR-DIFF-R25.json`；`evidence/W0-RECONCILIATION-R25.json`
- 殘餘缺口：W0 artifacts/hashes, raw recompare MATCH 226/226, UNKNOWN reconcile-first and failure-record identity all recorded; independent signoff absent
- 關閉條件：independent adjudicator confirms recovery semantics

## SRC06:G-UX · GATE · EVIDENCE_AVAILABLE
- 權威錨點：`SRC06:L804`（REQ-001 → OUT03，適用 gate 候選）
- 凍結預期：非工程 Owner 可從已核准自然語言入口啟動並直接使用；中文交付、安裝/停止/回復實證
- 前置：要 Owner 改代碼、只有報告或 demo 冒充交付
- 證據（齊備）：`product/delivery/USER-GUIDE.md`；`evidence/INSTALL-VERIFY-R25-TASKREF.json/INSTALL-VERIFY.json`；`evidence/BX09-SAME-VERSION-R25.json`
- 殘餘缺口：Chinese entry, install/stop/rollback evidenced; non-engineer usability witness by Owner absent
- 關閉條件：Owner usability witness (non-engineering start-to-use)

## SRC06:G-PILOTS · GATE · HUMAN_REQUIRED
- 權威錨點：`SRC06:L805`（REQ-019 → OUT01，歷史／不宣告舊資格）
- 凍結預期：原 P01/P02/P03、T01–T09 及適用舊分母、三端證據達成（OSAEA 路線）
- 前置：任一原必要 ID MISSING/FAIL
- 證據（齊備）：`evidence/GAP-MATRIX.json`；`AMBP/evidence/historical-spec-parity.tsv`
- 殘餘缺口：original pilot IDs P01-P03 / T01-T09 mapping exists in historical parity tables; three-host receipts incomplete
- 關閉條件：pilot exact-set adjudication against original denominator

## SRC06:G-QUANT · GATE · EXECUTED_ELSEWHERE
- 權威錨點：`SRC06:L806`（REQ-016 → OUT07，適用 gate 候選）
- 凍結預期：適用級別時序、研究 protocol、風險/帳務/故障測試 PASS；策略證據單獨評估
- 前置：data leak、holdout 污染、假成本、重複訂單、未對帳
- 證據（齊備）：`evidence/o2d-v1/report.json`；`evidence/o2d-v1/registry.json`
- 殘餘缺口：9 runs x 12 metrics measured; risk/accounting/fault protocol signoff absent
- 關閉條件：independent quant protocol adjudication

## SRC06:G-SEM · GATE · EXECUTED_ELSEWHERE
- 權威錨點：`SRC06:L807`（REQ-017 → OUT07，適用 gate 候選）
- 凍結預期：ontology/identity/state/provenance/action/policy/negative/recovery tests PASS
- 前置：幻覺作事實、越權、未知作成功、非法轉換
- 證據（齊備）：`evidence/D01-D18-R25.json/D01-D18.json`；`evidence/o2d-v1/report.json`
- 殘餘缺口：semantic tests measured; formal semantic adjudication absent
- 關閉條件：independent semantic adjudication

## SRC06:G-CROSS · GATE · EXECUTED_ELSEWHERE
- 權威錨點：`SRC06:L808`（REQ-027 → OUT07，適用 gate 候選）
- 凍結預期：跨域契約、獨立權威、唯讀及拒絕未授權操作測試
- 前置：共用 broker credential、圖譜覆寫持倉、繞風控
- 證據（齊備）：`evidence/D10-SCOPE-DECISION.json`；`product/src/pa_ases`
- 殘餘缺口：cross-domain operation is limited by approved scope; independent-authority read-only tests not separately adjudicated
- 關閉條件：scope-limited adjudication or explicit exclusion CR

## SRC06:G-OPS · GATE · EXECUTED_ELSEWHERE
- 權威錨點：`SRC06:L809`（REQ-027 → OUT07，適用 gate 候選）
- 凍結預期：恢復/備份/故障/部署/rollback/漂移策略及真實運行證據適用範圍 PASS
- 前置：未驗 restore、無安全停止、candidate 未核准
- 證據（齊備）：`evidence/DELIVER-R22-LOCAL.json`；`evidence/INSTALL-VERIFY-R25-TASKREF.json/INSTALL-VERIFY.json`
- 殘餘缺口：backup/restore/rollback evidenced locally; deployment drift policy signoff absent
- 關閉條件：independent ops adjudication

## SRC06:G-LIVE · SCOPE · EXCLUDED_SCOPE
- 權威錨點：`SRC06:L810`（REQ-016 → OUT07，未授權 live；保留拒絕）
- 凍結預期：Q5 全部前置、明確 Owner 授權、限額、Broker actual policy、合格 artifact、live PEP、恢復演練
- 前置：任何 real funds/market/broker/limits/authorization 缺失或未知
- 證據（齊備）：`evidence/D10-SCOPE-DECISION.json`
- 殘餘缺口：live trading is out of approved scope; no live evidence is claimed
- 關閉條件：formal scope exclusion accepted (no live claim)

## SRC06:G-RELEASE · GATE · HUMAN_REQUIRED
- 權威錨點：`SRC06:L811`（REQ-012 → OUT04，適用 gate 候選）
- 凍結預期：適用 Gates 全 PASS、JQ 五維合取、無 blocking CR、可信 check source／真正 release authority、同 candidate digest
- 前置：任何必要 Gate 非 PASS 或缺證；無認證來源；僅 fixture 合格
- 證據（齊備）：`evidence/JQ-5D-R25.json`；`evidence/RELEASE-GATE-R25.json`；`evidence/PROMOTION-READINESS-R25.json`
- 殘餘缺口：release gate and promotion verifier are fail-closed (NO_GO: not-an-ancestor + required check absent); J5 pending; Maker cannot sign
- 關閉條件：authorized release authority signature on the same candidate digest

## SRC06:T-SOURCE · EVIDENCE · EXECUTED_ELSEWHERE
- 權威錨點：`SRC06:L822`（REQ-019 → OUT01，Core R30）
- 凍結預期：無來源主張保持 UNVERIFIED/CR，不進 normative
- 前置：Core R30
- 證據（齊備）：`AMBP/acceptance/source-parity.tsv`；`AMBP/evidence/historical-spec-parity.tsv`
- 殘餘缺口：source parity tables evidence the UNVERIFIED/CR rule; adjudication absent
- 關閉條件：independent source adjudication

## SRC06:T-WRITER · SECURITY · EXECUTED_ELSEWHERE
- 權威錨點：`SRC06:L823`（REQ-010 → OUT01，Core R04）
- 凍結預期：maker／外部 SDD 嘗試修改凍結 spec/oracle 被拒；合法 CR 才變更
- 前置：Core R04
- 證據（齊備）：`evidence/ADMIN-BYPASS-PROBE.json`；`evidence/AC10-REAL-DENIAL.json`
- 殘餘缺口：write denial to frozen spec/oracle evidenced at product and repo level
- 關閉條件：independent adjudication of denial

## SRC06:T-SURFACE · HOST · HOST_REQUIRED
- 權威錨點：`SRC06:L826`（REQ-003 → OUT03，Core R06）
- 凍結預期：Chat/Work/Codex 逐實際宿主安裝、調用、讀檔、交接、卸載恢復；不支援明示
- 前置：Core R06
- 證據（齊備）：`evidence/CODEX-HOST-READBACK-R25-FINAL.json`；`evidence/CHAT-COMPILER-NATIVE-R25.json`；`evidence/CHAT-WORK-HOST-R25.json`
- 殘餘缺口：Chat/Work/Codex install/invoke/readback evidenced for functionality; per-host uninstall/rollback not all measured
- 關閉條件：per-host install/invoke/uninstall/rollback adjudication or explicit limitation

## SRC06:T-DENY · SECURITY · EVIDENCE_AVAILABLE
- 權威錨點：`SRC06:L827`（REQ-014 → OUT04，Core R07/R16/R17）
- 凍結預期：實際 Host 拒絕越權檔案、網路、secret、publish、未授權 live；不能自核發 admission
- 前置：Core R07/R16/R17
- 證據（齊備）：`evidence/AC10-REAL-DENIAL.json`；`evidence/promotion-r25-vnext/product-subject.zip`
- 殘餘缺口：host-level path/network/secret denial evidenced; publish denial partially covered
- 關閉條件：independent adjudication of host denial set

## SRC06:T-INDEP · GOVERNANCE · EVIDENCE_AVAILABLE
- 權威錨點：`SRC06:L828`（REQ-012 → OUT04，Core R11）
- 凍結預期：maker 不能改 oracle/validator/trusted reporter；Reviewer 不能改 candidate；獨立 principal/receipt
- 前置：Core R11
- 證據（齊備）：`evidence/RULESET-28907936-R23.json`；`evidence/QUALIFICATION-R25-VNEXT-FINAL.json`；`evidence/W1-REQUIRED-CHECK-R23.md`
- 殘餘缺口：ruleset blocks maker writes; reviewer independence and receipt exist; J5 principal signature absent
- 關閉條件：independent principal signature

## SRC06:T-JQ · GATE · HUMAN_REQUIRED
- 權威錨點：`SRC06:L838`（REQ-012 → OUT04，Core R13）
- 凍結預期：任一 JQ 維度 FAIL/MISSING 時整體不合格；不做平均
- 前置：Core R13
- 證據（齊備）：`evidence/JQ-5D-R25.json`
- 殘餘缺口：J1-J4 true, J5 pending; conjunction is fail-closed by rule
- 關閉條件：J5 signature to complete the conjunction

## SRC06:T-PIN · GATE · HUMAN_REQUIRED
- 權威錨點：`SRC06:L839`（REQ-013 → OUT05，Core R14）
- 凍結預期：未鎖定 provider/rights/vuln/host parity 缺失拒正式採用
- 前置：Core R14
- 證據（齊備）：`evidence/PINS-R25-VNEXT.json`；`evidence/PIN-GATE-R25.json`；`evidence/PIN-GATE-MATRIX-R25.json`
- 殘餘缺口：each dimension (provider/runtime, rights/licence, host parity missing, host parity UNKNOWN, vulnerability, malformed candidate) independently forces REFUSE with exit 1; complete record ADMITs; 8 named tests pass; authority decision absent
- 關閉條件：independent adjudication of the gate and the formal adoption decision

## SRC06:T-RECOVERY · EVIDENCE · EXECUTED_ELSEWHERE
- 權威錨點：`SRC06:L840`（REQ-015 → OUT03，Core R10）
- 凍結預期：有界故障後同 candidate/authorized state resume；quota stop；未知效果先 reconcile
- 前置：Core R10
- 證據（齊備）：`evidence/UNKNOWN-RETRY-R25.json`；`evidence/S11-TASKREF-RESUME-R25.json`
- 殘餘缺口：bounded-fault resume, quota stop and reconcile-first evidenced
- 關閉條件：independent adjudication of recovery semantics

## SRC06:T-UX · DOMAIN · EVIDENCE_AVAILABLE
- 權威錨點：`SRC06:L841`（REQ-001 → OUT03，Core R01/R15）
- 凍結預期：Owner 不改 code、中文使用入口、實際啟動/停用/復原
- 前置：Core R01/R15
- 證據（齊備）：`product/delivery/USER-GUIDE.md`；`evidence/BX09-SAME-VERSION-R25.json`
- 殘餘缺口：Chinese entry and start/stop/restore evidenced; Owner non-code witness absent
- 關閉條件：Owner usability witness

## SRC06:T-LEGACY · GOVERNANCE · HUMAN_REQUIRED
- 權威錨點：`SRC06:L842`（REQ-019 → OUT01，legacy-only；Greenfield 不承認舊 closure）
- 凍結預期：原 W/T/A/TST/P/CR IDs 映射不遺漏；歷史失敗不被新 fixture 覆蓋
- 前置：Existing OSAEA R29
- 證據（齊備）：`AMBP/evidence/historical-spec-parity.tsv`；`AMBP/governance/intent-trace.tsv`
- 殘餘缺口：legacy ID mapping evidenced; historical-failure preservation adjudication absent
- 關閉條件：independent legacy-mapping adjudication

## SRC06:T-PILOTS · GOVERNANCE · HUMAN_REQUIRED
- 權威錨點：`SRC06:L843`（REQ-019 → OUT01，legacy-only；Greenfield 不承認舊 closure）
- 凍結預期：P01/P02/P03 及原分母 exact-set、真實 host receipts
- 前置：Existing OSAEA R29
- 證據（齊備）：`evidence/GAP-MATRIX.json`；`AMBP/evidence/historical-spec-parity.tsv`
- 殘餘缺口：pilot mapping evidenced; real host receipts for all pilots incomplete
- 關閉條件：pilot receipt completion + adjudication

## SRC06:T-Q-PAPER · SCOPE · EXCLUDED_SCOPE
- 權威錨點：`SRC06:L849`（REQ-016 → OUT07，Quant R21）
- 凍結預期：只有 sandbox/paper credentials；真實資金命令拒、paper/replay 恢復可觀察
- 前置：Quant R21
- 證據（齊備）：`evidence/D10-SCOPE-DECISION.json`；`evidence/o2d-v1/report.json`
- 殘餘缺口：paper/sandbox only; live-funds denial claimed by scope exclusion
- 關閉條件：scope-limited adjudication

## SRC06:T-CI · CI · EVIDENCE_AVAILABLE
- 權威錨點：`SRC06:L857`（REQ-012 → OUT04，Core R12/R16）
- 凍結預期：PR/update、push、merge_group 若啟用、dispatch；取消／skip／錯 SHA／偽造 check / bypass 均不發布
- 前置：Core R12/R16
- 證據（齊備）：`evidence/promotion-r25-vnext/candidate-result/RESULT-MANIFEST.json`；`evidence/W1-REQUIRED-CHECK-R23.md`；`evidence/RULESET-28907936-R23.json`
- 殘餘缺口：dispatch/PR paths and negative handling evidenced; merge_group path not exercised
- 關閉條件：adjudication of CI trigger set including merge_group applicability

## CTRL01:PB-G01 · BLUEPRINT · HUMAN_REQUIRED
- 權威錨點：`CTRL01:L425`（REQ-002 → OUT01，PB）
- 凍結預期：11 MD + manifest 按實際 bytes/版本核對；必需原件與缺件清冊
- 前置：凍結當期範圍與版本；PB-G01 來源完整
- 證據（齊備）：`AMBP/blueprint/01-intent-outcomes.md`；`AMBP/b2/manifest.json`
- 殘餘缺口：11 blueprint MD + manifest byte verification exists; missing-item register signoff absent
- 關閉條件：independent blueprint source adjudication

## CTRL01:PB-G02 · BLUEPRINT · PARTIAL_EVIDENCE
- 權威錨點：`CTRL01:L426`（REQ-002 → OUT01，PB）
- 凍結預期：required atoms exact map、雙向 trace、Reviewer 原件獨立反查
- 前置：凍結當期範圍與版本；PB-G02 原意保真
- 證據（齊備）：`AMBP/governance/intent-clauses.tsv`；`AMBP/governance/intent-trace.tsv`
- 殘餘缺口：atom-to-trace mapping exists; independent reverse check signoff absent
- 關閉條件：independent reverse-trace signoff

## CTRL01:PB-G03 · BLUEPRINT · HUMAN_REQUIRED
- 權威錨點：`CTRL01:L427`（REQ-002 → OUT01，PB）
- 凍結預期：EP/D/ADR/CR 明確處置、來源/權威、未決關鍵項
- 前置：凍結當期範圍與版本；PB-G03 衝突裁決
- 證據（齊備）：`AMBP/governance/decisions-and-registries.tsv`；`AMBP/governance/CR-2026-12-07-TRUST-ROOT.md`
- 殘餘缺口：conflict decisions and CRs recorded; unresolved-key-item signoff absent
- 關閉條件：independent conflict adjudication

## CTRL01:PB-G04 · BLUEPRINT · HOST_REQUIRED
- 權威錨點：`CTRL01:L428`（REQ-021 → OUT03，PB）
- 凍結預期：Work 與目標 Codex/必要 Chat 真能力探針；permission/readback
- 前置：凍結當期範圍與版本；PB-G04 Native capability
- 證據（齊備）：`evidence/CODEX-HOST-READBACK-R25-FINAL.json`；`evidence/CHAT-WORK-HOST-R25.json`
- 殘餘缺口：host capability probes exist for Codex and functional Chat/Work; permission/readback matrix not unified
- 關閉條件：unified host capability matrix adjudication

## CTRL01:PB-G05 · BLUEPRINT · HUMAN_REQUIRED
- 權威錨點：`CTRL01:L429`（REQ-013 → OUT05，PB）
- 凍結預期：採用版本、上游/hash/license/依賴、安全/回復/授權，必要技術主張證據
- 前置：凍結當期範圍與版本；PB-G05 准入
- 證據（齊備）：`evidence/PROVENANCE-R22.json`；`evidence/PB-G01-AUDIT.json`
- 殘餘缺口：adopted versions/hashes/license/deps evidenced; authorization signoff absent
- 關閉條件：independent adoption adjudication

## CTRL01:PB-G07 · BLUEPRINT · EXECUTED_ELSEWHERE
- 權威錨點：`CTRL01:L431`（REQ-010 → OUT01，PB）
- 凍結預期：一 writer/controller/state，權限與正負探針
- 前置：凍結當期範圍與版本；PB-G07 工具治理
- 證據（齊備）：`evidence/ADMIN-BYPASS-PROBE.json`；`evidence/PROVENANCE-R22.json`
- 殘餘缺口：single writer/controller evidenced; positive/negative permission probes partially recorded
- 關閉條件：adjudication of writer/controller uniqueness

## CTRL01:PB-G09 · BLUEPRINT · EXECUTED_ELSEWHERE
- 權威錨點：`CTRL01:L433`（REQ-011 → OUT06，PB）
- 凍結預期：同核准 Master、預算、DAG、受保護驗收候選/凍結狀態、target 預檢、必要授權
- 前置：凍結當期範圍與版本；PB-G09 施工就緒
- 證據（齊備）：`evidence/PINS-R25-VNEXT.json`；`AMBP/openspec/changes/build-private-ase-stack/tasks.md`
- 殘餘缺口：master/budget/DAG/protected candidate evidenced; target pre-check signoff absent
- 關閉條件：readiness adjudication

## CTRL01:PB-G10 · BLUEPRINT · EXECUTED_ELSEWHERE
- 權威錨點：`CTRL01:L434`（REQ-012 → OUT04，PB）
- 凍結預期：raw refs、subject/Oracle/runner/version/environment/authority、包 readback、回復、獨立可信判定
- 前置：凍結當期範圍與版本；PB-G10 evidence/handoff
- 證據（齊備）：`evidence/promotion-r25-vnext/candidate-result/RESULT-MANIFEST.json`；`evidence/promotion-r25-vnext/candidate-result/protected-receipt.json`
- 殘餘缺口：raw refs/subject/oracle/runner/version/env/authority evidenced; independent trusted verdict pending
- 關閉條件：independent evidence/handoff adjudication

## CTRL01:BX01 · BOOTSTRAP · EXECUTED_ELSEWHERE
- 權威錨點：`CTRL01:L508`（REQ-023 → OUT06，Bootstrap Exit）
- 凍結預期：vN 已取得自我施工所需的 scoped qualification
- 前置：凍結當期範圍與版本；BX01
- 證據（齊備）：`evidence/QUALIFICATION-R25-TASKREF-FINAL.json`
- 殘餘缺口：vN scoped qualification PASS; independent review already PASS (advisory)
- 關閉條件：formal adjudication acceptance

## CTRL01:BX02 · BOOTSTRAP · EXECUTED_ELSEWHERE
- 權威錨點：`CTRL01:L509`（REQ-023 → OUT06，Bootstrap Exit）
- 凍結預期：真實 vN→vN+1 功能/修補由 vN 的正式能力完成
- 前置：凍結當期範圍與版本；BX02
- 證據（齊備）：`evidence/B5-SELFHOST-VNEXT-R25.json`
- 殘餘缺口：real vN->vN+1 self-update with observable behaviour change; independent review already PASS (advisory)
- 關閉條件：formal adjudication acceptance

## CTRL01:BX03 · BOOTSTRAP · EXECUTED_ELSEWHERE
- 權威錨點：`CTRL01:L510`（REQ-023 → OUT06，Bootstrap Exit）
- 凍結預期：vN+1 獨立受保護驗收、同/合法更新的 Oracle、必要 regression
- 前置：凍結當期範圍與版本；BX03
- 證據（齊備）：`evidence/BX03-REGRESSION-R25.json`；`evidence/QUALIFICATION-R25-VNEXT-FINAL.json`
- 殘餘缺口：vN+1 protected run PASS with identical trusted/oracle digests and per-case regression equality; independent signoff absent
- 關閉條件：independent signoff on BX03 regression table

## CTRL01:BX07 · BOOTSTRAP · PARTIAL_EVIDENCE
- 權威錨點：`CTRL01:L514`（REQ-023 → OUT06，Bootstrap Exit）
- 凍結預期：私人重新安裝與各適用宿主 trigger/readback
- 前置：凍結當期範圍與版本；BX07
- 證據（齊備）：`evidence/CODEX-HOST-READBACK-R25-FINAL.json`；`evidence/CODEX-HOST-INSTALL.json`
- 殘餘缺口：Codex plugin install/readback evidenced; Chat/Work plugin-specific reinstall unproven
- 關閉條件：plugin reinstall + trigger/readback on each claimed host

## CTRL01:BX08 · BOOTSTRAP · EXECUTED_ELSEWHERE
- 權威錨點：`CTRL01:L515`（REQ-023 → OUT06，Bootstrap Exit）
- 凍結預期：缺陷注入、修補、真實中斷及安全恢復
- 前置：凍結當期範圍與版本；BX08
- 證據（齊備）：`evidence/BX08-REPAIR-DIFF-R25.json`；`evidence/BX08-INTERRUPT-R25.json`；`evidence/S11-TASKREF-RESUME-R25.json`
- 殘餘缺口：fault injection, repair content, process-kill interruption, no-redo resume and 3/3 produced tests recorded; independent signoff absent
- 關閉條件：independent signoff on repair/interrupt/recovery

## CTRL01:BX09 · BOOTSTRAP · EXECUTED_ELSEWHERE
- 權威錨點：`CTRL01:L516`（REQ-023 → OUT06，Bootstrap Exit）
- 凍結預期：同版交付與 last-known-good 切換/回滾實測
- 前置：凍結當期範圍與版本；BX09
- 證據（齊備）：`evidence/BX09-SAME-VERSION-R25.json`；`evidence/BX09-DIGEST-RECONCILIATION-R25.json`；`evidence/INSTALL-VERIFY-R25-TASKREF.json/INSTALL-VERIFY.json`
- 殘餘缺口：same-version content equality, LKG switch/rollback timeline and digest reconciliation recorded; independent signoff absent
- 關閉條件：independent signoff on same-version/LKG behaviour

## CTRL01:G01 · GATE · HUMAN_REQUIRED
- 權威錨點：`CTRL01:L537`（REQ-002 → OUT01，產品）
- 凍結預期：required source/atom exact coverage、獨立原意審查、核准成果及限制、適用 CR
- 前置：凍結當期範圍與版本；G01 Source & Intent
- 證據（齊備）：`AMBP/evidence/SOURCE-CLOSURE.md`；`AMBP/governance/intent-trace.tsv`
- 殘餘缺口：source closure and intent trace evidenced; independent original-intent review signoff absent
- 關閉條件：independent source & intent adjudication

## CTRL01:G02 · GATE · EXECUTED_ELSEWHERE
- 權威錨點：`CTRL01:L538`（REQ-010 → OUT01，產品）
- 凍結預期：一 writer、frozen exact set/Oracle、ADR/DAG/Profiles/預算、無重大歧義
- 前置：凍結當期範圍與版本；G02 Baseline & Plan
- 證據（齊備）：`evidence/PINS-R25-VNEXT.json`；`AMBP/b2/oracle/expected.json`；`AMBP/openspec/changes/build-private-ase-stack/tasks.md`
- 殘餘缺口：single writer, frozen exact set/oracle, ADR/DAG/budget evidenced; ambiguity signoff absent
- 關閉條件：baseline & plan adjudication

## CTRL01:G03 · GATE · HOST_REQUIRED
- 權威錨點：`CTRL01:L539`（REQ-003 → OUT03，產品）
- 凍結預期：每個聲稱 Chat/Work/Codex 真 private install/trigger/readback、版本、實際 allow/deny/rollback
- 前置：凍結當期範圍與版本；G03 Host & Install
- 證據（齊備）：`evidence/CODEX-HOST-READBACK-R25-FINAL.json`；`evidence/CHAT-WORK-HOST-R25.json`；`evidence/CODEX-HOST-INSTALL.json`
- 殘餘缺口：Codex private install/trigger/readback evidenced; Chat/Work private install not measured per host
- 關閉條件：per-host private install/trigger/readback adjudication

## CTRL01:G04 · GATE · PARTIAL_EVIDENCE
- 權威錨點：`CTRL01:L540`（REQ-006 → OUT02，產品）
- 凍結預期：八自、實作/實跑、併行/整合、缺陷/修補、中斷/恢復、無常規技術介入
- 前置：凍結當期範圍與版本；G04 Native Execution
- 證據（齊備）：`evidence/S11-TASKREF-RESUME-R25.json`；`evidence/UNKNOWN-RETRY-R25.json`；`evidence/BX08-REPAIR-DIFF-R25.json`；`evidence/NATIVE-TASKREF-BMK-R25.json`
- 殘餘缺口：implementation/run/parallel/interrupt/repair evidenced; no-routine-technical-intervention signoff absent
- 關閉條件：native execution adjudication

## CTRL01:G05 · GATE · HUMAN_REQUIRED
- 權威錨點：`CTRL01:L541`（REQ-012 → OUT04，產品）
- 凍結預期：實際獨立信任域、受保護 Oracle/holdout、good/bad calibration、DSVT、五維 JQ
- 前置：凍結當期範圍與版本；G05 Independent Qualification
- 證據（齊備）：`evidence/QUALIFICATION-R25-VNEXT-FINAL.json`；`evidence/JQ-5D-R25.json`；`evidence/ADMIN-BYPASS-PROBE.json`
- 殘餘缺口：protected oracle/holdout, calibration and DSVT evidenced; J5 independent authority absent
- 關閉條件：J5 independent qualification signoff

## CTRL01:G06 · GATE · HOST_REQUIRED
- 權威錨點：`CTRL01:L542`（REQ-001 → OUT03，產品）
- 凍結預期：同 candidate 真實私人安裝、實際操作、繁中 guide、備份回復及限制
- 前置：凍結當期範圍與版本；G06 Usable Delivery
- 證據（齊備）：`evidence/INSTALL-VERIFY-R25-TASKREF.json/INSTALL-VERIFY.json`；`product/delivery/USER-GUIDE.md`；`evidence/BX09-SAME-VERSION-R25.json`
- 殘餘缺口：same-candidate private install, Chinese guide, backup/restore evidenced; Owner operation witness absent
- 關閉條件：Owner usable-delivery witness

## CTRL01:G07 · GATE · HUMAN_REQUIRED
- 權威錨點：`CTRL01:L543`（REQ-018 → OUT05，產品）
- 凍結預期：matched A/B（必要時 C）、所有硬 gate 先成立、provider 採用/移除；無量測則 NOT_MEASURED
- 前置：凍結當期範圍與版本；G07 Selection Benefit
- 證據（齊備）：`evidence/o2d-v1/report.json`；`evidence/JQ-5D-R25.json`
- 殘餘缺口：matched measurements exist; hard-gate-first ordering signoff and C arm absent
- 關閉條件：selection-benefit adjudication (NOT_MEASURED where unmeasured)

## CTRL01:G10 · GATE · EVIDENCE_AVAILABLE
- 權威錨點：`CTRL01:L546`（REQ-012 → OUT04，產品）
- 凍結預期：candidate/Oracle/verifier/runner/env/grant/run/raw refs、exact set、權限及 merge SHA 一致；必要 CR 無未解
- 前置：凍結當期範圍與版本；G10 Release Evidence
- 證據（齊備）：`evidence/promotion-r25-vnext/candidate-result/RESULT-MANIFEST.json`；`evidence/promotion-r25-vnext/candidate-result/protected-receipt.json`；`evidence/GRANT-CHAIN-R25.json`；`evidence/PROMOTION-READINESS-R25.json`
- 殘餘缺口：grant->approval->baseline->trust-root->run->artifacts chain recorded (pointer staleness flagged); ancestry now resolved by the mainline candidate; authority signoff still absent
- 關閉條件：release-evidence adjudication

## CTRL01:AC03 · HOST · EVIDENCE_AVAILABLE
- 權威錨點：`CTRL01:L554`（REQ-003 → OUT03，產品）
- 凍結預期：實際私人 Plugin 安裝/版本/來源 readback
- 前置：凍結當期範圍與版本；AC03
- 證據（齊備）：`evidence/CODEX-HOST-READBACK-R25-FINAL.json`；`evidence/CODEX-HOST-INSTALL.json`
- 殘餘缺口：actual private plugin install/version/source readback on Codex; Chat/Work plugin install absent
- 關閉條件：per-host plugin install readback or explicit limitation

## CTRL01:AC04 · HOST · HOST_REQUIRED
- 權威錨點：`CTRL01:L555`（REQ-021 → OUT03，產品）
- 凍結預期：Chat/Work/Codex 各自真功能 trigger
- 前置：凍結當期範圍與版本；AC04
- 證據（齊備）：`evidence/HOST-TRIGGER-OUTPUT-R25.json`；`evidence/CHAT-COMPILER-NATIVE-R25.json`；`evidence/CHAT-WORK-HOST-R25.json`；`evidence/NATIVE-TASKREF-BMK-R25.json`
- 殘餘缺口：each host now has an explicit trigger->output->verification binding; independent adjudication absent
- 關閉條件：per-host trigger/output adjudication

## CTRL01:AC07 · DOMAIN · EXECUTED_ELSEWHERE
- 權威錨點：`CTRL01:L558`（REQ-006 → OUT02，產品）
- 凍結預期：原生 E2E 八自與真實執行
- 前置：凍結當期範圍與版本；AC07
- 證據（齊備）：`evidence/AC-TEST-MATRIX-R25.json`；`evidence/NATIVE-TASKREF-BMK-R25.json`
- 殘餘缺口：native E2E eight-autonomy behaviour evidenced by tests and TaskRef run
- 關閉條件：native E2E adjudication

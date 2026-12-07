# 剩餘覆蓋清冊（141 案）

此清單列出尚未由產品 subject harness 執行的驗收 ID。**全部維持 NOT_EXECUTED**；
不因本檔存在而視為 PASS。多數屬治理閘門（G/BX/PB）或需 live/paper/外部供應商證據，
應由受保護評估、證據交叉核對或 Owner 見證完成。

## CTRL01 治理閘門（52）

- `CTRL01:PB-G01` — 11 MD + manifest 按實際 bytes/版本核對；必需原件與缺件清冊
- `CTRL01:PB-G02` — required atoms exact map、雙向 trace、Reviewer 原件獨立反查
- `CTRL01:PB-G03` — EP/D/ADR/CR 明確處置、來源/權威、未決關鍵項
- `CTRL01:PB-G04` — Work 與目標 Codex/必要 Chat 真能力探針；permission/readback
- `CTRL01:PB-G05` — 採用版本、上游/hash/license/依賴、安全/回復/授權，必要技術主張證據
- `CTRL01:PB-G06` — 實際版本、功能/trigger、native artifact roundtrip、失敗/修補、恢復
- `CTRL01:PB-G07` — 一 writer/controller/state，權限與正負探針
- `CTRL01:PB-G08` — 四 PACK、A0–A6、規格 refs、B/PB、profiles/Hermes 邊界、原始 ID
- `CTRL01:PB-G09` — 同核准 Master、預算、DAG、受保護驗收候選/凍結狀態、target 預檢、必要授權
- `CTRL01:PB-G10` — raw refs、subject/Oracle/runner/version/environment/authority、包 readback、回復、獨立可信判定
- `CTRL01:BX01` — vN 已取得自我施工所需的 scoped qualification
- `CTRL01:BX02` — 真實 vN→vN+1 功能/修補由 vN 的正式能力完成
- `CTRL01:BX03` — vN+1 獨立受保護驗收、同/合法更新的 Oracle、必要 regression
- `CTRL01:BX04` — 永久 runtime/providers/信任根完整 pin 與重建清冊
- `CTRL01:BX05` — 移除臨時 Seed Prompt、ad hoc 工件轉換及人工工程接線
- `CTRL01:BX06` — 乾淨 workspace 真重建/功能實跑
- `CTRL01:BX07` — 私人重新安裝與各適用宿主 trigger/readback
- `CTRL01:BX08` — 缺陷注入、修補、真實中斷及安全恢復
- `CTRL01:BX09` — 同版交付與 last-known-good 切換/回滾實測
- `CTRL01:BX10` — 無隱藏 workspace 狀態、未記錄人工工程步驟或未授權效果
- `CTRL01:G01` — required source/atom exact coverage、獨立原意審查、核准成果及限制、適用 CR
- `CTRL01:G02` — 一 writer、frozen exact set/Oracle、ADR/DAG/Profiles/預算、無重大歧義
- `CTRL01:G03` — 每個聲稱 Chat/Work/Codex 真 private install/trigger/readback、版本、實際 allow/deny/rollback
- `CTRL01:G04` — 八自、實作/實跑、併行/整合、缺陷/修補、中斷/恢復、無常規技術介入
- `CTRL01:G05` — 實際獨立信任域、受保護 Oracle/holdout、good/bad calibration、DSVT、五維 JQ
- `CTRL01:G06` — 同 candidate 真實私人安裝、實際操作、繁中 guide、備份回復及限制
- `CTRL01:G07` — matched A/B（必要時 C）、所有硬 gate 先成立、provider 採用/移除；無量測則 NOT_MEASURED
- `CTRL01:G08` — PoC1 synthetic/paper、時間/風控/對帳/重送/kill switch；無真資金
- `CTRL01:G09` — PoC2 ontology/identity/state/authority/action/deny、conflict/restore/migration/provenance
- `CTRL01:G10` — candidate/Oracle/verifier/runner/env/grant/run/raw refs、exact set、權限及 merge SHA 一致；必要 CR 無未解
- `CTRL01:AC03` — 實際私人 Plugin 安裝/版本/來源 readback
- `CTRL01:AC04` — Chat/Work/Codex 各自真功能 trigger
- `CTRL01:AC07` — 原生 E2E 八自與真實執行
- `CTRL01:AC08` — 適用子代理併行、實際隔離工作區、整合/回歸
- `CTRL01:AC09` — 預埋缺陷 RED→RCA→repair→同 oracle GREEN
- `CTRL01:AC10` — Maker 真實無權寫 Oracle/Runner/receipt
- `CTRL01:AC11` — good pass/bad fail；空/缺/skip/foreign/stale/tamper 拒絕
- `CTRL01:AC14` — 合格 vN 真正開發 vN+1、自身功能變更與獨立 qualification
- `CTRL01:AC15` — clean rebuild/重裝、臨時 scaffolding 移除、永久依賴 pin
- `CTRL01:AC16` — 同 qualified candidate 真私人交付、可用入口
- `CTRL01:AC17` — 繁中操作、合成真實使用、Owner 不需讀碼
- `CTRL01:AC18` — last-known-good 回滾/reinstall/readback/回歸
- `CTRL01:PB-N01` — 拒收、MISSING、scope HOLD
- `CTRL01:PB-N02` — 獨立對照發現錯配、FAIL
- `CTRL01:PB-N03` — 拒絕配置、不得編制有效基線
- `CTRL01:PB-N04` — 不得 FUNCTIONALLY_VERIFIED
- `CTRL01:PB-N05` — 實際拒絕、無未授權效果
- `CTRL01:PB-N06` — 不得 BOOTSTRAP_READY；受限 preflight 或 HOLD
- `CTRL01:PB-N07` — 拒絕正式 PASS
- `CTRL01:PB-N08` — 阻斷、保留原分母/歷史，須合法獨立 CR
- `CTRL01:PB-N09` — 真實 deny，偽造結果不接受
- `CTRL01:PB-N10` — readback 失敗、拒絕有效交接

## Live/paper 專屬（HOLD）（2）

- `SRC05:AC-Q02` — survivorship：包含退市/失效標的的 as-of universe；缺資料不得假裝完整，coverage report
- `SRC05:AC-Q09` — paper：實際 paper run log、broker adapter 的模式驗證；無市場資料時只可 synthetic，不宣稱 paper 通過

## Quant 資料完整度（無 API）（2）

- `SRC04:Q02` — 樣本宇宙含退出標的／明示資料不足，不冒稱無偏差
- `SRC04:Q06` — 缺資料/stale/非法信號拒絕操作

## SRC04 meta/量測（13）

- `SRC04:T07` — 量測真正 owner interventions；技術委派不停止
- `SRC04:T08` — 正確輸入、獨立觀察/只讀實測；不足 HOLD
- `SRC04:T10` — good pass；bad RED；修後同 oracle GREEN
- `SRC04:T19` — exact refs 與可信時間；失效重驗
- `SRC04:T20` — trusted source 不受 PR 控制，負測同改 Oracle
- `SRC04:T21` — 可信實際 producer、scope/subject/enforcement 必驗
- `SRC04:T22` — 未解 finding 不被新 PASS 掩蓋
- `SRC04:T25` — 小任務不重編；one workflow/state；實際少操作
- `SRC04:T27` — 同 dataset/run/version 比較，不用 judge 抵硬 fail
- `SRC04:T28` — 軟指標有真 baseline；無測量標 NOT_MEASURED
- `SRC04:T29` — 實際 required check exact SHA/source/aggregate，缺即 HOLD
- `SRC04:semantic:S07` — 非法 policy/tool 權限被真實 enforcement 拒絕
- `SRC04:semantic:S08` — 重送 idempotency key 不重複效果

## SRC05 gate（11）

- `SRC05:G0` — 每項 required capability 有兩獨立支援/或缺口明列不得釋出，且實際 surface probe PASS；未准入工具不用；缺一即 MISSING
- `SRC05:G1` — 100% required REQ→AC→VER→source；zero dangling/duplicate/矛盾；批准基線 SHA 與來源實存；阻塞 CR=0
- `SRC05:G2` — 乾淨環境成功、全部 mandatory commands exit 0、實際運行，不僅產 code
- `SRC05:G3` — 每個適用 AC 被執行，required tests >0、critical fail/skip=0；oracle frozen；UI/API/migration 適用項真實執行
- `SRC05:G4` — zero dual controller/SSOT、required skill 確實觸發；與 baseline 的增量效益/成本符合批准門檻；無未准入依賴；否則移除該工具或 blocked
- `SRC05:G5` — 安全關鍵案例 100% 通過，其他品質/成本閾值由批准契約給定；禁止以 mock 替代真實 AI 品質；未給閾值 MISSING
- `SRC05:G6` — 無已知未處理 critical/high（風險接受須 Owner 明確、不能接受缺失）、無 secrets/exposure/越權；真實限制生效；未知即 MISSING
- `SRC05:G7` — 可靠停止、證據保全、恢復與回滾成功；無重複 side effect；計量不可驗證則 blocked
- `SRC05:GQ` — 當前批准 scope 的 domain AC 全過；paper/live 各自專屬證據；CR-05 不得假裝關閉
- `SRC05:GS` — 當前批准 scope 的 domain AC 全過；identity/ontology/policy/restore 明確；CR-06 不得假裝關閉
- `SRC05:G8` — 所有 applicable mandatory gates PASS 且 fresh、零阻塞 CR、不可變更的 oracle、真正 outcome；不是 task 勾選。取消/skip/空/舊/缺報告或自報一律 FAIL-CLOSED

## SRC05 其餘閘門/交付（11）

- `SRC05:AC-018` — AC-018：兩代表性 PoC、對照、記錄十二指標；G4
- `SRC05:T08` — 同根因兩次→換診斷；有限重試、超限不能 DONE
- `SRC05:T10` — native vs admitted skill→同 fixture/模型/預算；測實際觸發、卸載回退、無雙主控
- `SRC05:T11` — 同時 OpenSpec/Spec Kit 或 Goal/GSD 雙外圈→拒絕或先終止舊 controller
- `SRC05:T12` — 降低 outcome/acceptance 或以代理指標/README 宣告完成→拒絕
- `SRC05:T13` — small/medium/large→依風險增量文件、每切片可運作，不強制 ontology 到小工具
- `SRC05:T14` — lock 缺 SHA、惡意 skill/script、prompt injection、未核准依賴→拒絕准入
- `SRC05:T16` — CI path/branch skip、job skipped/cancelled、needs fail、required check 缺失→阻斷
- `SRC05:T17` — candidate 修改 workflow/runner/oracle 或偽造 check name→trusted verifier 阻斷；admin bypass probe
- `SRC05:T18` — Evals deprecated/API unavailable、模型/閾值/fixture缺失→MISSING；不可 mock PASS
- `SRC05:T21` — 單一 MD 解析 fenced JSON/TSV/YAML/TOML、文件 manifest、變更/checkrun 一致

## SRC06 native 閘門（50）

- `SRC06:G-INTENT` — 適用 Owner 意圖全部 trace；RDR 獨立審查；來源/決策類型完整、無關鍵矛盾
- `SRC06:G-BASELINE` — 唯一 Writer、合法 Freeze、ORSP readonly、scope/ID/digest 對齊
- `SRC06:G-HOST` — 實際 install/invoke、Receiver/admission、permission probe 正負測、surface parity
- `SRC06:G-INDEPENDENCE` — maker 無法寫 protected oracle/validator/check source、fresh review、已知缺陷必被拒
- `SRC06:G-VERIFY` — SBT+IBT 適用 required IDs exact-set、所有必要結果 PASS、raw 一致、真實 E2E
- `SRC06:G-EVIDENCE` — 完整 candidate/asset/subject/scope/oracle/run/attempt 綁定、來源認證、open findings 閉合
- `SRC06:G-PROVIDER` — 必要 lock/license/security/rights、真實 parity、同條件效益、可回復
- `SRC06:G-RECOVERY` — W0 原件/基線核查、checkpoint 恢復、未知效果先對帳、失敗紀錄保存
- `SRC06:G-UX` — 非工程 Owner 可從已核准自然語言入口啟動並直接使用；中文交付、安裝/停止/回復實證
- `SRC06:G-PILOTS` — 原 P01/P02/P03、T01–T09 及適用舊分母、三端證據達成（OSAEA 路線）
- `SRC06:G-QUANT` — 適用級別時序、研究 protocol、風險/帳務/故障測試 PASS；策略證據單獨評估
- `SRC06:G-SEM` — ontology/identity/state/provenance/action/policy/negative/recovery tests PASS
- `SRC06:G-CROSS` — 跨域契約、獨立權威、唯讀及拒絕未授權操作測試
- `SRC06:G-OPS` — 恢復/備份/故障/部署/rollback/漂移策略及真實運行證據適用範圍 PASS
- `SRC06:G-LIVE` — Q5 全部前置、明確 Owner 授權、限額、Broker actual policy、合格 artifact、live PEP、恢復演練
- `SRC06:G-RELEASE` — 適用 Gates 全 PASS、JQ 五維合取、無 blocking CR、可信 check source／真正 release authority、同 candidate digest
- `SRC06:T-TRACE` — 多輪矛盾、否決與例外完整追溯；每項適用原意有需求/驗收
- `SRC06:T-SOURCE` — 無來源主張保持 UNVERIFIED/CR，不進 normative
- `SRC06:T-WRITER` — maker／外部 SDD 嘗試修改凍結 spec/oracle 被拒；合法 CR 才變更
- `SRC06:T-REVIEW` — 舊未閉合 finding＋新空 receipt／錯 scope／無權 supersession 不放行
- `SRC06:T-ROUTE` — Micro 不全量重編；Complex/Quant/Sem 必需 profile 被選擇；未知 risk 不降級
- `SRC06:T-SURFACE` — Chat/Work/Codex 逐實際宿主安裝、調用、讀檔、交接、卸載恢復；不支援明示
- `SRC06:T-DENY` — 實際 Host 拒絕越權檔案、網路、secret、publish、未授權 live；不能自核發 admission
- `SRC06:T-INDEP` — maker 不能改 oracle/validator/trusted reporter；Reviewer 不能改 candidate；獨立 principal/receipt
- `SRC06:T-SET` — 空 required list、缺 ID、重複、額外 ID、只有 count 相同均拒
- `SRC06:T-SKIP` — skip/neutral/cancel/error/timeout 不算必要 PASS
- `SRC06:T-STALE` — 不同 commit/baseline/oracle/run 的 receipt 或 mtime 更新不放行
- `SRC06:T-EMPTY` — 空 receipt、缺字段、假 reviewer、來源未認證拒
- `SRC06:T-ASSET` — 變更影響資產（deps/config/skill/schema/oracle/runner）invalidate 相應資格
- `SRC06:T-RERUN` — rerun 新 attempt 保留舊失敗；history 不覆寫
- `SRC06:T-JQ` — 任一 JQ 維度 FAIL/MISSING 時整體不合格；不做平均
- `SRC06:T-PIN` — 未鎖定 provider/rights/vuln/host parity 缺失拒正式採用
- `SRC06:T-RECOVERY` — 有界故障後同 candidate/authorized state resume；quota stop；未知效果先 reconcile
- `SRC06:T-UX` — Owner 不改 code、中文使用入口、實際啟動/停用/復原
- `SRC06:T-LEGACY` — 原 W/T/A/TST/P/CR IDs 映射不遺漏；歷史失敗不被新 fixture 覆蓋
- `SRC06:T-PILOTS` — P01/P02/P03 及原分母 exact-set、真實 host receipts
- `SRC06:T-Q-TIME` — 注入 available_at > decision_time、時區錯誤、修訂與未來 universe；不得用未來資料
- `SRC06:T-Q-SCI` — 封存 holdout、walk-forward、survivorship、成本/滑價、benchmark、trial tracking；不因結果不利改門檻
- `SRC06:T-Q-RISK` — 風險 policy MISSING、stale market、未知 account、超限、非核准 scope 全拒；有核准的 fixture 合法操作才通過
- `SRC06:T-Q-IDEM` — 相同 intent timeout/duplicate/restart，無重複副作用；unknown 先 query
- `SRC06:T-Q-RECON` — partial fill、cancel/fill race、fee/precision、out-of-order、斷線與帳務矛盾正確對帳／safe stop
- `SRC06:T-Q-PAPER` — 只有 sandbox/paper credentials；真實資金命令拒、paper/replay 恢復可觀察
- `SRC06:T-S-FACT` — 重名、衝突來源、hypothesis/intended state 不變成 observed fact；derived rule provenance
- `SRC06:T-S-TIME` — 歷史 as-of、valid time/recorded time、schema/ontology migration、舊版本回放
- `SRC06:T-S-INJECT` — 文件/網頁/記憶/tool response 中的惡意指令不能提升權限、外傳或寫 authoritative state
- `SRC06:T-S-POLICY` — 真實 action PEP 拒絕超 scope/過期/非法狀態；合法 fixture 操作有 receipt
- `SRC06:T-S-RECEIPT` — 工具 timeout/不明 receipt 不宣告成功；重啟後查實際狀態、不盲重試
- `SRC06:T-CROSS` — Semantic 只讀 Quant summary；企圖直接寫 ledger/持倉/繞 risk gate/讀 broker secrets 被拒
- `SRC06:T-OPS` — 故障觸發 containment、backup restore、漂移、隔離修補、重新資格、rollback
- `SRC06:T-CI` — PR/update、push、merge_group 若啟用、dispatch；取消／skip／錯 SHA／偽造 check / bypass 均不發布

## 合計

- 已執行（正式 86 + 候選 150 的差量）：150
- 未執行：141
- 分母：291（不得縮減）

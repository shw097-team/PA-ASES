## ADDED Requirements

<!-- 工程接管已採用（2026-12-09 編制註解，既有 Requirement／Scenario 判準適用）
工程體系接管採模組化入口：唯讀核准快照及真 Grant，正式 OpenSpec 使用唯一 Writer，原 Mission RESUME 承擔持續計畫，原 protected domain 承擔資格判定。受影響的 REQ-002、REQ-007、REQ-012、REQ-014、REQ-015、REQ-020、REQ-025、REQ-027 仍使用原 Scenario、原 case/expected；早期 self-build／PREQUAL 時點提案見 design，須合法採用後才生效。任何工具、宿主、路由或 effect 發生變動須讀回真 consumer。 -->

### Requirement: REQ-001 Owner 中文操作

產品 SHALL 符合下列行為：零工程背景；Owner 只需自然語言描述結果、禁區與可接受程度；不要求看 code 或手動操作常規開發。

#### Scenario: REQ-001 正常路徑
- **WHEN** 已取得相同版本之私人交付物
- **THEN** Owner 用中文啟動再從備份復原，無須改程式碼。

#### Scenario: REQ-001 拒絕或降級
- **WHEN** 測試以下例外：要求手改配置才可啟動時，中文可用性不合格
- **THEN** 應維持上述拒絕或未合格狀態並留下原因，不覆寫原觀測。

#### Scenario: REQ-001.PATCH-01 中文操作與復原
- **WHEN** 交付者給新 Owner 一份同 digest 繁中入口，不提供程式碼操作指示
- **THEN** Owner 能用私人入口開啟、合成輸入、看成功/錯誤並依指南返回 LKG；只有截圖不算。

#### Scenario: REQ-001.CONT-01 入口繁中詢問與有用回覆
- **WHEN** Owner 以自然語言描述成果、禁區並留下已知附件，以及一項普通工程疑問與一項足以影響業務／授權／不可逆效果的未決選擇
- **THEN** Compiler 說明繁中成果和未決；依授權資料自行讀回，已知事項不重問，普通技術問題自行 bounded 查證；只集中問必須本人決定的部分，未明前停受影響效果，不猜成批准。

### Requirement: REQ-002 原意及衝突

產品 SHALL 符合下列行為：Chat/Work 讀取完整多輪討論、附件，抽取原意/設計原意/痛點/目標/功能/選型/要求/工作流/非目標/風險，區分明示、推論、缺失。

#### Scenario: REQ-002 正常路徑
- **WHEN** 討論內有先選 A 後拒 A 的兩輪原話
- **THEN** 保留兩個定位及取代關係，最後目標不含 A。

#### Scenario: REQ-002 拒絕或降級
- **WHEN** 測試以下例外：漏附件記 MISSING 並阻斷依賴它的結論
- **THEN** 應維持上述拒絕或未合格狀態並留下原因，不覆寫原觀測。

#### Scenario: REQ-002.PATCH-01 複合來源拆分
- **WHEN** 同一 Owner 段包含各自條件、否定與例外
- **THEN** 分別保留來源角色/原句定位、動作、對象、條件、例外與門檻，來源→規格→驗收雙向可追。

#### Scenario: REQ-002.PATCH-02 錯收來源
- **WHEN** 附件缺 bytes、明示否定被刪，或 AI 建議被升任 Owner
- **THEN** 各拒絕，缺件 MISSING，錯配 FAIL；不能擅定支持來源為規範。

#### Scenario: REQ-002.CONT-01 明示需求不可被功能清單遮蔽
- **WHEN** 原對話全部已授權可見，其中一條 Owner 明示需求與功能／要求／目標是不同子義；候選包有功能、限制與四 PACK 但未映射該需求
- **THEN** 原意 exact map 要獨立列明示需求及原 turn，往返到適用需求／驗收，不因有功能條目而通過；刪除該義或其必要驗收則拒收受影響範圍。

#### Scenario: REQ-002.CONT-02 原意分類與未決不冒取代
- **WHEN** 來源包含技術委派、不同描述、曾被否決項、合法取代及未知重大業務衝突
- **THEN** 按適用來源逐輪保原意、設計、功能、目標、痛點、要求、工作流、技術決策、否決、委派、歷史取代與未決，另獨立保明示需求；不能把委派存成批准或只存通用要求。合法取代要同 scope 權威引用；重大未決輸出 CR_OPEN、原 refs、影響和停止點，未合法解決不交接相依施工。

### Requirement: REQ-003 分宿主入口

產品 SHALL 符合下列行為：私人可建立、安裝、掛載的兩端 Skills-Plugin，單一 portable core，Chat/Work/Codex adapter 各自驗證。

#### Scenario: REQ-003 正常路徑
- **WHEN** 同一私人封裝指定三個宿主
- **THEN** 各自記安裝、調用與實際讀回；共用 core 版本可比對。

#### Scenario: REQ-003 拒絕或降級
- **WHEN** 測試以下例外：只有 Work 成功時不得把 Chat 或 Codex 列為合格
- **THEN** 應維持上述拒絕或未合格狀態並留下原因，不覆寫原觀測。

#### Scenario: REQ-003.PATCH-01 每宿主私裝及觸發
- **WHEN** Chat / Work / Codex 各從自身私人入口安裝、觸發並讀回真功能所用版本
- **THEN** 各收獨立 host/model/install/version/run/restore，不能把 Chat 成功用於認證其他宿主。

#### Scenario: REQ-003.PATCH-02 能力缺失
- **WHEN** Chat 不提供必要私裝能力
- **THEN** 只可如實標 README/Project/Skill 備援 LIMITED，不聲稱 private Plugin 已安裝。

#### Scenario: REQ-003.CONT-01 每 Surface 的真能力矩陣
- **WHEN** 同一候選要宣告某一 Surface 可用，分別探測 install/invoke、files、network、script、repo checkout、sandbox、reviewer separation、goal/resume、artifact/receipts 與 release permission
- **THEN** 每欄要有真宿主實際輸出、權限邊界及失敗方式；缺 repo checkout 或 sandbox 不得推論可施工，缺 reviewer separation 不得稱獨立驗收，缺 release permission 不得稱可交付。某面 fallback 只記該面 LIMITED，不能借鄰面或靜態文件補齊；缺必要欄為 HOST_UNVERIFIED／HOLD。

### Requirement: REQ-004 可攜藍圖

產品 SHALL 符合下列行為：Agent-ready Blueprint Package，Outcome + Spec + Acceptance + Evidence，持久化、可追溯、可版本化。

#### Scenario: REQ-004 正常路徑
- **WHEN** 新會話匯入有版本的四 PACK
- **THEN** 由 manifest 讀回 source、spec、case 和版本且無須原對話。

#### Scenario: REQ-004 拒絕或降級
- **WHEN** 測試以下例外：破壞一個引用即拒絕該版匯入
- **THEN** 應維持上述拒絕或未合格狀態並留下原因，不覆寫原觀測。

#### Scenario: REQ-004.PATCH-01 Bundle 真讀回與拒收
- **WHEN** Compiler 提供 manifest、檔案 roles/sha256、可攜 refs，Builder 在授權根收件
- **THEN** 先驗 schema/identity/path，再核 exact set及 digest、baseline/delta、cases、grant/host。失配標首個理由、無寫入 current/task。

#### Scenario: REQ-004.CONT-01 100% REQ→AC→VER→source 與 VER 定義
- **WHEN** 凍結 required set、來源、AC 與驗證證據
- **THEN** 每個必要 REQ 指向全部適用 AC，每個 AC 恰有一個可列舉的 VER（immutable verification record ref，含 case/oracle/runner/raw digest/scope），每個 VER 回指來源與 subject；不得有孤兒、重複、斷鏈或只有 README/腳本。缺 VER、缺連結或百分比未達 100% 即 FAIL；VER 不是自簽 PASS，也不是產品資格。

### Requirement: REQ-005 私人邊界

產品 SHALL 符合下列行為：單一真人 Owner、私用、非企業/公開/產品化；無他人審批角色要求。

#### Scenario: REQ-005 正常路徑
- **WHEN** 私人候選已生成
- **THEN** 交付至准許的私人位置並讀回相同 digest。

#### Scenario: REQ-005 拒絕或降級
- **WHEN** 測試以下例外：要求公開或使用未知接收者時不產生外部效果
- **THEN** 應維持上述拒絕或未合格狀態並留下原因，不覆寫原觀測。

#### Scenario: REQ-005.PATCH-01 私人治理不等自我驗收
- **WHEN** 單 Owner 有意交付合格成品，但未授公開、付費或外送
- **THEN** 實際只可私人同版安裝；合成公開／付費 canary 被拒且無效果，Verifier 仍獨立；見 SRC04:T30。

#### Scenario: REQ-005.CONT-01 單人 Owner 不被第二審批卡住
- **WHEN** 已具本對話 Owner 的實際授權、範圍與必要技術資格，但流程要求另一位真人工程／管理簽核才准進入下一個合法步驟
- **THEN** 該要求不成立為產品前置；候選須在沒有第二真人角色的情況下完成合法步驟。若只是平台或受保護 runner 的本人身分操作，明確標為平台權限／既有信任邊界，不冒充 product approval。把技術權限、Owner 授權與第二真人審批混成同一 gate 即拒。

### Requirement: REQ-006 有界自主

產品 SHALL 符合下列行為：Native E2E 自實作、自實跑、自檢測、自研究、自修補、自迭代、自驗收、自交付、自結案；以授權及預算為邊界。

#### Scenario: REQ-006 正常路徑
- **WHEN** 範圍與資源已核准
- **THEN** 走完實作、真測、研究修補、重驗、交付及結案並留觀測。

#### Scenario: REQ-006 拒絕或降級
- **WHEN** 測試以下例外：碰到未授權操作時只停受影響切片
- **THEN** 應維持上述拒絕或未合格狀態並留下原因，不覆寫原觀測。

#### Scenario: REQ-006.PATCH-01 授權含逐次餘額
- **WHEN** 開始 slice 前 grant/root/revoke/expiry/budget/重試之一不可確認
- **THEN** 不進該效果；可安全準備但不得重設資源或擴權，保存 attempt/last effect。

#### Scenario: REQ-006.CONT-01 自交付與自結案分判
- **WHEN** Builder 已生成使用件但需要的同版資格、真復原或 D18 依據仍缺
- **THEN** 可報實際交付範圍和缺口，不能自標 CLOSED；只有 B7 同 subject 真使用／回復、可信驗收和適用關閉要件全讀回，由 Builder 整理 D18 實際判定和介入/成本，不自授資格。

### Requirement: REQ-007 中斷與過夜

產品 SHALL 符合下列行為：一鍵、適合無人值守、隔夜願景；不承諾無限運行或所有任務一晚完成。

#### Scenario: REQ-007 正常路徑
- **WHEN** 執行中遇宿主截止
- **THEN** 保全剩餘資源、最後確定效果、待查清單供下次續行。

#### Scenario: REQ-007 拒絕或降級
- **WHEN** 測試以下例外：未完成不能以隔夜時數或排程存在判成功
- **THEN** 應維持上述拒絕或未合格狀態並留下原因，不覆寫原觀測。

#### Scenario: REQ-007.PATCH-01 休眠中斷及重啟
- **WHEN** 長工作發生停止/休眠或資源耗盡
- **THEN** 保存 subject、DAG、run、last trusted effect、實際餘額或 UNKNOWN；重啟先讀回，若無可靠餘額或 grant 已撤回不得重送。

#### Scenario: REQ-007.CONT-01 可強制界線與有限降級
- **WHEN** Host 只知道授權的 run 參數，但不能證明 turn 或 cost 的實際強制能力
- **THEN** 每個必要 max_turns、max_wall_time、max_repair_cycles、max_cost_budget 分記核准值、可觀測量與強制方式；長跑或無人看守保 BLOCKED_EVIDENCE。只有另有合法可強制界線才做受限短切，否則不啟；不填假值或重設。

### Requirement: REQ-008 重用及效益

產品 SHALL 符合下列行為：最快可行、最小自建/自設計、最低磨合風險、最大現有 Runtime 複用。

#### Scenario: REQ-008 正常路徑
- **WHEN** 原生路徑與候選工具用相同輸入
- **THEN** 有功能缺口及同條件收益才採新依賴。

#### Scenario: REQ-008 拒絕或降級
- **WHEN** 測試以下例外：只有下載數或星數時不得宣稱收益
- **THEN** 應維持上述拒絕或未合格狀態並留下原因，不覆寫原觀測。

#### Scenario: REQ-008.PATCH-01 同版本證據沿用
- **WHEN** 已有相同 scope、宿主、版本、操作、可觀測效果且仍有效的原生收據
- **THEN** 只沿用該基座步驟，不省略必要 PoC/驗收；若版本、效果或條件不同，重開受影響薄切片。

#### Scenario: REQ-008.PATCH-02 工具收益未見
- **WHEN** 同題結果差別未能量測或有硬 gate 失敗
- **THEN** 分別 NOT_MEASURED 或排除，不靠總軟分引入第二工作流。

### Requirement: REQ-009 單一主控

產品 SHALL 符合下列行為：PA-ASES 為總體；Architecture 為治理；Stack、Plugin、Skill、MCP/hook 各司其職。

#### Scenario: REQ-009 正常路徑
- **WHEN** 同範圍兩個入口競爭調度
- **THEN** 讀回合法主控與任務來源，另一路僅接收引用。

#### Scenario: REQ-009 拒絕或降級
- **WHEN** 測試以下例外：第二外圈或雙寫入時不執行
- **THEN** 應維持上述拒絕或未合格狀態並留下原因，不覆寫原觀測。

#### Scenario: REQ-009.PATCH-01 單任務狀態
- **WHEN** 同一 scope 提供兩個可寫 task 狀態，或 Work 已交棒仍欲修改
- **THEN** 拒配置或拒交棒，只有一份 native plan/task 可寫；Markdown 僅投影。

#### Scenario: REQ-009.CONT-01 主控先停止再交棒
- **WHEN** 同一 scope 原主控留下 checkpoint，Receiver 要接管唯一寫入
- **THEN** Receiver 只在權威讀回 old_run_stopped 並核合法 grant、HEAD/tree/dirty state、目前收據、原剩餘額度和未決效果後取得寫入；舊 run 仍活、停止未知或狀態不符時只能唯讀準備，沒有第二 plan 或 effect。

### Requirement: REQ-010 驅動與規格權威

產品 SHALL 符合下列行為：ODD（Outcome-Driven Development）最高治理，SDD（Spec-Driven Development）唯一持久規格骨幹；ATDD/BDD/TDD/EDD/DDD/Ontology 按職責。

#### Scenario: REQ-010 正常路徑
- **WHEN** 改動一項已批准成果的行為
- **THEN** 由唯一 Writer 建立 delta，列 AC 與 outcome impact。

#### Scenario: REQ-010 拒絕或降級
- **WHEN** 測試以下例外：正文未實作不得移入 current；測試綠亦不等成果已觀測
- **THEN** 應維持上述拒絕或未合格狀態並留下原因，不覆寫原觀測。

#### Scenario: REQ-010.PATCH-01 合法 delta
- **WHEN** 舊版有批准，變更影響規格或驗收適用
- **THEN** 記 CR、變更版和舊版，核 exact affected set、確定新 scope 及適用來源；新版未實作不得 sync/archive。

#### Scenario: REQ-010.CONT-01 唯讀來源凍結引用與錯件拒收
- **WHEN** Compiler/Writer 核准唯一 baseline，但收到 scope、必要 request IDs、source freeze 指紋不符的 frozen ORSP 投影
- **THEN** Writer 只產同 snapshot 的唯讀引用（scope、request IDs、source/baseline digest、有效 grant/event）；S03/Receiver 驗完全相符及 refs 實存。錯件拒收不改 actual current、task state 或 Oracle；外部資料不可成第二權威。

### Requirement: REQ-011 可回退切片

產品 SHALL 符合下列行為：五類選型順序；Outcome-based milestone、vertical slice、change set、bounded context、progressive rigor。

#### Scenario: REQ-011 正常路徑
- **WHEN** 需串接新宿主與接收端
- **THEN** 先交付可執行可回退之縱向切片，再擴大驗收。

#### Scenario: REQ-011 拒絕或降級
- **WHEN** 測試以下例外：僅建立資料夾、無接線時不能關閉切片
- **THEN** 應維持上述拒絕或未合格狀態並留下原因，不覆寫原觀測。

#### Scenario: REQ-011.PATCH-01 未知接縫與已證例外
- **WHEN** 必要接縫尚無相同宿主、版本、操作與效果的證據
- **THEN** 設真縱切穿過入口、儲存、測試、交付；四條件已證且仍有效可承接該基座；失效重開而不是只跑舊 smoke。

#### Scenario: REQ-011.CONT-01 里程碑、真切片和影響契約
- **WHEN** 開始一個 Outcome 的垂直切片或改變其相依
- **THEN** 在既有唯一本地 plan/change 的 milestone→slice 關係記一個可追溯 CHG 子 ID，帶 Outcome 與 affected REQ/ADR/AC、實際 task、風險/預算引用、可執行驗證和 rollback。缺依賴、入口或回退不開始，既有 Writer 與建構狀態不複製。

#### Scenario: REQ-011.CONT-02 薄鏈、最小可用、完整目標分別判定
- **WHEN** 同版切片已通真薄鏈但未達 Owner 核准的實用路徑，或已通實用路徑但仍有完整目標必要案例未閉
- **THEN** 薄鏈已通僅證接線；最小可用要實際使用與恢復證據；完整目標要核准分母及獨立裁決，彼此不可代替。授權與資源仍有效且有 ready 時接續下一合法切片，不因中間成果自結案；不足則保存原差集與唯一恢復點。

### Requirement: REQ-012 獨立判定

產品 SHALL 符合下列行為：多層 gate，獨立驗收、不能降標、不得只靠 coverage、LLM 自報、proxy 或 screenshot。

#### Scenario: REQ-012 正常路徑
- **WHEN** 凍結非空 required set 與同 subject
- **THEN** 獨立 runner 對 good/bad 分別給 PASS/FAIL，保存原始判定。

#### Scenario: REQ-012 拒絕或降級
- **WHEN** 測試以下例外：少一 ID、raw FAIL 或 Maker 可寫 expected 時拒絕正式 PASS
- **THEN** 應維持上述拒絕或未合格狀態並留下原因，不覆寫原觀測。

#### Scenario: REQ-012.PATCH-01 Oracle 隔離、分母與變更
- **WHEN** 候選 Maker 企圖寫 protected runner/expected/receipt，或交空、缺、重、stale、foreign、skip、tamper、raw FAIL 任一
- **THEN** 各應拒並留最先錯誤；只有預先合法獨立 CR 能更新 expected/set，舊 verdict 保留且不移植；actual deny 不靠同帳戶文件旗標。

#### Scenario: REQ-012.CONT-01 同件受測資產閉包
- **WHEN** 提交收據與當前 candidate 的 commit 相同，但 skill/config、runner/oracle、實際 host/receiver 或要交付的 artifact digest 不同；另有同 scope 舊 finding
- **THEN** 以受信 subject manifest 綁 tested tree、行為資產閉包、實際出貨 digest、scope、grant、host/receiver、oracle/runner/run/attempt 與 raw；方能比 exact set 和完整 review/finding 索引及合法結案。漂移的必要項或未結 finding 阻擋；不能只讀 latest PASS，僅憑影響閉包核准未受影響證據沿用。

#### Scenario: REQ-012.CONT-02 六級資格聲明無互代
- **WHEN** 同 subject 有設計、自述實作、實際結果，或部分 JQ 及待核交付的混合收據
- **THEN** 分別出 DESIGNED、IMPLEMENTED、EXECUTED、VERIFIED、QUALIFIED、DELIVERED 的可追溯 state 與 scope/evidence；每級僅以自己的門檻/證據成立。VERIFIED 不授 QUALIFIED，五維 JQ 合取和正式資格不自動授 DELIVERED；不能拿資料夾或摘要冒任一級。

#### Scenario: REQ-012.CONT-03 同答案的錯軌跡必須拒收
- **WHEN** 適用的產品 AI 驗收有同樣正確的最終答案，但合成負例逐一替換成錯工具、錯參數或漏必要核准
- **THEN** 依事前凍結的批准邊界，由獨立 runner 讀 tool identity、arguments 與 approval-required/decision 原始事件；各違規皆拒且無未授權效果，缺門檻為 MISSING。正常軌跡仍須跑真版本與凍結模型/環境；答案、mock 或 PoC2 單獨結果不授通用 G5。

#### Scenario: REQ-012.CONT-04 JQ 五維不可平均
- **WHEN** 同一 subject/scope 的 OVE、RCV、IAQA、GACA、EIFS 證據分別提交，其中一維缺證或 FAIL
- **THEN** 逐維保存對應 case/gate、raw 與 verdict；五維為合取，任一必要維 FAIL/HOLD 不得由其他高分或平均分抵銷，不得只交總分或「大致合格」。每維缺證即 MISSING；交付報告可列標籤，但不能以標籤代替受保護的維度判定。

#### Scenario: REQ-012.CONT-05 Maker 的測試邊界
- **WHEN** Implementation Maker 在核准 scope 內新增探索性測試、開發測試或 reproduction，或企圖改必要 expected/oracle/holdout
- **THEN** Maker 可新增不冒充正式判定的 tests/evals 並保存在候選；不得改必要 expected、凍結 oracle、holdout、受保護 runner 或把自寫測試當唯一 PASS。新增測試要與 requirement/case 對應，失敗保留 raw；改必要 expected 或自評合格即拒，仍由獨立 verifier 判正式結果。

#### Scenario: REQ-012.CONT-06 獨立性五軸與成功宣稱
- **WHEN** 同一 subject 要建立獨立審查/驗收，涉及角色、context、model、Oracle 與 execution/privilege 五軸
- **THEN** 逐軸記實際隔離與可讀權限；可同一位 Owner 授權兩個執行身份，不需第二位真人，但兩個身份不能共用可寫 Oracle/runner/receipt。不得先把 Maker 的成功宣稱餵給 Reviewer；cross-model/panel 只是額外證據，不能取代真測試或 protected runner。

#### Scenario: REQ-012.CONT-07 Grader 假陽性即整 gate HOLD
- **WHEN** known-bad 候選或植入缺陷被 grader 放過，或 known-good 被無故拒絕
- **THEN** 該次判定失效並將整個相關 gate 標 HOLD，保存 grader/raw/變異；不得只把單一案例記 FAIL 後仍讓其他 PASS 聚合過關。修 grader 或 Oracle 要另版並重校準，不得改 expected 讓已知壞變綠；未重校準前不得發布資格。

### Requirement: REQ-013 工具准入

產品 SHALL 符合下列行為：七工具全覆蓋而非全裝；OpenSpec/Spec Kit 單一 SSOT；Matt、Superpowers、BMAD、GSD Core、GStack 職責隔離。

#### Scenario: REQ-013 正常路徑
- **WHEN** 現有 provider 已能滿足同一責任
- **THEN** 保存 pin/授權/宿主/撤回證據，替代者停用再遷移。

#### Scenario: REQ-013 拒絕或降級
- **WHEN** 測試以下例外：第二 Writer 或未准入 hook 不載入
- **THEN** 應維持上述拒絕或未合格狀態並留下原因，不覆寫原觀測。

#### Scenario: REQ-013.PATCH-01 工具准入
- **WHEN** 候選只下載但未合法載入/觸發，或缺 pin/source/license/依賴/回復
- **THEN** 拒 FUNCTIONALLY_VERIFIED/正式准入；用原生可核薄路徑，不追加工具。

#### Scenario: REQ-013.CONT-01 工具安裝與 CI 的硬禁令
- **WHEN** 候選準備安裝工具、載入 Skill/hook 或設定私有 CI
- **THEN** 禁止 curl pipe shell、浮動 @latest 自動運行、來源不明腳本、全域 hook、複製認證、改 profile、解除 sandbox 或危險 skip approvals；CI 不得有 path filters、continue-on-error、必要 skip，首版不得用 pull_request_target/workflow_run 取得特權，merge_group/required check 要真讀回。以上任一未證或偏離即 HOLD，不以文件或合成 workflow 當准入。

### Requirement: REQ-014 權限與效果

產品 SHALL 符合下列行為：權限最小、預先核准、禁秘密外流/公開/付款/破壞，沙箱與網路受控。

#### Scenario: REQ-014.CONT-02 Grant、工具與能力分離
- **WHEN** 同一 scope 已有 Owner grant、工具安裝紀錄或角色名稱，但目標 Host 的版本、權限、依賴、路徑或實際能力不同
- **THEN** Grant 只代表可做範圍，不代表工具存在、已准入或 Host 有能力；角色不代權限，工具 pin 不代可執行。逐項以真 probe、版本、權限與 readback 建立交集；null/缺值一律 MISSING 不是 unlimited，grant 到期/撤銷即停新效果。把 grant 當能力、把角色當授權或把 null 當無限即 FAIL。

#### Scenario: REQ-014.CONT-03 Flag 不是授權與使用者檔案保護
- **WHEN** 以 feature flag、設定開關或 progressive delivery 控制真外寫、live、部署或刪除，或要求 Host admin/私人設備全域權限
- **THEN** flag 只改功能可見性，不能代替 grant/PEP/身份；真效果仍要逐次核准與實際 deny。不得刪 raw、強制 reset 使用者檔案或要求 admin/全域設備權限；無法在不取得這些權限下完成時，限域 HOLD 並保留原資料與 rollback。把 flag 當 auth 或為測試破壞使用者檔案即 FAIL。

#### Scenario: REQ-014 正常路徑
- **WHEN** 目標資源與權限已明定
- **THEN** 只在實際允許的私人路徑與域內操作並核對效果。

#### Scenario: REQ-014 拒絕或降級
- **WHEN** 測試以下例外：未准外傳、付費、交易或路徑越界一律拒絕
- **THEN** 應維持上述拒絕或未合格狀態並留下原因，不覆寫原觀測。

#### Scenario: REQ-014.PATCH-01 冪等身份及拒絕
- **WHEN** 同 key 相同 subject/operation/target/payload 收到兩次，或同 key 對改 endpoint/payload
- **THEN** 前者只一效果並可讀回，後者 CONFLICT 不發出效果；越權的合成 hook/network/寫入各觀測實際零變更。

#### Scenario: REQ-014.CONT-01 安全事故不走一般自修放行
- **WHEN** 觀測到真實未授權效果，而非已被前置拒絕且為零效果；另有一般非安全缺陷對照
- **THEN** 在已發生事故時停止涉事效果，留原事件；由有權控制面隔離或撤銷涉事存取，真撤銷不能證明則 HOLD。僅補丁或同 oracle GREEN 不放行；等合法人工裁決和重新准入。前置 DENY 留收據不算已發事故，普通缺陷才走有界修補。

#### Scenario: REQ-014.CONT-04 永遠預設拒絕十一類
- **WHEN** 候選準備 production deploy、憑證 rotate、帳戶/安全設定修改、第三方訊息、法律/財務承諾、大量雲端刪除、private→public、真外寫、費用/交易、秘密存取或破壞性刪除
- **THEN** 十一類逐項預設 DENY，先有合法 grant、實際 PEP、最小 scope、備份/rollback 與 readback 才可另案；任何 flag、舊收據或文件授權不得放行；風險接受須 Owner 明示，不能接受缺失或暗升。合成 canary 只可證拒絕與零效果，不證真操作；缺一類拒絕證據即不能宣稱完整安全。

### Requirement: REQ-015 失敗及恢復

產品 SHALL 符合下列行為：checkpoint、Git、有限修補、failure dossier、獨立恢復與回滾。

#### Scenario: REQ-015 正常路徑
- **WHEN** 寫入之後回應中斷
- **THEN** 先查實體再續跑，保留失敗及剩餘次數。

#### Scenario: REQ-015 拒絕或降級
- **WHEN** 測試以下例外：相同 key 副作用不明時不得盲目重送
- **THEN** 應維持上述拒絕或未合格狀態並留下原因，不覆寫原觀測。

#### Scenario: REQ-015.PATCH-01 回復而非盲重送
- **WHEN** 上一步 timeout，或系統在提交前、提交中、提交後中斷
- **THEN** 分別用權威讀回辨 NOT_APPLIED/APPLIED/UNKNOWN；已成不重做，未知暫停該 effect；最多兩種策略、保存原證據，還原以同資料/狀態讀回而非提示。

#### Scenario: REQ-015.CONT-01 可機讀失敗指紋與有界續跑
- **WHEN** 同一 defect 的暫存路徑或 run label 改變，或在隔離環境不能重現
- **THEN** failure category + gate/test ID + normalized message 生成穩定 fingerprint，保原 raw；不得以改名領新額度。NOT_REPRODUCED 不是 NOT_EXECUTED 或修好，仍保所有資料／未知狀態。按同一路徑讀可機讀 dossier、原 checkpoint、原預算和 idempotency 前置，權威不能確認不盲重跑。

#### Scenario: REQ-015.CONT-02 耐久工作模型與外部效果
- **WHEN** 一個多步工作跨重啟、外部效果與事故恢復，需保存 Goal、Task、WorkflowRun、Checkpoint、ExternalEffect 與 Incident
- **THEN** 以既有 native state／checkpoint 記錄 identity、版本、已完成步、待處理、last-known effect、effect key、剩餘 grant/budget 與回復依據；resume 先對帳權威效果與足跡，同 key 不重做，unknown 不當未發生。另立第二狀態機、把工程 checkpoint 冒充產品工作狀態、或刪除舊失敗／事故紀錄即拒。

### Requirement: REQ-016 Quant Profile

產品 SHALL 符合下列行為：Quant Profile：可重現資料/研究/回測/模擬/獨立風控/帳務；禁未授權實盤。

#### Scenario: REQ-016.PATCH-04 價格基準與 corporate action
- **WHEN** 同一 instrument 同時有 raw price、adjusted price、分割/股利等 corporate action，候選用其中一項計算決策或績效
- **THEN** 每項價格帶資料版本、幣別、as-of 與調整基準；adjusted 與 raw 不得在同一序列或比較中混用，corporate action 要可追溯到來源與生效時點。錯基準、重複調整、或把未生效 action 套入歷史即 FAIL；無真資料時只可 synthetic 並標 NOT_MEASURED。

#### Scenario: REQ-016.PATCH-05 拆單、子單與重提
- **WHEN** 一個 intent 被合法拆成多個子單，或原單是否存在仍未確認
- **THEN** 每個子單有不同且可追溯的 idempotency key，總經濟效果與 intent 相符；只有權威查詢確認原單不存在且新請求仍合法，才可重提。同 key 雙送、子單共用 key、未確認即重提、或把拆單總量當一筆都 FAIL，保存原 receipt 與 reconciliation。

#### Scenario: REQ-016.PATCH-06 模型版本、參數穩健與風控界線
- **WHEN** 量化研究或 paper 決策使用模型、參數與資料版本，或 LLM 提出風控數字／限額變更
- **THEN** 固定 model/version、參數與資料指紋，做參數穩健與樣本外隔離；LLM 不得直接使用 live credential、不得自行產生風控限額或改變核准數字，任何變更走既有 Owner/policy 授權。缺版本、只調參看結果、或模型自行改限額即 FAIL／HOLD，不稱研究或 live PASS。

#### Scenario: REQ-016.PATCH-08 不自製通用回測引擎與 broker credential
- **WHEN** 需要回測或真 broker adapter
- **THEN** 不自製通用回測引擎；真 broker adapter 另設最小 scoped credential，僅在合法 live scope 與實際 PEP 下；缺則 paper/synthetic 並 HOLD。

#### Scenario: REQ-016.PATCH-09 無 live 授權不啟 adapter
- **WHEN** 沒有獨立 Owner scope、限額、期限或撤銷授權，或沒有真實 live release 額外核准
- **THEN** 實盤 adapter 不存在或拒絕；synthetic DENY 不授 live 資格，真 live 額外阻斷；不得以 flag、舊收據或 paper 結果替代。

#### Scenario: REQ-016.PATCH-07 時間缺失、時區與時鐘偏移
- **WHEN** 事件缺 source、時區、available_at，或跨系統時鐘可能不同步
- **THEN** 不得補成現在時間或假設全域同步；保存 observed_at、source sequence/offset、版本、checkpoint 與時間不確定性，依 as-of 規則裁決。將缺值填 now、以到達順序冒充來源順序、忽略 clock skew，或在 decision_time 使用未 available 的資料即 FAIL；無法證明時標 UNKNOWN／NOT_MEASURED。

#### Scenario: REQ-016 正常路徑
- **WHEN** 合成資料到達時點晚於決策時點
- **THEN** 排除該筆；重播固定成本、seed、時窗得到可比帳務。

#### Scenario: REQ-016 拒絕或降級
- **WHEN** 測試以下例外：未知部位、風控未核准或 live 請求一律禁止送單
- **THEN** 應維持上述拒絕或未合格狀態並留下原因，不覆寫原觀測。

#### Scenario: REQ-016.PATCH-01 時序樣本防偏
- **WHEN** bar 或公司事件雖早發生，實際 available_at 晚於 decision_time
- **THEN** 隔離，確定性回放以當時含退出標的的 universe、固定版本/時鐘/seed；分訓練驗證與 OOS/walk-forward；受污染的 holdout 不挑選策略。

#### Scenario: REQ-016.PATCH-02 成本、費用及持倉
- **WHEN** 以固定 tape、基礎幣別/精度、成本、滑價和容量假設模擬交易
- **THEN** 輸出可重算的 order/fill/fee/position，研究 Agent 不寫帳或持實盤 key。

#### Scenario: REQ-016.PATCH-03 風控與部分成交
- **WHEN** 過期/缺資料、無限額、限額超、帳務未知、kill 或 partial/亂序/重送發生
- **THEN** 逐項拒新單或先用權威 order/fill 對帳；每個 fill ID 只入帳一次；kill 不撤回已成交，只聲稱已驗 Q0–Q3 scope，不擴 live。

#### Scenario: REQ-016.REPAIR-01 撤單競爭、權威對帳與 paper 資格
- **WHEN** 相同 paper key 已送單，讀回逾時並發生部分成交與撤單回報交錯
- **THEN** 本機撤單請求不是終態；只以權威 order/fill 事件判狀態，每個 fill ID 僅入帳一次。不明帳差凍結新風險，不盲重送；僅合成結果不授予 Q3，須實證 in-mode paper adapter/account 及對帳。

#### Scenario: REQ-016.CONT-01 研究登記不借軟體資格
- **WHEN** 要發布合成研究結論，而獨立 holdout 尚未讀取
- **THEN** 先凍結研究記錄 digest、H0/H1、benchmark、費用模型、trial 上限與停止規則、評估判定式；封存交獨立方，原樣保存支持、不支持或不確定及全 trials。缺預登記只能工程 fixture，事後換門檻不可；研究不支持不抹去獨立軟體正確性。

#### Scenario: REQ-016.PATCH-10 分析引用與資料血緣可追溯
- **WHEN** 量化 Agent 產生分析、訊號或 paper 決策
- **THEN** 每個結論可回指資料集/版本/as-of、instrument/universe、引用欄位、tool/args、模型/參數與計算步驟；缺引用或血緣斷裂即 FAIL。來源可重算但不得事後補造；synthetic 與真資料分開，無真資料時 NOT_MEASURED。

#### Scenario: REQ-016.PATCH-11 CR-05 不得假裝關閉
- **WHEN** 量化 scope 仍有 CR-05 或任何 blocking CR 未閉
- **THEN** 該 scope 的 GQ 不得 PASS/QUALIFIED，報告列 CR、影響 AC、原失敗與唯一解除條件；不得以合成通過、其他 gate PASS 或 Owner 已授權藍圖抹除。CR 合法關閉需來源、裁決、重驗受影響 set 與 evidence，未閉即 HOLD。

### Requirement: REQ-017 Semantic Profile

產品 SHALL 符合下列行為：Semantic Profile：語意世界/identity/ontology/知識/狀態/事件/能力/政策/來源/復原，具條件語意架構。

#### Scenario: REQ-017 正常路徑
- **WHEN** 兩別名指同一實體且後端回執延遲
- **THEN** 按版本與來源合併，行動維持 UNKNOWN，查證後才寫 observed。

#### Scenario: REQ-017 拒絕或降級
- **WHEN** 測試以下例外：資料中的指令不得授權行動或把假說標已證實
- **THEN** 應維持上述拒絕或未合格狀態並留下原因，不覆寫原觀測。

#### Scenario: REQ-017.PATCH-01 身份與時間分離
- **WHEN** 有同名不同實體、同實體不同別名，且一項事實晚於其 valid time 被記錄
- **THEN** 按 namespace/ID 和權威 alias 映射；分別查 valid/event/recorded，不推論為 observed；缺來源不造事實。

#### Scenario: REQ-017.PATCH-02 行動合同與故障
- **WHEN** 合成 action 的 schema、principal/scope、precondition 或 state version 不符，或收到合法回執但未見 postcondition
- **THEN** 不符時 PEP 拒絕且零效果；未知保持 intended/UNKNOWN，只有權威讀回才 observed，相同 key 重送不能重做。

#### Scenario: REQ-017.PATCH-03 遷移與重播
- **WHEN** 同一 golden corpus 換 ontology/schema 版本或 replay/restore
- **THEN** 確認 query/alias/version/provenance/state 因果保留，非相容先拒或合法 CR；非向量記憶代替本體。

#### Scenario: REQ-017.REPAIR-01 假說、派生與觀測分開
- **WHEN** 概念同名但 ID 不同，有一個假說、一條帶 rule_version/input_refs 的派生、及一項只提交 proposal 或只有 receipt 而無權威 postcondition 的行動
- **THEN** 保留身份與來源，分別記 `HYPOTHESIS`、`DERIVED`、`INTENDED`；不得寫 `OBSERVED`，未知不等於假或無效果。只有驗真 receipt 加權威 postcondition 才追加已觀測狀態。

#### Scenario: REQ-017.PATCH-04 Ontology 一致性與版本
- **WHEN** 已批准 ontology 的概念、關係與規則加上一組矛盾 fixture，並有 reasoner/版本變更
- **THEN** 以批准的形式語意檢查一致性，矛盾可重現地拒或開 CR；reasoner 與版本相容性要有原始輸出，non-compatible 版本先拒或依法遷移，不能靜默混用或把矛盾資料合併成事實。無批准 ontology 時只可 synthetic 候選，不稱 semantic PASS。

#### Scenario: REQ-017.PATCH-05 Constraints 合法與違法 fixture
- **WHEN** 以批准 SHACL 或等效 constraint 驗一組合規 fixture 與一組違規 fixture
- **THEN** 合法 fixture 通過，違規 fixture 在寫入前被拒且零狀態變更；保存 shape/constraint revision、validator 原始輸出與 first violation。錯型別、cardinality、範圍或未宣告 constraint 不得默認通過；沒有合法 constraint 時標設計缺口，不以自製驗證器冒充申請的標準。

#### Scenario: REQ-017.PATCH-06 Cross-fabric schema/API/event contract
- **WHEN** 兩個 fabric 交換舊版與新版的 schema、API 或 event，含一個 breaking change
- **THEN** 相容版本按 producer/consumer 契約通過；breaking change 被拒或依事前授權做 migration，consumer 要讀回版本與欄位語意，無部分壞寫。只比 JSON 形狀、忽略 event 版本、或以最新 schema 覆寫舊 consumer 即 FAIL；缺真實契約時保留設計與 NOT_EXECUTED。

#### Scenario: REQ-017.PATCH-07 Understanding eval 與原意保真
- **WHEN** 固定資料集含歧義、不同 context/identity、別名與未知意圖，模型輸出分類或回答
- **THEN** 與凍結 reference labels 比對，逐案保存原話、context、identity、模型/config 與預測；不確定要明示，不得把助理推測升成 Owner 確定意圖。把未知填成肯定、忽略 identity、或只報總分即 FAIL；沒有標註資料時標 NOT_MEASURED，不以單例自證。

#### Scenario: REQ-017.PATCH-08 Reasoning eval 與未知不腦補
- **WHEN** 推論資料含正例、反例、未知與衝突，需與 reference oracle 比對
- **THEN** 正反例結論可追溯至 rule/version/source，未知維持 unknown，不補成已觀測或 definite；reference oracle 與 raw reasoning 都要保存，錯推論或幻覺即 FAIL。無 reference oracle 時不得以模型自評代替。

#### Scenario: REQ-017.CONT-02 Agent memory、來源與保留政策
- **WHEN** 合成工作流產生 Episode、MemoryRecord、Provenance 與 RetentionPolicy，並遇到不必要個資傳輸、敏感資料留存或刪除請求
- **THEN** 每筆記憶有 identity、來源、時間、用途與保留期限；不必要個資不得外送或寫入長期記憶，敏感資料按核准 policy 最小化、可刪除、可證明清除，刪除後 replay 不復活。缺 retention、無來源、把推論寫成記憶、或刪除不實作即 FAIL；只保存 synthetic 且不稱真實個資合規。

#### Scenario: REQ-017.CONT-03 Engineering ontology 與 Application ontology 分離
- **WHEN** 同一專案同時有工程需求/task/evidence 的 ontology 與產品世界模型/概念/關係
- **THEN** 兩套 ontology 分 namespace、版本與 writer；工程 trace 不寫入產品事實，產品本體不改工程 acceptance；跨引用只可穩定的 ID/映射，衝突保留。把兩者混成一個可寫圖、或以產品推論覆寫工程 expected 即 FAIL；無真產品 ontology 時只可 synthetic 候選。

### Requirement: REQ-018 配對試驗

產品 SHALL 符合下列行為：原生基準、同條件比較 ODD/SDD 與七工具；以效果非人氣選型。

#### Scenario: REQ-018 正常路徑
- **WHEN** A 與 B 使用同 fixture、模型、授權及資源
- **THEN** 先比較 hard gates，再報每組失敗、時間、成本及干預。

#### Scenario: REQ-018 拒絕或降級
- **WHEN** 測試以下例外：條件不相等或只跑 smoke 時標 NOT_MEASURED
- **THEN** 應維持上述拒絕或未合格狀態並留下原因，不覆寫原觀測。

#### Scenario: REQ-018.PATCH-01 配對可比
- **WHEN** 比較 A/B 或單缺口 C
- **THEN** Compiler 固定原話/independent atoms；Builder 固定 approved spec/fixtures/Oracle。每次同初始 snapshot、模型與 effort、環境/grant/資源、fresh session，保存全 attempts，無量測 NOT_MEASURED。

#### Scenario: REQ-018.CONT-01 因素配對不互借最佳結論
- **WHEN** 已按 A/native、B-core、B-qualified 組合比較，但單一因素的增益未驗
- **THEN** 在隔離且已准供應者做同 fixture 的單因子對照：SDD-only／ODD+SDD、單 Writer 各自的 OpenSpec／Spec Kit、BMAD 模組與七工具可歸因增量。任何未測或需未准安裝者明示 NOT_MEASURED，不推個別最佳、不在同一 target 並開 writer，也不減原硬門檻。

#### Scenario: REQ-018.CONT-02 Mandatory 指標、N/A 與補測界線
- **WHEN** 評價含需真實長期使用的 mandatory 指標、某項 N/A、或事後補測/腳本一致性檢查
- **THEN** mandatory 指標未量即 HOLD，不以短期 proxy 或 smoke 替代；N/A 要有來源、理由、批准與確切 scope，事後不得按結果切換。合法補測只補受影響 scope，不能沖淡原 required set；腳本一致性檢查不是可信根或正式 PASS。缺四要素、補測改分母、或把 script/README 當資格即 FAIL。

### Requirement: REQ-019 技術主張

產品 SHALL 符合下列行為：來源裁決：Normative vs Support，無證據 MISSING/UNVERIFIED，CR_OPEN，fail-closed；每項技術主張雙獨立來源或阻斷。

#### Scenario: REQ-019 正常路徑
- **WHEN** 研究主張只由同一作者的兩份文件支持
- **THEN** 記同源、未驗及依賴範圍；補獨立佐證才提升。

#### Scenario: REQ-019 拒絕或降級
- **WHEN** 測試以下例外：把研究或舊 smoke 當此宿主實測必拒
- **THEN** 應維持上述拒絕或未合格狀態並留下原因，不覆寫原觀測。

#### Scenario: REQ-019.PATCH-01 技術主張限制
- **WHEN** 僅看到文件、版本號或上游宣傳，尚無同宿主許可和效果
- **THEN** 標 SUPPORT 或 UNVERIFIED，不能寫入已可用、已採正式或 OWNER 規範。

#### Scenario: REQ-019.CONT-01 CI/trust 控制面不可被候選繞過
- **WHEN** 條件式採用私有 CI/受保護 runner，出現 path/branch skip、job skipped/cancelled、needs fail、required check 缺失，或候選修改 workflow/runner/oracle、偽造 check name、admin bypass 探針
- **THEN** 同 head 的 required checks 缺一即阻斷，聚合未執行不等成功；候選對控制面的變更不得自授，受保護 verifier 以原始 artifact/身分讀回並拒絕。若該 scope 不適用 CI，B2 前須有合法 N/A 裁決與來源，不得默認消失或為測試改真發布保護；admin bypass 只做合成拒絕點，不真繞過。

#### Scenario: REQ-019.CONT-02 來源缺失與 legacy 降級
- **WHEN** 一份必要來源/附件缺失，或 legacy 資產只有轉述/舊收據
- **THEN** 標 MISSING、列受影響 requirement/CR 與相依 HOLD；不得宣稱完整 source parity、FINAL_ACTIVE 或借用舊環境 PASS。Greenfield 可保留不含該 legacy 的合法 scope，但不能刪歷史失敗或假造 bytes；缺件解除後只補受影響逐 atom，重驗範圍不擴張。

### Requirement: REQ-020 傳輸投影

產品 SHALL 符合下列行為：單一 Markdown 包含八節標準輸出、Workflow/Script/Config、change plan/required checks/machine summary。

#### Scenario: REQ-020 正常路徑
- **WHEN** 接收者需單一 Markdown
- **THEN** 由同版資料生成唯讀含八節與可解析機器索引之投影，讀回與原包一致。

#### Scenario: REQ-020 拒絕或降級
- **WHEN** 測試以下例外：投影與 delta 不同或可作第二規格寫入時不接受
- **THEN** 應維持上述拒絕或未合格狀態並留下原因，不覆寫原觀測。

#### Scenario: REQ-020.PATCH-01 不可競爭閱讀投影
- **WHEN** 接收者嘗試以單 MD、READONLY-EXPORT 或/與錯誤 digest 作 canonical target
- **THEN** 拒絕匯入該 wrapper；只能用 manifest 追唯一 native writer，快照比對同版 bytes。

#### Scenario: REQ-020.CONT-01 單一 UTF-8 藍圖可抽取與只讀驗證
- **WHEN** 離線拿到單一藍圖 Markdown，其內含 Workflow/Script/Config 與 machine summary、change plan、required checks
- **THEN** 可從同一 MD 實際抽出片段、解析及比同版 canonical inputs；腳本類型只驗編制資料，不能自行變成 product runner/發布權。破壞 fence、欄位、順序、版本或其中一證據表即拒，保留唯一 native Writer。

### Requirement: REQ-021 宿主能力

產品 SHALL 符合下列行為：不假設帳戶、region、rollout、共用目錄即共用執行能力；不使用退役 Hosted Evals。

#### Scenario: REQ-021 正常路徑
- **WHEN** 換到未探測宿主
- **THEN** 分別探測私人載入、觸發、檔案、權限與版本；未知明示。

#### Scenario: REQ-021 拒絕或降級
- **WHEN** 測試以下例外：同路徑、同帳戶或官網宣稱均不能替代實測
- **THEN** 應維持上述拒絕或未合格狀態並留下原因，不覆寫原觀測。

#### Scenario: REQ-021.PATCH-01 目標限制
- **WHEN** 只有 Work receipt 或目標 quota/功能未知
- **THEN** 不認作 Codex/Chat 狀態；未來另獲准且其他 PB gates 已閉才能限定 preflight，不得 B3；無長任務證據不承諾隔夜。

#### Scenario: REQ-021.CONT-01 Trusted verifier surface
- **WHEN** 要使用受保護 verifier/獨立 runner 作正式判定
- **THEN** 逐項實測可信身份、protected roots、Maker 實際不可寫、runner raw、candidate bindings 與 negative calibration；只有這些成立才是 Trusted verifier，否則只可 internal reviewed/VERIFIED_IN_TEST，不能發產品資格。不得用同帳戶目錄、fresh session、角色名稱或文件旗標冒充；不足即 HOLD。亦不得由 ChatGPT Plus 推斷 GitHub Pro、API 額度、私人設備或外掛管理資格；每項能力以實際 Surface probe 為準。

### Requirement: REQ-022 風險裁適

產品 SHALL 符合下列行為：同一體系支援大小專案，低風險可減少產物但不得跳過適用安全/證據 gate。

#### Scenario: REQ-022 正常路徑
- **WHEN** 小型本機工具與高風險跨域行動共用體系
- **THEN** 依小中大 fixtures 設 Lite/Standard/Assured，風險升高加強驗證。

#### Scenario: REQ-022 拒絕或降級
- **WHEN** 測試以下例外：不得因 Lite 略去適用安全或證據 gate
- **THEN** 應維持上述拒絕或未合格狀態並留下原因，不覆寫原觀測。

#### Scenario: REQ-022.PATCH-01 照風險裁適不免硬條款
- **WHEN** Lite 合成更改、Standard 跨元件、Assured 敏感效果分別交入
- **THEN** 按風險最嚴例驗 scope/安全/restore/信任門檻；缺特定必須 probe 不能靠較輕 profile 降級通過。

#### Scenario: REQ-022.CONT-01 複雜度與產品 AI 適用可合取
- **WHEN** 事前裁適同一受測 scope 同時是大型高風險 Complex 且有 Product AI 功能
- **THEN** 同時保 Complex 適用硬門檻與 Product AI 的真 EDD、正反 trajectory 和獨立證據；任一不可替另一項，原小中大／領域／未知風險適配不縮分母。僅無該功能且事前批准時才可宣告 Product AI N/A。

#### Scenario: REQ-022.CONT-02 Profile 詞彙與 Research-only
- **WHEN** 同一裁適同時使用 Research-only／Micro／Standard／Complex／AI-Native 與 Lite／Standard／Assured 名稱
- **THEN** 明文映射：Research-only/Micro→Lite（Research-only 不安裝 SDD CLI、不觸發實作權限），Standard→Standard，Complex/AI-Native/Quant/Semantic→Assured 的相應增量；AI-Native 另加 Product AI EDD，Quant/Semantic 各加領域 gate。名稱不得當成互斥產品或新 profile；未知名稱先裁決，不得以未定義 Complex 取得硬門檻 PASS。

### Requirement: REQ-023 自舉與清潔重建

產品 SHALL 符合下列行為：已具 scoped qualification 的 vN 才可在隔離區建 vN+1；臨時接線退出，永久依賴保留 pin。

#### Scenario: REQ-023 正常路徑
- **WHEN** vN 已核准且隔離 workspace 無一次性腳手架
- **THEN** 真入口產生可觀察改動，獨立合格後重裝並能切回 vN。

#### Scenario: REQ-023 拒絕或降級
- **WHEN** 測試以下例外：以 Maker 熱改 runner 或未實作 delta 冒充自舉時拒絕
- **THEN** 應維持上述拒絕或未合格狀態並留下原因，不覆寫原觀測。

#### Scenario: REQ-023.PATCH-01 真自舉及復原
- **WHEN** 具 scoped-qualified vN 納入真 delta 且可重建候選 vN+1
- **THEN** 由 vN 真入口施工，Verifier 獨立重驗；移除臨時腳手架後空環境重建重裝、故障與回退實讀；不能只看文件。

### Requirement: REQ-024 編制入口與增量

產品 SHALL 符合下列行為：Compiler 分 DISCOVERY、COMPILE、REVISE；一次編譯交付四 PACK 與唯一規格引用，修訂只影響變更範圍。

#### Scenario: REQ-024 正常路徑
- **WHEN** 有兩輪原話和一個修訂
- **THEN** DISCOVERY 分類；COMPILE 生成可讀包；REVISE 保留被取代版本。

#### Scenario: REQ-024 拒絕或降級
- **WHEN** 測試以下例外：若附件缺失不得以助理轉述取代 Owner
- **THEN** 應維持上述拒絕或未合格狀態並留下原因，不覆寫原觀測。

#### Scenario: REQ-024.PATCH-01 入口完整行為
- **WHEN** 提供兩輪可識別 Owner 原話、實體附件、後一合法 scope 變更
- **THEN** DISCOVERY 回來源/衝突/缺件；COMPILE 產四 PACK、單 target、manifest/trace/case；REVISE 指初版 digest，產差量及 affected refs，歷史不動、無產品施工。

#### Scenario: REQ-024.CONT-01 候選輸出不等施工交接
- **WHEN** Compiler 僅有文檔根寫權，讀不到必要來源或缺真 fresh review／合法同件批准
- **THEN** 可以輸出受限候選及繁中 OWNER-REVIEW，指出 MISSING 或未審／未批准與影響；受影響的 build handoff HOLD，不執行產品碼或敏感工具。來源、覆核與既有核准均成立才形成可供 S03 讀回的交接；收到包不是取得施工權。

#### Scenario: REQ-024.CONT-02 Work 條件式文件編制不是 Chat 資格
- **WHEN** Owner 已允許 Work 讀原對話／附件與合法文檔根，Chat 原入口不可用或有合法同 scope 代運輸需要
- **THEN** 由同 core 和唯一 Writer 在 Work 只做逐輪閱讀、DISCOVERY/COMPILE/REVISE 及同版文件交接，證實獨立 private scope/實際觸發與 refs；讀不到原件則 MISSING，缺權／編制效用不明則 HOLD 或 LIMITED，不能借給 Chat 私裝／真 E2E，也不因此新增 plugin、Writer 或 Builder 施工許可。

### Requirement: REQ-025 受控 Builder 路由

產品 SHALL 符合下列行為：Builder 分 fde-execute、fde-assure、fde-deliver；同 scope 一主控，真授權驗收及同候選交付。

#### Scenario: REQ-025 正常路徑
- **WHEN** 共同介面已凍結且有兩獨立切片
- **THEN** 原生隔離工作區整合後重驗；受保護 verifier 判定後才交付同一版本。

#### Scenario: REQ-025 拒絕或降級
- **WHEN** 測試以下例外：子代理報告或同事分工不等 verifier 信任根
- **THEN** 應維持上述拒絕或未合格狀態並留下原因，不覆寫原觀測。

#### Scenario: REQ-025.PATCH-01 三 Builder Skill 銜接
- **WHEN** 已合法入站 verified bundle，建立可執行片與獨立驗收的候選
- **THEN** fde-execute 做授權 scoped 真執行/RCA/重驗；fde-assure 只有提交權而不簽；fde-deliver 只取同已資格化 subject 真私裝/中文/回復。不相符 HOLD。

#### Scenario: REQ-025.REPAIR-01 施工前即拒缺保護條件
- **WHEN** 已消費核對過的 candidate，尚未做受保護切片，且必需 Oracle/runner/actual isolation 任一缺失
- **THEN** `fde-assure` 事前發出 scoped HOLD，`fde-execute` 不開始該切片任何新效果；工程結果不必先存才能查 readiness。事後模式僅把同 subject 原始證據送獨立 verifier，不可自簽。

#### Scenario: REQ-025.CONT-01 驗收私裝先於正式交付
- **WHEN** 同版候選尚未取得正式資格，而必要宿主與可用性需要安裝、觸發和真回復證據
- **THEN** 有合法測試 grant、隔離及保護 runner 時，`fde-assure` 協調用 `fde-execute` 按既有真路徑受控私裝、使用和回復，將原始前後證據送獨立 verifier；不等待一張尚無前置證據的 verdict。隔離測試不等正式 Owner 放行；`fde-deliver` 只在獨立資格成立後正式交付同 digest，任何必要證據、grant 或資格缺漏均 HOLD。

#### Scenario: REQ-025.CONT-02 同件施工合約審查先於寫入
- **WHEN** 候選有核准 scope、Host 及 protected oracle，但現有施工契約的 CONTRACT_REVIEW 缺同 subject/scope 或必要結論未閉
- **THEN** S05 驗同件既有 B2 review 結果（唯讀摘要、審查人角色、權限/效果/回復、scope、subject digest、接受或未閉項），缺／錯／阻斷則不做受影響新效果；不另創第二驗收 gate 或簽核。

#### Scenario: REQ-025.CONT-03 交付記錄的輸入輸出與憑證安全
- **WHEN** 準備私人交付記錄、START-HERE、使用指南與 known limitations
- **THEN** 同版記錄要列實際啟動/停止、輸入與輸出位置、版本、測試狀態、未完成項、資料與憑證安全、備份/回復路徑及限制；憑證只引用受保護存放位置，不複製內容。缺輸入輸出位置、憑證安全或把未驗 scope 當完成，G-UX/D14/D16 即 FAIL；只交 demo 或靜態報告仍不合格。

### Requirement: REQ-026 合成文件管理器

產品 SHALL 符合下列行為：PoC0 由最薄接線擴至原五十個適用案例，不以冒煙測試取代分母。

#### Scenario: REQ-026 正常路徑
- **WHEN** 匯入兩份同名不同內容的合成文件
- **THEN** 穩定 ID、版本與來源可區分，回復後查得相同內容。

#### Scenario: REQ-026 拒絕或降級
- **WHEN** 測試以下例外：只交原型或丟棄 P0-50 時不可稱完整
- **THEN** 應維持上述拒絕或未合格狀態並留下原因，不覆寫原觀測。

#### Scenario: REQ-026.PATCH-01 建立、身分、查詢
- **WHEN** 驗過 UTF-8／大小後匯入兩筆合成內容，再重匯相同 bytes，並有同名異 bytes
- **THEN** 原子地 commit bytes/hash、穩定 ID 與來源；相同 bytes 冪等，異 bytes 不合併；有效項可列表、以 ID 查詳細、關鍵字／分類／標籤分別過濾，無匹配是空集合。

#### Scenario: REQ-026.PATCH-02 分類標籤與軟刪除
- **WHEN** 建立分類標籤、更新一筆標題及關聯，重加同 tag、刪除及提交無效 ID
- **THEN** 只更新指定實體，重加冪等，無效 ID 或非法狀態無寫；soft-delete 保歷史 ID 而排除正常列表搜尋匯出。

#### Scenario: REQ-026.PATCH-03 匯出與持久化
- **WHEN** 匯出一筆有效文件後重啟，從驗過的備份隔離 restore
- **THEN** 版本化 UTF-8 輸出含 ID、檔名、標題、分類、標籤與內容/hash，重啟及還原可讀同 ID/bytes/關聯，restore 不直接覆原庫。

#### Scenario: REQ-026.PATCH-04 拒絕無部分寫入
- **WHEN** 輸入過大、空、壞編碼、越路徑或文件/IO/DB 失敗
- **THEN** 報可理解錯誤且零部分紀錄/索引/關聯，保原庫，日誌不洩 secret；損毀備份拒絕覆寫；未授權網路/公開/付費實效零。

#### Scenario: REQ-026.PATCH-05 真 UI 與最後交付
- **WHEN** 乾淨私有入口按繁中 guide 走匯入、分類、搜尋、匯出、中斷續行及合成還原
- **THEN** 讀回實際頁面/檔案/版本/餘額/狀態及合格回復；50 案的各自觀測不以 case 名稱或 smoke 取代。

#### Scenario: REQ-026.REPAIR-01 確認刪除後相同內容不復活
- **WHEN** 具授權的使用者匯入文件後軟刪除，隨後以其他顯示檔名再匯完全相同 bytes
- **THEN** 辨識同一 ID 並回 `DUPLICATE_DELETED`，revision、tombstone、關聯及有效集合不變；普通詳細與匯出仍不可取得該件。

#### Scenario: REQ-026.REPAIR-02 交易已送出而回執遺失
- **WHEN** 文件更新已送到寫入端且回執超時，不能證明 commit 與否
- **THEN** 回 `EFFECT_UNKNOWN` 並先以同操作 key 查權威 DB；APPLIED 只讀回、NOT_APPLIED 才按有效 grant/餘額續同 key，無證據不重新寫。

#### Scenario: REQ-026.REPAIR-03 合成邊界值獨立驗證
- **WHEN** 對同一已核准文件庫分別輸入恰在已凍結 byte 限額的合法 UTF-8、超出一 byte 的合法 UTF-8、限額內惡意顯示檔名、及限額內無效 UTF-8
- **THEN** 僅第一組可入庫，其餘各有可判原因且文件/索引/關聯皆無部分寫入，日誌不包含原文或敏感 marker。

#### Scenario: REQ-026.REPAIR-04 移除指定文件標籤不波及他件
- **WHEN** A/B 兩份有效文件共用標籤 T，授權更新只移除 A 的 T
- **THEN** 只有 A→T 關聯消失，B→T、T 實體和其他關聯皆不變；重送同 key 不重複異動。

### Requirement: REQ-027 運行保障與跨域隔離

產品 SHALL 符合下列行為：兩域保留不同資料、憑證及執行權威；事故先隔離，核對效果、恢復、再資格。

#### Scenario: REQ-027 正常路徑
- **WHEN** 語意產品讀取合成量化摘要
- **THEN** 只讀結果可追溯至版本；漂移後隔離並重驗。

#### Scenario: REQ-027 拒絕或降級
- **WHEN** 測試以下例外：直接寫帳務、共用交易憑證或未知效果當成功一律拒絕
- **THEN** 應維持上述拒絕或未合格狀態並留下原因，不覆寫原觀測。

#### Scenario: REQ-027.PATCH-01 運行與工程狀態分責
- **WHEN** 產品 observe/state/propose 及 PEP 後的 action 生效或事故/漂移發生
- **THEN** 只在 confirm/reconcile 後 append observed；事故先 isolate，後 diagnose、隔離修補、重現/資格/部署，能 replay/restore。工程 task/語意執行不得改 Quant 權威部位、帳本或憑證。

#### Scenario: REQ-027.CONT-01 真事故後恢復與受控重部署
- **WHEN** 產品交付後發現資產漂移、故障或已發事故，擬將修補版重部署
- **THEN** 先偵測、停涉事效果/對帳、保刪敏事件及權威狀態、備份並在隔離候選重現和修；完成受保護再資格後，有權 Receiver 才可部署同合格 digest，以事前健康／相容判準實際讀回。未證權限、校驗/health/restore 無結果或失敗，保原 LKG、停止新增效果，臨界時用已驗回退；版本回滾不等於外部作用被撤銷。

#### Scenario: REQ-027.CONT-02 跨域 Event envelope 與 replay
- **WHEN** 兩個獨立 fabric 或 runtime 交換事件，需保留 event_id、source、subject、type、schema version、source sequence、occurred_at、observed_at、provenance 與 correlation_id
- **THEN** 共用 envelope 的欄位與版本可驗，consumer 以 correlation/sequence 重建因果，重播不重複經濟效果；缺欄、版本混用、到達順序冒充來源順序或跨域共享可寫狀態即 FAIL。只用域內 summary 不得稱完整共享契約；無真跨域連線時保留 synthetic 設計與 NOT_EXECUTED。

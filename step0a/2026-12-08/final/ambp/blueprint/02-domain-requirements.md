# PACK 02 · Domain, Ontology & Requirements Specification Pack

PA-ASES_AMBP · 2026.12.05-local.4 · 設計候選，不是施工授權。

## 02.1 Shared glossary

AMBP 是一次可重建的產品藍圖包，不是已安裝產品。Compiler 將來源變成目標；FDE 是消費該目標的 Builder。Writer 持有規格文字，Oracle 持有獨立判定基準；evidence 是觀測，qualification 是對確定版本及範圍的判決。ODD 定成果，SDD 管持久行為，EDD 由評估回饋；DDD 界定語言與邊界，Ontology 定義型別、關係與約束。BDD 說明例子、ATDD 外環訂驗收、TDD 內環驅動修補。「八自」是歷史總稱，實作、實跑、檢測、研究、修補、迭代、驗收、交付、結案九項文字責任均保留。


固定詞義：`proposal` 是意圖，不是已准效果；`receipt` 是可讀回觀測引用，不是資格；`qualification` 綁 subject、scope、Oracle、runner、授權及 raw。`observed` 由權威狀態與 postcondition 產生，`inferred` 由推理，`intended` 表提案，三者不可互晉。事件發生、記錄與可用時間不得互換。

## 02.2 Engineering domain

工程關係：Owner 委派 grant；一次觀測到的原話 atom 可支持多個 outcome/requirement；change 改特定 baseline；切片消費 change 和授權；run 綁 candidate 與環境，每個 attempt 的 evidence 不變。finding 必須明確關閉，不能因下一個 run 綠了就覆蓋。例：相同名稱不同 digest 是不同 subject，即使 mtime 相近也不能共用核准。


工程主鍵建議為 `source_id+raw_digest+span`、`change_id+base_digest+target_digest`、`scope_id+native_task_id`、`candidate_digest+run_id+attempt_id`、`finding_id+first_evidence_ref`。同 case 重驗追加 attempt；新版本保留上次結果為歷史。Approval/Grant 分開：一個凍條文，一個授權效果；任何人均不可用前者產生新的網路或寫入權限。

## 02.3 Bounded contexts

原意與規格、施工與路由、獨立驗收、交付與恢復是四個責任邊界，而非四個微服務。編制端不能簽驗收，交付端不能重建成另一版本冒充已驗件。Quant ledger 與 Semantic knowledge 也不是同一種「狀態」：前者的部位只由量化帳務決定，後者最多引用其有來源的摘要。


Context 所有權：Intent 寫 source classification 和 conflict；Spec Writer 寫 native delta；Execution 控 native DAG/task 與候選輸出；Qualification 獨占 expected/holdout/可信 runner；Delivery 只能投影已核對的版本及實裝讀回。PoC0 文件庫自有 content/relation/store；不以任務狀態當文件真相。Quant 與 Semantic 各有 principal、schema、儲存及政策；跨域匯出只讀版本摘要。

## 02.4 Functional scope

[行為目錄](../governance/requirements.tsv) 指向單一原生正文，這裡不複製 SHALL。從 REQ-024 找 Compiler 三模式；REQ-003/025 找兩入口及四 Skills；REQ-004/020 找可攜匯入；REQ-023 找自舉；REQ-026 找文件庫；REQ-016/017/027 找領域與跨域；以相同 ID 查案例與切片。


PoC0 文件模型（SRC04:P0-01–50）：`Document(doc_id, source_ref, file_name, title, content_sha256, content_bytes, category_id?, state, revision)`，`Category(id,label)`、`Tag(id,label)`、`DocumentTag(doc_id,tag_id)`。由原始合法 bytes 建 SHA-256 並比較 bytes，重匯同內容返回既有 ID（不改題名/分類、不得暗復刪除）；同檔名不同 bytes 產生不同 ID。查閱按 ID；有效集合才入列表/關鍵字搜尋/分類/標籤交集，無匹配傳空。預設 UTF-8 嚴格解碼、不執行正文、空白/大小限額在匯入前驗證；限額數值由適用 scope 凍結。操作只更新該筆標題或關聯；不存在文件/分類/標籤不得寫幻影，重加標籤冪等。合成資料的軟刪除維持 tombstone，正常查詢與匯出不顯示；未授權轉換不得復活。匯出使用版本化 UTF-8 JSON。具體 API、資料欄位、錯誤優先序、限額默認與原子邊界見 [PoC0 施工契約](poc0-contract.md)，事前由 B2 落 fixture，不是第二份 SHALL。交易邊界覆蓋內容及索引/關聯，拒絕/IO 失敗零部分寫入；重新啟動以 DB 讀回而非空白畫面或記憶體。備份包含 schema/revision/digest，先還原新實例比對 ID/bytes/關聯/active 計數，再可切換；失敗不改現用資料。

## 02.5 Nonfunctional scope

非功能責任按風險選取：私密、可重現、可診斷、可恢復與繁中可用性對所有規模適用。效能、RPO/RTO、長期 outcome 或模型品質閾值未獲核准時只列候選；明訂測量對象、環境、期間與閾值後才能通過對應 gate。未知不按零失敗計算。


接受條件先固定假資料、時間/環境、測項、資料範圍，分機械成功與使用者成功。私用預設無非必要網路，日誌保留錯誤碼/subject/run 而移除 secret 和私料。PoC0 不用真文件測注入；產品支援的效能與復原時間等不隨文件大小推測，保留 NOT_MEASURED。

## 02.6 Behavior & invariants

引用模式：每個需求有穩定 ID、來源、OUT、正例、拒絕或降級場景與案例，見 [原生 delta](../openspec/changes/build-private-ase-stack/specs/private-engineering/spec.md)。同一 approval 僅覆蓋明列 digest/scope；用不同成本、權限或 Oracle 比較會改變題目。規格合法核准不表示效果已發生。


狀態原則：匯入未核對 subject 不可排程；Grant 失效不可開始新效果；候選覆核前 current 不動；權威回執丟失保留 UNKNOWN、不得把缺 receipt 解釋為零效果；驗收分母空缺或結果被改寫不屬 PASS；last-known-good 只在回復讀回完成後可切換。每組列各自正反場景，而不是以同一次成功代替多個要求。

**Grant／工具／能力三層。** Owner scope 只給可做範圍；grant 不代表工具存在、已安裝或 Host 有能力，角色名也不代權限。實際執行取 grant∩工具 pin∩Host 版本/權限/路徑/依賴 probe 的交集；grant 可撤銷、有期限，null/缺值一律 MISSING 不是 unlimited。到期或撤銷即停新效果並讀回已發生狀態。

**Flag 不是授權。** feature flag、設定開關或 progressive delivery 只改功能可見性，不能代替 grant/PEP/身份；真外寫、部署、交易或刪除仍要逐次核准、實際 deny 與 rollback。不得為完成工作刪 raw、強制 reset 使用者檔案或要求 Host admin/全域設備權限；做不到就限域 HOLD。

## 02.7 Profiles

General Lite 用小型本地改動、Standard 用多元件整合、Assured 用會產生敏感副作用的切片；small/medium/large 都要測。Quant 合成資料明確分 available_at、decision_time、固定時窗/seed、退出標的、費用滑價與精度；研究、風控、訂單、成交與帳本分責，重送/斷線先查帳。Semantic 分 entity/alias、valid/event/recorded time、observed/inferred/intended；同名非同 ID。只有版本、權限、precondition 都成立才執行 action；receipt 缺失不是成功。版本化 migration、replay、restore 均須在合成世界測試。


**Quant（SRC06 §11、SRC04 Q01–12）。** 設 `Instrument/Market/Quote/Bar/CorporateAction/Signal/Strategy/Order/Fill/Position/Portfolio/Account/RiskLimit` 各自 identity、dataset/source/version、事件時間、可用時間、決策時間與時區；用 UTC 比較但保留市場時區/日曆，fixed-point/Decimal 與明確各幣別四捨五入，未定懸置。當時可交易標的含後來退出者；未在 decision 時可得的 bar 或 corporate action 不用。隔離訓練/驗證/樣本外及 holdout，按時序 walk-forward 凍折；調參及多重比較次數可追，禁止以 holdout 選參數。以假資料固定 seed、策略/資料版本、費用、滑價、容量、延遲及成交模型，觀測暴險、回撤及帳務，不承諾收益。路徑為資料→研究→確定性回測/組合→獨立風控/授權→模擬 tape→分筆成交→ledger/reconcile；研究不持執行憑證。資料缺漏/過期、上限缺/違反、帳戶不明、kill 都拒新單。部分成交合併每個權威 fill ID，重送/亂序/取消/中斷先查訂單與成交；kill 不回滾已成交。

**量化研究入場（非交易授權）：** 研究端在取得 holdout 前鎖帶 digest 的 H0/H1、benchmark、trial 次數／停止規則與判定法；獨立端持有封存並記所有 trials 與結論「支持／不支持／不確定」。無事前註冊僅能是工程 fixture；軟體合格、策略研究結論與 paper 等級各分報，無法互借。

Q0 研究資料及假說；Q1 可重現回測；Q2 獨立樣本外/時間外驗證；Q3 paper 真 adapter 的模擬帳務對賬；Q4 shadow 只觀測不下單；Q5 live 前獨立資格；Q6 受控 live。設計保留七級，本案最多按合法凍結的 synthetic/historical/paper 觀測，Q4–6 不由前級推導；Q5/6 與市場、券商及真限額須另外授權。

**Semantic World Native OS Fabric（SRC06 §12、SRC04 S01–12）。** 是既有 OS 上的語意 middleware，不是 kernel、driver、單 RAG/KG 或向量記憶。`Entity(namespace,id,alias,type,version)`、`Relation`、`Fact(value, source, valid_time,event_time,recorded_time, state_kind, causal_ref)`、`Event`、`Agent`、`Capability`、`Policy`、`Action`、`Effect`。同名不能合併，已知同實體的別名應解析同 ID，歧義回明確候選而非猜測。`valid time` 問當時有效、`recorded time` 問到當時系統知道什麼、`event time` 問實際事件順序；三問結果可不同。觀測、帶規則版與來源的派生、未證假說及意圖保留不同類別與 provenance；未知非 false。行動先核 principal/scope/capability/schema/版本及 precondition，PEP 拒絕越權或注入而零效果，變更採期望狀態版本，競爭寫入後者須重讀；只有實際 postcondition/receipt 才追加 observed。重播、相同 key 重試或 schema migration 均須保持已證語意及因果，不兼容時 HOLD。

General Lite：在單本機工具用最小 source/spec/acceptance/restore；Standard：多元件加 contract/E2E；Assured：敏感效果加隔離資格與真拒絕；small/medium/large 各造 fixture。無 AI 產品功能事前明列 EDD-2 不適用，非把測試結果填 PASS。

### Profile 別名與產品職責
Source 名稱 **Research-only／Micro／Standard／Complex／AI-Native** 與候選 **Lite／Standard／Assured** 不是互斥產品。Research-only/Micro 對應 Lite；Research-only 不安裝 SDD CLI、不觸發實作權限；Standard 對應 Standard；Complex/AI-Native/Quant/Semantic 對應 Assured 的相應增量。AI-Native 另加 Product AI EDD，Quant/Semantic 另加領域 gate；未知名稱先裁決，不能拿未定義的 Complex 取得硬門檻 PASS。

### 產品耐久工作與記憶
產品耐久工作以 Goal→Task→WorkflowRun→Checkpoint→ExternalEffect→Incident 為語意，但只使用既有 native state／checkpoint，不自建第二狀態機。Semantic 記憶保留 Episode、MemoryRecord、Provenance、RetentionPolicy；每筆有 identity、來源、時間、用途、保留期限，敏感資料最小化、可刪除且 replay 不復活。跨域事件另用帶 event_id/source/subject/type/schema version/source sequence/occurred_at/observed_at/provenance/correlation_id 的 envelope；域內 summary 不冒充共享契約。

## 02.8 Trace & change

變更時先以 source ID 找 intent，再找 OUT/REQ/AC、架構及 tasks。只有合法變更才建立 ordered delta；產品未實作永不把 target 搬到 current。Greenfield 的 R29 舊 W0 責任見 SRC06 與 SRC08:L17611 的明示差異；歷史資料不刪，不把舊 T 或 AC 冒充本次同號用例。

領域切片的輸入／產出、負例與恢復讀回見 [領域接口](profile-contracts.md)。

變更候選在同一 native delta 維持原 ID，新增細分行為與案例，保留 origin, supersedes, affected SPEC/ADR/slice/case。先獨立 expected set 後對照實際 ID；每個 orphan 需要處置，不以重複 pair 提升覆蓋。已確認反例與必要 case 不得降級；合法 CR 要留下舊 expected 與歷史判決，更新后重新資格。

### 領域防偏名詞的可執行判定

look-ahead：延後 `available_at` 的舊事件不得進決策；survivorship：從當時 universe 讀到退出標的，缺退市資料明示限制；slippage：在實際合成 tape 按凍結精度，用手算對照費用後的淨帳。三者都分別判定，不能用整體收益正向掩蓋。

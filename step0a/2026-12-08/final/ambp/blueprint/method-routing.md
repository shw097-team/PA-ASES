# 具名方法裁適與停止條件 · 2026.12.05-local.4

PACK03 執行設計補頁。每列保留原處置；採用是承接責任而非安裝，按需項只在有可觀測缺口時選，拒採項保留其可取目的但不導入第二流程。未實跑的項目不授予資格。

## 驅動

ODD/EDD 與唯一 SDD 為主；合併型方法只補指定責任，以 source→行為→case 追，不能額外授權或改 scope。

| 名稱 / 來源 | 可用目的 | 採用、合併、條件或拒採定位 |
|---|---|---|
| PDD · SRC04:L1390 | 真實業務痛點 | 成果入口／回饋，按需實驗；PACK 01/04 |
| ODD · SRC04:L1391 | 可衡量的業務成果 | 主核心；§5.1–2 / §5.5 |
| HDD · SRC04:L1392 | 可驗證的業務假設 | 成果入口／回饋，按需實驗；PACK 01/04 |
| DDD · SRC04:L1393 | 領域模型、業務規則 | 語義規格副核心；§5.2–3 |
| Ontology-DD · SRC04:L1394 | 實體、關係、語義、行動 | 語義規格副核心；§5.2–3 |
| MDD · SRC04:L1395 | 模型與模型轉換 | 橫向或條件能力；PACK 02–04，不另設流程 |
| SDD · SRC04:L1396 | 結構化需求規格 | 語義規格副核心；§5.2–3 |
| Contract-DD · SRC04:L1397 | 系統之間的契約 | 橫向或條件能力；PACK 02–04，不另設流程 |
| API-DD · SRC04:L1398 | API 介面與資料結構 | 橫向或條件能力；PACK 02–04，不另設流程 |
| BDD · SRC04:L1399 | 可觀察的業務行為 | 行為介面／內外迴圈；§5.2/5.5，合併責任 |
| ATDD · SRC04:L1400 | 業務驗收測試 | 行為介面／內外迴圈；§5.2/5.5，合併責任 |
| Double-Loop BDD · SRC04:L1401 | 外部行為與內部測試迴圈 | 行為介面／內外迴圈；§5.2/5.5，合併責任 |
| SBE · SRC04:L1402 | 具體業務範例 | 行為介面／內外迴圈；§5.2/5.5，合併責任 |
| TDD · SRC04:L1403 | 先測試、後實作 | 行為介面／內外迴圈；§5.2/5.5，合併責任 |
| Property-DD · SRC04:L1404 | 系統不變量與屬性 | 橫向或條件能力；PACK 02–04，不另設流程 |
| Type-DD · SRC04:L1405 | 型別與型別約束 | 橫向或條件能力；PACK 02–04，不另設流程 |
| Security-DD · SRC04:L1406 | 安全需求與威脅模型 | 橫向或條件能力；PACK 02–04，不另設流程 |
| EDD · SRC04:L1407 | AI 行為評估與品質指標 | 主核心；§5.1–2 / §5.5 |
| VDD · SRC04:L1408 | 可驗證性與證據 | 橫向或條件能力；PACK 02–04，不另設流程 |
| Context-DD · SRC04:L1409 | 任務、領域及環境上下文 | 橫向或條件能力；PACK 02–04，不另設流程 |
| Harness-DD · SRC04:L1410 | 執行控制、工具、回饋迴圈 | 橫向或條件能力；PACK 02–04，不另設流程 |
| Feedback-DD · SRC04:L1411 | 使用者及系統回饋 | 成果入口／回饋，按需實驗；PACK 01/04 |
| Data-DD · SRC04:L1412 | 真實營運資料 | 成果入口／回饋，按需實驗；PACK 01/04 |
| Experiment-DD · SRC04:L1413 | 實驗結果與因果驗證 | 成果入口／回饋，按需實驗；PACK 01/04 |

## 節奏

先以 IID 薄片及唯一 DAG；需 spike 才加，入口與出口由 PACK04，失敗退上一可用版。

| 名稱 / 來源 | 可用目的 | 採用、合併、條件或拒採定位 |
|---|---|---|
| Iterative Development · SRC04:L1418 | 根據回饋反覆修正 | 核心切分／節奏；§5.4 |
| Incremental Development · SRC04:L1419 | 持續增加可運作的能力 | 核心切分／節奏；§5.4 |
| Small Batch Development · SRC04:L1420 | 降低每次變更與審查範圍 | 核心切分／節奏；§5.4 |
| Timeboxed Development · SRC04:L1421 | 固定探索或開發時間 | 按風險與適用性；§5.4/5.7，不強制獨立流程 |
| Continuous Flow / Kanban · SRC04:L1422 | 限制 WIP、改善交付流速 | 按風險與適用性；§5.4/5.7，不強制獨立流程 |
| Dual-Track Agile · SRC04:L1423 | 並行進行業務探索與工程交付 | 按風險與適用性；§5.4/5.7，不強制獨立流程 |
| Vertical Slicing · SRC04:L1424 | 端到端完整功能 | 按風險與適用性；§5.4/5.7，不強制獨立流程 |
| Thin Vertical Slicing · SRC04:L1425 | 最小可驗證的完整功能 | 核心切分／節奏；§5.4 |
| User Story Slicing · SRC04:L1426 | 將大型需求拆成小型故事 | 按風險與適用性；§5.4/5.7，不強制獨立流程 |
| Outcome / Value Slicing · SRC04:L1427 | 以可衡量業務成果決定邊界 | 核心切分／節奏；§5.4 |
| MVP / MLP · SRC04:L1428 | 驗證產品價值與使用體驗 | 按風險與適用性；§5.4/5.7，不強制獨立流程 |
| Tracer Bullet Development · SRC04:L1429 | 優先打通真實端到端技術路徑 | 核心切分／節奏；§5.4 |
| Walking Skeleton · SRC04:L1430 | 建立最小可執行系統與交付管線 | 核心切分／節奏；§5.4 |
| Technical Spike · SRC04:L1431 | 限時解決特定技術不確定性 | 按風險與適用性；§5.4/5.7，不強制獨立流程 |
| Proof of Concept / Prototyping · SRC04:L1432 | 驗證技術或產品假設 | 按風險與適用性；§5.4/5.7，不強制獨立流程 |
| Risk-First Development · SRC04:L1433 | 優先處理最可能阻礙交付的風險 | 按風險與適用性；§5.4/5.7，不強制獨立流程 |
| Vertical Slice Architecture（VSA） · SRC04:L1434 | 依使用案例組織程式碼 | 按風險與適用性；§5.4/5.7，不強制獨立流程 |
| DDD Bounded Context · SRC04:L1435 | 依業務語義與規則建立邊界 | 按風險與適用性；§5.4/5.7，不強制獨立流程 |
| Modular Monolith · SRC04:L1436 | 單一部署單元內的清楚模組 | 按風險與適用性；§5.4/5.7，不強制獨立流程 |
| Evolutionary Architecture · SRC04:L1437 | 可持續且受控的架構演進 | 核心切分／節奏；§5.4 |
| Incremental Refactoring · SRC04:L1438 | 小型、可驗證的結構改善 | 按風險與適用性；§5.4/5.7，不強制獨立流程 |
| Dependency-Aware Task Decomposition · SRC04:L1439 | 建立可執行任務及相依關係 | 核心切分／節奏；§5.4 |
| Parallel Agent Execution · SRC04:L1440 | 同時處理相容的獨立工作 | 按風險與適用性；§5.4/5.7，不強制獨立流程 |
| Worktree / Workspace Isolation · SRC04:L1441 | 防止 Agent 修改互相干擾 | 按風險與適用性；§5.4/5.7，不強制獨立流程 |
| Stacked Pull Requests · SRC04:L1442 | 拆分具有依賴關係的程式變更 | 按風險與適用性；§5.4/5.7，不強制獨立流程 |
| Trunk-Based Development · SRC04:L1443 | 頻繁整合小型程式變更 | 按風險與適用性；§5.4/5.7，不強制獨立流程 |
| Continuous Delivery · SRC04:L1444 | 隨時保持可發布狀態 | 核心切分／節奏；§5.4 |
| Progressive Delivery · SRC04:L1445 | 控制功能發布範圍與風險 | 核心切分／節奏；§5.4 |
| Strangler Fig Pattern · SRC04:L1446 | 逐步替換舊有系統功能 | 按風險與適用性；§5.4/5.7，不強制獨立流程 |
| Branch by Abstraction · SRC04:L1447 | 在不依賴長期功能分支下逐步替換實作 | 按風險與適用性；§5.4/5.7，不強制獨立流程 |

## 測試

按風險選適用層並以固定 fixture/預期、可拒絕與原始觀測證明；不加不必要工具，但不能裁掉 hard case。

| 名稱 / 來源 | 可用目的 | 採用、合併、條件或拒採定位 |
|---|---|---|
| Spec-to-Test · SRC04:L1452 | 需求規格、驗收條件 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Example-to-Test · SRC04:L1453 | 業務案例、Specification by Example | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Ontology-to-Test · SRC04:L1454 | 實體、關係、業務規則 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Model-Based Testing（MBT） · SRC04:L1455 | 狀態模型、行為模型 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Code-to-Test · SRC04:L1456 | 現有程式碼及實作 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Contract-to-Test · SRC04:L1457 | API、Schema、資料及工具契約 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Automated Unit Testing · SRC04:L1458 | 函式、類別及局部邏輯 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Automated Integration Testing · SRC04:L1459 | 元件及外部系統整合 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Automated Acceptance Testing · SRC04:L1460 | 業務驗收條件 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Contract Testing · SRC04:L1461 | 生產者與消費者介面 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| End-to-End Testing（E2E） · SRC04:L1462 | 完整使用者及業務流程 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Regression Testing · SRC04:L1463 | 既有行為不被破壞 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Mutation Testing · SRC04:L1464 | 確認測試能發現人工缺陷 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Independent Verification · SRC04:L1465 | 避免實作與測試共用錯誤假設 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Test Oracle Engineering · SRC04:L1466 | 確定正確預期結果 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Tests-as-Data · SRC04:L1467 | 保存獨立、可重用的驗收資料 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Coverage Analysis · SRC04:L1468 | 發現未被測試的程式及需求 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Test Adequacy Analysis · SRC04:L1469 | 評估測試套件的實際驗證能力 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Property-Based Testing（PBT） · SRC04:L1470 | 驗證大量輸入下的不變量 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Fuzz Testing · SRC04:L1471 | 發現非預期輸入及安全缺陷 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Metamorphic Testing · SRC04:L1472 | 驗證輸入變換後的結果關係 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Differential Testing · SRC04:L1473 | 比較不同實作的結果 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Combinatorial Testing · SRC04:L1474 | 有效率地覆蓋條件組合 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Formal Verification · SRC04:L1475 | 以數學模型驗證特定性質 | 條件補充；不可取代硬性 Oracle 或自改預期；§5.5 |
| Automated Agent Evals · SRC04:L1476 | Agent 任務品質 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Trajectory Evaluation · SRC04:L1477 | 多步驟決策及工具行為 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Multi-turn Evaluation · SRC04:L1478 | 長對話、記憶及狀態一致性 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| LLM-as-a-Judge · SRC04:L1479 | 語義、理由及回答品質 | 條件補充；不可取代硬性 Oracle 或自改預期；§5.5 |
| Agent Simulation Testing · SRC04:L1480 | 模擬使用者及真實業務環境 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Automated Red Teaming · SRC04:L1481 | 越權、Prompt Injection、資料外洩等風險 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Data-Driven Testing · SRC04:L1482 | 以不同資料執行相同測試 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Synthetic Test Data Generation · SRC04:L1483 | 建立安全且廣泛的測試資料 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Test Fixtures & Factories · SRC04:L1484 | 建立可重複的初始狀態 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Ephemeral Test Environments · SRC04:L1485 | 確保測試可重現、互不干擾 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Service Virtualization · SRC04:L1486 | 模擬 ERP、CRM、API 等依賴 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Record & Replay Testing · SRC04:L1487 | 重現真實互動及故障情境 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Continuous Testing · SRC04:L1488 | 隨程式碼變更持續驗證 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Automated Quality Gates · SRC04:L1489 | 阻止不合格變更 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Test Impact Analysis · SRC04:L1490 | 決定變更影響哪些測試 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Agentic Test Orchestration · SRC04:L1491 | 自動規劃、執行及分析測試 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Self-Healing Test Automation · SRC04:L1492 | 修正測試定位器等維護問題 | 條件補充；不可取代硬性 Oracle 或自改預期；§5.5 |
| Test Harness Engineering · SRC04:L1493 | 統一管理測試工具、環境與權限 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Trace-to-Test · SRC04:L1494 | 將真實問題轉成回歸案例 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Trace-to-Eval · SRC04:L1495 | 將真實 AI 行為轉成評估資料 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Continuous / Online Evaluation · SRC04:L1496 | 監測正式 AI 系統品質 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Synthetic Monitoring · SRC04:L1497 | 定期執行關鍵業務流程 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Shadow Testing · SRC04:L1498 | 在不影響正式決策下驗證新版本 | §5.5／§6.4，依已凍結分母；不默認全案執行 |
| Chaos / Resilience Testing · SRC04:L1499 | 驗證故障、逾時與恢復能力 | §5.5／§6.4，依已凍結分母；不默認全案執行 |

## 工件

保留必要內容，優先投影現有 PACK/OpenSpec/交付/證據；無實際消費者不新增檔和 Writer。

| 名稱 / 來源 | 可用目的 | 採用、合併、條件或拒採定位 |
|---|---|---|
| Product Brief · SRC04:L1504 | 產品意圖與價值 | PACK 01；可合併／按需，非新增權威 |
| Problem Statement / Discovery Report · SRC04:L1505 | 業務痛點與根因 | PACK 01；可合併／按需，非新增權威 |
| Vision & Scope · SRC04:L1506 | 長期方向與範圍邊界 | PACK 01；可合併／按需，非新增權威 |
| Project Charter · SRC04:L1507 | 授權、責任、目標 | PACK 01；可合併／按需，非新增權威 |
| Outcome & Success Metrics · SRC04:L1508 | KPI、基準、目標及衡量方式 | PACK 01；可合併／按需，非新增權威 |
| BRD · SRC04:L1509 | 業務及組織需求 | PACK 02；可合併／按需，非新增權威 |
| PRD · SRC04:L1510 | 產品功能與使用者價值 | PACK 02；可合併／按需，非新增權威 |
| SRS · SRC04:L1511 | 功能及非功能需求 | PACK 02；可合併／按需，非新增權威 |
| FRD / Functional Specification · SRC04:L1512 | 具體系統行為 | PACK 02；可合併／按需，非新增權威 |
| Feature Specification · SRC04:L1513 | 單一可交付功能 | PACK 02；可合併／按需，非新增權威 |
| Domain Glossary · SRC04:L1514 | Ubiquitous Language | PACK 02；可合併／按需，非新增權威 |
| Domain Model / Context Map · SRC04:L1515 | DDD Bounded Context | PACK 02；可合併／按需，非新增權威 |
| Business Ontology Specification · SRC04:L1516 | 實體、關係、語義 | PACK 02；可合併／按需，非新增權威 |
| Business Rules & Invariants · SRC04:L1517 | 可驗證的領域限制 | PACK 02；可合併／按需，非新增權威 |
| State & Action Model · SRC04:L1518 | 合法狀態轉換與操作 | PACK 02；可合併／按需，非新增權威 |
| AS-IS / TO-BE Workflow · SRC04:L1519 | 業務流程改善 | PACK 02（體驗與設計交叉引用）；可合併／按需，非新增權威 |
| User Journey / Story Map · SRC04:L1520 | 使用者需求及切片 | PACK 02（體驗與設計交叉引用）；可合併／按需，非新增權威 |
| BPMN / Process Model · SRC04:L1521 | 流程、事件、角色 | PACK 02（體驗與設計交叉引用）；可合併／按需，非新增權威 |
| UX Specification / Wireframes · SRC04:L1522 | 互動行為與介面 | PACK 02（體驗與設計交叉引用）；可合併／按需，非新增權威 |
| Agent Workflow Specification · SRC04:L1523 | 工具、決策、人工核准 | PACK 02（體驗與設計交叉引用）；可合併／按需，非新增權威 |
| TDD / TDDoc · SRC04:L1524 | 特定技術方案 | PACK 03；可合併／按需，非新增權威 |
| SAD · SRC04:L1525 | 系統整體架構 | PACK 03；可合併／按需，非新增權威 |
| HLD · SRC04:L1526 | 元件與系統關係 | PACK 03；可合併／按需，非新增權威 |
| LLD · SRC04:L1527 | 介面、資料及實作細節 | PACK 03；可合併／按需，非新增權威 |
| ADR / RFC · SRC04:L1528 | 方案選擇、理由與取捨 | PACK 03；可合併／按需，非新增權威 |
| API / Tool Contract · SRC04:L1529 | OpenAPI、MCP、輸入輸出 | PACK 03（需求與治理交叉引用）；可合併／按需，非新增權威 |
| Data / Event Contract · SRC04:L1530 | Schema、品質及版本 | PACK 03（需求與治理交叉引用）；可合併／按需，非新增權威 |
| Constitution / Engineering Standards · SRC04:L1531 | 全域工程原則 | PACK 03（需求與治理交叉引用）；可合併／按需，非新增權威 |
| NFR / Quality Attribute Spec · SRC04:L1532 | 效能、可用性、可靠性 | PACK 03（需求與治理交叉引用）；可合併／按需，非新增權威 |
| Security & Policy Specification · SRC04:L1533 | 權限、威脅模型、禁止操作 | PACK 03（需求與治理交叉引用）；可合併／按需，非新增權威 |
| `AGENTS.md` / Project Context · SRC04:L1534 | 工程指令與文件索引 | 橫向 Context/Harness，PACK 03/04；可合併／按需，非新增權威 |
| Steering / Rules Files · SRC04:L1535 | 持久化工程上下文 | 橫向 Context/Harness，PACK 03/04；可合併／按需，非新增權威 |
| `SKILL.md` / Agent Skills · SRC04:L1536 | 專業工作流程與知識 | 橫向 Context/Harness，PACK 03/04；可合併／按需，非新增權威 |
| Tool / MCP Configuration · SRC04:L1537 | 可用工具與系統整合 | 橫向 Context/Harness，PACK 03/04；可合併／按需，非新增權威 |
| Harness Policies / Hooks · SRC04:L1538 | 自動驗證與執行控制 | 橫向 Context/Harness，PACK 03/04；可合併／按需，非新增權威 |
| Implementation Plan · SRC04:L1539 | 技術路徑及交付順序 | PACK 04；可合併／按需，非新增權威 |
| Slice / Story Specification · SRC04:L1540 | 最小功能交付單元 | PACK 04；可合併／按需，非新增權威 |
| Task Graph / Task Manifest · SRC04:L1541 | Agent 任務執行 | PACK 04；可合併／按需，非新增權威 |
| Change Proposal / Delta Spec · SRC04:L1542 | Living Spec 演進 | PACK 04；可合併／按需，非新增權威 |
| Technical Spike Record · SRC04:L1543 | 不確定性、實驗及決策 | PACK 04；可合併／按需，非新增權威 |
| Acceptance Specification · SRC04:L1544 | ATDD、BDD、Spec-to-Test | PACK 04（引用核准需求，Oracle 受保護）；可合併／按需，非新增權威 |
| Test Plan / Test Specification · SRC04:L1545 | 測試範圍及策略 | PACK 04（引用核准需求，Oracle 受保護）；可合併／按需，非新增權威 |
| Tests-as-Data / Test Oracles · SRC04:L1546 | 獨立驗收契約 | PACK 04（引用核准需求，Oracle 受保護）；可合併／按需，非新增權威 |
| Eval Specification / Dataset · SRC04:L1547 | EDD、Agent Evals | PACK 04（引用核准需求，Oracle 受保護）；可合併／按需，非新增權威 |
| Traceability & Evidence Report · SRC04:L1548 | 需求到交付的證據鏈 | PACK 04（引用核准需求，Oracle 受保護）；可合併／按需，非新增權威 |
| Release Plan / Go-live Checklist · SRC04:L1549 | 正式交付 | PACK 04；可合併／按需，非新增權威 |
| Deployment / Rollback Plan · SRC04:L1550 | 風險控制 | PACK 04；可合併／按需，非新增權威 |
| Operations Runbook · SRC04:L1551 | 監控、事故及恢復 | PACK 04；可合併／按需，非新增權威 |
| Handover / Enablement Pack · SRC04:L1552 | 客戶接手與採用 | PACK 04；可合併／按需，非新增權威 |
| Outcome & Learning Report · SRC04:L1553 | KPI、回饋、下一輪改善 | PACK 04；可合併／按需，非新增權威 |

## 歷史選型提問的適配與證據限制

SRC08:L8191–8195 分別詢問現成**方法**與現成**工具**是否適配；詢問不是「已證明都不適用」。本版工程裁決是：方法可組合沿用 ODD／OpenSpec SDD／ATDD/BDD／IID，責任由五大選型分開；工具可在 Native／OpenSpec 和已准精選 Skill 上實現各子責任，單一現成封裝是否同時滿足兩面真私裝、權限、跨端執行與獨立可信驗收仍未證，非宣稱不存在。只有兩類均無適配路線時才按原問題解釋卡點並建最小新接線；現保留能用的基座而不重造全栈。

| 歷史推薦類別（SRC08:L12111–12117） | 本版依據 | 2026 年 11 月 1 日後的評論／熱度 |
|---|---|---|
| 代表性 PoC／技術工具 | PoC0 文件庫作真薄與全版；適用 Quant／Semantic 各自提供風險尖峰；採用路徑受工具准入及真 Host 約束。 | 未有可核的時窗樣本、總數或排名，不報社群最優。 |
| 驅動、節奏／切分、測試 | 適用責任、isolated fixture、與 native 同條件硬門檻及配對 A/B；目前是設計而非實測比較。 | 未取得可對齊的近期評論數及熱度，不作相對優越性證據。 |
| 文檔包選型 | 四 PACK 內容契約＋唯一 OpenSpec、同 subject readback、驗收條件與恢復清楚；不同導出格式不另立 Writer。 | 未取得核實時窗數字，既有本機可用性不能替代社群需求；僅保留工程裁決。 |

上表不將評論熱門等同真實准入、資格或採用授權；數據不足標 NOT_MEASURED，不能補造評論，也不因歷史調研問題要求本輪無授權連網。

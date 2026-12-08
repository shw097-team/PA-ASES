# PACK 03 · System Architecture, Contracts & Design Pack

PA-ASES_AMBP · 2026.12.05-local.4 · 設計候選，不是施工授權。

## 03.1 Reference Architecture

A0 是單人私用、原生優先的地基。A1 由 ODD 到 SDD/行為與 EDD 回饋；A2 選 IID 與縱切；A3 設計可拒絕的驗證；A4 用四 PACK 及唯一變更承載；A5 最後才配 provider。A6 橫向管故障、觀測、授權與恢復。五個選型分別是驅動、節奏切分、測試、文檔、工具，不是五個常駐服務。七層另分工程架構、方法、上下文與規格、工作流與 Skills、執行宿主、驗證證據、封裝整合；分別落到 ADR、slice、OpenSpec、技能路由、宿主、獨立 verifier、私人 adapter。


| 選型及層次 | 輸入 → 工程動作 → 判定 |
|---|---|
| A0 地基 | 私人單 Owner、hard constraints → 以可用原生權限與工件裁適 → 不因快速而外傳/擴權。MFOD 取可行成果不擴 scope，MSSD 用最少充分規格、MISC 裁控制但不得跳硬門檻、MLA 只最大化合法自主；RBC/RBPT 依副作用加精度。 |
| A1 驅動 | PDD 痛點、HDD 假說與 ODD 成果／失敗基線 → SDD + DDD bounded context、Ontology 語義（Semantic 必要、Quant 按題）→ BDD/SBE 以可判定例子做 ATDD 外迴圈，再在 IID 切片內以 TDD Red/Green/Refactor/Regression；EDD 固定評估再回饋，同題確定性規則不能由 LLM 代替。 |
| A2 節奏 | Outcome Slice → Thin Vertical Slice → DAG → ATDD/TDD micro-loop。Walking Skeleton + Tracer Bullet 穿過真宿主、資料、持久化、驗收及交付。技術未知用限時 spike；PoC 證特定可行效果；prototype 只測互動；MVP/MUP 必須有可用範圍，不另設必經階段。VSA 優先、modular monolith 為起步，不因同 monolith 合併信任權限。 |
| A3 測試 | 外部核准例子做 SBT，從實際架構與故障補 IBT，DSVT 合併；受保護資格各維合取，四 EDD 按適用評估回饋。測試工具按風險而非全裝。 |
| A4 文檔 | 四 PACK 各持適當權威，覆蓋 WHY/WHAT/DOMAIN/FLOW/HOW/RULES/VERIFY/EXECUTE/CONTEXT/DELIVER/EVOLVE；docs-as-code + living delta，先讀主版、按需展開引用，不重寫原生 spec/tasks。 |
| A5 工具 | 查可用原生與既有證據後再找缺口，bind host、pin、最小 grant、正反例、回退；未證只候選。七能力層具體對應：架構→ADR/contract、方法→slice/迴圈、規格→OpenSpec、工作流→Skills、執行→Host、證據→隔離 verifier、封裝→private adapter/manifest。 |
| A6 橫向運行保障 | 產品正常：observe → state → propose → PEP → execute → confirm/reconcile → append → feedback。事故：detect→contain→diagnose→隔離修補→重現→獨立資格→受控部署；先阻新效果，保存最後權威狀態再恢復。structured log、metrics/traces 追劣化、重播/遷移/備份/roll back；不把一次交付當日常運行。 |

Context Engineering 控制讀什麼與來源；Harness Engineering 把真權限、資源與回復接上；Contract/Security engineering 設不變量與拒絕。採 small batch、必要時 progressive delivery/autonomy；共享 contract 先串行核定，再分隔工作區併行，合併後回歸。架構適應以 fitness function 觀測；schema 演進先 expand、雙讀比對、遷移成功再 contract；失敗回原版本，不給雙 writer。

## 03.2 System Context & Components

資料流：原件 → Compiler → 可攜 bundle → Builder → 私人成品；控制流：Owner grant → host enforcement → 核准範圍內的效果；證據流：實際讀回 → 獨立判定 → 同版交付。三個 Runtime 分工程執行、獨立資格、產品本身；不得因共用主機就共享 verifier 寫權或產品憑證。


Portable Core 包 `methods/`（ODD/EDD/IID/DSVT）、`policies/`（effect/授權/資格）、`templates/`（四 PACK、交付與回復）、`contracts/`（bundle/task/receipt）及 `profiles/`；只描述版及資料契約，不自建常駐服務。Chat adapter 只讀授權對話並輸出 bundle；Work/Codex adapter 只翻譯實際 native Goal/Plan、檔案、runner 與權限。Qualification Runtime 用真正隔離的 oracle/holdout/身份；Product Runtime 各域持自有狀態/憑證，不能消費工程 grant 當產品能力。Provider 可替換，以同 `subject/contract/cases` 證明，不影響 source/spec Writer。

PA-ASES 自身施工使用原 B3–B7／S01–S12 與原驗收集合；這些 construction slice handlers 屬產品建造、測試及具名操作，並非任何新專案的通用任務全集。產品使用時，Chat Compiler 對該新專案輸出原意、四 PACK、批准的目標及可攜任務契約；Autonomous Builder 在 Work／Codex 實際宿主將合法專案任務轉譯為原生 Goal/Plan/Task 和既有唯一 OpenSpec working change，在相應根與 grant 內施工、測試、研究、修補、恢復、提交獨立資格和交付。TaskRef 的 project/mission namespace 與 write scope 需明確；不得把任意文字當 shell 命令，不得硬編 T01 為假計畫，也不得以 Sxx 的固定 handler 成功代替新專案成果。Portable Core 提供契約、政策、技能及接縫，native host 掌主控，Verifier 保持獨立。缺宿主真能力或合法 task mapping 則限域 HOLD，不退化為自造 scheduler 或假 APPLIED。

## 03.3 Plugin/Skills design

blueprint-compile 讀討論，以 DISCOVERY 記來源缺口、COMPILE 交四 PACK、REVISE 建 delta。fde-execute 讀 grant／change，以 DAG 選 ready slice；fde-assure 組織 SBT/IBT、將 candidate 提交只讀審查而不簽正式 verdict；fde-deliver 只取已資格化 subject，做私裝、中文使用與復原讀回。接口傳 ref/digest 而非完整私料，每步按需讀來源。


兩封裝分別是 **PA-ASES Blueprint Compiler**（Chat、單一 `blueprint-compile`）及 **PA-ASES Autonomous Builder / FDE STACK**（Work/Codex、`fde-execute`、`fde-assure`、`fde-deliver`），共同由一版 Portable Core 產生。交付前在適用宿主用原生 Plugin Creator / Skill Creator 或已證等效私有 loader 產生可讀回的 manifest；不自造 manifest schema、安裝路徑、官方命令或可用性。`SKILL.md` 只放 trigger、輸入/輸出、停條件及按需資料 ref；`AGENTS.md` 只明確範圍、主控與索引。正式私裝前驗 manifest/資產 digest，裝後從真入口用合成 marker 查版、觀測品質及拒絕，卸載再證舊版/狀態復原。私裝不可證時 Markdown/Project/Skill 備援僅標 LIMITED，不能聲稱等價私裝。

| Skill | 觸發及先讀 | 操作、輸出與拒絕 |
|---|---|---|
| `blueprint-compile` | Chat 收多輪對話/附件；先讀 scope、來源可見性與前版，按需讀裁決/原件 | DISCOVERY 出 source/缺件/衝突/新 scope；COMPILE 出四 PACK、唯一 target/版本 manifest；REVISE 讀舊 digest、變更與受影響案例，交新候選+原版引用。缺 required source 不造，無權不接 Builder、不施工；以入口在第二輪重讀版本及合法變更為成效。 |
| `fde-execute` | Work/Codex 收 verified bundle/target、真 grant；先讀版本、截點、DAG、Oracle 狀態，按需讀 slice contract | native goal/plan 只推 ready slice；實作、運行、收集 observed、限次 RCA/repair、重驗、checkpoint。未知效果轉 reconcile，授權到期停止新動作；輸出 same subject 的候選與原始觀測，不能代 verify。 |
| `fde-assure` | 開始受影響實作前（readiness）或候選實跑後（qualification submission）；讀同 subject scope、事前 required set、runner/Oracle 與權限 | 事前缺 refs/隔離/校準即返回 scoped HOLD、禁止該切片新效果；事後 Maker 整理自檢與同件 raw，向獨立方提交只讀候選。實證拒絕對 expected/runner/receipt 的 Maker 寫入，依獨立 raw 判結果，reject missing/skip/tamper。回傳 finding/可信引用，不簽或假借正式 verdict。 |
| `fde-deliver` | 收相符 candidate digest 與可信 scoped qualification，先讀安裝權限、host lock、上個有效包與備份 | 當地私裝、真觸發、繁中 walkthrough、實際恢復；照 D01–18 組合同版交付及已知限制。digest 改變、無私裝權限或 restore 失敗 HOLD，只可說明窄範圍；不可重新打包改內容沿用舊收據。 |

MCP 僅真資料/工具/行動界面缺口，逐 capability allow/deny 且憑證由宿主持有；hooks 限 deterministic 輔助檢查，下線不讓權限失控。禁止由任一者當委派主控。

### 入口輸出由誰消費

**去除資格／私裝等待循環。** 驗收用私裝屬同件授權試驗：`fde-assure` 組織既有 case/保護方，請 `fde-execute` 在實際目標或該宿主依法隔離的測試範圍私裝、觸發、中文操作與回復；必要時用事前獲准的非工程使用評估。收據交獨立 verifier 判 G03/G06/適用 G/JQ；此處不進正式使用、不移交可正式運行件。`fde-deliver` 僅在 verdict 同件合格後做正式私裝/交付、readback 及 D18，不能用一次事後安裝彌補缺驗收 evidence。兩者同一候選 digest，實際宿主不互借，不加第四 Builder Skill。

S02 `blueprint-compile` 實際 Chat bundle/manifest/target → S03 importer；缺 member/錯 digest，current/task 零變更。S05/S08 `fde-execute` 的同件 candidate/run/checkpoint → S09，缺 grant 不生新效果，UNKNOWN 歸 reconcile。`fde-assure` 在 S05 給 readiness finding，S09 給 verifier 引用 → S10；自簽或外來 verdict 不進交付。S10 `fde-deliver` → Owner 私裝實體、繁中 guide、LKG 讀回；錯版本不得用舊資格。AC03/04、T05/T06、SRC06:T-SURFACE 的實測鍵 `surface + skill + core/package digest + run`；目錄、marker 單項或異宿主收據不抵真功能。B1/B3 依可用原生 APP 證選 loader/入口，未實證停該接縫。

**Maker 測試邊界。** Implementation Maker 可在核准 scope 新增探索性測試、開發測試與 reproduction，保存在候選作自檢；但不得改必要 expected、凍結 Oracle、holdout、受保護 runner 或把自己的測試當唯一 PASS。正式判定仍由獨立 verifier；改必要 expected 或自評合格即拒。

## 03.4 Host Capability Matrix

Chat：本次未檢新包私裝與觸發；Work：新根實際檔案、shell、OpenSpec 可讀，未測成品安裝；Codex：僅舊 Seed 探針，未做目標接收；Hermes：後續。model、長任務、網路、hooks、subagents/worktree、各自的實裝與可恢復能力，未實測一律 UNVERIFIED。只在能讀同版 candidate 的宿主主張該能力。


| 宿主 | 真入口 → 專屬最小探針 | 證據／失敗處理 |
|---|---|---|
| GPT Chat | 以私人 Compiler 入口處理兩輪合成討論+附件，下載/讀回精確私有 bundle；分別查 model、讀檔/網路、實際 stage 和 install/uninstall | 若只有 Markdown/Project 備援，證該輸出、不聲稱 native Plugin。無本地 shell/worktree 能力不得推定存在。 |
| GPT Work Local | 真本地 Builder 入口讀 bundle、沙盒 canary + runner，測停後保留版本/餘額、私裝 trigger/卸載 | 本案有本機檔案/shell/CLI 證據，無產品私裝證據；Work Cloud 不能借用。 |
| GPT Work Cloud | 僅在另有已核准雲端/private 空間可用時測同版收件、檔案/網路/runner/長任務、撤回與回復 | 不上傳此私料，未知 UNVERIFIED，無對等權限只保無效果輸入。 |
| Native Codex Local | 私人安裝 Builder、讀本地 bundle/target、Goal/Plan、隔離子代理工作區與 Git 合併，分別真驗 permit/deny/kill/resume | 不採 Work 或 Seed 作目標通過；先 readback raw，再核資格。 |
| Native Codex Cloud | 只在合法 target 與私有 repo、網路、儲存及 raw 皆可核時以雲端實際版本重跑對應探針 | 不承接 Codex Local/Work 的收據，不見可信效果就 HOLD。 |
| Trusted verifier／independent runner | 可信身份、protected roots、Maker 實際不可寫、runner raw、candidate bindings、negative calibration；必要時真 repo checkout、sandbox、reviewer separation、release permission | 缺一即只可 internal reviewed/VERIFIED_IN_TEST，不發產品資格；同帳戶目錄、fresh session、角色名或文件旗標不得冒充。 |

每面單獨收：version/model/effort、install source/private/invoke/卸載、files/shell/network、Goal/Plan、subagents/worktrees/hooks、permission/canary、恢復、long job/quota、實際結果摘要+digest，不以「功能名存在」推得。Goal 不可用用 native Plan（必要時受控版本化 ExecPlan 投影、不並列活 state）；不支持長任務不承諾隔夜，保存 quota/到期或標 UNKNOWN；沒有真併行證據不得判 AC08。

**安裝／CI 硬禁令。** 禁止 curl pipe shell、浮動 `@latest` 自動運行、來源不明腳本、全域 hook、複製認證、改 profile、解除 sandbox 或危險 skip approvals。若採私有 CI，不得有 path filters、continue-on-error、必要 skip；首版不得用 `pull_request_target`/`workflow_run` 取得特權，`merge_group` 與 required check 要真讀回。任一未證即 HOLD，不以文件、合成 workflow 或舊收據代替。

## 03.5 Toolchain & Routing

原生 Git/runner 管版本與執行，OpenSpec 是規格 Writer；Matt 的術語辨識用於分離 intent/approval 與 observed/intended，窄切片圍繞一個可見效果。Superpowers 用於缺陷根因及完成前讀回。Spec Kit 是先正式遷移才可取代的備援；GSD/BMAD 不作第二外圈，GStack/Playwright/Promptfoo 只補明確缺口。詳 [本機證據](../toolchain/evidence.md)。


工具狀態不得混用：已選、已安裝、已載入、已觸發、同版觀測、正式資格六級各記證據；選型用同樣 fixture 和 rollback。以下路由是設計，未授權不安裝、不升級、不預設平台支援。若連版本、來源、雜湊、license/NOTICE、依賴、權限或卸載都不能證，停用候選。安裝與觸發不可由下載代替。

| 具名路由 | 啟用條件 → 證明與替代 |
|---|---|
| Git／runner／PowerShell／Node／Python；npm、uv、pip、lockfiles | 先用已安裝工具與固定資產。以本地 commit/blob、還原乾淨重建、權限實測，不以 `hash-object` 當 restore。解析依賴 lock 和 artifact digest；未知不要網路安裝。 |
| OpenSpec 2.0.0（本地觀測）／Spec Kit；Kiro、cc-sdd、Spec Kitty | OpenSpec 以 `proposal.md` 說 why、`design.md` 綁設計、`tasks.md` 唯一施工清單、`spec.md` 唯一行為 delta，使用 `validate`/show 讀回；未實作不可 sync/archive。2.3.0 只歷史提名。只有實證故障且合法遷移才以 Spec Kit 一次取代，做 exact behavior/delta/task roundtrip 並能退回一 Writer；Kiro/cc-sdd/Spec Kitty 候選研究，不同時運作。 |
| Matt Pocock | `grilling`、`grill-me`（歷史名）、`grill-with-docs` 澄清真業務衝突；`domain-modeling` 釐清狀態/語彙；`research` 補非私密證據、`to-tickets` 抽薄片但只投影 native DAG；`tdd` 配失敗重現，`diagnosing-bugs` 做根因；`improve-codebase-architecture` / architecture improvement 發現切縫；`to-spec` / `implement-spec` 不得另寫規格/任務；`wayfinder` 找入口、`retro` 尋下降、`handoff` 做只讀摘要、`writing-for-agents` 控上下文。各按實際 pin/載入及一個行為前後讀回，缺未裝名稱只用方法，回 native 工件。 |
| Superpowers | `systematic-debugging` 同題失敗→根因，`test-driven-development` 走 RED/GREEN，`verification-before-completion` 真讀回；`brainstorming`、review、planning、subagent development 按需；若流程搶外圈退回原生，不能簽獨立驗收。 |
| BMAD Method、BMAD TEA、BMAD Loop、core-tools、toolsmith | 複雜架構需要多視角才用裁切 Method，無缺口用 ADR；TEA 只產測試設計不持 Oracle；Loop 預設關，只有證出原生長週期缺口、可隔離而不雙 controller 才做同題；停用回 native checkpoint。 |
| GSD Core（`open-gsd/gsd-core`、`@opengsd/gsd-core`）；`gsd-build/get-shit-done`、GSD-2、gsd-pi | 名稱不等同。只在 phase/context recovery 真缺口隔離評估正確身份，測 stop/resume 及不重設額度；不能接管 native task。其餘為不同候選，保留歷史身份不當 Core。Symphony、Attractor、Ralph、OpenHands、SWE-agent 不採為 Coding 主控；除非合法獨立反事實研究，仍無安裝。 |
| GStack `qa-only`、`plan-eng-review`、Playwright、`codex exec` / `codex review` | 用受控合成 fixture 真測 UI 或只讀 review；GStack 不開 `ship`、更新、外部模型、遙測、傳輸；否則回本地 Playwright/原生 review。沒有 UI 的切片可驗 CLI/API，不得抵 PoC0 UI。Qodo、CodeRabbit、Greptile 如需外送而無授權則禁，只用本地。 |
| pytest／Vitest；Ruff／TypeScript／ESLint | 選 Python 或 TS runtime 的單元、型別/靜態；不把 lint 當功能。Hypothesis／fast-check 用狀態不變量与可重播 seed；Stryker／mutmut 僅針對偵測薄弱點；TLA+／TLC 僅高風險狀態機模型，不能取代真測。Gherkin 對齊 BDD 而不再造規格。 |
| JSON Schema、Pydantic、OpenAPI；AsyncAPI、Schemathesis、Pact | 先簡約資料契約；HTTP 真邊界才做 OpenAPI/Schemathesis，非同步才 AsyncAPI，跨部署 producer/consumer 才 Pact。JSON Schema/Pydantic 能驗格式不能簽權限。失敗返回可相同 fixture 重驗的 parser/contract。 |
| Promptfoo、DeepEval、Native Evals、LangSmith、歷史 Hosted Evals〔拒採〕、LLM-as-a-Judge | 先看本地確定性檢查；真正模型主觀輸出需要時用固定 dataset 評；先隔離資料與評估權限，外部/Hosted 未授權禁。模型 judge 只補人標對照，不取代計算/風控/資格；歷史託管服務不作依賴。 |
| GitHub Actions、OpenSSF、OWASP、OSV-Scanner、pip-audit、Gitleaks、Semgrep、Scorecard、actionlint、zizmor、SBOM、attestation、SLSA、SCA | 若採私有 CI，候選 smoke 與可信資格身份隔離，按需要掃依賴(CVE)、secret、程式及 workflow，再以 SBOM/attestation/供應鏈證據綁候選；OpenSSF/OWASP/SLSA 作控制參考非 PASS。actions/checkout 僅合法 pinned runner，B2 才綁實際 App/required check。不能外傳則本地 dry/read-only，標非正式資格。 |
| Markdown、ExecPlan、ADR、PRD、SRS、EARS、arc42、C4、API | 包內按需投影產品目的/語言/約束/介面與視圖；ExecPlan/PRD/SRS 不競爭任務/需求權威；artifact 大小不能代完整性。 |

Quant 候選：Python/pandas/Polars/NumPy 做資料研究，DuckDB + Parquet/Apache Arrow 做固定快照，跨流程持久化才考 PostgreSQL；vectorbt 僅研究，不能替代事件 tape/風控。依已核准合成題擇一：NautilusTrader 對事件/成交；QuantConnect LEAN 對多市場與事件模型；Freqtrade 僅合成加密範圍，CCXT 不得直連真環境或繞風控。TradingAgents、Vibe-Trading 僅研究候選（execution 禁）；Docker/uv 只在符合既有環境且能乾淨回復時選。用同 point-in-time fixture、部分/亂序成交及 kill/斷線，比對結果後決定，不以安裝量當資格。

Semantic 候選：Property Graph First 用 Neo4j、Neo4j Ontology Graph Specification 作設計參考，Graphiti 只能做帶來源的時間記憶，不作 canonical truth；若有正式推理/互通要求，Semantic Web First 用 RDF/RDFS/OWL、SHACL、SPARQL、JSON-LD、PROV-O 與 IRI/URI，以 RDFLib/pySHACL 起步，容量或 query 缺口才 Oxigraph/Jena。兩路用同 corpus 測 query/as-of、約束、來源、migration與 replay；擇一權威，其他是單向 projection 並報 loss，不能假等價。OpenClaw 只有真 action PEP/recovery 可測才評，LangGraph 或 OpenAI Agents SDK 為替代，CrewAI 非工程主控；pgvector 只檢索、Postgres/PostgreSQL 只必要持久化，NATS 只確有事件總線缺口、Temporal 只耐久重試缺口、OPA/Open Policy Agent 只邊界政策可釋出；OpenTelemetry 觀測但不改真相。切除未證 provider，不加常駐控制器。

**歷史 Hosted Evals：REJECTED，不是現行依賴。** 別把舊品牌／研究提及當可執行託管；需要效益時只從 repo-native runner 或已合法 pin 的本地 Promptfoo 開窄候選，跑同 `SRC04:T27/T28` 並在退出時清除臨時接線。工具候選未匯入、未安裝、未比較即 `NOT_EXECUTED`，不是遙測或准入授權。

## 03.6 Contracts

匯入檢查依序為：解析 schema/mission/revision → 限根正規化 → 校驗檔案與 digest → 查 current 和依序 delta → 查 acceptance refs → 核實 grant 及 host。adapter 輸入 capability、subject、precondition、idempotency_key；輸出 observed status、effect_ref、host、run 和 attempt。不可判定則 UNKNOWN。驗收 receipt 還需 oracle/verifier/runner/env/grant/raw refs，不接受 candidate 自簽的 PASS。


| 契約（候選邏輯欄位，實際用選定 native schema） | 生產者 → 消費者；驗證與錯誤 |
|---|---|
| Bundle `{schema_version,mission_id,revision,base_ref,target_ref,files[path,role,sha256],acceptance_ref,scope_ref}` | Compiler→Importer。先解 schema/identity（SCHEMA_UNSUPPORTED），正規化 scope、拒 duplicate/絕對／UNC／reparse/逃逸（PATH_DENIED），再驗 exact inventory及 bytes（MISSING_MEMBER/DIGEST_MISMATCH），查 current+ordered delta/approval subject（BASE_MISMATCH），後核 cases、grant、host（AUTHORITY_REQUIRED/HOST_UNVERIFIED）；拒收不碰 current/task。匯出應含 same digest roundtrip；閱讀版不是匯入件。 |
| `Change{change_id,base_digest,target_digest,source_refs,affected_refs,status}`／`Approval{subject,scope,actor,decision,expires}` | Writer→Reviewer/Owner/Receiver。候選 PROPOSED，只有實際合法事件可升 APPROVED_TARGET；舊版/change order 不符拒增量。未實作仍不得 sync/archive。 |
| `TaskRef{native_plan,task_id,depends_on,write_scope,input,expected}`／`Checkpoint{subject,run,task,attempt,last_effect,status,remaining,failures}` | 主控→runner/恢復端。DAG 不可有環/cross-root，未完依賴不取；寫入前核真的 last-effect。無 native state 不造第二權威，解析失敗或截點 mismatch 不續。 |
| `Grant{authority_ref,principal,scope,allow_effects,root,expires,revoke_ref,remaining}`／`Action{subject,operation,target,expected_state_version,capability,key,precondition}` | Host enforcement/PEP 再核 principal、更嚴者勝；帶 schema_version 與 deadline。key 以 subject/target/op/idempotency namespace 垂直綁定；同 key 異 payload/endpoint→CONFLICT，不能重用成功。 |
| `AdapterResult{request_digest,host,run,attempt,code,effect_ref,observed_at,postcondition_ref}` | Adapter→Builder 或產品 event store。權威查詢明確未發生才是 NOT_APPLIED；效果讀回成功才 APPLIED；timeout/receipt 未到為 UNKNOWN；policy 拒絕並觀測零效果=DENIED。UNKNOWN 不盲重送；同 key reconcile、另輸出 receipt。 |
| `EvidenceRef{candidate,scope,case,oracle,verifier,runner,env,grant,run,raw_digest,result}`／`Delivery{subject,host_lock,qualification_ref,guide,backup_ref,recovery_ref}` | 受保護 verifier→消費者；Delivery 不寫資格，依 raw 查過期/tamper/foreign。Recover 先隔離還原並讀回實際內容、版本和狀態，失敗保留 LKG。 |

每次 run 的 input identity 以實際 project/mission、approved target/spec、source/bundle/DAG、task scope/input、所用 lock/adapter 及必要授權參照形成；current pointer 不是所有輸入的代名詞。CLI/readiness 在任何施工效果前核選定 tasks 所需全部輸入，缺 bundle/sources/ref 或授權不進相依效果。既有 checkpoint 先耐久記 request/effect key、完整輸入身份、原資源保留、權威接收方及尚未確定效果，才可向外提交；在中斷可能已發生效果而尚無 postcondition 時，重啟必須視為 UNKNOWN 並對帳。APPLIED 只依實際權威 postcondition，明確未發才 NOT_APPLIED，policy 拒絕需零效果；同 key 異 payload/endpoint CONFLICT。原子提交/耐久化之實作依已選 runtime，無法證明時不得承諾 exact-once。恢復採核准上限、既有實際消耗及更嚴格平台限制，任何新參數不可擴大舊 grant；同 RCA 最多兩種不同策略保歷史。已 UNKNOWN 的 task 及相依 HOLD，無相依合法 READY 仍由 native Plan 推進。安全事故依原獨立再准入，不以修補通過代替事故處置。

`EvidenceRef` 的 `subject_manifest_ref` 必須帶 immutable digest、`repo_id/tested_commit/tested_tree/asset_closure[{path_or_id, kind, digest}]/delivery_artifact/actual_host/receiver/scope/grant`；asset closure 必含所有改變結果的 files/dependencies/skills/config/schema/runner/oracle/environment。另帶 `review_index_ref+digest` 及 `run/attempt`；索引 enumerate 同 scope finding、原始結果及合法 closure/supersession，不能只指 latest PASS。消費者依 RECEIPT 真初始主體與部署 digest 對帳：保護消費者先驗來源和欄位，再驗同件/閉包、完整 findings、raw 與資格；無法證明未受影響，不沿用舊結果。

收件分候選唯讀檢查與授權施工 import。候選檢查可檢查原 PACK bytes、角色、schema、必要成員和 source/intent/ref closure，不可更新已啟用 current 或 tasks；施工 import 必須有唯一已核准 target、明確 scope、合法 grant/host、適用 acceptance 引用、baseline/ordered delta、四 PACK exact role 及合法 DAG（任務 identity、依賴、write_scope、input、expected）。schema/role/路徑/manifest/digest/來源／target／revision／approval／scope/host 各按原契約獨立驗證；任一必需比對失配即拒（不能以 revision 正確遮蔽 target 錯誤），缺批准與未知 scope 不預設 OPEN。由 producer 產生源於實際 spec 的任務與引用；adapter 只轉譯已可證對應的欄位，不創造缺失的原意、批准、acceptance 或假 DAG。合法舊 schema 若缺新必要欄只進唯讀 migration；保留原件及 lineage、實際核定轉換與新 subject 後才施工。全驗成功後方可在授權根使用隔離 staging、原子可恢復 publish/current 切換，保留 LKG。任一驗證或中斷失敗不得有部分 current/task 寫入；讀回前後內容及狀態證明。

版本比對分為內容身份（按已合法核定的 canonical contract）、精確 artifact bytes 身份（原 ZIP、binary、簽證不正規化）及 run/event provenance（時間、run/attempt、來源）。對 Git blob LF 與 Windows CRLF 只按既有 CR 已批准的文字檔規則比對內容；保留 raw bytes hash，不將 LF hash 當 artifact hash。發布 manifest 顯式綁定兩私人包、四 Skills、Portable Core、adapters、source/spec、lock、實際 host 及全部影響結果的 assets，允許元件版本號不同而須證同一 release closure。原 raw、receipt、oracle、runner、grant、scope、subject、signer/attestation、run/attempt 和 findings 索引全部對帳。任一身份不符、缺失、foreign、duplicate、skip、tamper、過期或未知受影響則 HOLD；只在獨立證明未受影響時消費舊證據。每 case 用原 expected 與真 observed 語義判定，不用字串相同或報告列有該 ID 充當 PASS。

文件傳輸版 Workflow/Script/Config 連 native refs 與同版 target snapshot；Workflow runner、腳本真命令、配置/可信執行身份以 B2 為界，未取得 MISSING，不用本次文件檢查器充產品 workflow。

**跨域 Event envelope。** 域內事件不是完整跨域契約；必要交換保留 `event_id, source, subject, type, schema_version, source_sequence, occurred_at, observed_at, provenance, correlation_id`，consumer 以 correlation/sequence 重建因果，重播不重複經濟效果。缺欄、版本混用或共享可寫狀態即拒；無真連線只留 synthetic 設計，不稱完整共享契約。

**Host matrix 四缺口。** 每 Surface 除 install/files/network/Goal 等，還要實測 **repo checkout、sandbox、reviewer separation、release permission**。缺 repo checkout/sandbox 不得推論可施工，缺 reviewer separation 不得稱獨立驗收，缺 release permission 不得稱可交付；fallback 只記該面 LIMITED，不借鄰面。

**R4 永遠預設拒絕類。** 真外寫、production deploy、憑證 rotate、帳戶安全修改、費用/交易、公開或 private→public、第三方訊息/法律財務承諾、大量雲端刪除、改 trust root、未經核准的破壞或秘密存取均逐項拒絕；只在另有合法 grant、實際 PEP 與回復路徑時另案，不能以文字授權放行。

## 03.7 Authority & security

原件唯讀；主控獨寫本次候選；Reviewer 唯讀、提 finding；Verifier 的 expected/holdout/發布身份須與 Maker 強制隔離；Receiver 做自己的版本及權限核對。R0–R4 依副作用升級；符號連結、路徑逃逸、外送、secret、付費、公開或 live 不因文字授權而放行。不同宿主若無相等隔離能力就降資格，不以角色名替代 enforcement。

Maker 不能讀/代用管理秘密、寫受保護 oracle/holdout/runner/receipt，子代理/不同 PAT/目錄不構成隔離。候選只作不可信資料，持特權程式來自獨立核准且固定的可信 ref/版本，不允許任意 source_ref 選程式後持管理秘密執行。正式 promotion 不採停用保護再 push 的舊路徑；使用事前核准的獨立最小權限渠道，驗精確 expected-old/new trust SHA、產品 subject、祖先/快轉、序列化、CR/manifest/校準、授權、保護與 ref 讀回。未知效果先權威 reconcile；不依賴 finally 恢復安全，不盲強推。若平台無可證安全渠道，保持保護、限域 HOLD 正式升格。F2 歷史偏離保留並由隔離控制面重新判定受影響 lineage、原 oracle 與資格。

`pa-ase/qualified` 是依事前 scope 的 G01–G10 可信平台 Required Check；產品薄範圍 PASS 不得被消費為完整 release/main 合格。檢查發布方需證明精確可信 workflow/identity、真正受測 subject/merge SHA、run/attempt、原 required case set／scope、verdict、manifest/attestation、有效性；僅 GitHub App ID、CI SUCCESS、最新 run、內部 checks 欄位均不足。主線規則依實際 default branch 及適用 ref 讀回、強制可信 check。預先校準缺、錯身份／workflow、錯 SHA、錯 scope、薄資格、錯 run、過期／tamper、skip/cancel/空集合、merge queue 適用性；禁止必要檢查被 path filter 或 continue-on-error 掩蓋。任何假陽性整相關 gate HOLD、另版修並重校準。

封裝與清冊分「歷史原件」與「現行合法投影」。原 ZIP、原 manifest、原 approval/grant、`b2/READINESS.md` 的歷史 bytes 與簽證不得覆寫或只重算 hash 宣告閉合；`b2/manifest.json` 與實際檔案不一致時，必須先取得真差量語義、原凍結與合法批准，再決定唯讀投影、另版 closure 或 CR／再准入。`b2/READINESS.md` 本次實測 3658 bytes／`b305fcff…`，manifest 宣告 3595 bytes／`b0790608…`，維持 HOLD 待有權方處理。`ACTIVE-TARGET.json` 只指合法設計，不是產品狀態；其 `pb`／`product` 與 `ACTIVE-TARGET.md` 或 approval/grant 不一致時，以實際權威證據為準並記 finding，不直接改寫指標。任何新正式 revision 只在合法批准、受影響重驗及 readback 成立後啟用；local.5 只是候選名稱。


R0 READ：在已授權根讀 blueprint，不外送，驗真讀/無寫；R1 reversible：隔離該一致合成文件候選，先記版本、測可回退、驗不影響 LKG；R2：只對另有 allowlist/pin/license 的依賴及合成測試，用資源上限和拒絕探針，未授權網路不碰；R3：資料 migration/敏感部署須 scope 同意、獨立合格、備份、reconciliation/rollback；R4 真外寫、費用、公開、真交易、刪除或改 trust root，預設 DENY 且本次禁。人類文字不是平台 permit；可信 runner、Oracle、holdout、receipt 驗 Maker 採「真正無寫權」的合成 canary，不靠 fresh session/分支/read-only 標籤。

## 03.8 Event & degradation

正常事件為 grant→slice/run→readback→提交驗收；revoke 或配額到頂先停止新效果，記 checkpoint。未知效果先問接收方讀回既有 key；找不到權威觀測就 HOLD，不靠重試猜測。schema 不相容拒收而非靜默轉換，受影響版本保留。修補在隔離候選，重新資格後才能替換 last-known-good。


工程事件：SourceReceived/ConflictOpened → BaselineProposed/Approved（合法批准才有）→ SliceReady/RunStarted → RunObserved/TestFailed/QualificationRejected → RepairProposed/CheckpointSaved → Accepted/Delivered/OutcomeFeedback。Revoke/Quota/Timeout/Interrupt 暫停新效果→讀權威→歸為 APPLIED/NOT_APPLIED/UNKNOWN→同 subject 恢復或 STOP。若撤回、零資源、兩次同 RCA 已耗或無權威狀態，保存失敗與餘額；獨立安全切片可合法繼續，受影響項不越界。產品事件獨立，例如 ActionProposed→PolicyDenied（無作用）或 EffectObserved（帶 postcondition）、Quant LedgerReconciled，不能作工程 task 完成訊號。不得另建 daemon。

## 03.9 ADR & tradeoffs

[裁決原表](../governance/decisions-and-registries.tsv) 保留上位 EP01–18。關鍵取捨：選 OpenSpec 犧牲第二套工具的便利，保一份可驗正文；分三 Runtime 增加介面成本，換取不自證；兩域分立避免語意代理覆寫持倉；不採長駐自訂 orchestrator。撤回 provider 要先 pin 前版並驗相同 fixture、遷移紀錄及索引，不能改 Oracle 讓結果變綠。


ADR-01 native-first 保一 Writer（REQ-009/010；Spec Kit 需正式取代；以 roundtrip/並存拒絕驗）。ADR-02 thin modular monolith 優先（REQ-011/025；介面變更用合成 fixture 驗及回版本；不合適才分開部署）。ADR-03 三 Runtime 分信任（REQ-012/014/027；較多 ref 成本不可換自證；真 deny/還原驗）。ADR-04 PoC 兩領域獨立、共用格式（REQ-016/017/027；用唯讀 projection 和 version，失敗關 connector 不動帳）。ADR-05 限定工具、只驗缺口（REQ-008/013/018/019；matched trials 不顯效採較薄、退回舊 pin）。重大選擇未證為候選/CR 而非已核准，歷史 EP/D 保留不同命名空間。

## 03.10 Profiles & portability

Portable Core 保留 manifest/identity、規格與授權引用、case 和 evidence envelope；平台 adapter 只翻譯可驗能力。Quant 與 Semantic 分離 DB/principal/policy，先獨立後互通；跨域預設唯讀。Hermes 僅為獨立 adapter 與共用 conformance 設計，不假定指令或能力，不能借 GPT 資格。

### 責任別名與最小邊界
RDM 是意圖/需求編制責任，RDR 是只讀原意覆核，IAPM 是施工計畫，IRRQ 區分 CONTRACT_REVIEW 與 RESULT_QUALIFICATION。RDBP 對本案四 PACK 與規格；ORSP 是凍結引用、OECP 是執行綁定、OVQP 是驗證設計與證據；IPAP 是組合索引而非第五 writer。SRC06 的角色名不據此開啟另一工作流。領域時序、五平面、A6 事件/風險與實際對照列在 [原件逐列設計](../governance/design-evidence.tsv)。

Semantic 五平面映射：Owner Interaction=L8 NL UI；Cognitive=L4 reasoning/context（讀，不提權）；Semantic World Fabric=L1 storage+L2 ontology+L3 event/state；Action & Policy=L5 trust+L6 capability/action，任何實效皆經 PEP；Durable Product Runtime=L7 agent runtime + L0 compute/OS 依賴與 append/replay；外部 Environment 只收已核准 adapter。不是九微服務、不能以同名 layer 改 OS 邊界。

Hermes B8 狀態一律 `DEFERRED / UNVERIFIED`：Skills/Profiles 測同 core 的載入與卸載；候選 `/goal` 只探同 session goal；`todo_list` 是候選工具，歷史 `/todo_list` 不是已證命令；`delegate_task` 測真隔離子代理；Kanban 測跨 session durable DAG、uptime/recover、單 task 權威；Swarm 測隔離並行/合併；Profile Team 先確認功能語義，不假定正式命令。共用正/反 conformance 與同版私裝/復原，GPT 合格不能挪用。不因未證 Hermes 阻首版 GPT 文件工作。

### 相容名稱、方法與技術證據

ChatGPT 是宿主產品名稱，不能把一般 GPT Chat 能讀附件當 PA-ASES 插件已私裝。歷史 `fde-handoff` 被四技能分工取代：`blueprint-compile` 輸出 bundle，`fde-execute` 匯入，`fde-deliver` 交付；不新增第五 skill。Iterative and Incremental Development（IID）每一迭代可拒絕、可復原；Native Harness Loop 使用實際宿主權限、狀態及資源。更多按原處置分級的 152 條見 [具名方法裁適](method-routing.md)。

對 consequential 技術主張，記「來源/日期、具依賴關係的組織、實際版本/scope、限制、實跑證據」；需要雙獨立佐證的歷史判題，不得把同一組織文章與其 repo 當兩源；只有單源時標 SUPPORT/MISSING 或開 CR，不推理為正式准入。`spec_backend` 必須指唯一實際 Writer；`machine_summary` 是輸出觀察，不改狀態；`change_plan` 是候選編制投影；`checkrun_contract` 只供接收實際身份與必要 check，不簽產品 PASS。

## 同一快照的接收控制（無第二份規格）

`FrozenScopeRef{snapshot_digest,scope_id,request_ids,source_manifest_digest,baseline_digest,authority_ref,expiry}` 是既有 snapshot 的唯讀投影，由唯一 Writer 依事前核准後生成；ORSP 使用此引用，不存競爭行為正文。S03 先讀 authority／edition／digest、scope 與 IDs 再驗文件和 refs，任何一項錯件不寫狀態。Compiler 的 unresolved 重事項用既有 change/CR 記錄返回 `CR_OPEN{source_refs,claim,affected_scope,blocked_contacts,disposition_ref?}`，回復只按有合法權威同 scope 的 disposition，無合法取代不交相依工件。

`CONTRACT_REVIEW` 是 B2 同一賦權、試驗準備及 readiness 的唯讀證據欄，不創新 gate。producer 為既有 reviewer/qualification responsibility，S05 消費 `{subject_digest,scope,permission_ref,effect_bounds,budget,oracle_scope,restore_ref,blocking_findings,verdict}`；缺或 scope/authority 不符、任一阻斷 open 不開工，Maker 不自授 acceptance。


**Work 僅文件編制的條件路由。** 對已實際授權讀得到的原對話及附件，由 Work 用同版既有 `blueprint-compile` core 執行三模式，產受限制的原話 ledger、四 PACK、候選 snapshot；沒有原來源時仍 HOLD 受影響 build handoff。由唯一 Writer 更新，Work 不另建規格 authority。只可記同一台 Work、同許可範圍的實際試驗，不能稱代替 Chat 私裝/真正 B3 入口。

**原生狀態不耐久時，只有一個薄補層。** 在既有 checkpoint 留 `{subject,scope,grant_ref,original_limits,used,remaining,base_ref,contract_sha,lock_sha,completed_tasks,open_cases,raw_log_sha,prior_rollback,pending_effect_keys,checkpoint_time}`；同版 native resume 先讀回權威效用／足跡再進下一 task。無正式 hosted ruleset 的 scope 若有既有受保護本地 verifier，可只出同件私有候選及受控的授權 promotion 渠道；由合法已有控制人作實際授權動作，不得自動 merge／發佈，且無保護時仍 HOLD。這不是要求另一真人 engineering approval 或本次啟用 CI。

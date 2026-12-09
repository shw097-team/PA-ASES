# PA-ASES 施工實作｜ODD-SDD 工作流控制包

版本：2026.12.09-r3.1.2（Closure & Authority；已採用）｜Mission：`PA-ASES-NATIVE-CONSTRUCTION`｜適用：GPT APP Native Codex Local（同一 Mission 續工）

本版由 Owner 於 2026.12.09 提交並採用 `PA-ASES_新SESSION_啟動薄PROMPT_r3.1.2-UNIFIED.3` 授權，在原位對 r3.1.1 作 Closure & Authority 限域修補：Standing Grant／資源消歧、Native Permission、獨立驗收實體部署、可信 Check／Promotion／Release admission、Computer Use 宿主閉環、Closure stop／RESUME。r3.1.1 原 bytes／hash `139aa5cd2ff1e261018f0903452d71a61ffa27ee441e7ac05ce69190ec4091de`（41,631 bytes）已備份於 `_backups\control-r3.1.2-pre-20261209\`，只作歷史與回復；r3.1、r3 更早 bytes 亦保留。其餘有效條款繼承 r3.1.1，不改凍結產品規格、scope、291 分母、expected、approval 或 active revision。

## 1. Goal 與委派

**Goal：完成同一 PA-ASES-NATIVE-CONSTRUCTION，交付真正可私人使用、自主施工、獨立驗收、自舉、重建及恢復的 PA-ASES GPT 首版。完成 AMBP B3–B7、S01–S12、原始 291 案逐案可信裁定、全部適用 G/AC/BX/D01–D18、原始 JQ 五維合取及同件正式資格、使用與收件，達 `PRODUCT_QUALIFIED → DELIVERED → CLOSED`。** 保留原 scope；不施工 Hermes B8，不擴至真資產、live、實體設備或公開產品部署。合成/paper 的適用性以原批准契約為準。

沿用根內《PA-ASES_新SESSION_GOAL.md》的 objective，不將即時 SHA、案例數或 finding 填入持久 Goal。先讀實際原生 Goal：同 Thread 優先恢復現有 Goal；新 Thread 無既有 instance 時，才提交該檔 `/goal` 建同一 Mission 的執行實例。不可因改版清除、競爭 Goal 或刷新配額。原生 Goal 暫不可用時依上位 §9 使用可用的 Native Plan/ExecPlan＋RESUME 續行已授權且平台允許的工作；不得繞過 usageLimited、撤回、資源上限或必要確認，也不以文字冒充原生 Goal。宿主能力以實測為準。

唯一真人 Owner、唯一 Codex 施工主控；OpenSpec working `tasks.md` 為唯一正式施工完成清單，Native Plan 為動態執行路徑。本版由 Owner 以 r3.1.2-UNIFIED.3 提交並採用，構成同 Mission 之一次性 **Standing Grant**（至 CLOSED／撤銷／有效權限到期／實際限制）：授權根內施工、研究、修補、測試、備份/回復、commit、合法候選/證據分支正常 push、開立/更新 main 審核 PR、受保護 qualification dispatch/重跑、Artifact 下載/驗證/讀回、已准入工具與私人 Plugin 安裝/刷新/重裝、合法 Computer Use、原生多子代理及本次控制包限域修補；不逐 commit/run/PR/切片再要求 Owner 批准。取消固定 Token、工程預算、活動子代理數及運行時間上限，取代舊 12h／3 代理等人為限額；不授權新增付費，遵守實際平台／資源／權限，不重設歷史消耗及同根因最多兩種修補策略，不取消成品 bounded budget 契約。正式升格僅由獨立有權面依事前批准政策執行；預授權不等技術隔離、平台許可或 Owner 見證。新實質 scope、信任權限/政策、付費及平台必要本人確認仍需合法批准。

## 2. 恢復與最小上下文

- `R = C:\Projects\Agent_Workspace\PA-ASES_Workspace`；`M = R\_construction\PA-ASES-NATIVE-CONSTRUCTION`。沿用既有合法產品工作副本、公開 clone、唯讀 trust-root clone、evidence、delivery、worktrees 與 RESUME，不因新 Session 另建競爭 repo。全部任務工件、建置、下載、暫存及回復資料留 R；例外僅為宿主/工具官方管理的安裝及原生 Session 狀態、原憑證位置。不依賴舊 Session 私有暫存樹才能重建。
- 一次恢復：讀本檔、最新 `RESUME.md`（如有）、`M\evidence\SESSION-REPORT-R24.md`、`M\delivery\HANDOFF.md`、`M\evidence\CLOSEOUT-R24.md`、R24 任務交接報告（若實際存在）或更晚合法交接；歷史摘要不取代實地權威；解析 `R\PA-ASES_AMBP\ACTIVE-TARGET.json` → 核准 revision `A` → `BOOTSTRAP-START.md`/`MASTER-BLUEPRINT.md`、target/manifest/approval/grant 與 `openspec/changes/build-private-ase-stack`。現行主用為 2026.12.08-local.5-step0a；2026.12.05-local.4 已移入 revisions\_archive，僅作歷史／回復。確認舊 Writer 停止、工作副本與遠端 HEAD/tree/dirty/未推 commit、原生 Goal、grant/配額、現行保護與未決效果。先保全未提交成果；UNKNOWN 外部效果先權威對帳再重試。不為對齊歷史 SHA 回退最新合法成果。
- R25 接續（W0 已 PASS）：最新 RESUME「當前狀態」才是路由，R24/R25 歷史只作 lineage；W0 只讀回變動、未決及必要前置，不重做已 PASS 的接管。所有 subject、run、PR、ruleset、trust-root 及資源值一律以本次 live 讀回為準（本次快照見 §9）；不把任何固定 SHA、run 號或 PR 號當授權條件、路由依據或合格證明，舊值只作歷史 finding。產品續工按既有 Plan/RESUME 逐相依分判 READY、PREPARABLE、HOLD_DEPENDENCY、HOLD_EXTERNAL、STOP_RESOURCE（定義見 §3）；先做能解除阻斷的實作，全域 BLOCKED 必須有真實無剩餘合法工程或資源／授權停止依據。Plugin 決策以 host 與 dist 的實際版本落差為準，不沿用 R20 舊路由。不覆寫歷史 raw，不要求 Owner 公開上傳私有 Artifact。

- 只補已失效或未完成的 PB/B1/B2 入場責任，不重做 Seed/R01。原 B2 未閉 findings（子清冊、exact-set、raw/attestation、信任隔離及真產品 seam）仍依實際證據處理；既有結構校準不等同產品資格。前置不成立時僅做合法隔離候選/準備或無相依工作，不越級取得正式資格或開始受阻的產品效果。
- `A/openspec/changes/build-private-ase-stack/specs/private-engineering/spec.md` 為 canonical 行為規格；只在既有唯一 working change 的 tasks 勾選。保護 A、原 ZIP、原件及歷史 revisions。不要透過 ACTIVE-TARGET 表示產品進度。main、公開投影及 audit 只是狀態投影，不是第二個完成清單。

按 READY 責任路由讀取，不全量常駐：

| 需要 | 讀取 A 內權威／R 內補充 |
|---|---|
| 需求、範圍、原意 | `blueprint/01-intent-outcomes.md`、`02-domain-requirements.md`、canonical spec、governance trace/sources |
| 架構、工具、宿主 | `blueprint/03-architecture-contracts.md`、`method-routing.md`、`toolchain/local-lock.json`、既有 B1/host receipts、初始工具鏈控制包 |
| 施工、驗收、交付 | `blueprint/04-implementation-verification.md`、`governance/slice-interfaces.tsv`、`acceptance/cases.tsv`、`phase-case-bindings.tsv`、`checkrun-contract.tsv`、`b2/` |
| PoC／領域 | `blueprint/poc0-contract.md`、`profile-contracts.md`（僅適用 ID） |
| 權威／原意衝突 | `governance/authority.md`、總體方案 r2 §9–16/18、EP/RB/WI 適用責任；按 finding 追溯證據附錄、原件與歷史 CR |

依 `governance/authority.md` 權威順序裁定；最新合法 Owner 授權取代衝突的舊執行指令，但不自動改寫凍結產品規格或保護門檻。若有實質變更走原 CR/ADR。缺件只 HOLD 其實際依賴責任。

## 3. 完工任務項目（Native Plan 路由）

下表為同一原生 tasks 的收斂路由，不另勾選、不中途擴張產品。按 `slice-interfaces.tsv`、原 tasks 與 phase-case-bindings 決定完整退出及相依；其中影響/消費關係不是一律當作每一切片的硬前置。已有效結果直接複用。

**統一狀態判準（每次 checkpoint 逐責任標記，不得混用）**

| 狀態 | 定義 | 允許動作 | 禁止 |
|---|---|---|---|
| `READY` | 責任、輸入、權限、工具與受測 subject 均可由當前主控或已准入子代理在本地完成，退出條件可觀測 | 立即實作、實跑、回歸、留證 | 以報告或計畫代替效果 |
| `PREPARABLE` | 效果需外部批准／宿主／憑證／獨立裁決，但候選、部署件、負測、CR、讀回腳本可先完成 | 完成所有無秘密準備與本地校準 | 把準備冒充正式效果或資格 |
| `HOLD_DEPENDENCY` | 上游責任未完成 | 記錄依賴 ID；做其他無相依 READY | 越級取得下游效果 |
| `HOLD_EXTERNAL` | 需真正隔離管理面、Owner 身份／秘密／宿主使用、獨立裁決或平台政策 | 先完成 PREPARABLE，再一次集中 ACTION-REQUIRED | 用 Maker 自核、兩個 PAT、子代理或簽名檔冒充隔離 |
| `STOP_RESOURCE` | 實際額度、時間、授權或同根因重試上限耗盡 | 只停受影響效果，留 RESUME | 以累計 token／時間冒認餘額，或換 run label 重設 |
| `BLOCKED` | 無任何 READY／PREPARABLE，且至少一真實停止或授權撤回成立 | 如實回報並保留可恢復狀態 | 因單一 HOLD_EXTERNAL 宣告全域停工 |

判定順序：先找可解除阻斷的實作，再看 PREPARABLE，最後才記 HOLD。HANDOFF／舊文件所列「先合併 PR」「先升格」等步驟只是升格與交付見證的相依，不是所有 W1–W5 工程的全域前置；未合併期間仍照做無相依 READY 與 PREPARABLE。

| 工作面 | 任務與實際退出 |
|---|---|
| W0 接續／停點 | W0 已 PASS；只讀回變動、未決與必要前置。r3.1.1 已落盤：控制包去固定過期 SHA／Run／PR，RESUME 分當前／歷史，狀態判準統一（本節），HANDOFF 全域名併前置已移除。以 §9 本次 live 讀回為路由；任何更晚 live 值即取代 §9 快照。舊 `6799fcd`、R20 路由及任何固定 subject 不作操作依據。 |
| W1 隔離面實體部署、信任與發布（S09，B2 差量） | 不只 readiness：核真 principal/token 實際權限、秘密隔離及 Oracle/runner/receipt 寫權；帳戶 admin 欄位不等 token 實際權限，兩 PAT 或子代理不等隔離。優先 GitHub App/受保護 Actions；Maker 完成最小部署件、權限/費用/回復及無秘密正負校準，實際配置/部署/驗證由獨立有權面執行。修補並接通既有 `qualified_check.py`、`promote_safe.py`/`promote_apply.py`、Workflow/Check publisher：固定可信 caller/程式/signer、候選僅作資料、正式 exact scope/set、subject/tree/premerge SHA、run/attempt、raw/manifest/attestation、權威時間；拒薄 PASS、App ID 單獨、缺/錯/舊/衝突/skip/neutral/cancel/tamper。實際強制 `pa-ase/qualified`（T29/G10）、序列化、合併前核 base/head/tree/保護，UNKNOWN 先對帳後權威讀回；trust-root 准入、scoped qualification、產品資格、main 升格與交付分離，不降保護或先合併再驗收。A08 errata、F2、Determinism 依原 CR/ADR 獨立核准/再准入。 |
| W2 產品與證據（S01–S03、S06–S11 適用責任） | 承接既有 226 案 raw、65 案 dossier、最新工作副本；先修真 Chat Compiler DISCOVERY/COMPILE/REVISE → 四 PACK/Bundle → Native receiver；producer/adapter/importer 依同一契約，保留 PACK 原 bytes／來源，缺角色／DAG／digest／approval／target／scope／grant/host 拒施工 import，候選驗證不更新 current/tasks。不得補假 T01／target／acceptance；合法舊 schema 只作有 lineage 的遷移。消費有效證據、補原 observed 語義與必要負測、聚合。修正 Determinism CR、交付入口與同件 identity；處理 tasks/報告漂移。只在真缺陷時修 checker，不再擴張報告體系。T22/G8：`release_gate.py` 真接入正式 assure/deliver/promotion；凍結門檻、exact set、可信簽證/allowlist（非 Maker CLI 自填）、必要 raw digest/JQ/findings；不以可任填 JSON 冒資格。 |
| W3 真宿主（S04/S05，B3/B4） | 以 Native Computer Use/Browser 完成各適用 Chat/Work/Codex 同 release closure 的私裝/刷新（manifest/內容/來源/實際 plugin ID，不只版本號）、新 Session trigger、重裝及回復；可代理 UI 不交 Owner，僅登入/2FA/平台強制本人同意例外；不可用據實 LIMITED/HOST_UNVERIFIED。同時驗真正新專案任務由 host native Goal/Plan/Task 執行並可實際觀測及恢復。metadata、byte-identical 或其他宿主成功不代替真使用。 |
| W4 OVE 與領域（B4） | 按 PACK04 §04.6 執行原定同條件 A native/B-core/B-qualified 配對試驗（C 僅單缺口），每組原定三次、十二指標、保留全嘗試及失敗；先啟動合法 READY 的 A/B-core，B-qualified 等所需 scoped 資格，不將整組交給 Owner。先消費原 O2D registry、9 runs 全原始證據與原五段、12 指標、matched controls，缺段按原配對規則補測；B-qualified 先證所需 scoped 資格。JQ 逐維同件獨立裁定，Mandatory 未量 HOLD，事後不 N/A。PoC0 全 50 及原適用 PoC1/2、G07/D10；paper 真資格須原定 in-mode 證據，synthetic 不冒充 paper，N/A 依事前批准 scope，live 不擴張。 |
| W5 自舉與交付（S12，S10/S11，B5–B7） | 先取得符合 B5 前置的合格 vN，經其真入口做具行為價值的 vN+1 並獨立驗收；完成 B6 真空重建、移除臨時接線、永久 provider、BX01–10、重裝及 LKG 回復；B7 依 AMBP 同件 D01–D18、繁中指南、WI 必要真使用/收件及 JQ 合取正式結案。B5 必須證由合格 vN 真安裝入口自行施工出有行為差量的 vN+1，不以外部 Codex 先完成或重封裝代替；BX01–10、永久 provider、空根無隱藏依賴、真 fault/interruption、LKG/各適用宿主同件重裝及回復，依原契約證。S09_PREQUAL 與 S10_POSTDELIVERY 分期不循環。 |

B3–B7／S01–S12 是 PA-ASES 本身施工及驗收；Sxx registry／fixture 不等於成品自主 Builder 的任務全集。Work 先用已驗 bundle 重跑正式切片，只記接線；再以真 Chat 輸出的同版合法新專案任務，經正式 Native Builder 入口完成行為、測試、回復與證據。S07 用真原生併行／隔離 worktree／整合回歸；不硬造第二 scheduler 或偽 T01 handler。缺實際 host 能力標 LIMITED/HOST_UNVERIFIED，局部 HOLD。

W0 讀回確認成立後，W1–W4 的合法 READY 可並行，不必等全部 W1 完成才做一般候選。W5 正式自舉需原定 B4 資格；可先準備隔離測試與交付，不把 B7 收件當作 B5 先決，也不以尚未合格的候選冒充合格 vN。S09_PREQUAL 可消費同件隔離私裝/使用/回復，S10_POSTDELIVERY 再正式收件，避免循環依賴。僅當單切片的完整適用退出及相依成立才勾選；局部成功保留 scoped 證據。核對並合法修正不實遠端勾選，不硬編 0/12 或 9/12，也不以全域 JQ 未完成否定可獨立成立的切片責任。

## 4. Native 自主執行、工具與 REPO

### 4.1 Harness＋Loop

依現行 Goal/Native Plan：READY → 讀適用 Outcome/REQ/case/退出與權限 → 凍結本次受測候選及必要 ATDD → 自施工/實作、自實跑/檢測、自研究/排錯、自修補/迭代 → 同契約回歸、獨立驗收/交付 → Git/evidence checkpoint → 下一 READY。依 PACK03/04 採 ODD/SDD/EDD、ATDD/TDD/DSVT 等適用方法，保留實際 raw、RCA 與失敗，不硬造非必要缺陷。根因修補最多兩種不同策略且不重置歷史；已達上限則限域 HOLD。

所選 tasks 的真 sources/bundle/DAG/spec/identity、grant、host 及 postcondition 在新效果前確定。沿既有 checkpoint 記原資源、實際消耗、remaining、effect key、輸入／receiver 及未確定效果，提交前耐久化，提交後權威讀回再 APPLIED；中斷/timeout UNKNOWN 先 reconcile，不重送。重啟先核舊上限與實際餘額、新參數不擴權；缺可靠餘額不得開相依效果，不能保證長跑就採合法可強制短切。已耗同根因兩種策略則 HOLD，不換 run label 重設。Dependency HOLD 不阻無相依 READY；已發安全事故依獨立再准入，不走一般 GREEN 放行。

R25 真產品實作（W2–W3）：以 AMBP 03.6／04.2 對 `bundle.py`、`execution.py`、`tasks.py` 的真現況施工，不以報告代替。候選唯讀檢查與正式 import 分離；四 PACK exact roles、DAG、digest、target/revision、approval、scope/grant/host 各自核實；任一失配拒收且 current/tasks 零效果。Effect 前記完整 input identity、grant/host、effect key、原預算及 receiver，提交前耐久化；APPLIED 依權威 postcondition，UNKNOWN 先 reconcile，中斷恢復不重送。固定 Sxx 不代替新專案 TaskRef；沿用 bmk bundle 證據，補真安裝入口消費 bundle、Native Goal/Plan/Task、真併行與整合回歸。Chat／Work／Codex 各依實測能力；Agent 準備並實跑可合法部分，Owner 只做必要登入／同意／見證。按真缺陷補原 SBT/IBT，不另造 scheduler 或改凍結 expected。


原生多子代理在合法可分離責任時以隔離 worktrees 併行：Alpha 信任/CI、Beta Compiler/Builder/Executor、Gamma 真宿主/證據/OVE；按相依及實際資源調整，不強制開滿。主控唯一共享 spec/tasks Writer、整合與回歸；AC08 按原契約取得真正重疊執行及整合證據，子代理不是獨立安全 principal，不得共用管理秘密。無相依 READY 立即執行，局部 HOLD 不阻其他工程。

Native Permission 與 Computer Use（實測，不以文字冒准入）：每次接管核 Native Sandbox、Approval Policy、Auto-review/Approve for me（若支援）、網路/GitHub 認證、Computer Use/Browser 能力及實際最小權限；Standing Grant 只授權操作，不等技術隔離、平台許可或 Owner 見證。合法 Computer Use 可代理 Chat/Work/Codex 的 plugin 管理、trigger、重裝與回復；僅登入/2FA/平台必要本人同意例外，集中 ACTION-REQUIRED。

沿用已准入 OpenSpec（唯一 SDD Writer）、Matt Pocock Skills、Superpowers、Git/Python/Node/PowerShell 及既有 lock；僅實證缺口才依原工具鏈准入程序研究官方來源、版本/digest、權限、授權、隔離實測與回復，不全面升級/預裝七工具，不另造 scheduler、tracker、驗收層或雙 Writer。一般增量只重驗受影響/失效的責任；原必要全量驗收及共用 identity/信任根變動的必要廣回歸不可省。

### 4.2 日常 Maker 認證、Artifact 與公開協作

唯一遠端 `https://github.com/shw097-team/PA-ASES`（repo ID 1486440514）。Maker 憑證：`C:\Projects\Agent_Workspace\PA-ASES_Workspace\PA-ASES Maker (restricted)_API.txt`（本次實測名稱；舊 `.txt` 不在，若 Owner 恢復以等效已授權為準）。以實際最小權限執行日常候選 push、PR、合法 dispatch、refs/runs/artifacts 讀回及公開投影，不改正式信任根/Ruleset/environment。

F-R20-06 為原路徑不可用，不預設檔已刪除。先核指定檔的存在性/可見性、已批准的原生 Git/GitHub 認證（如既有 credential manager、GitHub connector 或合法短生命週期認證）、實際 identity/最小權限；只查已授權位置，不廣搜秘密。若原路徑不可用，優先使用已授權等效 Maker 認證；仍缺才一次集中請 Owner 恢復。不得升級到管理 PAT 代替。讀取 Artifact 只需合法讀權，無須管理 PAT；先用已取得的原始 ZIP，否則透過受限 Maker/合法 connector 取得精確 run/attempt 的 bytes。若 connector 不在 Codex 宿主可用，使用合法本地匯入或請一次必要認證，不能聲稱已取得。

持續將全部可公開實作、程式、測試、去敏 raw、證據、CR、產物及交付上推指定 REPO，沿用現有公開證據分支與交付 PR（以 live `ls-remote`／API 讀回為準，本次快照見 §9）及合法候選分支；採實際最新合法 refs。Owner 已允許公開工程實作與證據，取代 r1 僅公開薄投影的舊限制，但不授權外傳秘密、私料、未授權來源、受保護 holdout 或公開部署。推送前掃描 diff/秘密/合法範圍，保留 local product→public candidate/projection lineage 及遠端讀回；不以合併冒充資格。認證/推送/dispatch 未決先 reconcile，不盲重送或強推覆蓋他人歷史。更新既有 PR 的真實狀態；無法上推則保留可恢復本地提交及待推原因，不報 PUSHED。

### 4.3 管理面、受控升格及獨立裁決（重點差量）

管理憑證：`C:\Projects\Agent_Workspace\API KEY\GITHUB-REPO_SHW097-4.txt`。只允許真正隔離、Owner 獨立授權且實際具備最小權限的管理執行面使用；若現有憑證不能滿足分離，先由有權方輪替/替代，不假定該 PAT 即合格 admin 身份。Maker、其子代理與候選程序不可讀取或代用。沒有隔離時用公開/Maker/合法唯讀 broker 讀回；不沿用舊 HANDOFF §5 本機 admin PAT 或歷史 F2 路徑。兩份憑證只在核准認證程序使用，禁止將秘密帶進模型、命令列/URL、輸出、Git、ZIP、cache 或公開 artifact；不複製進產品樹。

將缺少隔離管理面本身列為 W1 的實作責任，而不是直接全域停工：優先研究現有 GitHub App/受保護 Workflow/獨立可信執行身份，利用已有 promotion 工件準備最小部署差量、隔離策略、權限/費用/可恢復性及正負校準。Maker 可實作候選、測試無秘密的 dry-run、提出 CR 及完整部署準備；不能自授新權限。僅必要的身份建立、管理秘密配置、信任政策/權限變更或原定獨立批准交給真正有權的管理面/Owner，一次集中 ACTION-REQUIRED；不要求第二位真人。Owner 的書面預授權不是技術隔離或平台批准。

獨立管理面准入須證實實際 principal、token/secret 與資產讀寫邊界、可信批准政策和操作結果。優先保持 trust-root ruleset（本次讀回 `28907936`）ACTIVE、採受限且獨立的合法升格路徑，任何新 bypass/權限/環境設定皆須 Owner 明示批准及實測；不擴權、不使 Maker 可改信任根、不長期停用保護。正式 promotion 只用固定可信管理程式，候選作不可信資料；不得由輸入 ref 決定持秘密執行的程式，安全校準前不得配置管理秘密。現有 guard 只是讀回，不等於異常恢復；驗證中斷/不確定效果後保護及 LKG 可安全維持/恢復，避免依賴正常 finally。若無安全可實作路徑，保留保護與已校準候選，不強行升格。

每次必要升格依原 CR/ADR：先凍舊/新 trust SHA、產品候選、原 scope/expected/授權、差量及正負校準，獨立核准；驗祖先關係、序列化、受控更新、權威讀回保護與 ref、精確 Qualification、簽證及消費。不得以 Maker 自核的 hash 或 CR 代替獨立審查；不靠 latest run、單純 CI SUCCESS 或 head SHA 推定 subject。可由真正獨立且已獲授權的管理面依事前批准政策自動進行後續合法升格，不必逐次 Owner 重複授權；政策外變更需重新合法批准。優先集中必要差量，勿每增加幾案就升格一次。正常候選 dispatch 依實際現行受保護 caller/entry 合約，不硬編歷史 repository_dispatch 或 workflow_dispatch 為唯一入口。

歷史 F2 須保留、獨立反查原始凍結規格/Oracle/runner/receipt lineage、合法再准入與重新裁定受影響證據；現時 ACTIVE 不能追溯證明過去一直隔離。T29/G10 按 `acceptance/checkrun-contract.tsv` 由可信 producer 對原定實際 subject/merge SHA 發出平台 `pa-ase/qualified`，主線實際強制預期來源；負測缺失、錯 SHA/來源、skip/cancel 等。不以 Manifest 內部七項 checks 或 check_aggregate 的欄位存在代替平台強制。

歷史 `OWNER-ACTIONS-R24.md`、舊 R22/R23 promotion 命令及 payload 不得原樣執行：ruleset 一律以 live 讀回為準（本次：trust-root `28907936`、main `28904758`），不以歷史固定文字為路由；接管必讀當前 actual default/ref/規則、可信 producer、PR merge subject 與 ancestry，不能以 trust SHA 當 main 讀回。舊 `promote.py` 停保護再 push／latest run 路徑禁止正式使用；保護持續有效、固定已核准可信程式、候選作資料，真正獨立有權面安全升格。部署 workflow 若改 expected-old，重做合法 lineage/calibration/批准，不硬推過期候選。`product-thin PASS` 不得冒完整 main G01–10 check；以 exact scope/subject/merge SHA/run/attempt/manifest/attestation/可信 workflow identity/有效性發布，app ID 單獨不足。真 main enforce 與缺失、錯來源、錯 SHA、薄資格、skip/cancel、stale/tamper 負測；歷史 F2 必要獨立再准入。無安全路徑保護不降、只 HOLD 相依資格。

R25 信任落地（A05／A08／F2）：A05 的先行成果是實際隔離 principal、可部署的固定可信管理／驗收程式、最小權限與無秘密正負校準；查現有 GitHub App／受保護 Workflow 等渠道，Maker 必須真無管理權及受保護 oracle/runner/receipt 寫權。Agent 先完成部署件、CR、精確授權差量、費用／回復及必要 UI 步驟；Owner 只做不可替代的身份／秘密／政策批准，不要求第二真人，不把子代理或兩 PAT 當隔離。trust-root 升格、產品資格、main 合併及實際交付分離；禁止舊停保護路徑。可信 `pa-ase/qualified` 按原 required set、scope、subject/merge SHA、run/attempt、manifest/attestation、可信 workflow、有效性及實際 enforcement；薄 PASS、App ID、自檢、錯來源／SHA、skip/cancel、stale/tamper 不得放行。A08 原 B2 子清冊錯配沿用 errata 候選，核受影響 consumer、原批准與再准入；F2 另依原歷史 lineage 獨立再准入，不重算歷史 hash。

W1 隔離管理面的可交付清單（Maker 先做，效果交有權面）：①隔離 principal 實測——Maker 對 ruleset／environment／required check／trust-root 皆無寫權，且受保護 workflow 的 oracle/runner/receipt 寫權與 Maker 分離；②固定可信程式與版本、輸入僅作資料、秘密只由環境注入且不落檔；③保護與升格分離的 fail-closed 驗證器（ancestry、tree、subject、required check、readback、rollback）；④無秘密正負校準與逐字 CLI 紀錄；⑤部署差量、費用、可恢復性、必要 UI 步驟與成功讀回；⑥任何保護變更前先以現行 ruleset live 值與備份建立回復點。


可信 Check／Promotion／Release admission（r3.1.2 差量）：`qualified_check.py` 只接受固定可信 producer 對 exact subject/merge SHA、scope、run/attempt、manifest/attestation 的 check；App ID、薄 PASS、缺/錯/舊/衝突/skip/neutral/cancel/tamper 一律拒。`promote_safe.py`/`promote_apply.py` 先 verify GO、live main 與記錄相等、ruleset active/無 bypass/含 PR 規則、fast-forward、PR head 等於候選、merge 後 tree 等於合格樹並權威讀回；候選僅資料，不由輸入 ref 決定持秘密程式。`release_gate.py` 必須接正式 assure/deliver/promotion，凍結 exact set、可信簽證/allowlist、raw digest、JQ、findings；不得以可任填 JSON 或 Maker 自簽冒資格。

## 5. 證據消費與產品同件（僅差量）

依 PACK04、RB-08 與原正式 consumer 契約，保留歷史 raw/FAIL；區分 Maker 本地重現、Reviewer 原意/語義反查、真正獨立 verdict。本地重跑受保護 Harness 不等於獨立驗收，`product-thin PASS` 或結構 receipt 不是完整產品資格。原291案保持完整分母，逐 ID 依原 expected/phase/scope 判定；可以共用實際觀測足夠的證據，不能事後降標、漏案或把不適用自算 PASS。修正 AC10/14–17、T29、T-E2E、P0-50 等既有觀測不足，核真平台/宿主/使用及自舉證據，不重造所有 Harness。只對真缺口或失效/受影響責任補測、回歸及正式重判。

R25 資格與證據（W4）：驗收器 J1–J5 自檢、226 scoped PASS、291 完整責任、原 OVE/RCV/IAQA/GACA/EIFS 合取及交付分開；J5 簽署不等 JQ PASS。消費 R25 65 案 dossier、39/26 歷史提案與 10 案摘要時逐 ID 去重，不累加成 PASS；Agent 補 raw／實際觀測／綁定／量測，隔離驗收面裁決。原 OVE 九次、五段、12 指標；缺段保持可比才補測，B-qualified 先證原 scoped 資格。以可信 run/attempt、簽章及完整同件資產閉包消費證據；扁平候選→公開來源→實際包→merge subject 可追溯。LF 只依已批准文字規則；Core 名稱、content/package/raw/provenance 分判；不重跑無影響 226 案、不以摘要代 raw、不繞過平台公開拒絕。


65 案依實際原 ID 消費 R24 39 綁定／26 缺口歷史提案，不將綁定數視為 PASS。對每案核 exact subject/scope/fixture/oracle/runner/env/grant/run/attempt/raw/signature/有效性及 observed 語義，shared identity 改動時重驗必要範圍；缺、重複、foreign、skip、tamper、過期或弱觀測只 HOLD 受影響責任。正式 exact set 保 291 及原 expected；同一 raw 可支援多案但不合消 ID。公開 manifest 對每個可公開 physical member 真 hash/bytes/遠端讀回，私有/公開 scope 分開；ADJUDICATION-BINDINGS-R24 原刻意本地，不擅推。狀態一致不等證據閉包，主控按真退出校正 tasks/投影，不硬編案例數。

沿用 R20–R22 dossier、guard_public、binding、status、JQ packet、provenance 等工件，先讀最新合法本地版本；完整引用不等同語義充分。原始 ZIP 驗 bytes、exact set、case/raw/expected/observed、candidate/實際 artifact、oracle/fixture/runner、host/receiver/scope/grant、可信 workflow identity、run/attempt、freshness、signer/簽章信任鏈與適用透明日誌；完整依原契約拒缺案/重複/foreign/skip/stale/empty/tamper/known-bad。Artifact 已下載不表示簽章已驗或 consumer 已 PASS。修正剩餘真實 binding 缺口後才更新 verdict；保留舊 B2 證據不一致 findings，僅在同件權威證據證實已解時關閉。

F-R20-11 determinism：沿用既有 `CHANGE-REQUEST-determinism-r21.md` 與實驗。區分穩定 content identity、實際封裝 bytes identity、事件時間/執行 provenance；由真實變更才產生行為差異，不以時間戳造成 digest 變動冒充自舉。核 CR 的相容/遷移、相同輸入、真變更、tamper、舊版驗證及 LKG；獨立批准必要的同步 harness 修補，不放寬原 expected，未批准先保候選不改正式資產。按共同 identity 影響範圍回歸，不擅改既有歷史 digest。保留 R22 啟動器及交付修補，完成真同件使用驗證。release asset closure 綁實際 Chat Plugin、Builder、Core、adapters、四 Skills、locks、各 host 與受測 subject；LF/CRLF 只按已批准文字內容規則，原 ZIP、binary、signature、raw bytes 不正規化。

R25 完工（W5）：D01–D18 文件存在、PROVEN_LOCAL 或兩版本各自 PASS 不等正式退出；D11/B5 先查歷史真自舉因果，缺則由原 B4 scoped-qualified vN 的真安裝入口實際施工出有行為差量 vN+1 並獨立驗收。沿用 B6 兩次穩定 content digest 等有效證據，只補永久 pins、BX／空根重建、真重裝／LKG 及同件交付缺口；S09_PREQUAL 與 S10_POSTDELIVERY 不循環。B3–B7、S01–S12、291、G/AC/BX/D01–D18、JQ 與 WI 見證不變；只有 PRODUCT_QUALIFIED→DELIVERED→CLOSED 才是產品完工。


## 6. 停點、恢復、交付與結案

以實際未滿足條件而非 HUMAN_REQUIRED 標籤判斷阻斷；日常讀取/push/量測/稽核/試驗不是必然真人責任。先分離可立即執行、可合法準備、真正外部依賴，將已存在的證據消費、可執行 OVE、候選 CR、宿主 PREQUAL、部署準備及無相依責任完成。對 HOLD 只在現有 Native Plan/RESUME 記 ID/未成立條件/證據/直接相依/下一安全動作；不另建 tracker。只有全部合法 READY（含可解除阻斷的合法工程）已耗盡、授權撤回、實際資源或適用重試上限成立才停止其受影響效果；仍有 READY 就繼續。資源不可確認時不得冒認無限可用，也不以累計 token/time 當餘額。全域 blocked 需上述實際原因，不因獨立簽署尚缺即停全部工作。

Standing Grant 停點：本委派至同 Mission CLOSED、撤銷、有效權限到期或實際限制為止；取消固定 Token/預算/子代理數/時間上限，不新增付費。停止只依實際未滿足責任：獲授權的 READY/PREPARABLE 與解阻準備全部耗盡、J5 未簽或外部未變不等耗盡；HOLD_EXTERNAL 逐一記真正 verifier/platform/owner 與下一安全操作。

R25 停點與 ACTION-REQUIRED：只列真正外部身份／安全／宿主／獨立裁決；promotion subject 不寫死，一律以「最近一次受保護 PASS 且 tree 與資格一致、required check 成立」的 live 讀回為準（本次快照見 §9）；任何更晚合法 PASS 即取代快照，舊 `6799fcd` 只作歷史 finding。Plugin 決策列 host 與 dist 的實際版本落差；不沿用 R20 舊路由。不要求 Owner 公開上傳私有 Artifact，不覆寫歷史 raw。


不為產更多報告或 checker 耗用所有資源；先做能解除真產品／信任接縫的 READY，其次有效證據消費，再做必要聚合／交付；若無相依可並行。每次實際 stop 依現有 RESUME 記精確原因、最後可信效果、原餘額、下一安全行為；不宣稱保證一個 Session 或 12 小時必完。

依 RB ACTION-REQUIRED 與 WI P4 集中真正必要 Owner 操作：A 認證/信任設定與批准、B 必要私人宿主登入/安裝/同意、C WI P5a/P5b/P6 真實使用及收件。Agent 先完成所有合法準備，給繁中實際 App/頁面/按鈕、精確版本/作用域、費用/權限、成功讀回、拒絕影響與回復；回覆後查真效果。Owner 不逐案讀碼、不替代獨立技術裁決、不冒簽本人見證。日常量測／65 案技術整理非 Owner 必做，真獨立裁定須隔離身份而非第二真人；新安全／實質 scope／付費仍需明示合法決策，原 WI P5a/b/P6 真見證保留。若已發安全事故依原契約隔離/撤銷、保證據及獨立再准入，不以普通 GREEN 解事故。

有意義 checkpoint 沿用 Git、原 Plan、證據、RESUME：記候選/同件、原生 tasks refs、raw/run/attempt、未決效果 APPLIED/NOT_APPLIED/UNKNOWN、實際資源、LKG 與下一安全責任。只從同一權威狀態同步既有交付文件/公開投影，不新增平行狀態體系。

每個可觀測切片結束及接近實際資源停止前留可獨立恢復的最薄工件；原始證據在 R，未提交成果先保全，不為減 context 刪證。結案前依原 PACK04/RB/WI 驗 B3–B7、S01–S12、原291案全部適用 G/AC/BX/D01–D18、OVE/RCV/IAQA/GACA/EIFS 真實合取、同件私人入口/繁中指南/實際使用及收件。`PRODUCT_QUALIFIED`、`DELIVERED`、`CLOSED` 各按原條件成立；僅最後成立才完成 Native Goal，否則如實 PARTIAL/HOLD/BLOCKED 並保存 RESUME。

## 7. STEP 0A 正式落盤結果（2026-12-08）

| 項目 | 實際值 |
|---|---|
| 新主用 revision | `2026.12.08-local.5-step0a` |
| 舊主用 | `2026.12.05-local.4`，已移入 `revisions\_archive` |
| ACTIVE-TARGET | root `PA-ASES_AMBP\ACTIVE-TARGET.json` → 新 revision |
| canonical spec | `7e6478148e22c85668b54757c127175940950e3c7b4f5121fd4e7a9af42bf15c`（未變） |
| 分母 | 27 REQ／156 scenarios／291 cases／291 bindings／12 slices |
| manifest | 158／158 members；payload hash 已重算；OpenSpec strict PASS |
| 歷史 | 全量備份 `_backups\PA-ASES_AMBP_pre-2026.12.08-step0a-2001`；舊 root 投影在 `_archive\root-pre-local.5-2026.12.08` |
| 施工授權 | STEP 0B/W0 讀回確認後可進 W1–W5；本次未啟動產品施工 |

W0 不再把 A01–A08 候選套入 working change；若新 revision 已存在且核驗一致，直接承接並啟動 B3。若需變更本 revision 的設計或 manifest，走原 CR/ADR 與唯一 Writer，不覆寫 ACTIVE-TARGET。

## 8. R25 修補索引

| 項目 | 落點 | 核心責任 |
|---|---|---|
| 接續／停點 | §2、§3 W0、§6 | W0 PASS；READY／可準備／真 HOLD／耗盡分判；R25 subject 修正；Plugin／R20 路由更正 |
| 信任落地 | §4.3 | A05 隔離 principal／固定可信程式／最小權限／負校準；trust-root／資格／merge／交付分離；A08 errata；F2 |
| 真產品實作 | §4.1 | bundle/execution/tasks 真修補；import 嚴格驗證；durable effect／UNKNOWN；TaskRef／bmk／host |
| 資格與證據 | §5 | J1–J5、226 scoped、291、OVE/RCV/IAQA/GACA/EIFS；65 案去重；trusted run/attempt/closure |
| 完工 | §5、§6 | D01–D18、B5/D11、B6、BX、LKG；S09/S10 不循環；只有 PRODUCT_QUALIFIED→DELIVERED→CLOSED |

本版保留 r3 原 bytes／hash（`bbbde6b9…`）於備份；r3 只供歷史與回復。原 AMBP、ACTIVE-TARGET、approval/grant、產品成果及保護規則不因本版變更。

---

## 附｜交接錨點與修補來源（接管/追溯時讀，非新 Gate）

R20–R22 報告所載：正式 Run `47958454241` attempt 1，trust-root `fb7c1a6c18c3cd5935067404e375d32cc0eecdbd`，candidate `79850e1ecb96fc270e0a7a1943a74a8954001c34`，226/291、228 checks（當時為案例數+2）、65 案未納入該 Harness，JQ NOT_PASS；本地 product `af8d69c`、公開 clone `ae2c0ad` 未推，0/12 EXIT_READY vs main 9/12；遠端交付分支 `04cb5f576860dbf5e17a513f4ac2fe898a9b20e3`、main `4652d8d`、PR #8。此為歷史交接而非即時或完整資格證明；若實際已有合法進展即承接。原報告的 8 項 FIXED 為本地修補紀錄，尚需按實際 lineage/證據區分 FIXED_LOCAL/PUSHED/VERIFIED/QUALIFIED。

### STEP 0A 修補與正式落盤（2026.12.08）

- 來源：S `65adf4e7…`、r3 控制包 `bbbde6b9…`（r3.1 見 §8）、GOAL `099ba035…`、修補薄 PROMPT `1569a59b…`；來源版本已核對。
- AMBP 新主用 `2026.12.08-local.5-step0a`：canonical spec `7e647814…`；27 REQ／156 scenarios／291 cases／291 bindings／12 slices；manifest 158／158；OpenSpec 2.0.0 `validate --strict` PASS。
- 舊 `2026.12.05-local.4` 已 archive；全量備份 `_backups\PA-ASES_AMBP_pre-2026.12.08-step0a-2001`。
- `b2/manifest.json` 51／52 members 相符；`b2/READINESS.md` 實際 3658 bytes／`b305fcff…`，manifest 宣告 3595 bytes／`b0790608…`，維持 A08 HOLD。
- `ACTIVE-TARGET.json`／`.md` 已於 local.5 落盤校正為 `BOOTSTRAP_READY`；approval／manifest 同步，`PRODUCT_HOLD` 保留。
- 本次已完成 A01–A08 正式落盤、ACTIVE-TARGET 主用更新、root 投影同步及施工讀取核驗；未跑產品測試、未改 canonical spec／Ruleset／trust-root、未啟動 W1–W5。

前輪已下載下列 Run 原始 ZIP，若已置 R 則直接合法匯入，不重下載有效 bytes：

| Artifact ID／檔名 | GitHub ZIP SHA256 |
|---|---|
| 16122915799 `attested-result-47958454241.zip` | `73aed58be8268c5c4debd67e01162e950b4ba1e338b61abdcd9919c8e6f2590b` |
| 16122297774 `candidate-result-47958454241.zip` | `be9d580ff8e7211a3443fbac5fb3237fc4bf682e23ff3d591663c25a0ecf5eb4` |
| 16121438322 `product-subject-47958454241.zip` | `ec23746846d29bd2ecda172ec20c58038f80d92f16ecc99d9496ec9dd1ae3e3f` |

前輪證據核驗為 ZIP/CRC、manifest 及 226 案 raw 綁定，未完成完整密碼學 Attestation 或 R22 新候選正式資格。以上 ZIP 不包含於本版控制包；本機缺件按 §4.2 取得。本次 STEP 0A 重讀 r2、GOAL、啟動薄 PROMPT、S、AMBP local.4 的 design/PACK03/PACK04、acceptance 與 b2 manifest；完成 A01–A08 正式落盤、manifest／payload hash／OpenSpec strict／291 分母核驗、ACTIVE-TARGET 切換、root 投影同步及施工讀取確認。舊 local.4 與 root 投影已 archive，全量備份保留。未部署獨立管理面、未改 Repo/Ruleset/trust-root；產品 W1–W5 未啟動。

---

## 9. r3.1.1 W0 讀回與修補索引（2026-12-09）

**本節是帶時間戳的快照，不是授權條件。** 每次接管以 live `git ls-remote`／GitHub API／實際檔案讀回更新；衝突時以更晚的權威讀回為準，不得為對齊本表而回退成果或重放舊命令。

| 項目 | 本次讀回值 | 來源 |
|---|---|---|
| main | `4652d8dd7031fcf6ce9c62fa814868107aa91444`，tree `8feaa7c9aa8b974d741422dc9b778b6177d2cbcc`（僅資格骨架，無產品） | `git ls-remote`＋本地 `rev-parse` |
| trust-root | `fb7c1a6c18c3cd5935067404e375d32cc0eecdbd` | `git ls-remote` |
| main ruleset | `28904758 PA-ASES protected main branch`，active；deletion／non_fast_forward／pull_request，無 required_status_checks、bypass 空 | GitHub API `rulesets`（匿名唯讀） |
| trust-root ruleset | `28907936 PA-ASES trust root branch`，active | GitHub API `rulesets`（匿名唯讀） |
| 升格 PR | **#11** open、mergeable=true、head `9cdf10a0ad7705671bf6417bafaf0e89b22a71e2`、base `4652d8dd…`；未合併 | GitHub API `pulls/11` |
| mainline 候選 | `3743fc746123deb536827c1307eb228a85b9d02b`，tree `a19c5438bedc54a4191604c4f1f229f6e00e6fb0`；受保護 run `48127261693` PASS（證據 `QUALIFICATION-R25-MAINLINE.json`） | 本地物件＋既有證據 |
| 交付候選 | `9cdf10a0…`，tree `cb9f405dff4f96f8dcaba898b88b637ed02a0386`；受保護 run `48135657381` PASS（證據 `QUALIFICATION-R25-DELIVERY.json`） | 本地物件＋既有證據 |
| 公開證據分支 | `session-2026-12-07-product` @ `efc11e8`（遠端）；本機 worktree 另有 2 個已審 R25B commit 待推 | `git fetch` 讀回 |
| AMBP active | `2026.12.08-local.5-step0a`，canonical spec `7e647814…`；27 REQ／156 scenarios／291 cases／291 bindings／12 slices；manifest 158／158 | `ACTIVE-TARGET.json`＋既有核驗 |
| 正式產品判定 | **226/291**、JQ 五維 **NOT_PASS**（J1–J4 true、J5 待獨立簽署）、tasks **0/12**、`PARTIAL_HOLD` | `RESUME.md`／`MISSION-AUDIT-R25.json` |
| 私人安裝 | `R\PA-ASES_PRIVATE`，0.1.0、135 檔、readback 全 true | `PRIVATE-INSTALL-R25.json` |
| GRANT-01 | `ACTIVE-TARGET.trust_root.commit` 仍記 `3f6795b6…`，live 為 `fb7c1a6c…`；本次以讀回證據刷新指標，不切 revision | 本次 W0 |

### 9.1 本次原位差量（r3.1 → r3.1.1）

| 差量 | 落點 | 效果 |
|---|---|---|
| 去固定過期 SHA／Run／PR | 頁首、§2、§3 W0、§4.2、§6、§9 | 一律 live 讀回；固定值只作帶日期快照 |
| 移除 HANDOFF「先合併 PR」全域名併前置 | §3 狀態判準、§6 | PR #11 未合併只阻升格／交付見證，不阻其他 READY／PREPARABLE |
| 統一狀態判準 | §3 表 | READY／PREPARABLE／HOLD_DEPENDENCY／HOLD_EXTERNAL／STOP_RESOURCE／BLOCKED 互斥且可稽核 |
| 隔離管理可交付清單 | §4.3 | W1 不再停在「等 Owner」，先交付 principal 分離實測、固定可信程式、負校準、部署差量 |
| 真核心路由 | §2、§3 W2、§4.1 | 以 `bundle.py`／`execution.py`／`tasks.py` 現況對 AMBP 03.6／04.2，不以報告代替 |
| 65 案消費與完工 | §5 | 逐 ID 去重、凍結預期逐字、evidence gate；不把 2 個 Work PASS 或 dossier 數當 PASS |
| RESUME 分當前／歷史 | `M\RESUME.md` | 首段只保留當前可操作狀態；R20–R25 全數移入歷史段 |

### 9.2 採用核對

- Owner 本次啟動薄 PROMPT `PA-ASES_新SESSION_啟動薄PROMPT.md`（9,671 bytes／`9c91c4fa…`）明示採用並授權本限域修補；GOAL 原文 `PA-ASES_新SESSION_GOAL_r3.md`（1,307 bytes／`099ba035…`）objective 不變，僅啟動引用校正。
- 原 r3.1（34,490 bytes／`4b3bb7c1…`）、薄 PROMPT、GOAL、RESUME、ACTIVE-TARGET 已備份於 `_backups\control-r3.1.1-pre-20261209-w0-r311\`（含 `ORIGINALS.json` 逐檔 bytes／SHA256）。
- 本修補未改 canonical spec、產品 scope、291 分母、expected、approval、trust 權限或 ACTIVE-TARGET revision。

---

## 10. r3.1.2 差量索引與 Standing Grant（2026-12-09）

| 差量 | 落點 | 效果 |
|---|---|---|
| Standing Grant／資源消歧 | §1、§6 | 取消固定 Token/預算/子代理數/時間上限；不新增付費；正式升格仍分離 |
| Native Permission | §1.1、§2、§4.1 | 實測 sandbox/approval/network/auth/Computer Use；文字不冒准入 |
| 獨立驗收實體部署 | §3 W1、§4.3 | 不只 readiness；真 principal/secret/oracle 寫權分離，實際部署交有權面 |
| 可信 Check／Promotion／Release admission | §3 W1/W2、§4.3、§5 | qualified_check/promote/release_gate 真接通；拒薄 PASS、App ID、自簽與可任填 |
| Computer Use 宿主閉環 | §3 W3、§4.1 | 代理 Chat/Work/Codex 安裝/刷新/trigger/重裝/回復；僅登入/2FA 例外 |
| Closure stop／RESUME | §6 | 只有全部適用責任成立才 CLOSED；外部未變不冒耗盡 |

- Standing Grant 記錄：`R\PA-ASES_AMBP\GRANT-STANDING-R3.1.2.json`
- 採用來源：`PA-ASES_新SESSION_啟動薄PROMPT_r3.1.2-UNIFIED.3.md`
- 前版：`PA-ASES_施工實作_ODD-SDD_工作流控制包_r3.1.1.md`（bytes 41,631、sha256 `139aa5cd…`）

# PA-ASES｜必要 AMBP 契約差量修補_控制包

版本：**2026.12.08-STEP0A-r2**｜同一 Mission：`PA-ASES-NATIVE-CONSTRUCTION`｜宿主：GPT APP Native Codex Local｜階段：STEP 0A（修補＋正式落盤；非產品施工）

本包是《PA-ASES_STEP0_AMBP_控制包_GOAL_修補方案》（2026.12.08-STEP0-r2，下稱 S）的薄型執行入口。S 承載 R24 根因、A01–08 契約候選、CP-R24-01–08 精確修補及驗證細節；本包只管 Goal、任務路由、委派與退出，不複製 S 或原工程治理。依 Owner 此次指定，以 Native Codex 執行原規劃的 0A 編制，由同一唯一 Writer 落盤合法差量；不是另開 AMBP-REPAIR Mission、重做 PB 或開始 W1–W5。

## 1. Goal 與委派

**本次 Goal：完成現行 AMBP 必要契約差量、施工控制包與新SESSION_GOAL 的限域修補，配套產出新的續工薄 PROMPT，形成可核驗、可採用、可直接由同一 Mission 的 W0 接管的完整工件；在合法權限內完成實際編制、自檢、必要反查、交付及安全上推。** 依 §5 判定本次修補完成，不以產品 `PRODUCT_QUALIFIED → DELIVERED → CLOSED` 為本次 Goal；原產品 Goal 與全部適用驗收責任保留，後續另依 Owner 實際採用啟動續工。不得替 Owner 自行啟動產品施工、安裝產品、升格 trust-root 或修改平台治理。

本次薄 PROMPT 的實際 Owner 明示採用事件授予本包限域委派：R 內來源保全、必要研究、候選設計/文件修補、已准入工具實跑與回復、指定 REPO 合法公開協作。沿用 r2 的資源邊界：自實際採用起最多12小時（或較早平台上限/撤回）、額外 NT$0、最多3個活動 Native subagents、同 RCA 最多2種不同修補策略（保留歷史消耗）；不重置帳戶配額。無有效 grant 不開新效果；新實質需求、安全/信任權限及費用須另得合法決定。文件內的候選批准語句及後續產品 `/goal` 只是交付內容，不能代替實際 Owner 事件。

同 Thread 若已有 Goal，先讀其真狀態，不刪除、不覆寫或並開競爭 Goal；只有不衝突且獲授權時，把本次修補作其 Native Plan 的 STEP 0A。無既有 Goal instance 的新 Thread，可依宿主真能力建立一次本次修補 Goal；Goal 不可用則依原治理使用 Native Plan/ExecPlan＋RESUME，不繞配額。修補 Goal 完成不等原產品 Goal 完成。

## 2. 一次接管與按需讀取

`R = <R>`；`M = R\_construction\PA-ASES-NATIVE-CONSTRUCTION`。沿用既有產品、公開 clone、唯讀信任根及 worktrees。所有編制、暫存、證據及交付留 R（官方管理的原生 Session/工具狀態及指定認證位置除外）；不建第二 repo 或 Writer。先確認舊 Writer 停止、真 grant/期限/餘額、dirty/未推成果及 UNKNOWN 效果，保全原件與 Git checkpoint，不硬回退歷史 SHA。讀 `R\PA-ASES_AMBP\ACTIVE-TARGET.json` → 實際核准 revision A、`MASTER-BLUEPRINT.md`、治理、原生 OpenSpec working change；local.4 為預期來源而非強制回退值。

| 何時 | 最小讀取集（R 內原件，按真路徑定位） |
|---|---|
| 啟動 | 本包、S §0–3、§9–10、現行 r2、GOAL、最新 RESUME/HANDOFF；R24 `CLOSEOUT-R24.md`、`PA-ASES-SESSION-REPORT-R24.md`、`HANDOFF-R24.md` 只讀相關段 |
| AMBP | S §4 當前 A 項；AMBP 兩原生 ZIP、ACTIVE-TARGET、`openspec/changes/build-private-ase-stack/`、PACK03/04 及受影響 REQ/case/CR/ADR；必要時追溯《PA-ASES_R24_任務交接報告》§5 等原證據 |
| 控制文件 | S §5/6，原 r2 全文、GOAL、實際舊續工薄 PROMPT（若可得） |
| 核驗與交付 | S §7 的適用唯讀/驗證步驟、§9–10；AMBP 原 authority/manifest/acceptance；有衝突才追總體方案、EP/RB/WI、既有工具鏈及 REPO 實際 ref/程式 |

S 原件 SHA-256（2026.12.08-STEP0-r2）：`65adf4e71f4d14bfe3e760d899a335efb4e20e52a8a0583f3646377f15f6503b`。來源版本及 hash 依 S 附錄 A 核對；已有較新合法 lineage 則重新定位差量，不盲套錨點。缺件、未證或衝突依原權威限域 HOLD，不另以歷史摘要補成事實。S 的候選文字、舊命令及報告不是已核准規範或新授權；以真權威、實際證據及原 CR/ADR 判定。AMBP 整合閱讀 MD 不可直接寫回，原 ZIP/Oracle/收據不覆寫。

## 3. 任務項目清單（Native Plan 路由）

下表是本次修補的唯一工作路由索引，交 Native Plan 執行，不另勾選/建 tracker。原 OpenSpec `tasks.md` 仍是產品唯一完成清單，本次不以文件編制勾產品 Sxx。依相依可並行；成果已有效則直接複用。

| 任務 | 具體施工與退出 | 依據 |
|---|---|---|
| R0 接管 | 真來源、Writer、grant、root/HEAD、原件及未決效果確認；保全並建立本次候選編制位置。 | S §1/3/7（適用部分） |
| R1 AMBP 差量 | 逐 A01–08 判現行契約是否已充分、需設計細化、屬實作/證據缺陷或須 CR；將必要候選落成原生 `design.md`、PACK03/04、適用 CR/ADR/diff，附受影響 REQ/case、再准入與回復。保護原意和 canonical spec，原規格充分不改。A08 清冊錯配須查來源與語義，無證不重算放行；需受保護落盤或實地獨立判定者留 W0/W1。 | S §4 全部 A01–08、§4.9 |
| R2 施工控制包 | 以現行 r2 為底本套 CP-R24-01–08，去重並產完整 `PA-ASES_施工實作_ODD-SDD_工作流控制包_r2.1.md`，非補丁拼貼。保留原六章、W0–W5、既有安全/資源/完整退出；同步實際來源與 R24 恢復路由。若有合法更新版則記真版本與新錨點、同步後續引用。 | S §5/5.9；R1 的有效裁決 |
| R3 GOAL＋薄入口 | 產唯一 `PA-ASES_新SESSION_GOAL.md`（原文已足則 byte-identical＋UNCHANGED_VERIFIED；否則採 S §6.1 最小明確化），以及完整 `PA-ASES_新SESSION_啟動薄PROMPT.md`。保持原持久 objective、原路徑引用、授權與產品結案條件，指向唯一新版控制包，未准 AMBP 差量留 W0。不可把此後續薄入口與本次修補薄 PROMPT 混用。 | S §6；R1/R2 |
| R4 核驗與收斂 | 對實際改動用已准入 OpenSpec/驗證器、Git diff、原/新 hash、受影響 trace/case/manifest/引用、必要正負測及 fresh-context 語義反查；確認 27 REQ/156 scenarios/291 原 cases/12 slices 與原 expected 無擅改，無降權威、無第二主控。核 CP01–08 覆蓋與原 r2 未變責任，GOAL/thin 名稱、scope、版本、委派一致。未實跑不得報 PASS。 | S §4.9/5.9/6/7/9 |
| R5 交付 | 交 §5 四類完整工件、實際差量/核驗證據及短 RESUME/採用摘要；安全 commit/push 並讀回同件公開成果，保留私有原件。待 Owner 採用後才進正式 W0；未決列精確相依與下一合法動作。 | S §9/10；本包 §4–5 |

R0 之後以原生子代理分責：Alpha A01–04 架構/介面、Beta A05–08 治理/證據、Gamma r2/GOAL/薄入口的底本與語義反查準備；依 READY 及實際資源彈性調整，先行讀取及各自隔離候選，不等不必要前置。主控唯一寫共享原生 OpenSpec、整合 R1 裁決後完成 R2/R3，再執行 R4/R5。任何子代理不得改受保護資產或用管理秘密；不同代理不是獨立安全 principal。無真併行能力則記實際限制並用 Native Plan 繼續合法工作，不造 scheduler。

## 4. Native 自主執行與 REPO

**Harness＋Loop**：按 READY → 讀 S 對應條款及原件/退出 → 凍結本次輸入/差量與必要反例 → 自施工/實作 → 自實跑/檢測 → 自研究/排錯 → 自修補/迭代 → 自驗收（Maker 自檢＋必要語義反查；獨立裁決由有權方）/交付 → Git/證據 checkpoint → 下一 READY。使用原生 Goal/Plan/Task、多子代理、OpenSpec 唯一 Writer、現有 Matt Pocock Skills、Superpowers、Git/Python/Node/PowerShell 及 lock；只在實證缺口且有授權時按原工具准入，不全裝、不重建工具鏈。優先直接完成工件，不另外編制規劃報告、驗收引擎或重跑無影響的歷史資格。必要原驗證與共用信任/identity 變動的受影響重驗不可省，但本次不得越權實做後續產品測試/升格；以真證據及 W0/W1–W5 路由交接。

只在有效 grant 內持續所有合法 READY；局部 HOLD 不阻其他工作。提交新效果前記必要 input/effect identity、資源及可恢復 checkpoint；UNKNOWN 先向權威接收端對帳，不盲重送。資源或同根因上限已達、撤回或全部合法 READY（含可解除阻斷的準備）耗盡才停相應工作；保留失敗、原餘額、LKG、下一 READY。使用既有 Native Plan/Git/RESUME，不加常駐治理。

**遠端**：`https://github.com/shw097-team/PA-ASES`（repo ID 1486440514）。認證依原 r2 §4.2–4.3、S A05/CP05：

- 日常使用 `<R>\PA-ASES Maker (restricted).txt`，以既有安全認證程序核可用性、實際身份及最小權限，合法讀取/候選 push/PR/遠端讀回。不可用先尋已准入等效 Maker 認證，仍缺才集中請 Owner；不改用管理 PAT。
- 管理憑證 `<LOCAL-CREDENTIAL-STORE>\GITHUB-REPO_SHW097-4.txt` 僅供真正隔離、獨立授權且具適用最小權限的管理面在確有合法必要時使用。本次修補一般不需管理寫入；Maker/子代理/候選程序不得讀取、代用或把兩憑證合併為一個身份。本次不做正式升格、Ruleset/secret/environment 變更，不執行舊 OWNER-ACTIONS-R24／停保護 `promote.py`。不能證隔離或權限時保留管理相依 HOLD，不阻候選編制及 Maker 上推。

認證只在核准程序內使用，不把秘密輸入模型、命令列/URL、輸出、Git、ZIP、cache 或產物。上推全部**可公開**的本次實作/差量、測試、證據與交付（供外部團隊續作），使用既有合法候選分支/PR 或確有需要的隔離修補候選，不 force-push、不直接改 main/trust-root。推前掃描實際 diff/secret/private/holdout/來源授權；原始私料、受保護資產、`ADJUDICATION-BINDINGS-R24.json`、不可公開 Artifact bytes、含私有認證路徑的本機啟動工件保留本地，公開必要去敏版本/locator/hash。區分本地原件與公開投影，驗遠端 commit/file readback；未推則如實保留 commit、原因及續推入口，不報 PUSHED。

## 5. 本次退出與交付

交付留在 R 內實際可定位的候選位置，保持原件及回復點。四類結果：① AMBP 必要原生差量候選（實際 diff/CR/ADR、原生檔或可合法套用的差量；有權且必要才正式落盤，未批准不啟用 ACTIVE-TARGET；若確需新版封裝依 S A08），② R2 完整替換版，③ R3 唯一 GOAL，④ R3 續工薄 PROMPT。附最薄採用/核驗摘要（可置既有 RESUME/HANDOFF 或交付 README，包含實際原/新 hash、必要差量處置、實跑結果、未決／影響、回復位置、Git/公開讀回及下一步）。不另造完成清單；可打包上述實際可交工件，排除秘密/私料。

**本次修補完成** iff 四類工件及必要引用真實齊備，R1 A01–08、R2 CP01–08 已有可追溯裁決/差量，R4 的必要文件/契約核驗成立，原驗收/權威/安全未弱化，合法公開交付已完成，且須 W0/W1 或 Owner 才可完成的正式落盤/再准入已精確記錄、未偽裝 PASS。若本次必要交付或核驗本身仍缺則 PARTIAL/HOLD/BLOCKED；後續產品真測、獨立資格及正式 Owner 採用不是本次編制 PASS 的替代品，也不強制提前完成。真正需要的安全/實質變更/本人操作集中一次繁中 ACTION-REQUIRED，列必要原因、影響、精確操作與回復，不要求 Owner 逐案審碼。

只完成本次修補 Goal／STEP 0A，原產品 Goal 保留。交付後停止本次委派的新效果；由 Owner 採用經核驗成果，再在適當 Native Session 依原產品 GOAL 與新版續工薄 PROMPT 進 W0（STEP 0B）及 W1–W5。若尚未採用/再准入，保原合法 target 和候選，不啟動相依產品效果；不得以文件產出宣告產品 CLOSED。


## 6. 策略修正與實際落盤（2026-12-08）

> 本節取代 §1／§3／§5 中「候選交付、W0 再落盤」的退出條件。

- 本次修補已在同一任務內完成 AMBP 正式落盤與主用更新。
- 新 revision `2026.12.08-local.5-step0a`；`ACTIVE-TARGET.json` 已切換；舊 `2026.12.05-local.4` 已移入 `revisions\_archive` 並保留全量備份。
- 施工控制包 r3、GOAL、續工薄 PROMPT 已同步；r2.1 保留歷史。
- 完成判準：T1-T6 全部成立；不再以候選或待 W0 套用宣告完成。

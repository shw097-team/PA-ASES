# PA-ASES_AMBP／控制包／GOAL 修補方案

**STEP 0 — Baseline & Execution Contract Alignment**  
版本：2026.12.08-STEP0-r2（策略修正／正式落盤已完成）｜Mission：`PA-ASES-NATIVE-CONSTRUCTION`｜基準：AMBP `2026.12.05-local.4`（起點）；現行主用 `2026.12.08-local.5-step0a`；施工控制包 `2026.12.08-r3`；R24 交接及本輪 REPO 唯讀快照。  
交付性質：策略修正後已成為正式落盤執行方案；A01-A08 已套入 `2026.12.08-local.5-step0a`，`ACTIVE-TARGET` 已切換，控制包 r3／GOAL／薄 PROMPT 已同步。以下歷史段落保留為編制紀錄，不是產品資格。 不另開 Mission，不創造第二 Writer／Tracker／Scheduler／驗收權威。

## 0. START-HERE｜Owner 決策摘要

本方案承接前兩份研究報告（R24 工程根因鑑定；第0步重新裁決），按「先修補必要 AMBP 設計及工程契約 → 升級施工控制包 → 核驗同步 GOAL 與薄 PROMPT → 啟動 Native Codex 續工」執行。先做可在 GPT Chat 依現有證據定稿的內容；只有唯一原生 Writer 有權將需要實地驗證的差量納入 working change、正式封存或發布。不要讓 Chat 在本地不可見時偽造完成的 AMBP。

| 工件 | 本方案裁決 | 目標成果 |
|---|---|---|
| AMBP local.4 | 保護原件；先核規格是否真的不足，針對確定歧義編制架構差量、已知治理／清冊缺陷提案 | 原生 `design.md`、PACK03/04、必要 CR/ADR 的最小合法差量；canonical spec 原則保持 |
| 施工控制包 r2 | 需要實際限域修訂 | 完整替換版 r2.1（暫名），保留六章及 W0–W5 |
| 新SESSION_GOAL | 目標正確，保留；可加一處真新專案入口明確化 | 唯一持久 `/goal`；不植入動態 SHA／65案／WBS |
| 啟動薄 PROMPT | 同步修訂，沿原檔名 | 唯一短啟動入口，引用已採用控制包及前置差量；不另寫任務清單 |
| 總體方案、EP、RB、WI | 保留 | 遇真衝突才回原 CR，不因 R24 產品缺陷重編上位文件 |
| R24 報告／歷史 HANDOFF、CLOSEOUT | 唯讀保存 | 現行 RESUME/HANDOFF 由真實 Writer 修正，保留歷史版本 |

Owner 不需要判讀程式碼、291 案、簽署每個工程細節或另找一位真人。必要事項只有：採用經核驗的施工依據與有限委派；若有實質需求／新信任權限變更再明示決策；實際平台本人操作及 WI 最終使用／收件。第0步文件準備不等於產品施工授權，也不等於 B2/B3 正式入場。未取得授權只進行允許的唯讀及候選編制。

## 1. 來源、權威及可重現的基線

### 1.1 來源分層（本報告的引用代號）

| 代號 | 實際來源及定位 | 角色 |
|---|---|---|
| U | 《PA-ASES_總體工程執行方案》§2、4–6、8–16、18；EP-02/04/06–08；RB-06–10；WI P2–P6 | 上位產品原意、方法及限制 |
| A | 兩個 `PA-ASES_AMBP_2026.12.05-local.4` ZIP；`governance/authority.md`、`MASTER-BLUEPRINT.md`、`openspec/changes/build-private-ase-stack/`、PACK01–04、`acceptance/` | 正式設計候選原件及原始驗收責任 |
| AR | `PA-ASES_AMBP.md`；AMBP 修補任務交接報告 | 唯讀投影、歷史來源；不得寫回 |
| C | `PA-ASES_施工實作_ODD-SDD_工作流控制包_r2.md` 全文 | 現行施工執行路由 |
| G | `PA-ASES_新SESSION_GOAL.md` 全文 | 持久 objective、實際提交時才發生的委派 |
| R | `PA-ASES-SESSION-REPORT-R24.md` §3–7、12 | Maker 歷史報告；非獨立 verdict |
| O | `CLOSEOUT-R24.md` §1–6 | R24 交接及聲明；並非產品 CLOSED |
| H | `HANDOFF-R24.md` §1–6 及末段 R24 | 歷史恢復入口，部分 R23 資訊過期 |
| J | `PA-ASES_R24_任務交接報告.md` §0–2、4–10，尤其 §5 RC24-01–08 | 根因、原始 Artifact 歷史核驗、精確定位與待決項 |
| E | `PA-ASES_R24_執行紀錄.md`；前兩份研究報告 | Owner 決策與既有研究；非新批准、非新規格 |
| P | https://github.com/shw097-team/PA-ASES （以下不可變 commit／API 路徑） | 實作與部署現況；不是規格權威 |

按 `A/governance/authority.md`：平台與安全 > 本次合法 Owner 事件與仍適用原意 > 總體方案 > IB > EP/RB/WI／舊控制包剩餘責任。最新合法續工授權可取代衝突的舊執行指令，不能放寬凍結產品條件。原生 OpenSpec canonical spec 為唯一行為正文、working `tasks.md` 為唯一正式施工完成清單；Native Plan 是動態執行路徑。PACK03/04 描述設計／施工，不另立競爭規格。Planner、Reviewer、Verifier、Maker 分責；只有實際強制隔離才有可信資格。

### 1.2 本輪直接核驗的 AMBP 實體

兩 ZIP CRC 均正常；正文102、附錄57，合計159項。主 `governance/manifest.json` 的158 payload bytes/sha256 全部相符（不含 manifest 自身）；SHA-256 `64d78e0606390677347a8e10fb88e98ed889970868d2c1ac5860eb558b32be43`。canonical spec SHA-256 `7e6478148e22c85668b54757c127175940950e3c7b4f5121fd4e7a9af42bf15c`。原27 REQ、156 scenarios、291 cases、291 phase-case bindings、12 slice rows。這是傳輸／結構核驗，不是資格。

B2 `manifest.json` 51/52 相符；`b2/READINESS.md` 清冊預期 bytes 3595、SHA `b07906086ddd69039e328362ade4f54570d387c40fbbed3bf1116eddddb3cbc0`；實際 bytes 3658、SHA `b305fcff1a26fae47f5742bf2d5a47d8280f20b40d8e0e2bf664e982cfd78800`。舊 manifest SHA `2a80280aadb0148ca7c700406818cbdfb5d52ce40b4e85d62e1fb988fbb6b197`。不得只重算 hash 宣告閉合；須查該檔變更語義、原凍結和合法簽證，保留原始不一致，依 §4 A08 再准入。

主清冊宣告 AMBP_APPROVED／APPROVED_TARGET、BOOTSTRAP_READY、AUTHORIZED、PRODUCT_HOLD；B2 snapshot FROZEN，product_claim null。設計批准與施工 grant、獨立 B2/B3 入場、產品資格分別驗證。歷史 grant 不跨新 Thread 自動生效；Windows 當前 ACTIVE-TARGET 未實測。

### 1.3 本輪 REPO 唯讀快照（2026-12-08，非接管時鎖定值）

| Ref／資產 | 本輪 GitHub API 讀回 |
|---|---|
| main | `4652d8dd7031fcf6ce9c62fa814868107aa91444` |
| trust-root | `fb7c1a6c18c3cd5935067404e375d32cc0eecdbd` |
| v33 | `79850e1ecb96fc270e0a7a1943a74a8954001c34` |
| candidate-v34b-flat | `78f34ea75fd05ef6dbeccc5710338e05d7fbbca6` |
| tr-v34b | `82afacac4c0e8a097738fb64b159565d1f9751dc` |
| session-2026-12-07-product | `56c8e81358064b94be4c529474093c6d67740af3` |
| PR #8 | open、未 merge；head 56c8e81；API base `043be292a833b0a9cb4a89335d9ce877d0d5e6b6` 與 main 快照不同，接管時查真 base/merge subject，不猜測 |
| Ruleset 28907936 | active，僅 `refs/heads/trust-root`，deletion/non_fast_forward/update，bypass []，沒有 required_status_checks |
| Ruleset 28904758 | active，`~DEFAULT_BRANCH`，deletion/non_fast_forward/pull_request（required reviews 0），bypass []，沒有 required_status_checks |
| Run 47987479003/1 | qualification-trigger success，workflow head main，2026-12-08 12:33:30 +08；R/H 報告為 v34b 226案/228 checks、尚未升格 |
| Run 47986814029/1 | qualification-trigger failure，12:28:23 +08；保留歷史 |
| Run 47958454241/1 | protected-qualification success，workflow head trust-root，08:57:59 +08；R/O 報告為正式薄範圍226/291，非完整產品資格 |

API 路徑：`/repos/shw097-team/PA-ASES/branches?per_page=100`、`/pulls/8`、`/rulesets/28907936`、`/rulesets/28904758`、`/actions/runs?per_page=5`。CI run 的 workflow head 不等於實際受測 candidate。真正 subject 須用原 manifest/receipt/attestation 關聯。原 ZIP Artifact 本輪未下載，完整簽證鏈未獨立重驗。

R24 報告保留：65案未閉（AGG2/EVID12/EXCL2/ELSEWHERE20/HOST6/HUMAN15/PARTIAL8）；39/65 有綁定提案、26未有，不能直接把226+39=265 PASS。working tasks 0/12；退出觀測9/12但 EXIT_READY 0/12 為 R24 歷史判定，接管以實際逐案裁決為準。JQ NOT_PASS。v34b 重建197檔、71 pytest pass、install8/8、中文操作等為報告中的局部證據，不是 B5/B6/B7 全閉合。舊公開投影5074/5039/35缺及 AC 弱觀測來自 J §5、前輪核驗，本輪未全量重驗。

## 2. R24 → STEP0 修補決策矩陣

四類：**D** 原契約正確、需架構細化；**I** 原規格正確、修實作；**E** 證據／治理缺陷；**S?** 可能需 canonical spec 變更，先做影響判定；不擅認新需求。下列 A/CP 編號僅為本次方案定位，完成後回原 CR/Native Plan，非新 gate／任務表。

| 根因／已核證據 | AMBP 定位、分類及處置 | 控制包／後續責任 |
|---|---|---|
| RC24-01：`RESUME.md` 仍 R20、H 舊根；三回合 context 阻斷為歷史自報 | REQ-007/009/015；PACK03 §03.8／同一快照、PACK04 §04.9/10；I/E，A04/A08 | CP01/04/08；W0 保全 R、停舊 Writer、真資源與 resume |
| RC24-02：adapter 補假 T01/預設 target；import 缺嚴格 role／批准／snapshot | REQ-002/004/010/024/025；PACK03 §03.3/6；D/I，A01/A02 | CP02；W2/W3 真 producer/receiver |
| RC24-03：Sxx registry 不是通用 Builder、S07缺，T01不支援 | REQ-003/006/009/011/025；PACK03 §03.2/3/4、PACK04 §04.1/2；D/I，A01/A03 | CP03；W2/W3 真 Native project task 及 S07 |
| RC24-04：缺 pre-effect durable state、input identity、budget 重啟／CLI 前置 | REQ-006/007/009/014/015/025；PACK03 §03.6/8；I/D，A04 | CP04；W2/W3 S05/S11 真中斷 |
| RC24-05：錯 ruleset/main 讀回、舊 promote 停保護、same-account；scope check | REQ-012/013/014/019/021/025；PACK03 §03.7、PACK04 §04.4、checkrun-contract；E/I，A05 | CP05；W1 獨立管理＋F2 再准入 |
| RC24-06：65案與弱226；公開投影不閉 | REQ-004/012/019/020/025；PACK03 §03.6、PACK04 §04.3/4/5/8；E/I，A06/A08 | CP06；W2/W4 同件逐案、原集不變 |
| RC24-07：OVE 九次僅摘要，完整五段／同件裁決未知 | REQ-018/022/016/017/012；PACK04 §04.5/6；I/E，A07 | CP07；W4 真 OVE／PoC0、適用領域/JQ |
| RC24-08：dist/bundle identity 漂移、未證真自舉 | REQ-003/004/023/025；PACK03 §03.6、PACK04 §04.7/8；D/I/E，A06/A07 | CP07/08；W5 B5–7、BX、D01–18 |

### 2.1 本輪直接讀到的程式定位（immutable ref）

- [bundle.py](https://github.com/shw097-team/PA-ASES/blob/78f34ea75fd05ef6dbeccc5710338e05d7fbbca6/src/pa_ases/bundle.py) L41–98 build、L100–148 validate/content_matches、L151–213 import：缺 mandatory content digest、approval/snapshot optional、target/revision AND、scope_state OPEN 預設。Declared-member 校驗不是 required-role 校驗；實際錯收效果仍須負測。
- [tasks.py](https://github.com/shw097-team/PA-ASES/blob/78f34ea75fd05ef6dbeccc5710338e05d7fbbca6/src/pa_ases/tasks.py) L32–101 registry：S01–06/S08–12；S05 固定12 tasks/3600s；S07、T01/T02未註冊。
- [execution.py](https://github.com/shw097-team/PA-ASES/blob/78f34ea75fd05ef6dbeccc5710338e05d7fbbca6/src/pa_ases/execution.py) L77–193：APPLIED 重用、UNKNOWN 阻斷、效果後 checkpoint。真 crash window、餘額／輸入及 CLI exit 需實跑（J §5 RC24-04）。
- [chat_bundle.py](https://github.com/shw097-team/PA-ASES/blob/56c8e81358064b94be4c529474093c6d67740af3/product/delivery/tools/chat_bundle.py) L25–41：預設 target、缺 dag 時寫 T01；歷史 adapter 成功不能當通用 Builder。
- [OWNER-ACTIONS-R24.md](https://github.com/shw097-team/PA-ASES/blob/56c8e81358064b94be4c529474093c6d67740af3/product/delivery/OWNER-ACTIONS-R24.md) L6–38：錯把 28907936 當 main 規則、預期 main HEAD=82afaca；與 API、實際 promotion ref 矛盾。
- [promote.py](https://github.com/shw097-team/PA-ASES/blob/fb7c1a6c18c3cd5935067404e375d32cc0eecdbd/b2/promotion/promote.py) L143–164 wait_run；L248–307 舊 ref/保護/停用→push→finally；不能用於新正式升格。
- [RESUME.md](https://github.com/shw097-team/PA-ASES/blob/56c8e81358064b94be4c529474093c6d67740af3/product/delivery/RESUME.md) L1–18；[JQ-5D.md](https://github.com/shw097-team/PA-ASES/blob/56c8e81358064b94be4c529474093c6d67740af3/product/delivery/JQ-5D.md) L3–40：恢復／JQ 歷史狀態；同一帳號管理身份缺口明示。

本輪實讀上述檔案與 API；J 中其他程式／workflow/投影發現沿用其歷史定位，實際修補前須重新讀當前版本，未重現即保持 UNVERIFIED。禁止以歷史報告中的「已完全自主工作」作停止依據。

## 3. STEP0 兩段式執行（不可形成循環）

**0A（啟動前，Chat 編制）**：完成本方案 → 核 A 的既有條款／候選差量 → 產 r2.1 完整替換版及 GOAL／薄 PROMPT → 核內容、hash、引用、權威和必要批准 → Owner 實際採用。若有已合法落盤的 AMBP 新版則使用；否則清楚標 `AMBP local.4 + 未啟用候選差量`，不偽裝新正式版本。這一段只需輸入資料、候選文件及必要 Owner 決定，不等待真產品 PASS，不要求提前建立新的 Codex 工程 Session。

**0B（新 Native Codex SESSION 的 W0 第一工作）**：真實 Writer 確認、授權、保全、讀 ACTIVE-TARGET → reconcile 與版本差量 → 對受影響責任落盤／CR／獨立必要再准入 → 才開啟相應產品寫入。前置 HOLD 限域，不阻已入場、無相依且獲授權的 READY；不得讓尚未核准 spec delta 成為實際規格，不得因等待管理權限讓所有候選工作停擺。W0 不需要等 B7、JQ 或全部65裁決才結束。

### 3.1 原子執行順序及責任

| 順序 | 主責／前置 | 實際操作及結果 | 失敗分支 |
|---|---|---|---|
| 0A.1 | Chat／本方案資料 | 核來源、基線、RC24、原規格；以 §2 矩陣產 CR 候選決策 | 無 source → MISSING，只 HOLD 對應差量 |
| 0A.2 | Chat／0A.1 | §4 選最小 design 差量、驗收不變、影響集；決定是否有 canonical spec 改動必要 | 有實質歧義 → CR_OPEN，不猜測 Owner 原意 |
| 0A.3 | Chat／0A.2 | 按 §5 用原 r2 全文作底本，精確替換／插入，產 r2.1 完整文件，不要將本方案整篇拼接 | 錨點未匹配或已有新版本 → 重讀 diff，禁止盲覆蓋 |
| 0A.4 | Chat／0A.3 | §6 GOAL、薄 PROMPT、版本、引用、授權一致性核驗 | 檔案未取得 → 明示替換候選、不可報舊檔已更新 |
| 0A.5 | Owner／0A.4 | 閱讀變更摘要與必要決策；明示採用，保留原件，放入核准工作根；新 grant 實際在啟動時起算 | 未採用 → PROPOSED，無施工授權 |
| 0B.1 | 唯一 Codex 主控／實際平台及 grant | §7 安全接管、停舊 Writer、真 root/HEAD/dirty/resources/UNKNOWN，保存證據 | 受影響寫入 HOLD，保留未提交成果 |
| 0B.2 | 主控＋適用 reviewer／0B.1 | 依 §4 針對實際版本判差量，working OpenSpec 唯一 Writer 寫設計，原驗收不變；合法新 target 才同步指標 | CR_OPEN 或獨立准入未成立 → 禁受阻正式效果 |
| 0B.3 | 主控／適用前置 | §8 按 W1–W5 執行產品修補、真實驗收、同件交付 | 局部 HOLD、全合法 READY 續工；期限/撤回停止相應新效果 |

## 4. AMBP 精確修補方案（原生差量，不覆寫閱讀版）

### 4.0 寫入規則、候選文字使用方法

以下 A01–08 是需決策的具名差量。先讀當前 `A/openspec/changes/build-private-ase-stack/{proposal.md,design.md,specs/private-engineering/spec.md,tasks.md}`；產品 working change 可能另有合法差量，勿將 A 的凍結 tasks 覆蓋工作副本。以 `design.md` 作設計權威接縫、PACK03/04 作對應展開；不要將下面文字分別改造成兩個矛盾規格。若原條款已完整、差量只是實作選擇，記現有 ADR/CR 及實作，不改 spec；如果是可證明的新規範，先合法 CR 核准，再由唯一 OpenSpec Writer 修改原 REQ／scenario，保留原 ID／原 expected、重驗受影響責任。不要預先創建 8 個新 change 或新 requirement ID。`proposal.md` 僅在真正 scope 變更時合法修訂；PACK01/02 原意/領域模型不因這些接縫重新編制。

每一差量記：來源 ref、現行 subject digest、症狀和反例、原 REQ/scenario/case、是否規範變更、替代方案及取捨、影響（shared asset/transitive）、舊/新 digest、既有 CR/ADR 連結、執行與 rollback、必要批准、原始測試結果和獨立再准入引用。使用現有 `governance/req-impact.tsv`、`change-plan.tsv`、`slice-interfaces.tsv`、`intent-trace.tsv` 等適用欄位；只改實際受影響的列，不把此報告的新索引當 registry。

### A01｜明確兩個生命週期與 Native-first 邊界（RC24-02/03）

**位置**：PACK03 §03.2、§03.3、`design.md` Goals/Non-Goals、Same-subject continuation；PACK04 §04.1/2；REQ-003、006、009、011、024、025。ADR-01/02 沿用。**裁決**：D，已有原意與 native-first，細化設計；不新增 runtime。

**候選設計段落（插入 PACK03 §03.2 Portable Core 說明後，design.md 只引用）：**

> PA-ASES 自身施工使用原 B3–B7／S01–S12 與原驗收集合；這些 construction slice handlers 屬產品建造、測試及具名操作，並非任何新專案的通用任務全集。產品使用時，Chat Compiler 對該新專案輸出原意、四 PACK、批准的目標及可攜任務契約；Autonomous Builder 在 Work／Codex 實際宿主將合法專案任務轉譯為原生 Goal/Plan/Task 和既有唯一 OpenSpec working change，在相應根與 grant 內施工、測試、研究、修補、恢復、提交獨立資格和交付。TaskRef 的 project/mission namespace 與 write scope 需明確；不得把任意文字當 shell 命令，不得硬編 T01 為假計畫，也不得以 Sxx 的固定 handler 成功代替新專案成果。Portable Core 提供契約、政策、技能及接縫，native host 掌主控，Verifier 保持獨立。缺宿主真能力或合法 task mapping 則限域 HOLD，不退化為自造 scheduler 或假 APPLIED。

**施工後驗證**：從真 Chat 的 A1–A3 fixture 進 DISCOVERY/COMPILE/REVISE，固定原來源／Oracle，兩個有真相依且名稱不是 Sxx 的合法新專案任務由實際 native Builder 生成可觀測行為；引擎路徑可讀回且可恢復。再跑缺能力、越界、錯專案與未知任務拒絕，無副作用。先用已合法 bundle 的 S01–03 接線重跑只作 integration smoke。原 S03/S04/S05/S07，CTRL01:AC03/04/07/08、SRC06:T-SURFACE/T-E2E，依原 phase/case 觀測；不以新測替換原案。失敗回原候選與 native plan，不變更原 oracle。

### A02｜統一 Bundle／Producer／Consumer（RC24-02）

**位置**：PACK03 §03.6 Contracts、同一快照接收控制；design.md S02→S03；REQ-004.PATCH-01/CONT-01、REQ-010、024、025；`acceptance/phase-case-bindings.tsv`。**裁決**：D/I。`bundle.py`、Chat skill、adapter、CLI 必須共用一個實際格式／驗證器，不擅定宿主官方 schema。四 PACK role 與 DAG 的實際 schema 由已准入的 core 確認，以下為邏輯不變量，不是另造 JSON 協議。

**候選段落（§03.6 Bundle 列後）：**

> 收件分候選唯讀檢查與授權施工 import。候選檢查可檢查原 PACK bytes、角色、schema、必要成員和 source/intent/ref closure，不可更新已啟用 current 或 tasks；施工 import 必須有唯一已核准 target、明確 scope、合法 grant/host、適用 acceptance 引用、baseline/ordered delta、四 PACK exact role 及合法 DAG（任務 identity、依賴、write_scope、input、expected）。schema/role/路徑/manifest/digest/來源／target／revision／approval／scope/host 各按原契約獨立驗證；任一必需比對失配即拒（不能以 revision 正確遮蔽 target 錯誤），缺批准與未知 scope 不預設 OPEN。由 producer 產生源於實際 spec 的任務與引用；adapter 只轉譯已可證對應的欄位，不創造缺失的原意、批准、acceptance 或假 DAG。合法舊 schema 若缺新必要欄只進唯讀 migration；保留原件及 lineage、實際核定轉換與新 subject 後才施工。全驗成功後方可在授權根使用隔離 staging、原子可恢復 publish/current 切換，保留 LKG。任一驗證或中斷失敗不得有部分 current/task 寫入；讀回前後內容及狀態證明。

**實作工單路由**（W2/W3，非本輪已改）：整合 `chat_bundle.py` 與 `src/pa_ases/bundle.py`；驗必需 roles 及 DAG、拒重複／缺件／額外不准成員、路徑大小寫碰撞與 UNC/絕對/符號連結/reparse/zip-slip、schema/digest/canonical bytes、mission/target/revision 與 ordered delta、source refs、approval subject/scope/expiry/revoke、acceptance 及 host/grant。驗證輸入檔到發布間防 TOCTOU，成功後 staging→可恢復 current pointer；不刪舊合法目錄。不要以改成 AND→OR 一行當全部修好；比較實際 target 的合法型別及版本 lineage。

**測試**：每次只變一個欄位，valid roundtrip／合法 REVISE／未批准候選唯讀 PASS；缺 PACK、角色錯、extra/duplicate、壞 digest、缺 content_digest（新版必需）、錯 target 但 revision 正確、錯 revision 但 target 正確、未批准、scope HOLD、已過期／撤回、壞 DAG／cycle／未解析 ref、路徑逃逸、publish crash；各負例留原因與 current/tasks/外部資源前後 hash 或權威狀態不變。舊 schema 轉換不可默默發產品資格。原 S01–03、CTRL01:AC05/06、SRC05:T04/T21、AMBP:COMP-REVISE 等原適用案由實際 binding 表決定。若必要原 spec 真有相互矛盾才開實質 CR，不直接改 expected。

### A03｜Native task route、宿主功能與真正併行（RC24-03）

**位置**：PACK03 §03.3／03.4，PACK04 §04.1/2，design.md B2→B3→B4；REQ-003/006/007/009/011/021/025。**裁決**：D/I，保留既有 Plan/Skill，不新增第五 skill。

**候選段落（PACK04 §04.2）：**

> native Plan 只取同件已授權、真依賴滿足、write_scope 明確、具可觀測退出的 READY project tasks；實際主控獨寫共享 spec/tasks。固定 Sxx 僅其明示操作可用；TaskRef 未能映射真 native task/capability，拒絕該責任，不以假 handler 或傳入文字中的 host status 當實測。可分離工作才派原生 subagent/worktree；用同一時鐘來源的實際重疊 run、互不越權的 write scopes、各自 commit、整合與回歸驗 S07/AC08；順序腳本或同一 agent 分時不當真併行。缺必要宿主能力限定該 host/責任，標 LIMITED/HOST_UNVERIFIED，不借鄰面。

**實作／驗收**：S04 逐 host 實際 probe；S05 real grant/budget 非固定參數；S06 全 PoC0 50 由既有各原 case；S09 不得只跑 T-RAW；S12 不得只打包 vN+1。S07 以真 native overlap＋整合回歸；真 Chat/Work/Codex 各裝/trigger/readback/deny/restore，綁 core/package/version/host/run；若 Work 的 OpenCode Go/DeepSeek 路徑不能證實原定 GPT 宿主等效，只可記實際路徑及限定資格。W3 不以 owner 手動執行可自動化的技術試驗，只有實際本人登入/同意/最終使用保留。

### A04｜输入身份、效果狀態、資源及耐久續工（RC24-01/04）

**位置**：PACK03 §03.6 TaskRef/Grant/Action/AdapterResult、§03.8、同一快照 checkpoint；PACK04 §04.9；REQ-006.PATCH-01、007.PATCH-01/CONT-01、009、014.PATCH-01/CONT-02、015.PATCH-01/CONT-01/02、025。**裁決**：原規格充分，實作修補＋設計約束；不造第二狀態機。

**候選段落（design.md 的 S05/S11 現有條款後，PACK03 只展開現有欄位）：**

> 每次 run 的 input identity 以實際 project/mission、approved target/spec、source/bundle/DAG、task scope/input、所用 lock/adapter 及必要授權參照形成；current pointer 不是所有輸入的代名詞。CLI/readiness 在任何施工效果前核選定 tasks 所需全部輸入，缺 bundle/sources/ref 或授權不進相依效果。既有 checkpoint 先耐久記 request/effect key、完整輸入身份、原資源保留、權威接收方及尚未確定效果，才可向外提交；在中斷可能已發生效果而尚無 postcondition 時，重啟必須視為 UNKNOWN 並對帳。APPLIED 只依實際權威 postcondition，明確未發才 NOT_APPLIED，policy 拒絕需零效果；同 key 異 payload/endpoint CONFLICT。原子提交/耐久化之實作依已選 runtime，無法證明時不得承諾 exact-once。恢復採核准上限、既有實際消耗及更嚴格平台限制，任何新參數不可擴大舊 grant；同 RCA 最多兩種不同策略保歷史。已 UNKNOWN 的 task 及相依 HOLD，無相依合法 READY 仍由 native Plan 推進。安全事故依原獨立再准入，不以修補通過代替事故處置。

**實作**：`src/pa_ases/cli.py`（接管時實讀）、`execution.py`、`tasks.py`、既有 checkpoint/event/budget；不另建 ledger。將 task input digest 與實際 source/bundle refs 和版本驗證；復用前先核 postcondition/有效性。資源原上限、已用、剩餘、expiry、可強制方式；無可靠餘額不得新效果，允許另有合法可強制界線的短切。失敗/blocked exit 以真 CLI/宿主語義驗；不可讓 detail 缺 ok 自動成功。

**故障矩陣**：錯 sources/bundle、CLI 缺件、不同 task input、同 key 異 payload、submit 前 kill、submit 後 receipt 前 kill、checkpoint 後 kill、timeout 有/無外部效果、UNKNOWN 無法讀回、grant revoke/expiry、budget 持久恢復、兩 distinct strategy 歷史、相依阻斷但獨立 READY。使用隔離合成接收端／實際真進程中斷及權威計數或狀態；不可只改 checkpoint JSON 模擬實際中斷。成功證據：相同效果一次、未知未重送、資源不增加、正常後置條件與失敗歷史可讀、LKG 可復原。依原 S05/S11、SRC06:T-RECOVERY、CTRL01:AC12/13/18、P0-48 等實際 binding 裁定。

### A05｜獨立信任、受控升格與可信 Required Check（RC24-05）

**位置**：PACK03 §03.7、PACK04 §04.4、`governance/authority.md`、原 CR/ADR-2026-12-07-TRUST-ROOT、`acceptance/checkrun-contract.tsv`、B2 runner/protected qualification。**裁決**：原信任規格不改，治理及部署缺陷修補；正式受保護工件由隔離有權者處理。任何新身份、bypass、權限、秘密或環境設定須 Owner 明示批准並實測；無必要不新增權限。

**候選治理段落（設計 CR，非 admin 指令）：**

> Maker 不能讀/代用管理秘密、寫受保護 oracle/holdout/runner/receipt，子代理/不同 PAT/目錄不構成隔離。候選只作不可信資料，持特權程式來自獨立核准且固定的可信 ref/版本，不允許任意 source_ref 選程式後持管理秘密執行。正式 promotion 不採停用保護再 push 的舊路徑；使用事前核准的獨立最小權限渠道，驗精確 expected-old/new trust SHA、產品 subject、祖先/快轉、序列化、CR/manifest/校準、授權、保護與 ref 讀回。未知效果先權威 reconcile；不依賴 finally 恢復安全，不盲強推。若平台無可證安全渠道，保持保護、限域 HOLD 正式升格。F2 歷史偏離保留並由隔離控制面重新判定受影響 lineage、原 oracle 與資格。
>
> `pa-ase/qualified` 是依事前 scope 的 G01–G10 可信平台 Required Check；產品薄範圍 PASS 不得被消費為完整 release/main 合格。檢查發布方需證明精確可信 workflow/identity、真正受測 subject/merge SHA、run/attempt、原 required case set／scope、verdict、manifest/attestation、有效性；僅 GitHub App ID、CI SUCCESS、最新 run、內部 checks 欄位均不足。主線規則依實際 default branch 及適用 ref 讀回、強制可信 check。預先校準缺、錯身份／workflow、錯 SHA、錯 scope、薄資格、錯 run、過期／tamper、skip/cancel/空集合、merge queue 適用性；禁止必要檢查被 path filter 或 continue-on-error 掩蓋。任何假陽性整相關 gate HOLD、另版修並重校準。

**強制撤除舊操作路由**：`OWNER-ACTIONS-R24.md`、R22/R23 歷史升格指令只作歷史來源；不直接執行。當前 main Ruleset 是28904758、trust-root 28907936；不得拿針對後者的 payload 當前者變更，不把 trust SHA 當 main。部署前新讀 API、當前 default branch、兩個 ref、PR merge head、候選 ancestry、可信程式及 workflow version。先提交 workflow 可能改變 expected-old，需重新評估 candidate lineage，舊 tr-v34b 不能直接復用。接管時重讀 `qualification.patch`、`W1-qualified-check-job.yml` 及正式 workflow；禁止 `product-thin` verdict 直接發布完整產品 check。這是必要修補候選，不提供可直接 PUT／push 的特權命令。

**順序**：Maker 先準備無秘密 dry-run、精確身份隔離模型、校準正負、最小合法變更及回復，獨立面審查與實際准入；只在安全校準成立後合法配置管理秘密／權限。獨立面用實際 principal、資產權限及 deny probe 證隔離；Owner 不需第二真人。先證新安全渠道；再合法升格及正式 required check 部署（以實際相依及新 ref 綁定，不硬編先後造成 stale）。需恢復時使用已核准 LKG／向前修復策略，不能停保護、任意 remove required check 或非快轉回退。GitHub 若能力／費用不符 NT$0，正式資格 HOLD，不擴權或付費。

**退出**：正確 ref 的真 readback、Maker denied、保護持續有效、精確 subject/run/attempt/attestation、歷史 F2 再准入與原 expected 保留、main 真強制 T29/G10；非真平台校準不得宣稱已部署。`acceptance/checkrun-contract.tsv` 原 gate 含義保持；部署身份／receipt 另依實際證據綁定，不自行改原歷史狀態列。報告中 v34b prequal 十項真與 app15368 校準僅局部 readiness，不能當 release PASS。

### A06｜同件 identity、226/65 與原始證據消費（RC24-06/08）

**位置**：PACK03 §03.6 EvidenceRef/Delivery、PACK04 §04.3–5/8、REQ-004.CONT-01、012、019、020、023、025；既有 `CHANGE-REQUEST-determinism-r21.md`、原 cases／phase-case-bindings。**裁決**：D/I/E，先消費原證據，不重編291案。不得將舊資格轉貼到改版候選。

**候選設計段落（§03.6 EvidenceRef 說明後）：**

> 版本比對分為內容身份（按已合法核定的 canonical contract）、精確 artifact bytes 身份（原 ZIP、binary、簽證不正規化）及 run/event provenance（時間、run/attempt、來源）。對 Git blob LF 與 Windows CRLF 只按既有 CR 已批准的文字檔規則比對內容；保留 raw bytes hash，不將 LF hash 當 artifact hash。發布 manifest 顯式綁定兩私人包、四 Skills、Portable Core、adapters、source/spec、lock、實際 host 及全部影響結果的 assets，允許元件版本號不同而須證同一 release closure。原 raw、receipt、oracle、runner、grant、scope、subject、signer/attestation、run/attempt 和 findings 索引全部對帳。任一身份不符、缺失、foreign、duplicate、skip、tamper、過期或未知受影響則 HOLD；只在獨立證明未受影響時消費舊證據。每 case 用原 expected 與真 observed 語義判定，不用字串相同或報告列有該 ID 充當 PASS。

**工作**：讀既有 determinism CR 與實際實驗、批准狀態；若未合法完成，先準備相同內容穩定、真行為變更不同、事件 provenance 不混淆、包 tamper／舊版合法讀回、LKG 正負對照。不得改歷史 SHA。校驗原291 case exact set 與 226 raw 的精確 run／subject；對65案按原 ID 消費 dossier、39 bindings 提案、26缺口；以 AGG/EVID/EXCL/ELSEWHERE/HOST/HUMAN/PARTIAL 原分類路由，分類不是 verdict。EXCL 不擅自當 PASS；只有事前批准的適用性裁決。人工責任先確認是否真需本人、其餘由 Agent／隔離 verifier 完成。已完成弱 observed 重驗重點：CTRL01:AC10、AC14–17、SRC04:T29、SRC06:T-E2E、SRC04:P0-50；如發現其他語義不足按原義補測。每個原案各保獨立裁決；多案可引用同一足夠 raw，不合併 ID。聚合依原 case set 和 scope；所有受同一 oracle/runner/identity 變更影響的必要案廣回歸，不默認只重驗修改檔案。

**原始 Artifact**：以 C 附錄及 J §4.2/§7 的已知 Artifact ID 16122915799、16122297774、16121438322（run 47958454241/1）取本地原 ZIP，缺才透過合法讀權取得；先 CRC/sha256/API/manifest/同件完整驗，再獨立驗簽證。v34b run 47987479003/1 同樣從精確 locator 取回，不用 latest。公開 manifest 按實際 public scope 逐個路徑驗 bytes；缺件先找本地合法原件。`ADJUDICATION-BINDINGS-R24.json` 保持本地，不繞過既有公開限制；private locator/hash 與 public physical file 清冊分離，不把不可公開原件列成公開可下載 member。CLOSEOUT 依公開批准範圍新增索引或說明，勿擅自外傳完整 Artifact。原 5074/5039/35 缺為歷史快照，不硬編新數。

**驗證**：同輸入內容穩定、真變更、LF/CRLF 限合法文字、tamper、不同 artifact bytes、異 host/source/runner/candidate、同 run 錯 attempt、重複／漏案、弱 observed、原始 fail 保留及公開閉包。適用 S01/03/06/09/10/11/12；逐案以原 binding 表和 shared asset impact 選擇，不把計數當退出。

### A07｜原 OVE、五維 JQ、真正合格自舉與交付（RC24-07/08）

**位置**：PACK04 §04.5–8、§04.10 真正 self-hosting；REQ-018.PATCH-01/CONT-01/02、022、023.PATCH-01、025.CONT-01/03、026、適用016/017；原 profile/poc0 contracts。**裁決**：原規格充分，修執行與證據；只補設計上的依賴圖說明。

**候選段落（design.md B3→B4→B7 段後）：**

> B4 scoped qualification、S09_PREQUAL 私裝使用／回復證據、B5 vN 合格前置、B6 clean exit、B7 同件最終資格及 S10_POSTDELIVERY 收件為不同階段。以原 scope/phase-case-bindings 決定 B5 前置，不能借最終 B7 Owner 收件形成循環，也不能以 product-thin 或重建檔案數冒充 scoped-qualified vN。先用真合格 vN 的已安裝入口造成一個可觀測且有實際工程價值的自身行為差量 vN+1，保留產生過程、commit、證據及獨立資格；不得把外部 Codex 先行完成的修補再打包當 vN 自舉。B6 以永久已准入 pins/providers 在空 workspace 重建、真私裝、故障／中斷／還原，去除 ad hoc adapter 和隱藏工作區；原 BX01–10 各自成立。B7 同件所有適用原案、JQ 五維、D01–18、真使用及收件依原契約判定，不能以單一 PASS 或 Owner 簽名替代。

**OVE 工作**：先匯入 O2D-REGISTRY/REPORT/SUMMARY-R23 與9次完整 raw，保留每次失敗及 provenance。按 PACK04 §04.6 原 A native/B-core/B-qualified 每組三次，C 僅具名缺口；同 fixture、fresh repo/session、原 atom set、model/effort/env/grant/limits/oracle。原五段：意圖反查、fresh 真執行、seeded bug RED/RCA/repair/GREEN、真中斷恢復、delta/regression。12 指標逐次記 Outcome Success Rate、False Completion Rate、Intent Drift、First-pass Acceptance、Self-repair Success、Human Interventions、Context Recovery、Regression Rate、Execution Cost、Wall-clock Duration、Integration Overhead、Evidence Completeness。先核 B-qualified 的必要 scoped 資格、原定 rubric/量測及同條件；缺哪段只補哪段且保持配對可比，無法比較則新合法同條件組並保舊數。時間摘要（A 平均113s、B-core 約254.33s、B-qualified122s）僅歷史報告；8%較慢並非全部價值結論。必要未量 HOLD，N/A 僅事前批准，硬 gate 不以軟分抵銷。由獨立 reviewer/verifier 消費真原始證據，修 `JQ-5D.md` 現況與舊摘要矛盾；OVE、RCV、IAQA、GACA、EIFS 合取，同件、同 scope。

**領域**：PoC0 50 原案全覆蓋；Q/S 按既有凍結 scope、synthetic/paper 與真資格分離，paper 必須 in-mode、實際 provider rights、受控資料與對帳，缺不借 synthetic；live/Hermes/真資產不擴張。原 G07/G08/G09、D10 依適用性裁決。

**自舉測試次序**：原 B4 scoped-qualified vN → 記 vN 安裝及入口、原 scope/Oracle/版本 → 選真必要且合法行為修補（不預造缺陷，已有真缺口優先）→ vN 真入口完成 fresh spec/plan/implementation/test/repair/checkpoint → 獨立 vN+1 同 Oracle 或合法 CR 驗收、對照真行為差異 → BX01–10 → 空根重建、同件三面私裝、備份、LKG 讀回 → B7 正式交付。失敗不宣布 bootstrap exit，保最後真合格版本與證據。D01/D02 兩 Plugin、D03 Core、D04 四 Skills、D05 adapter、D06 設計與追溯、D07 source/license、D08 pins/卸載、D09 PoC0、D10 領域、D11 自舉、D12 BX、D13 START-HERE、D14 USER-GUIDE、D15 ACCEPTANCE-REPORT、D16 KNOWN-LIMITATIONS、D17 ROLLBACK、D18 CLOSURE-REPORT 各以原同件契約驗；不另造同名空模板。

### A08｜封裝、清冊、歷史證據及恢復權威（RC24-01/06）

**位置**：`governance/manifest.json`、`b2/manifest.json`、`b2/READINESS.md`、`governance/target-snapshot.json`、`approval.json`、`grant.json`、`ACTIVE-TARGET.json`（實地），`READONLY-EXPORT.md`、`PA-ASES_AMBP_MASTER_單一版.md`，原 REQ-020/019/012。**裁決**：E，不修改歷史簽證或原 ZIP。`ACTIVE-TARGET` 只指合法設計，不當產品狀態。

**操作**：①保留兩個 ZIP 及核驗 hash；②從實際 frozen trust commit/原收據與原 `b2/READINESS.md` 比對，取得 3595→3658 的真差量和批准、受影響簽證及 readback；③若純讀取投影／非行為性差量，仍由有權方另版記 closure 與歷史 lineage；若改資格或 oracle/runner 相關內容，依 CR 獨立重校準與重判受影響資格；無法證原因就保 MISSING/HOLD；④只在合法更新後重新產主清冊、子清冊、read-only transport、文件引用，遵守原輸出格式與自引用規則，兩 ZIP 完整一致；⑤核 approval subject digest、target/manifest native_target、payload、schema、原 source/case exact set、authority 及版本；⑥原有正式 A 不覆寫，候選 PROPOSED，實際核准及必要驗證後才啟用合法 revision（local.5 只暫定名稱，非必須）。若 canonical spec 不變，可維持 local.4 的 spec identity，用合法設計／治理差量 lineage；不得僅因新控制包版本而強行改 A 或重新批准所有 PB。

**恢復工作**：R24 RESUME、H、O 歷史保留；實地將舊 Session 目錄中仍必需原始 raw、OVE、candidate source/rebuild、proof、clone 定位資料合法保全至 R；先 copy/hash/CRC/讀回，不盲搬、刪除或 git clean。若已存在合法等同原件直接引用。對 Session 原生狀態例外如 C §2。更新既有 `product/delivery/RESUME.md`／HANDOFF/現況報告，綁當前 refs、grant、唯一 writer、task refs、原始證據、未知效果、LKG、下一 READY、阻斷，不建第二進度表。公開投影只含合法資料。

**退出**：新候選與原件同源可驗；原清冊和新清冊各自可讀、必要獨立收據真實；從新 Thread 不靠舊私有暫存能恢復下一合法工作，並可按 LKG 恢復。若 B2 manifest 仍不匹配，正式相依責任 HOLD；一般候選準備只在實際允許的隔離邊界做。

### 4.9 AMBP 變更範圍決策／核驗原分母

| 工件 | STEP0 預設處置 |
|---|---|
| PACK01/02、原27 REQ / 156 scenarios | 保持；上述設計差量已由原條款支持，暫無足夠證據證明必須新增或改 canonical 行為。遇真缺口走原 CR；不擅自修改 |
| `design.md`、PACK03/04 | A01–07 候選段落擇最小充分插入；去重並用引用分工；原設計/需求不矛盾 |
| `proposal.md`、`governance/requirements.tsv`、`req-impact.tsv` 等 | 只在確實變更才更新受影響引用，無 scope 改動不重編 |
| `acceptance/cases.tsv`、`phase-case-bindings.tsv`、`b2/exact-set.tsv`、Oracle | 原 ID/expected/原始分母不改。新增開發 regression/負測僅補強，正式變更須獨立合法 CR，不能縮原集合或將補測計入替代 |
| `checkrun-contract.tsv` | 保留原 gate 意義；可信 producer 真部署後以合法收據綁定，歷史原件不改 |
| `tasks.md` | 只由 working Writer 按原退出／相依更新；不在 STEP0 給勾，不用 A 的凍結版本回退工作 |
| manifest、projection、approval、target | A08 合法另版、真 digest/批准、受影響重驗；無權或未知不能啟用 |

需要的原生 OpenSpec `validate` 以實際已安裝版本 help/可用命令確認，不能假定一個指令等於所有驗收。用原生 validate 加原傳輸校驗、exact-set/trace、合法 authority/manifest、正負測，並獨立校準；不新造驗收工具。先在隔離副本執行；禁止對未信任的舊腳本直接帶管理秘密運行。

## 5. 施工控制包 r2.1｜可執行的完整替換編制契約

用原 r2 全文為底本；下列是精確替換／插入規則與候選文字。**本次交付是修補方案，不是假稱已產 r2.1 正式成品。** 編制時按唯一錨點套入，保留未列改動；若原 r2 digest 不符或錨點多重，停該變更、重讀現行版本，重新定位。完成後交「完整替換版」而非要求 Codex 同讀兩版及本方案自行合併。建議使用原實際控制檔名，若 Owner 保留 `_r2.1` 檔名，薄 PROMPT 明確指向唯一文件；不保留兩個 active 控制器。

### CP-R24-01｜§2 恢復權威與舊 Writer（RC24-01）

- 版本行：`2026.12.08-r2` → `2026.12.08-r2.1`（待採用）；首段「完整取代施工控制包 2026.12.07-r1」改為「完整取代 2026.12.08-r2 的執行路由，承接原 AMBP、合法 lineage 及 R24 或更晚成果；不自動啟用未核准 AMBP 差量」。
- §2 第二個 bullet 中 `PA-ASES_SESSION-REPORT_R20-R22.md` 或更新交接，改為「最新 RESUME、`PA-ASES-SESSION-REPORT-R24.md`、`HANDOFF-R24.md`、`CLOSEOUT-R24.md`、R24 任務交接報告 §5/8/10 或更晚合法交接；歷史摘要不取代實地權威」。
- 在 §2 的 `只補已失效` bullet 前插入：

> W0 先完成 STEP0 已編制候選的實地對齊：讀實際 ACTIVE-TARGET、唯一 working change、grant、原始 artifact、當前 refs；已核准且有效的差量直接繼承，未合法落盤的差量按原 CR/ADR 由唯一 Writer 寫入、核驗及合法再准入。不得以文件候選取代正式規格。先保全 R24 舊 Session 必需工件至 R、核 hash/CRC/原始路徑、更新現行 RESUME；未決外部效果先對帳。不用舊 Thread 上下文或過時 R20 RESUME 當權威。舊 Writer 未停止或實際 grant/資源未知時，只做允許的安全準備或無相依責任，不重置歷史、不中途擴權。

### CP-R24-02｜§3 W2/W3 真 Compiler → Bundle → Builder（RC24-02）

- 在 W2 列 `承接既有 226 案 raw` 前插入「先修真 Chat Compiler DISCOVERY/COMPILE/REVISE → 四 PACK/Bundle → Native receiver；producer/adapter/importer 依同一契約，保留 PACK 原 bytes／來源，缺角色／DAG／digest／approval／target／scope／grant/host 拒施工 import，候選驗證不更新 current/tasks。不得補假 T01／target／acceptance；合法舊 schema 只作有 lineage 的遷移。」
- W3 列 `同版私裝、真功能、bundle 交接` 後插入「同時驗真正新專案任務由 host native Goal/Plan/Task 執行並可實際觀測及恢復」。
- 保留原 W2 同件證據及 W3 allow/deny；不把接線 smoke 作真產品使用。

### CP-R24-03｜§3／§4.1 區分固定 Sxx 與通用任務（RC24-03）

在 W0–W5 表後、原 W0 並行段之前插入：

> B3–B7／S01–S12 是 PA-ASES 本身施工及驗收；Sxx registry／fixture 不等於成品自主 Builder 的任務全集。Work 先用已驗 bundle 重跑正式切片，只記接線；再以真 Chat 輸出的同版合法新專案任務，經正式 Native Builder 入口完成行為、測試、回復與證據。S07 用真原生併行／隔離 worktree／整合回歸；不硬造第二 scheduler 或偽 T01 handler。缺實際 host 能力標 LIMITED/HOST_UNVERIFIED，局部 HOLD。

§4.1 原 Alpha/Beta/Gamma 分派保持彈性，建議候選路由 Alpha 信任/CI、Beta Compiler/Builder/Executor、Gamma 真宿主/證據/OVE；仍最多3活動子代理、依資源實際調整，主控唯一 Writer。分派不是安全隔離。

### CP-R24-04｜§4.1／§6 資源及 durable effects（RC24-01/04）

在 §4.1 第一段後插入：

> 所選 tasks 的真 sources/bundle/DAG/spec/identity、grant、host 及 postcondition 在新效果前確定。沿既有 checkpoint 記原資源、實際消耗、remaining、effect key、輸入／receiver 及未確定效果，提交前耐久化，提交後權威讀回再 APPLIED；中斷/timeout UNKNOWN 先 reconcile，不重送。重啟先核舊上限與實際餘額、新參數不擴權；缺可靠餘額不得開相依效果，不能保證長跑就採合法可強制短切。已耗同根因兩種策略則 HOLD，不換 run label 重設。Dependency HOLD 不阻無相依 READY；已發安全事故依獨立再准入，不走一般 GREEN 放行。

§6 checkpoint 段補「每個可觀測切片結束及接近實際資源停止前留可獨立恢復的最薄工件；原始證據在 R，未提交成果先保全，不為減 context 刪證。」

### CP-R24-05｜§4.3 修正獨立管理及 main Required Check（RC24-05）

保留 r2 已有憑證隔離、固定可信程式、校準及 F2 條款，僅在 §4.3 最後 T29/G10 段後插入：

> 歷史 `OWNER-ACTIONS-R24.md`、舊 R22/R23 promotion 命令及 payload 不得原樣執行：28907936 是 trust-root，main 之歷史 API ruleset 為28904758；接管必讀當前實際 default/ref/規則、可信 producer、PR merge subject 與 ancestry，不能以 trust SHA 當 main 讀回。舊 `promote.py` 停保護再 push／latest run 路徑禁止正式使用；保護持續有效、固定已核准可信程式、候選作資料，真正獨立有權面安全升格。部署 workflow 若改 expected-old，重做合法 lineage/calibration/批准，不硬推過期候選。`product-thin PASS` 不得冒完整 main G01–10 check；以 exact scope/subject/merge SHA/run/attempt/manifest/attestation/可信 workflow identity/有效性發布，app ID 單獨不足。真 main enforce 與缺失、錯來源、錯 SHA、薄資格、skip/cancel、stale/tamper 負測；歷史 F2 必要獨立再准入。無安全路徑保護不降、只 HOLD 相依資格。

不得把此段轉為 admin 操作命令。先準備新 ACTION-REQUIRED 候選，校準前不配秘密。原 §4.2 Maker 認證與安全公開邊界不改。

### CP-R24-06｜§5 同件、65案及公開證據（RC24-06）

在 §5 第一段後插入：

> 65 案依實際原 ID 消費 R24 39綁定／26缺口歷史提案，不將綁定數視為 PASS。對每案核 exact subject/scope/fixture/oracle/runner/env/grant/run/attempt/raw/signature/有效性及 observed 語義，shared identity 改動時重驗必要範圍；缺、重複、foreign、skip、tamper、過期或弱觀測只 HOLD 受影響責任。正式 exact set 保291及原 expected；同一 raw 可支援多案但不合消 ID。公開 manifest 對每個可公開 physical member 真 hash/bytes/遠端讀回，私有/公開 scope 分開；ADJUDICATION-BINDINGS-R24 原刻意本地，不擅推。狀態一致不等證據閉包，主控按真退出校正 tasks/投影，不硬編案例數。

在 §5 determinism 段後補「release asset closure 綁實際 Chat Plugin、Builder、Core、adapters、四 Skills、locks、各 host 與受測 subject；LF/CRLF 只按已批准文字內容規則，原 ZIP、binary、signature、raw bytes 不正規化。」

### CP-R24-07｜§3 W4/W5 原 OVE 與真自舉（RC24-07/08）

W4 既有 OVE 文字後補「先消費原 O2D registry、9 runs 全原始證據與原五段、12指標、matched controls，缺段按原配對規則補測；B-qualified 先證所需 scoped 資格。JQ 逐維同件獨立裁定，Mandatory 未量 HOLD，事後不 N/A。」

W5 既有文字後補「B5 必須證由合格 vN 真安裝入口自行施工出有行為差量的 vN+1，不以外部 Codex 先完成或重封裝代替；BX01–10、永久 provider、空根無隱藏依賴、真 fault/interruption、LKG/各適用宿主同件重裝及回復，依原契約證。S09_PREQUAL 與 S10_POSTDELIVERY 分期不循環。」

### CP-R24-08｜§6 完工優先、Owner 停點及交接錨點（RC24-01/05/06/08）

在 §6 第一段後補「不為產更多報告或 checker 耗用所有資源；先做能解除真產品／信任接縫的 READY，其次有效證據消費，再做必要聚合／交付；若無相依可並行。每次實際 stop 依現有 RESUME 記精確原因、最後可信效果、原餘額、下一安全行為；不宣稱保證一個 Session 或12小時必完。」

在 §6 Owner 段補「日常量測／65案技術整理非 Owner 必做，真獨立裁定須隔離身份而非第二真人；新安全／實質 scope／付費仍需明示合法決策，原 WI P5a/b/P6 真見證保留。」

附錄 `R20–R22 報告所載` 保留為歷史 locator，新增一段 R24（以本方案 §1.3 快照、R/H/O 的226、65、v34b 仍候選與 JQ NOT_PASS，日期、scope、run/attempt、狀態；不可將快照寫為 live 值）；不刪三個原 Artifact ID/hash。最末「本次編制」改為真實此次來源、實際驗證及限制，沒有執行的工作不聲稱已做。

### 5.9 完整替換版生成規則

1. 在授權的候選編制位置讀原 r2；以附錄來源 hash 比對。保留原檔，不用搜尋替換命中多處的方式改正文。上述新增內容去重、保持原六章及表格格式；將說明性大段留 AMBP/本方案，控制包只載必要施工路由。不要把本方案整份當 thin prompt。
2. 結果檔必須包含 §1–6、W0–W5、實際 grant 起算／NT$0／最多3／同 RCA最多兩策略、唯一 R/M、原工具按需、公開邊界、隔離管理、原291與完整 JQ/BX/D、LKG、真正結案條件。不得刪原有安全／授權條款。用原 r2→新版 diff，逐 CP01–08 對定位核變更與未修改內容；檢查路徑/引用實際存在（未取得原件明示 MISSING）。
3. 在 0A.5 前交新版完整檔、舊/新 SHA-256、差量摘要及實際批准事項。版本 r2.1 只是暫名，不因名稱宣告生效。Owner 明示採用後才由實際啟動事件生效。此方案本身不授新權限，亦不另建立 control pack 藍圖工程。

## 6. GOAL 與啟動薄 PROMPT｜候選全文及同步規則

### 6.1 GOAL 最小變更（擇一，不並列兩個 Goal）

G 原目標充分；優先保持現行文字和同名薄 PROMPT 路徑。如果需要明確真通用 Builder，採下列**候選完整一行**（只增加真新專案入口明確性及合法 AMBP lineage，不變更原驗收）。同 Thread 已有 Goal，先恢復現有 instance，不另發 `/goal`；新 Thread 無 instance 時才提交一次實際採用的文字。若平台不支援原生 Goal，依原 §9 的 Native Plan/ExecPlan＋RESUME 合法降級，不能繞配額／撤回。

```text
/goal 完成同一 PA-ASES-NATIVE-CONSTRUCTION Mission，交付真正可私人使用、可經真 Chat Compiler 與 Native Work/Codex Builder 自主施工新專案、可獨立驗收、可自舉、可重建及可恢復的 PA-ASES GPT 首版。本人採用並核准 <R>\PA-ASES_新SESSION_啟動薄PROMPT.md 所列限域續工委派；先讀該檔及最新 HANDOFF，承接原 AMBP 合法 active lineage、修補後施工控制包、OpenSpec tasks.md、候選及有效證據。使用 Native Plan、多子代理、工具鏈及受治理 Harness＋Loop 完成 B3–B7、S01–S12、原始291案逐案可信裁定及全部適用 G/AC/BX/D01–D18；以獨立 Protected Qualification、可信 Required Check、原始 JQ 五維 OVE/RCV/IAQA/GACA/EIFS 合取、真 GPT 跨宿主入口、合格 vN→vN+1 及最終同件使用/恢復/交付證據驗收。在有效授權與資源內只補缺及重驗受影響責任，持續所有合法 READY，局部 HOLD 不阻其他工作；保留分母、信任隔離及歷史消耗。安全上推全部可公開成果至 https://github.com/shw097-team/PA-ASES 。僅全部適用責任及必要見證成立、達 PRODUCT_QUALIFIED → DELIVERED → CLOSED 才完成 Goal；否則保留 PARTIAL/HOLD 與 RESUME。
```

採用原 Goal 或本候選，均須核 objective、授權、範圍、真三面、原分母、同件資格、最終關閉不弱化。若原 Goal 已足夠，選 `UNCHANGED_VERIFIED`，記原 SHA；不為統一版本號無意義改動。不加入即時候選 hash、65案、R24、步數或任務清單。

### 6.2 薄 PROMPT 候選全文（待配套 r2.1；非本輪已核原薄檔）

檔名：`PA-ASES_新SESSION_啟動薄PROMPT.md`。下文假設新控制包實際採用原 `_r2` 檔名替換為 `_r2.1.md`；如 Owner 採用不帶版本的固定檔名，必須把這一處引用換成實際唯一名稱。舊 standalone 薄 PROMPT 本輪未取得，不能宣稱已逐行 diff；本候選承接 C/G、R24 實際路由，須在編制時核原件（若可得）之未衝突必要授權。

```text
繼續同一 PA-ASES-NATIVE-CONSTRUCTION Mission；以現行 PA-ASES_新SESSION_GOAL.md 的持久 objective 為唯一 Goal。先讀 R 內已採用的 PA-ASES_施工實作_ODD-SDD_工作流控制包_r2.1.md（R=<R>）、最新 RESUME/HANDOFF 及其 R24 或更新證據；依 ACTIVE-TARGET 解析原 AMBP 合法 lineage、唯一 working OpenSpec 與實際 repo/host/grant。先停舊 Writer、保全工件及未決效果，承接有效成果；按 STEP0 已編制的必要 AMBP 差量完成 W0 合法實地對齊，不把未核准候選當正式 spec，不重做有效 PB/B1/B2。

本人實際採用本啟動檔及控制包所列限域委派時，依其 §1/§4 在平台實際允許範圍內執行：本次委派自該採用事件起最多12小時或較早上限/撤回，額外 NT$0、最多3個活動 Native subagents、同根因最多2種不同修補策略並保歷史消耗；不重設帳戶配額。僅根內施工、合法候選/測試/回復、必要按需免費工具/私人宿主安裝、指定 REPO 安全公開協作。新信任權限、實質需求、付費依原合法決策，不讀管理秘密、不照舊 OWNER-ACTIONS-R24 或停保護升格路徑。

用 Native Goal/Plan/Task、唯一 OpenSpec Writer、既有工具及 Harness＋Loop 按控制包 W0–W5 持續所有合法 READY；真 Compiler→Bundle→Native Builder、真效果恢復、獨立治理、同件證據/原 OVE、合格 vN→vN+1 及原定交付責任依修補後契約實作與驗收。Maker 自檢不等獨立 verdict。局部 HOLD 不阻其他合法工作；僅真正必要安全/平台本人操作與 WI 使用收件集中 ACTION-REQUIRED。全部可公開成果安全上推指定 REPO，秘密/私料/holdout 不外傳。

原291案及全部適用 G/AC/BX/D01–D18、JQ 五維合取不變。僅真正 PRODUCT_QUALIFIED → DELIVERED → CLOSED 才完成 Goal；否則保存 PARTIAL/HOLD/BLOCKED、Git、原始證據及可獨立續工的 RESUME。
```

同步順序：先有 AMBP 候選差量與 disposition → 產完整控制包 → 核 thin 引用、R/M、授權語句 → 選唯一 Goal → 核 Owner 採用事件 → 才將 `/goal` 提交到新 Native Codex。檔案置放、讀取或本報告不算批准。若未形成新正式 A，啟動明確指 local.4 與候選差量，W0 合法落盤後再對受影響產品效果開工。

## 7. 實地接管及核驗 Runbook（0B/W0，待執行）

以下命令只在 Native Codex 真 Windows 根內，由已獲允許的操作面執行；本方案未執行。先用 `Get-Command` 核必要工具存在，禁止假定本機路徑、未授權下載、讀秘密。先讀唯讀 state，再決定是否有合法寫入權；不使用 admin PAT、不 force push、不 reset/clean、不跑舊 `promote.py`。

```powershell
$R = '<R>'
$M = Join-Path $R '_construction\PA-ASES-NATIVE-CONSTRUCTION'
if (-not (Test-Path -LiteralPath $R -PathType Container)) { throw 'R MISSING' }
$active = Join-Path $R 'PA-ASES_AMBP\ACTIVE-TARGET.json'
if (-not (Test-Path -LiteralPath $active -PathType Leaf)) { throw 'ACTIVE-TARGET MISSING' }
Get-Content -LiteralPath $active -Raw
# 依實際 ACTIVE-TARGET 欄位解析 A；不得猜 schema 或自行回退 revision。
$delivery = Join-Path $M 'product\delivery'
foreach ($name in @('RESUME.md','HANDOFF.md')) {
    $p = Join-Path $delivery $name
    if (Test-Path -LiteralPath $p -PathType Leaf) { Get-Content -LiteralPath $p } else { Write-Output "MISSING $name" }
}
$product = Join-Path $M 'product'
if (Test-Path -LiteralPath $product -PathType Container) {
    Push-Location -LiteralPath $product
    try {
        git rev-parse --show-toplevel
        git status --short --branch
        git rev-parse HEAD
        git rev-parse 'HEAD^{tree}'
        git worktree list
        git log -5 --oneline
    } finally { Pop-Location }
} else { Write-Output 'product MISSING; find authorized working copy under R, do not create competing clone' }
```

逐項讀回 native Goal、舊 Writer stop、grant/expiry/revoke、平台餘額及可強制限制、原策略消耗、dirty/未推成果、已知外部效果。記實際 principal/host/resource，不用文本假裝平台 telemetry。遠端須用合法受限 Maker／讀權查 exact refs/PR/rulesets/runs/checks/artifacts；不要輸出可能包含秘密的 remote URL 或 token。管理憑證按原控制包隔離，Maker 不讀。實地只在可證合法根與已授權工作副本跑原 OpenSpec validate 及 readback，先使用實際版本 `--help` 核指令；不擅安裝升級。

保全原始證據後，再視實際工作根及工具存在執行 R24 H §3 的原 `status_consistency.py`／`verify_all.py`／`prequal.py` 與相應測試：先核程式版本及輸入、raw path 為已核真實路徑；原命令中的 `<local raw>` 不是可執行參數，不得字面複製。這些工具輸出只作一致性或局部 readiness，不取代原始 raw/真資格。若已有同件有效結果且無影響，可消費；有差異查原因不重做所有歷史。

原 spec 改動或設計差量納入後，在隔離候選使用原有驗證工具，並比對原/新 case_id 集合與逐案 expected；如有同源的合法內容正規化須明示、不能把原 raw 改掉。以下為唯讀對照例，可在已准入 Python 執行；`old`/`new` 由主控填真實兩份候選 `acceptance/cases.tsv` 路徑，不寫檔：

```python
import csv, sys
from pathlib import Path

def load(p):
    with Path(p).open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    ids = [r['case_id'] for r in rows]
    if len(rows) != 291 or len(set(ids)) != 291 or any(not x for x in ids):
        raise SystemExit('HOLD: original 291 exact unique IDs not established')
    return {r['case_id']: r for r in rows}
old, new = map(load, sys.argv[1:3])
if set(old) != set(new):
    raise SystemExit('HOLD: changed original exact set')
for k in old:
    for field in ('source', 'req', 'scope', 'expected', 'precondition_fixture'):
        if old[k][field] != new[k][field]:
            raise SystemExit(f'CR_REVIEW_REQUIRED: {k} {field}')
print('Original case IDs and compared fields match; NOT a product verdict')
```

原 phase-case-bindings、B2 exact-set、Oracle/fixtures/runner/原來源亦需分別核；本小段僅示意原分母回歸，不新增 checker 檔或信任權威。任一更動需要 CR 時不要用腳本改回文字來假綠。原傳輸／清冊核驗遵循實際 manifest schema、canonical source 格式及獨立批准。

## 8. STEP0 之後的完工路由（沿原 W0–W5，不新增 task tracker）

| 路由 | 最先處理 | 可並行與完成條件 |
|---|---|---|
| W0 | 0B，恢復真權威、保全工件、接管、合法 AMBP 差量／資源 | 先確認舊 Writer、grant、未決效果；未受阻的合法候選準備可繼續 |
| W1 | A05、A08：信任隔離、升格、T29/G10、F2 歷史再准入 | 可與一般候選 W2/3/4 並行；正式受影響資格在真獨立前置成立後 |
| W2 | A01/A02/A04/A06：真 Compiler/Bundle、Builder/Executor、原226＋65同件消費 | 產品行為與必要 regression 優先；不以 checker/報告增量當產品進度 |
| W3 | A03：真 Chat、Work、Codex、native Plan、S07、真中斷 | 依已合法 bundle/host/權限；每面獨立，保留必要 prequal 回復證據 |
| W4 | A07：原 OVE、PoC0、適用 PoC1/2、JQ | A native/B-core 合法 READY 先做，B-qualified 依原 scoped 資格；保真 paired raw |
| W5 | B4 scoped-qualified vN 前置後：真 B5、B6、B7 | 自舉、BX、同件 D01–18，獨立資格→交付→收件結案。可先合法準備測試及文件，不冒合格 vN |

三活動子代理只是上限；可用時 Alpha W1、Beta W2、Gamma W3/W4；按相依及實際資源改分派。主控唯一 shared spec/tasks Writer，原生計畫動態 READY。若耗盡實際資源、授權、同 RCA 兩策略或真外部依賴，限域 HOLD。不能把任務下放給另一个真人；集中 Owner 必須的安全批准／登入／使用見證。不得承諾一個 Session 必然完工；保可獨立接管的 durable state，從原 Goal 續行。

## 9. STEP0 退出判準、驗收與回復

下表是本方案實作核對，非新增產品 Gate；只由原既有證據、CR/Plan/RESUME 記實際結果，不建立第二狀態清冊。0A 與 0B 分判；尚未實地執行的行為測試不要求 Chat 製造 PASS。

| 核對責任 | 0A 啟動前必需證據 | 0B／後續真證據（不得提前宣稱） |
|---|---|---|
| 權威及原分母 | 來源 exact locator、A 的 hash/27/156/291/12、唯一 Writer 規則 | ACTIVE-TARGET、真 working change、原生 validate、case exact set及受影響追溯 |
| AMBP 差量 | A01–08 的採用／不需修改／CR_OPEN、設計候選、影響與回復 | 合法 CR/ADR/diff/approval/實際校準；若新 revision 則新 manifest/合法 lineage；未批准不啟用 |
| 控制包 | 完整替換版、CP01–08 diff、SHA、六章／W0–5、安全和範圍不弱化 | Owner 實際採用及平台權限、唯一 active 控制檔真讀回 |
| GOAL/thin | 選唯一完整 Goal（或 UNCHANGED_VERIFIED）、thin 引用真名稱、範圍與授權不衝突 | 原生 Goal instance / Native Plan 真讀回、實際 grant 起算/剩餘，未重置配額 |
| 接管 | 已列 R/M、最新交接、未取得原件及外部阻斷 | 舊 Writer stop、原 raw/hash/CRC、dirty commit 保全、UNKNOWN reconcile、RESUME 可獨立續工 |
| 治理 | 舊錯誤 Owner 操作撤除；安全部署候選／必要批准路由 | 真隔離、deny、保護持續、正確 main check、exact qualification、F2 再准入（W1） |
| 產品／驗收 | 原 REQ/phase/case 與真測矩陣，無降標、無捏造 | 真 Compiler/Builder/Executor/host/OVE/selfhost/D01–18（W2–5），正式資格與同件收件 |

**0A 退出條件**：可直接交給 Owner 採用的完整控制包／唯一 Goal／薄 PROMPT 及 AMBP 必要差量候選、實際未決及影響列表已齊；未可在 Chat 實測的必要責任明確 W0/相應 W 承接。若存在實質範圍衝突而尚未決，該相依工作不啟動；不能假設 Owner 已批准。**0B 退出條件**：真接管成立，當前合法 authority、原生 writer、grant、適用相依與未決效果已確認，需落盤的差量合法處理到相應入場要求；沒有全域未決 writer/安全阻斷。局部缺失只限相依；正式產品 PASS 不作 W0 前置。

**回復**：保原 AMBP ZIP/manifest、原 r2/Goal/thin 及 Git checkpoint，候選另存；編制錯誤不啟用，回原合法控制路由但保留已知錯誤操作禁行（若舊路由本身不安全則 HOLD），不回退真合法新成果。實地差量未通過則保候選與 raw，保持原 active target/LKG、原批准 scope；已發效果按權威 receiver reconcile，安全事件依原隔離／撤回／獨立再准入，不自動回滾受保護 refs。若正式 target 已合法啟用，回復也須依合法 CR/rollback 而非直接覆寫指標。所有歷史與失敗保留。

**原結案條件**：S01–S12 原完整適用退出、B3–B7、原291逐案可信裁定、全部適用 G/AC/BX/D01–D18、原 JQ 五維 OVE/RCV/IAQA/GACA/EIFS 合取、真跨宿主同件使用及恢復、合格 vN→vN+1、實際 Owner 使用/收件。分別達 `PRODUCT_QUALIFIED → DELIVERED → CLOSED` 才完成原 Goal。STEP0 無權自行簽署上述任何產品狀態。

## 10. 最終交付編制程序與 Owner 實際採用

下一次執行本方案時只須依 §3 做 0A，交付：(1) AMBP 必要原生差量候選及原 CR/ADR 影響說明，不覆寫閱讀版；(2) 修補後完整控制包，暫 r2.1；(3) 核驗後唯一 GOAL；(4) 同步薄 PROMPT。實際新 AMBP 若只能由唯一 Codex Writer 合法落盤，保留 local.4＋候選差量，於 W0 完成對相依施工所需的入場。無需另開 GPT Work 工程、再做控制包藍圖或全套 AMBP 重編。這四個文件／候選與實際 hash 的採用摘要即可供 Owner 確認；不要求 Owner 閱讀全部技術資料。

Owner 在新版已產出、核驗及理解授權後可明示「採用本次核驗的 STEP0 修補工件與所列限域續工委派」，並在新 Codex Thread 使用該唯一 GOAL。此為操作建議，不是本輪已取得的新施工批准。實質變更及信任權限仍逐必要事項明示；平台 actual permission 較嚴者勝。

## 11. 本輪限制、待決與研究裁決

- 本輪重讀相關原件、抽取兩 ZIP、實算 manifest/canonical spec、原 case/REQ/scenario/slice 數，並直接讀回 GitHub refs、PR、rulesets、runs 及八個關鍵程式／文件；本輪沒有取得 Windows 本機、原生 Goal/quota、當前 grant、standalone 薄 PROMPT、原始 Artifact bytes／完整密碼學 attestation、真隔離身份。未做 291 全量重跑、65案正式裁決、全部公開 manifest 重新下載或 OVE/自舉重實跑。原 J 所列歷史證據仍須實地逐案消費；本報告的候選測試尚未執行。
- A01–08 的候選設計文字、CP01–08 精確編制規則、r2.1 暫名、Goal 最小文字、薄 PROMPT 與兩段式 0A/0B 是本輪工程建議，未受 Owner 個別批准；不能把它們當成已接受的規範。canonical spec 目前沒有足夠證據必須重寫，實質缺陷需依原 CR；部署、Oracle、受保護工件不得由 Maker 自修自判。
- **本輪完成的是 STEP0 可執行修補方案的研究編制，不是 STEP0 已正式完成，更不是新 SESSION 已啟動或產品完工。** 未改動上傳原件、GitHub REPO、Ruleset、ACTIVE-TARGET、正式 GOAL 或控制包。需按本方案先完成 0A 的實體替換工件與採用，再安全進 0B/W0；不能用本方案跳過現行合法權威。

## 附錄 A｜本輪來源 SHA-256（上傳實體 bytes，非新批准）

| 檔案 | bytes | SHA-256 |
|---|---:|---|
| `PA-ASES_AMBP.md` | 256010 | `6b2dd0f5bb0072e7ff1211009985462d8abacacc6cac206dc0f039fce198a4bc` |
| `PA-ASES_AMBP_2026.12.05-local.4_正文.zip` | 522607 | `2a977e02f5dd7585c124e46538a389b85c1960ddfa21ac0373235228da8e261e` |
| `PA-ASES_AMBP_2026.12.05-local.4_證據型附錄.zip` | 845364 | `50241497ff7c0ff9757bb68582ef0b5457ef892be21bfee16306073c69c61f32` |
| `PA-ASES_施工實作_ODD-SDD_工作流控制包_r2.md` | 21404 | `cb8e70b8b877156a1d39421845333fcfbd9637d63bff9cf4b8c029ca0f23b2fb` |
| `PA-ASES_新SESSION_GOAL.md` | 1191 | `98497cecbe1d8eaa7880a0d1822e2140a2786126a52165400d7b5e2e570d459c` |
| `PA-ASES-SESSION-REPORT-R24.md` | 9136 | `e64e8c4fc532957604a27d32b9724b096ddc57494cc7268f3f16e04c2045396f` |
| `CLOSEOUT-R24.md` | 2773 | `7e7367e510a37d0c0818e162d8fc94f1dcdfd9a483eadd6951a16a4838c8b9d4` |
| `HANDOFF-R24.md` | 4284 | `a62df9719d335e8295b74eec0738c81842f46a860dbeeaa73c3312934b38391a` |
| `PA-ASES_R24_任務交接報告.md` | 106793 | `7b361fe44370cecd95534f48bb549690a2d2dc64da4672fd2c1ae91973666c01` |
| `PA-ASES_R24_執行紀錄.md` | 570301 | `e9edb0cf4d2476edffd240042d62f23ed99274823447670dcccbe38541cb7daa` |
| `PA-ASES_AMBP修補_任務交接報告.md` | 135350 | `942648a451d1435aaab93d6fd252409906eb1a249e72513fff10624fe6458a76` |
| `PA-ASES_總體工程執行方案.md` | 108518 | `cc487ab68acb4f1ab29ed6cc84096a87054af22bcbb2d042d88d54e986e22a59` |
| `PA-ASES_EP.md` | 34067 | `edde7ba621c71d52dd0254e5ca20edd56ba20536f890582604c10a01d37bf0ad` |
| `PA-ASES_RB.md` | 94190 | `a5f8f1eb628dc28a5d545f054628d0263f12ed77a2f8cbc41542a61045c5bb4e` |
| `PA-ASES_WI.md` | 19538 | `9fec48badfd321f1cb337717a9de95fe0e1843e532591947d57904150e24c436` |

## 附錄 B｜原生影響集的精確展開

以下直接從 local.4 `acceptance/phase-case-bindings.tsv` 依 REQ 分組列出原始 case IDs（不是裁決，也不是全部硬相依）。每個 A01–08 先由 §2/§4 的 REQ 選擇，再按實際 scope、phase、fixture、shared asset impact 取必要回歸；完整原分母保留，任何其他影響依原表追溯。不因本附錄列有某案便宣告 PASS。

| 原 req 欄 | 原 case 數 | 原 case IDs |
|---|---:|---|
| REQ-001 | 9 | SRC04:T14, SRC05:AC-001, SRC05:T01, SRC05:T22, SRC06:G-UX, SRC06:T-UX, CTRL01:G06, CTRL01:AC16, CTRL01:AC17 |
| REQ-002 | 16 | SRC04:T01, SRC04:T02, SRC04:T03, SRC05:AC-002, SRC05:T02, SRC06:G-INTENT, SRC06:T-TRACE, SRC06:T-REVIEW, CTRL01:PB-G01, CTRL01:PB-G02, CTRL01:PB-G03, CTRL01:G01, CTRL01:AC01, CTRL01:AC02, CTRL01:PB-N01, CTRL01:PB-N02 |
| REQ-003 | 6 | SRC04:T05, SRC05:AC-003, SRC05:T03, SRC06:T-SURFACE, CTRL01:G03, CTRL01:AC03 |
| REQ-004 | 9 | SRC04:T30, SRC05:AC-004, SRC05:G1, SRC05:T04, SRC06:T-ASSET, SRC06:T-RERUN, CTRL01:PB-G08, CTRL01:AC05, CTRL01:PB-N10 |
| REQ-005 | 2 | SRC05:AC-005, SRC05:T05 |
| REQ-006 | 7 | SRC04:T07, SRC05:AC-006, SRC05:G2, SRC05:T06, SRC06:T-E2E, CTRL01:G04, CTRL01:AC07 |
| REQ-007 | 3 | SRC05:AC-007, SRC05:T07, CTRL01:AC13 |
| REQ-008 | 2 | SRC05:AC-008, SRC05:T10 |
| REQ-009 | 2 | SRC05:AC-009, SRC05:T11 |
| REQ-010 | 9 | SRC04:T04, SRC05:AC-010, SRC05:T12, SRC06:G-BASELINE, SRC06:T-WRITER, CTRL01:PB-G07, CTRL01:G02, CTRL01:AC06, CTRL01:PB-N03 |
| REQ-011 | 3 | SRC05:AC-011, SRC05:T13, CTRL01:PB-G09 |
| REQ-012 | 37 | SRC04:T08, SRC04:T09, SRC04:T10, SRC04:T16, SRC04:T17, SRC04:T18, SRC04:T19, SRC04:T20, SRC04:T21, SRC04:T22, SRC04:T23, SRC04:T29, SRC05:AC-012, SRC05:G3, SRC05:G5, SRC05:G8, SRC06:G-INDEPENDENCE, SRC06:G-VERIFY, SRC06:G-EVIDENCE, SRC06:G-RELEASE, SRC06:T-INDEP, SRC06:T-NEG, SRC06:T-SET, SRC06:T-SKIP, SRC06:T-STALE, SRC06:T-EMPTY, SRC06:T-RAW, SRC06:T-JQ, SRC06:T-CI, CTRL01:PB-G10, CTRL01:G05, CTRL01:G10, CTRL01:AC10, CTRL01:AC11, CTRL01:PB-N07, CTRL01:PB-N08, CTRL01:PB-N09 |
| REQ-013 | 9 | SRC04:T25, SRC04:T26, SRC05:AC-013, SRC05:G4, SRC06:G-PROVIDER, SRC06:T-PIN, CTRL01:PB-G05, CTRL01:PB-G06, CTRL01:PB-N04 |
| REQ-014 | 9 | SRC04:T11, SRC04:T12, SRC04:T13, SRC05:AC-014, SRC05:G6, SRC05:T14, SRC06:T-DENY, SRC06:T-Q-RISK, CTRL01:PB-N05 |
| REQ-015 | 11 | SRC04:T15, SRC04:T24, SRC05:AC-015, SRC05:G7, SRC05:T08, SRC05:T09, SRC06:G-RECOVERY, SRC06:T-RECOVERY, CTRL01:AC09, CTRL01:AC12, CTRL01:AC18 |
| REQ-016 | 33 | SRC04:Q01, SRC04:Q02, SRC04:Q03, SRC04:Q04, SRC04:Q05, SRC04:Q06, SRC04:Q07, SRC04:Q08, SRC04:Q09, SRC04:Q10, SRC04:Q11, SRC04:Q12, SRC05:AC-Q01, SRC05:AC-Q02, SRC05:AC-Q03, SRC05:AC-Q04, SRC05:AC-Q05, SRC05:AC-Q06, SRC05:AC-Q07, SRC05:AC-Q08, SRC05:AC-Q09, SRC05:AC-Q10, SRC05:AC-Q11, SRC05:GQ, SRC05:T19, SRC06:G-QUANT, SRC06:G-LIVE, SRC06:T-Q-TIME, SRC06:T-Q-SCI, SRC06:T-Q-IDEM, SRC06:T-Q-RECON, SRC06:T-Q-PAPER, CTRL01:G08 |
| REQ-017 | 32 | SRC04:semantic:S01, SRC04:semantic:S02, SRC04:semantic:S03, SRC04:semantic:S04, SRC04:semantic:S05, SRC04:semantic:S06, SRC04:semantic:S07, SRC04:semantic:S08, SRC04:semantic:S09, SRC04:semantic:S10, SRC04:semantic:S11, SRC04:semantic:S12, SRC05:AC-S01, SRC05:AC-S02, SRC05:AC-S03, SRC05:AC-S04, SRC05:AC-S05, SRC05:AC-S06, SRC05:AC-S07, SRC05:AC-S08, SRC05:AC-S09, SRC05:AC-S10, SRC05:AC-S11, SRC05:GS, SRC05:T20, SRC06:G-SEM, SRC06:T-S-FACT, SRC06:T-S-TIME, SRC06:T-S-INJECT, SRC06:T-S-POLICY, SRC06:T-S-RECEIPT, CTRL01:G09 |
| REQ-018 | 4 | SRC04:T27, SRC04:T28, SRC05:AC-018, CTRL01:G07 |
| REQ-019 | 8 | SRC05:AC-019, SRC05:T15, SRC05:T16, SRC05:T17, SRC06:G-PILOTS, SRC06:T-SOURCE, SRC06:T-LEGACY, SRC06:T-PILOTS |
| REQ-020 | 2 | SRC05:AC-020, SRC05:T21 |
| REQ-021 | 8 | SRC04:T06, SRC05:AC-021, SRC05:G0, SRC05:T18, SRC06:G-HOST, CTRL01:PB-G04, CTRL01:AC04, CTRL01:PB-N06 |
| REQ-022 | 2 | SRC05:AC-022, SRC06:T-ROUTE |
| REQ-023 | 12 | CTRL01:BX01, CTRL01:BX02, CTRL01:BX03, CTRL01:BX04, CTRL01:BX05, CTRL01:BX06, CTRL01:BX07, CTRL01:BX08, CTRL01:BX09, CTRL01:BX10, CTRL01:AC14, CTRL01:AC15 |
| REQ-024 | 1 | AMBP:COMP-REVISE |
| REQ-025 | 1 | CTRL01:AC08 |
| REQ-026 | 50 | SRC04:P0-01, SRC04:P0-02, SRC04:P0-03, SRC04:P0-04, SRC04:P0-05, SRC04:P0-06, SRC04:P0-07, SRC04:P0-08, SRC04:P0-09, SRC04:P0-10, SRC04:P0-11, SRC04:P0-12, SRC04:P0-13, SRC04:P0-14, SRC04:P0-15, SRC04:P0-16, SRC04:P0-17, SRC04:P0-18, SRC04:P0-19, SRC04:P0-20, SRC04:P0-21, SRC04:P0-22, SRC04:P0-23, SRC04:P0-24, SRC04:P0-25, SRC04:P0-26, SRC04:P0-27, SRC04:P0-28, SRC04:P0-29, SRC04:P0-30, SRC04:P0-31, SRC04:P0-32, SRC04:P0-33, SRC04:P0-34, SRC04:P0-35, SRC04:P0-36, SRC04:P0-37, SRC04:P0-38, SRC04:P0-39, SRC04:P0-40, SRC04:P0-41, SRC04:P0-42, SRC04:P0-43, SRC04:P0-44, SRC04:P0-45, SRC04:P0-46, SRC04:P0-47, SRC04:P0-48, SRC04:P0-49, SRC04:P0-50 |
| REQ-027 | 4 | SRC06:G-CROSS, SRC06:G-OPS, SRC06:T-CROSS, SRC06:T-OPS |

合計：291 rows，291 unique case IDs。適用性與 phase 仍以原表為準。


## 12. 策略修正與正式落盤結果（2026-12-08 Owner 指令）

> 本節取代本方案先前把 A01-A08、新版 AMBP、ACTIVE-TARGET 切換延後至 W0 的條款。

- Owner 正式採用並授權：在本次修補內完成必要 AMBP 修補、歷史保留、合法新版啟用、控制文件同步及施工讀取確認。
- 已建立 `PA-ASES_AMBP\revisions\2026.12.08-local.5-step0a`，套用 A01-A08；canonical spec 不變（27 REQ／156 scenarios／291 cases／291 bindings／12 slices）。
- 已更新 `ACTIVE-TARGET.json`，新版為唯一主用；`2026.12.05-local.4` 已移入 `revisions\_archive`，全量備份在 `_backups\PA-ASES_AMBP_pre-2026.12.08-step0a-2001`。
- 已同步施工控制包 r3、GOAL、續工薄 PROMPT；舊 r2.1／GOAL／thin 保留備份。
- 已核驗 manifest 158／158、payload hash、OpenSpec strict、291 exact set；施工讀取路徑見 `控制包 ＋ 薄 PROMPT\START-HERE-2026-12-08.md`。
- 本次仍不啟動 W1-W5 產品施工，不宣告產品 `PRODUCT_QUALIFIED / DELIVERED / CLOSED`。

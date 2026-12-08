# REPAIR-REVIEW · local.3 候選證據補充

本附錄是工程證據，不是規格或 Oracle。兩份 AUDIT 對 local.1。完整歷史 findings／36 單元及相容規格定位保存在 [local.2 處置](PATCH-REVIEW.md)、[audit 行表](audit-rows.tsv)、[歷史規格差量](historical-spec-parity.tsv)、[152 方法保留](methods-source-parity.tsv)。local.2 工具、機械掃描和舊收據只維持其版本敘述。

| 兩報告 finding（各自命名空間） | 對 local.3 實際處置／未閉 |
|---|---|
| A F01、F02、F14；B F01 | 保留原 36 單元、27 REQ 及各原始場景，續補 PoC0 契約、T-E2E 缺 ID、P0 逐 case→scenario/task。 [15 條高風險原意子義](repair-atom-delta.tsv) 綁九源原行＋SHA；這不是完整 required set，也沒有把 7,715 行語法候選全列成要求。 |
| A F03、F07、F13；B F02、F08、F09 | 已有兩入口四 Skill/各 Host 分列照用，補 fde-assure 事前拒收與消費者、權威對帳及一次接續入口；本機真 CLI 有限差量，仍缺必要宿主及 actual enforcement。 |
| A F04、F05、F10；B F04、F05 | 保留時間、ledger、ontology、五平面/L0–8 與 Hermes 延期；補撤單/成交競態、Q3 不等合成、SEM 4 種 fact 與權威 postcondition，先獨立後互通。缺舊 exact bytes 只阻相依裁決，不強求舊 W0。 |
| A F06、F09；B F06、F07 | 補 B2 不依賴產品、薄/全 S06 及 S09/S12 實際退出；十族 RB 分 26 子例含合法非空集合/空結果。formal PB／產品仍未跑、未凍結；不是文件負例代實權。 |
| A F08、F12；B F03、F07 | 沿現成路由及 152 項處置；退役 Hosted Evals 不作依賴，B2 凍結/B4 O2D 五段＋原 12 指標與權重/介入；未達同條件試驗，NOT_MEASURED，不宣稱最優。 |
| A F11、F15；B F01、F08 | 同版派生投影、封包、有效授權記錄與單一可讀回停止點。未達 §6.1 不切主用；兩包只交候選和實際證據。 |

## 執行、獨立反查與接續

- T1：先從指定根讀控制與真基線。預設根外寫入探針 `New-Item` Access denied；使用逐次允許的具體路徑命令，沒有取得永久 grant。baseline 逐檔指紋在 [local.2](baseline-local.2.json)。候選第一輪 CLI 的 `--version` 單參數 splat 出錯，已保留 [原始輸出](baseline-cli-original-attempt.json)，同 pin 改命令參數後 [重驗](codex-local-native-readback.json)。不存在 repo 的原 root query 不視為 Git 故障。
- T2：主控一 Writer；3 個原生子代理各讀內容、可行性、施工驗收，未寫原件／候選。從原抽取器 `T-[A-Z-]+` 拒含數字，定位真正漏列 `SRC06:T-E2E`，不是受保護測試失敗。進一步對 P0 綁全部 50 個原始 cases、RB 子例單變量，核准/資格分離。
- T3：fresh-context reviewer 獨立對候選比原件，重驗 OpenSpec 同 digest，確認真單一 change、12 未勾、50 原始期待。抓到 `DUPLICATE_DELETED` 和 lost-ack 未各自測、PB-N07 非空 set/空結果未獨立及舊 native-readback 易誤認現行；已補 case 分支、追加子例並將舊收據明標歷史，現行以 [Codex Local 輸出](codex-local-native-readback.json) 為準。Reviewer 範圍不是全原意、不是受保護驗收。
- **未關、唯一恢復線**：以九源各自對 read-only locator、`intent-trace` 和 `compound-scan` 做完整 required atom 的原獨立語義閉合；接續非主藍圖候選案例逐義裁決，補其有效設計/相容例外，重新對應所有適用 case/task。既未獲同件 §6.1 總驗證、也無信任根；不能做批准/切換，PB-G02/09/10 未閉。PB/B1 後續可在允許範圍查可復用 trusted runner、真 needed target probes，禁止先 B2/B3。
- T4 限域：讀回正文、附錄及實際 ZIP；候選可恢復，沒有假報完整四 PACK 語義定案。兩種 ZIP 同版拆裝；封包校驗是檔案級而非獨立安全執行。

## local.4 續跑差量 · 2026-12-06

承接上節 local.3 的結果；其動態資格不移植至本版。原 79 檔候選先以既有 manifest 核其未被改動。前回合 local.4 曾只是等位元組複本，未落地的嘗試不列成果；本輪經 Owner 明示 2 小時及狹窄平台 permission 後才寫入隔離版。CANDIDATE ≠ APPROVED_TARGET；一定先 §6.1，不等再次授權，也不略過實際平台權限。

- **R09 實作/測檢**：保留 291 原列、10 RB alias、26 PB 變體及全部舊 expected；[初始 RED](case-routing-initial-red.json) 讀回 114/291 缺 177。主控補逐案先決、操作、具名權威與 stage/scope/必要性及可觀測負例。獨立 Reviewer 對照原件及 291 逐列集合後查到 S08 producer 掛錯、B3/B7 借證、Q10/11/12 的 synthetic/paper 混用、G-LIVE 誤作當期、S12 semantic 觀測及 across-scope、跨族共用模板；主控逐項修路由。新增 50 個個別 P0 觀測與 24 個個別 Q/S 負例；原 ID/expected/status 都未動。B3 九案薄集不等 B4 全範圍，也不抵 B7 資格。
- **R01 等實質修補**：兩位 fresh-context Reviewer 分五份討論 Owner 回合＋研究選段、三份主藍圖原件抽查；另一位獨立查雙 audit、上位 §11/§18、IB。結論已落到 [31 條差量](repair-atom-delta.tsv)、唯一 spec 新 CONT 場景、實際 tasks 與四 PACK。主控修了中文需求入口與使用卡、獨立自結案、真停止再交棒、安全事故與普通 RCA 分流、同件行為資產閉包、Compiler 候選/交接分判、Host 實際限額及研究預登記。Owner 是否先裝全部／是否用薄 Prompt 是歷史探問，不把建議升格為授權；真交易、兩域完整成品都不在本輪。不是全九源的 required set 獨立裁決。
- **去循環與歷史**：上位 CTRL01:L261–266/L284–285 的 PB1 事前 PB freeze、PB4 校準、B2 產品另凍結；沒有自行增加 gate/第二 Owner。CTRL01:L521/L539–542 先在獲准範圍隔離私裝蒐真證據，後獨立取得資格才正式交付同件。缺兩份原件的 expected SHA/相依範圍在 [附件清冊](../governance/attachment-resolution.tsv)；Greenfield 不承擔虛構 legacy closure，但保現行拒絕/回復。
- **實證出口**：[文件與新 route 負例](document-verification.json) 只證設計形態、內容防降級與原生讀回。原件指紋/行數及完整 ZIP 至最終清冊同 digest；解包後再次使用原生 pin 檢驗，證明能重建，不證受保護執行。無獨立 trust/真正 PB/B1 全宿主；true live 不執行，B2/B3–B7 未執行。
- **唯一尚待恢復線**：[BOOTSTRAP-START](../BOOTSTRAP-START.md)；先補 R01 全適用語義閉合。R09 的設計進展是真實，但事前適用性與正式 bytes/expected/Oracle/runner 的保護凍結仍依 PB/B2；必要驗收絕不倒過來用新證據洗掉早期失敗。
**稽核器本身的差量**：[首次](local4-document-preseal-fail.json)／[再讀](local4-document-preseal-recheck-fail.json) 留 raw。二次版本標籤更新把檢查器 baseline 符號錯指 local.4（讀到 291 而非 local.3 114），已將過去版本路徑排除於替換。B7 存在但舊 guard 只接 ASCII 前置空白，漏中文分號；改分隔符識別，保持 B7 必須存在且 mutant 仍須被拒。P0-48 清楚列 P0-24 的程序重啟不可代流程續行。這些是候選設計檢查／其儀器的故障，不是產品測試或正式 Oracle 改動。


## 續輪擴大 R01 反查（不是全九源分母）

- **SRC08／SRC01**：直接讀 SRC08 全部 11 個 Owner turns 與 SRC01 U5（L4043–4060）並核原指紋；歷史方法／工具適配是研究問題、非「不存在」的結論。補 SRC08 L6410/8182 的獨立需求缺漏反例；區分必要工具已准的最小補裝路徑與本輪禁安裝；SRC08 L12111–12117 指定時窗評論未取得，保未測。這輪未重做繁中操作、模型/Hermes/Greenfield 核對。
- **SRC06 §7**：實讀 L253–288 的 Core **29/30** 項（該輪按分工不重開 Core R09；不是本控制包 R09）；反抽 31 T＋15 G 共 46/46 在 cases/links/phase 綁定，狀態一律未執行。具名差額為 12 類原意／委派、CR_OPEN、唯讀凍結投影、既有 CONTRACT_REVIEW 消費、六級聲明、append-only 路由、Ops 受控重部署及主張 ledger。已補 [spec](../openspec/changes/build-private-ase-stack/specs/private-engineering/spec.md) CONT、[架構](../blueprint/03-architecture-contracts.md)、[驗收](../blueprint/04-implementation-verification.md) 與 [領域 Ops](../blueprint/profile-contracts.md)，並保留既有 SRC06 有實質落點及安全限制。既有試驗設計不等真信任或安裝。
- **SRC04 §5／SRC05 §1.1 與兩域 AC**：覆核當時，SRC04 N 列 11/14 已有設計落點；SRC05 含 AC 的 REQ 設計 17/22 可關、42 個產品 AC 中 41 有設計；編制工件 AC-020 缺單 MD 內容。主控補 Work 條件編制、Outcome/milestone/CHG、dossier/穩定 fingerprint、TEST_ENV_ONLY、native 不耐久時薄 checkpoint、private ruleset 缺失的不可自動 promote，以及 O2D 原定單因素比較設計（真量測仍缺）。把 Workflow／Script／Config／三表實際嵌入[單一 UTF-8 全文](../PA-ASES_AMBP_MASTER_單一版.md)；[抽取器](../acceptance/check-transport-projection.py) 單件離線判定與代表性負例，不執行內嵌內容、不是產品 verifier。
- **結果邊界**：依各獨立抽樣落實 48 條可逐字定位的差量，不能將上述已覆蓋分母百分比外推到整個九源或全 291 列獨立語義 PASS。外部時窗研究、逐一科技原證及實際正式宿主仍未驗。無法用已可讀工件取代九源逐義及適用權威裁決。已關歷史等效及 scope 按主契約先裁明，前輪已驗不重做。

## 封包前獨立反查與修補差量 · local.4

- Reviewer 直接就 SRC05 L311–313／L860、CTRL01 L603–612 檢查正式交付倒置。保留 [初始自等待 RED](delivery-boundary-original-red.json)，把 `SRC05:G8`、`CTRL01:G06` 的同一 case 操作拆為 S09 同件隔離驗收／S10 真私交付及收件。`SRC04:T30` 的薄路不需要先有正式收件；`SRC06:G-RELEASE` 保受信裁決而不等交付事實。逐案 expected、case ID 及產品 gate 仍原案；靜態回歸拒四個互借／倒置變異。
- 傳輸 decoder 的 [原始 RED](transport-original-red.json)：原生 task 內同樣有章節編號，舊 checker 將它算成額外頂層節。只排除實際 `BEGIN/END read-only projection` 內文；繼續拒缺節、錯格式、改表、假 release。SRC04 §8.2 實讀 28 個具名路徑，[原差額](change-plan-source-original-red.json) 只有 6 條概略群組，[首次轉錄重驗](change-plan-source-first-green-attempt-red.json) 另外抓到 reason/REQ 錯欄。現 [同權威計畫表](../governance/change-plan.tsv) 逐列保留原處置類型與 gate，說清現有等效、未物化與受保護域；規劃列不得冒稱實物。刪路徑、假信任及重複三個變異均拒。
- 獨立 Reviewer 核 SRC09/SRC10 全 5 個 Owner turns 下的 14 個選型原行；三個 `intent-trace` 定位補到架構/Stack/私有包裝真正裁決，不把問題轉授權。SRC10 回應 L1428 是非互斥設計；`AC-022`／`T-ROUTE` 加 Complex × Product AI 交集。SRC07 L3195／L4383–4386 的三里程碑與合法續行落 `AC-011`；SRC11 L228 為支持，硬 gate 在 SRC05 L855，同答案錯工具、錯參數、漏必要核准各自拒，看真 trajectory，見 [RED](milestone-and-trajectory-original-red.json)。內層 TDD 或 hook 依原件不抵獨立外圈；未擴大產品 scope。
- 同根獨立 PB/B1 探查：Seed `INSTALL-LOCK`、上位 EP/RB/WI 的 bytes 與鎖一致；舊 Git fixture 僅在其原點讀回提交 `90c88dc…` 和還原內容 `alpha`。舊 Work 對另一 root，不適用此目標。Codex Local 2.0.0 已可對同件 spec/design/tasks 重用，不重安裝或重跑舊 Seed。指定根內未找到可指認、已綁定且實證 Maker 不可寫的 PB4 runner/issuer；`PRE_BOOTSTRAP_HOLD` 不改成僅待目標預檢。B1 的真目標宿主和 Git checkpoint/回復不借舊 fixture，B2 不進。
- 以上與早段同載 [來源差量](repair-atom-delta.tsv)，候選 native strict 與 [文件檢查](document-verification.json) 不能外推全語義閉合。上午權限失效後首寫收據真被拒；下午按 Owner 六小時窗口實授相同狹窄 turn permission 才重驗。未重設帳戶或同根因額度。

### 六小時續輪獨立取樣與反向閉合邊界

| 來源 | 有界實際檢查（沿用早輪已有效者） | 仍不能擴張的聲明 |
|---|---|---|
| SRC01／SRC07 | Reviewer 回讀 10 個 Owner turns，共 104 非空正文行、其中 9 屬前次已核 U5，本輪另對 95 行；獨立對照前版同輪 trace/spec/phase，找出選型原話、名稱決定、委派、自結案與必要人類介入的錯位。主控修 [原話／裁決](../governance/intent-trace.tsv)、[子義](../governance/intent-clauses.tsv) 與 T-TRACE、AC02、AC17、T-SOURCE/T-LEGACY/PB-G08。 | 討論中助理說法不等 Owner 准許；全歷史採納及其他段落複合條件未宣稱全證。 |
| SRC09／SRC10 | Reviewer 直接讀 5 turns、60/60 具正文行定位；14 個選型原行沿用，另讀 46 行；修 AC-005 S10、AC-008 S05、ODD 問題與 EP02 決策分判，並保 native REQ-009 實質落點。不升級前版模型/工具偏好、已失時窗評論量或不可見附件為批准。 | 60 行存在不等全部條件拆解；歷史附件相依 HOLD，評論量仍 NOT_MEASURED。 |
| SRC11 | 讀 296 行／7 節；51 筆既有研究摘錄核原句。補原行→既有 case/task 反向：資源、真人等待、origin／能力拒絕、兩次根因、failure dossier。三視角保研究候選，非另三個真人或新 gate。分開非登入確認與宿主不支援，兩者不可自行標 done，均須零新效果。 | 只採 `SUPPORT`，未核廠商當時／現在的產品執行窗口、未啟動本案 Cloud/瀏覽器真帳戶。 |

獨立反查發現四個具名機器場景雖有相近案例但無直連，保 [初始 RED](reverse-branch-original-red.json)。現 68 個有唯一具名 ID 的場景皆可反查：補缺件與否定分判、Chat fallback 不冒已安裝、未量與硬閘失敗不引第二流程、三類施工前缺項 S05 HOLD／零新效果。這是新增的結構＋具體拒絕設計，不把其餘共用 REQ 標籤的行為和全九源語義省略。總 [差量台帳](repair-atom-delta.tsv) 65 條保真原話／SHA／落點；保留未閉的全來源適用裁決及反向語義，不改 §6.1 結論。

## 12 小時 Harness Loop 收斂 · 最終獨立反查

- **規格結構**：`spec.md` 最終 27 REQ／156 scenarios；每個 scenario 恰 1 WHEN/1 THEN，0 個 requirement 前綴錯置；291 cases/291 bindings 一對一，全部 `NOT_EXECUTED`，12 tasks 0 勾。
- **來源**：279/279 Owner 行有 trace；108 條逐字 atoms；問題句 0 個升批准。SRC01/07/08/09/10/11 最終 fresh reviewer 無 residual semantic blocker；SRC04/05/06 最終 fresh reviewer 在 B01–B11/G01–G06 與 B2–B9 範圍無 residual semantic blocker。SRC11 只 SUPPORT，沒有把外部 citation 升成 Owner 授權。
- **已修差量**：scenario 歸屬正規化；REQ-016.PATCH-08/09/10/11 拆出 broker/scoped credential、無 live 授權、引用血緣、CR-05；REQ-014.CONT-04 十一類預設拒絕；REQ-004.CONT-01 定義 VER/100%；event envelope two-fabric、Durable Work 第二狀態機、child-order、T15/T01/T05 路由；JQ 五維、gate crosswalk、Trusted verifier、Maker 測試邊界、五軸、flag≠auth、null=MISSING。
- **仍需外部**：`manifest`/`document-verification` 需由 seal 重算；PB4 未找到可指認、Maker 不可寫的受保護 runner/身份；兩個歷史附件缺件仍 HOLD 其獨有 legacy 語義。這些不是文件語義 PASS，也不是產品 FAIL。

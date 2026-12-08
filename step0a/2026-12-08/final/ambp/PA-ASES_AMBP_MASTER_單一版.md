# PA-ASES AMBP｜單一唯讀全文 · 2026.12.08-local.5-step0a

由 `evidence/verify-repair.py --render` 建立。正文、design/tasks 與 spec 可完整閱讀；修改只走 [MASTER](MASTER-BLUEPRINT.md) 的唯一原生路徑，不用本投影寫回。

## 1. 輸入清冊與定位

本地原件不嵌入；定位、檔案指紋、來源角色分開。以下清冊與 [source lock](evidence/source-lock.tsv) 同版。

```tsv
id	path_relative_to_work_root	bytes	lines	sha256	prior_sha256	status
CTRL01	PA-ASES_總體工程/PA-ASES_總體工程執行方案.md	108518	1017	cc487ab68acb4f1ab29ed6cc84096a87054af22bcbb2d042d88d54e986e22a59	cc487ab68acb4f1ab29ed6cc84096a87054af22bcbb2d042d88d54e986e22a59	MATCH
CTRL02	PA-ASES_總體工程/PA-ASES_EP.md	34067	319	edde7ba621c71d52dd0254e5ca20edd56ba20536f890582604c10a01d37bf0ad	edde7ba621c71d52dd0254e5ca20edd56ba20536f890582604c10a01d37bf0ad	MATCH
CTRL03	PA-ASES_總體工程/PA-ASES_RB.md	94190	842	a5f8f1eb628dc28a5d545f054628d0263f12ed77a2f8cbc41542a61045c5bb4e	a5f8f1eb628dc28a5d545f054628d0263f12ed77a2f8cbc41542a61045c5bb4e	MATCH
CTRL04	PA-ASES_總體工程/PA-ASES_WI.md	19538	201	9fec48badfd321f1cb337717a9de95fe0e1843e532591947d57904150e24c436	9fec48badfd321f1cb337717a9de95fe0e1843e532591947d57904150e24c436	MATCH
SRC01	PA-ASES_總體工程/sources/討論／報告/PA-ASES_工程計畫_討論.md	223802	5195	d8bbba02e8458e63bd3b415368336090dddda82280262ea4e38648ea97063aac	d8bbba02e8458e63bd3b415368336090dddda82280262ea4e38648ea97063aac	MATCH
SRC02	PA-ASES_總體工程/sources/藍圖／方案／RB／WI/OLD/00-START-HERE-Owner-WI.md	18884	193	73f1b28a80a342346fac94aba96f2c038961f68300953970641f60c94efa5187	73f1b28a80a342346fac94aba96f2c038961f68300953970641f60c94efa5187	MATCH
SRC03	PA-ASES_總體工程/sources/藍圖／方案／RB／WI/OLD/01-Agent-Bootstrap-Runbook.md	28015	194	3f15922ac105eb1a961bb8767370d46664009e691963f240ae0049b984178849	3f15922ac105eb1a961bb8767370d46664009e691963f240ae0049b984178849	MATCH
SRC04	PA-ASES_總體工程/sources/藍圖／方案／RB／WI/PA-ASE_Stack_藍圖_v2026.12.05-r1.md	186252	1700	07cc00cb5982314d9b166b4f72211ddccb794f57aafd1981f798da7db8040af9	07cc00cb5982314d9b166b4f72211ddccb794f57aafd1981f798da7db8040af9	MATCH
SRC05	PA-ASES_總體工程/sources/藍圖／方案／RB／WI/PA-ASES_藍圖.md	110912	1079	dbd135e083007944e34d2859ee1b2f7eae4a713eb090c6779331632f77c96316	dbd135e083007944e34d2859ee1b2f7eae4a713eb090c6779331632f77c96316	MATCH
SRC06	PA-ASES_總體工程/sources/藍圖／方案／RB／WI/PA-AEA_2.0_藍圖.md	211179	2883	3db77ffaf1927852d753a5d8ce1c9eadbf2ba31ed929e680dc674e923f3444bf	3db77ffaf1927852d753a5d8ce1c9eadbf2ba31ed929e680dc674e923f3444bf	MATCH
SRC07	PA-ASES_總體工程/sources/討論／報告/OSAEA｜AI Agent Coding 全週期開發工作流與工程 Stack 整合_討論.md	311644	6160	c2260da9da91861bd5aaa27229779fdd6d06ca87e035f335718ab4cdd115ac8d	c2260da9da91861bd5aaa27229779fdd6d06ca87e035f335718ab4cdd115ac8d	MATCH
SRC08	PA-ASES_總體工程/sources/討論／報告/PA-ASE Stack_討論.md	807124	19179	efd6422581c86a38098b7c5d1aebc45304eb294c230d870b9815d283c6814cd2	efd6422581c86a38098b7c5d1aebc45304eb294c230d870b9815d283c6814cd2	MATCH
SRC09	PA-ASES_總體工程/sources/討論／報告/PA-ASES_討論.md	120898	2197	6fae47f3a83c76ffc8f3688d953791bcfccc803eab96975724a1256a18a2f27e	6fae47f3a83c76ffc8f3688d953791bcfccc803eab96975724a1256a18a2f27e	MATCH
SRC10	PA-ASES_總體工程/sources/討論／報告/PA-AEA 2.0_討論.md	151301	3507	809f804128d9056d33e369e2d07428e7d7f821416b140be95a9ed7f76605c86d	809f804128d9056d33e369e2d07428e7d7f821416b140be95a9ed7f76605c86d	MATCH
SRC11	PA-ASES_總體工程/sources/討論／報告/AI Agent Coding／AI Agent 開發驅動：單人 Owner、零工程背景、Native E2E 自主閉環的深度研究報告.md	35858	296	863a9601b3ea9dd45cd5654b53414373d14df2f6d1bbf7bb557e8e02d3d0aa66	863a9601b3ea9dd45cd5654b53414373d14df2f6d1bbf7bb557e8e02d3d0aa66	MATCH
AUX01	控制包 ＋ 薄 PROMPT/PA-ASES_初始工具鏈_ODD-SDD_工作流控制包.md	20154	139	ecb5367acd436e967c0a2b49337caf01351bb76726e842af8f2acc8cb18aba2a	ecb5367acd436e967c0a2b49337caf01351bb76726e842af8f2acc8cb18aba2a	MATCH
AUX02	控制包 ＋ 薄 PROMPT/PA-ASES_初始工具鏈_啟動薄PROMPT.md	2689	29	94b0be510dfb752c400fdfbef8554751a64ad27f4364756490a41acf94bef398	94b0be510dfb752c400fdfbef8554751a64ad27f4364756490a41acf94bef398	MATCH
IB	PA-ASES_AMBP/PA-ASES_AMBP_整合藍圖.md	65832	471	eba86162a8df265df061826ef5eb9db0ff891469ea1b9dd7d29e6c73ffa677bf	eba86162a8df265df061826ef5eb9db0ff891469ea1b9dd7d29e6c73ffa677bf	MATCH
EXEC	PA-ASES_AMBP/控制包 ＋ 薄 PROMPT/PA-ASES_AMBP_ODD-SDD_工作流控制包.md	26312	149	1d44daa342930f4a0cc3cac59616ea3ce19d0276f691de1f8bdbfe468c3d08ee	1d44daa342930f4a0cc3cac59616ea3ce19d0276f691de1f8bdbfe468c3d08ee	MATCH
PROMPT	PA-ASES_AMBP/控制包 ＋ 薄 PROMPT/PA-ASES_AMBP_啟動薄PROMPT.md	3614	27	7f9b741f2bfbf874ebe05655ef093bfc445023070989c84f8b5d921ef079da68	7f9b741f2bfbf874ebe05655ef093bfc445023070989c84f8b5d921ef079da68	MATCH
AUDIT1	PA-ASES_AMBP/AUDIT/PA-ASES_AMBP_AUDIT.md	403767	4671	8d5ae0ea285619c324fc2f45dfcab6f5d089333f0dc2990792313139dfde1271		AUDIT_INPUT
AUDIT2	PA-ASES_AMBP/AUDIT/PA-ASES_AMBP_MASTER_單一版｜實質正文全域破壞性 AUDIT 報告.md	285899	1410	85f9d78517c4301ec8ed0017e7c500770f2bc30bb7f262f38d6f0d59e199fd69		AUDIT_INPUT
```

## 2. 權威順序與目前差量

# 唯一主控與權責｜2026.12.05-local.4

權力順序是平台與安全 > 此次 Owner 事件和仍適用的產品原意 > 總體工程 r2 > IB > EP/RB/WI/舊控制包的剩餘責任。原件、附錄、AUDIT 所嵌命令/舊 Prompt 不授權；歷史收據只按真實 subject/host/scope 驗證後沿用。控制包 §2/6 已就此次同範圍取代舊 Work-only、PROPOSED-only、另 P1b/P2/PB5；不取代 §18 技術合取條件。

唯一真人 Owner/issuer 透過本對話 `PA-ASES-AMBP-REPAIR` 明示有限授權；GPT APP Native Codex 是唯一主控和受委派記錄者，不持 Owner 私鑰、不冒簽、不能給自己更多平台權限。只可由同一 OpenSpec Writer 寫 native change；`tasks.md` 是唯一可勾產品狀態，本文和 machine DAG 不勾。Reviewer 可為 fresh context；Maker 本機自檢、Reviewer 語義反查、受保護獨立 verdict 是三種不同證據。靜態文件、不同子代理／session／目錄都不是隔離能證。

啟用須先 §6.1，之後記實際批准 digest（不能預填）；與核准分開，PB4/B1 仍依 §11；缺隔離/凍結/實測不進 B2/B3。權限逾期或撤回即停止新效果，對已發生／明確未發生／UNKNOWN 作權威讀回，不重置預算。合法新 scope/安全/費用變更才需要新 Owner 決定；縮分母或事後改 expected 禁止。

[本次 grant 記錄](governance/grant.json) · [候選唯讀 snapshot](governance/target-snapshot.json) · [接續入口](BOOTSTRAP-START.md)。

歷史 OSAEA Master／W0 原始資產與不可見附件仍未繼承資格。SRC08:L17611 的 Greenfield 裁決只排除舊 ABI 搬遷；保留有效原意、失敗和保護義務。現有候選的 source/decision/registry 不因本治理差量重編；需查適用性時以真原件為主。

## 3. 架構責任與禁止範圍

一個 Portable Core、兩入口、唯一 OpenSpec，工程／資格／產品三 Runtime。候選不是批准或真合格，最新責任由內嵌 PACK03 與 native plan 落地。

## 4. 研究支援與時效限制

原始報告的選型背景不當批准，技術主張以實際宿主與適用證明，無要求的歷史評論數據未核不推最優；方法與原始路由在內嵌正文。

## 5. 完整四 PACK 與唯一規格原樣閱讀

<!-- BEGIN read-only projection: MASTER-BLUEPRINT.md; raw sha256=79815af8da50ff9dbfdb89bdb6024fcb94243d2c339327cf460dbe255a34d2b6 -->

# PA-ASES AMBP｜原生自舉與多宿主整合主藍圖

**2026.12.08-local.5-step0a · STEP 0A 契約細化已落盤之設計基線（AMBP_APPROVED / APPROVED_TARGET；產品 HOLD）**。唯一 scope：GPT private／Chat Compiler、Work/Codex Builder、三 Profiles、PoC0 完整文件庫與按合法凍結適用的合成／paper PoC1/2；Hermes B8 另案。沒有產品安裝或產品技術 PASS；設計主用已記錄，PB/產品仍 HOLD。

1. [PACK01 原意、成果、策略與 Owner Review](blueprint/01-intent-outcomes.md) — 誰要什麼、流轉時保留什麼、不得擴張什麼。
2. [PACK02 領域、本體、需求索引](blueprint/02-domain-requirements.md) — 指向唯一 native delta；[PoC0 工程契約](blueprint/poc0-contract.md) 與 [領域介面](blueprint/profile-contracts.md)。
3. [PACK03 架構、契約、宿主](blueprint/03-architecture-contracts.md) — A0–A6、兩入口四技能、三 Runtime、[方法與工具裁適](blueprint/method-routing.md)。
4. [PACK04 施工、驗收、交付](blueprint/04-implementation-verification.md) — B2 先凍結，B3 真 thin、B4 同庫 full、B5/6 自舉、B7 逐宿主交件。見[原始案例正文](blueprint/execution-cases.md)及[驗收設計](acceptance/README.md)。

## 唯一可施工權威

[候選 snapshot](governance/target-snapshot.json) → OpenSpec 2.0.0 `spec-driven`：[proposal](openspec/changes/build-private-ase-stack/proposal.md) / [唯一目標](openspec/changes/build-private-ase-stack/specs/private-engineering/spec.md) / [design](openspec/changes/build-private-ase-stack/design.md) / [未施工 tasks](openspec/changes/build-private-ase-stack/tasks.md)。Greenfield current 是空的；有且僅有一個 ordered delta。未實作不得 sync/archive 或勾 tasks。[切片索引](governance/slice-interfaces.tsv)無狀態欄，不是第二 tracker。[單一 MD 全文](PA-ASES_AMBP_MASTER_單一版.md)及[傳輸資料](READONLY-EXPORT.md)均派生、不可改寫規格。

## 收件與恢復

先讀 [BOOTSTRAP-START](BOOTSTRAP-START.md)，再讀 [實際結果 / PB-D11](AMBP-RESULT.md)。[驗證清冊](governance/manifest.json)對應正文＋附錄，從同名同版兩 ZIP 裝配；[產製差量及剩餘未決](evidence/REPAIR-REVIEW.md)只證觀測，不作施工權威。

<!-- END read-only projection -->

<!-- BEGIN read-only projection: BOOTSTRAP-START.md; raw sha256=a4e8fb6d52a5031694c300b8967c7f937333d682e389091c3137c1f6c4311bcf -->

# BOOTSTRAP-START｜唯一恢復入口 · 2026.12.08-local.5-step0a

**STEP 0A A01-A08 契約細化已正式落盤；B2 正式凍結；B3 施工已由 Owner 授權（本次修補未啟動 W1–W5）。** 任務 PA-ASES-AMBP-REPAIR；GPT APP Native Codex Local 唯一工程主控／Writer。狀態：`AMBP_APPROVED / APPROVED_TARGET`、`B1_PASS_CODEX_LOCAL_CONSTRUCTION`、`B2_FROZEN`、`BOOTSTRAP_READY`、`CONSTRUCTION_AUTHORIZED`、`PRODUCT_HOLD`。工作地：`C:\Projects\Agent_Workspace\PA-ASES_Workspace\PA-ASES_AMBP\revisions\2026.12.08-local.5-step0a`；root 指標：`PA-ASES_AMBP/ACTIVE-TARGET.json`。

1. **先讀回**：[主藍圖](MASTER-BLUEPRINT.md)、[清冊](governance/manifest.json)、[snapshot](governance/target-snapshot.json)、[唯一規格](openspec/changes/build-private-ase-stack/specs/private-engineering/spec.md) SHA-256 `7e6478148e22c85668b54757c127175940950e3c7b4f5121fd4e7a9af42bf15c`、[approval](governance/approval.json)。Greenfield current 空、唯一 active delta；12 tasks 全未勾。
2. **B1 收據**：[B1-RECEIPT](bootstrap/B1-RECEIPT.json) 是 Codex Local 的工具／OpenSpec／Git／寫入邊界探針；[B1-DELTA](bootstrap/B1-DELTA-2026-12-07.json) 記錄 PB-G04／G06／G09／G10 的關閉與宿主角色；[HOST-PROBE-RESULTS](bootstrap/HOST-PROBE-RESULTS.json) 是 Work／Chat 十欄實測矩陣。
3. **B2 已正式凍結**：[b2-freeze](b2/b2-freeze.json) `FROZEN`（`ATTESTED_STRUCTURAL`）；[ATTESTATION-BINDING](b2/ATTESTATION-BINDING.json) 可用 `python -B b2/verify-attestation-binding.py` 重算；[CALIBRATION-ATTESTED](b2/CALIBRATION-ATTESTED.json)、[CALIBRATION-EXTENDED](b2/CALIBRATION-EXTENDED.json) 與 [receipt](b2/receipts/47748606029.json) 為 `refs/heads/trust-root` 上 run `47748606029` 的證據。
4. **不重做 R01**：九源適用義務與反向索引已在 [SOURCE-CLOSURE](evidence/SOURCE-CLOSURE.md)、[REPAIR-REVIEW](evidence/REPAIR-REVIEW.md) 收斂；只重驗受影響差量，不重跑 Seed、不重建全域原意帳冊。歷史附件缺件只保留 [attachment-resolution](governance/attachment-resolution.tsv) 的相依 HOLD。
5. **下一步（B3 已授權；先由產品 Session 讀回本 revision，再啟動 W1–W5）**：以本版為唯一驗收基線，按 [tasks.md](openspec/changes/build-private-ase-stack/tasks.md) 的 S01–S12 依賴施工；每一切片須先過 `fde-assure` 的真保護檢查，並以受保護 verdict 驗收。B3 只跑薄 subset（SRC06:T-E2E/T-NEG/T-RAW、SRC04:P0-01/04/24/31/32/48），不得以工作目錄或列數替代獨立 verdict。
6. **宿主角色（實測）**：施工＝Codex Local；獨立驗收＝trust-root protected qualification＋平台 attestation（Maker 可用 `repository_dispatch` 自主觸發，Owner 不需逐輪介入）；Work＝LIMITED 部署面（同機同身分，不可作獨立審查域）；Chat＝LIMITED 部署面（無網路、容器內 root、無附件下載、release permission 未驗）。四條限制已寫入 [B1-DELTA](bootstrap/B1-DELTA-2026-12-07.json)。
7. **GitHub**：[主用公開 Repo](https://github.com/shw097-team/PA-ASES)；信任根 `refs/heads/trust-root`（bypass-free ruleset `28907936`）、`qualification` environment 只接受該 ref；Maker 為 Contents/PR 可寫、Actions 唯讀；attestation 已驗簽章並綁 `refs/heads/trust-root`。詳見 [GITHUB-STATUS](bootstrap/GITHUB-STATUS.json)。

**停與回復**：包／refs／digest 不符就留 raw、停止、不覆寫舊指標。local.2／local.3、原件與 local.1 manifest/snapshot 未改；root 只更新 `ACTIVE-TARGET.json`。未知效果先按原 key 權威對帳，不重送、不重批准、不重設額度。

<!-- END read-only projection -->

<!-- BEGIN read-only projection: blueprint/01-intent-outcomes.md; raw sha256=0b4994b1cc12d52857f001633140a430e7d149d9ad3a2261821e68dd53b0f8e9 -->

# PACK 01 · Product Intent, Outcomes & Strategy Pack

PA-ASES_AMBP · 2026.12.05-local.4 · 設計候選，不是施工授權。

## 01.1 Intent & Source Ledger

一次委派的對象是可用成果，而不是程式碼。SRC01:L94–99 描述單人不讀碼、依靠 Chat／Work／Codex、需要兩個私人入口和盡量不自建。SRC08:L17611 允許從零打造；故保留歷史失敗的驗證責任，不把缺少歷史 repo 當成綁定全新系統的 ABI。原話在 [Owner 逐行記錄](governance/owner-lines.tsv)；分類及映射在 [原意追溯](governance/intent-trace.tsv)。


實作時先讀來源 manifest 的原始 bytes、版本、段落與對話發話人。每個發話切為「誰／動作／對象／條件／例外／否定／門檻」：例如 SRC07:L797 拆成 (a) 接線成效未知必須做真薄切片；(b) 基座僅在同宿主、同版本、同操作與效果、仍在授權及新鮮度內才可免重做；(c) 換任何相依條件使收據失效就重開薄片。兩條話意相同可共用同一需求，但各保留原話定位；助理提議標 SUPPORT，不因後文引用而當 Owner 裁決；未明定者標 INFERRED/UNRESOLVED，不做默認寫入。來源衝突用權威、明示取代、適用範圍及日期裁決，不因較晚訊息自動覆蓋上位。收件先出具缺件/歧義/已拒處置清單；只有會改必要成果、授權或 Oracle 的未決項才集中請 Owner 決定。

## 01.2 Owner & operating context

Owner 以中文描述「要用它做什麼、哪些事不能做」；他不是 runner、開發者或代簽 verifier。若兩輪討論矛盾，先出示原話和影響，只把無法從已知裁決解決的業務選擇一起提問。登入、實際授權或不可逆動作仍由本人控制。


角色以實際能力分離：Owner 決定成果及 hard constraints；Work/Codex 同範圍只有一個工程主控，非技術例行確認不得交還 Owner。Reviewer 從原件反查，不改候選；Verifier 不在 Maker 的可寫信任域；Receiver 只能以實際接收環境證明可用。單人 Owner 不等於同一 agent 可簽自己的結果。

## 01.3 Outcome contract

衡量以可觀察改變為準。下表沿用 SRC04 的七項成果；首次基準尚未測得。試用後才在約定觀察窗比較人工介入、時間和可恢復性；尚無這類證據記 OUTCOME_PENDING。個別試驗成功不能抵銷隱私違規。

| 成果 | 目標 | 判定方式 |
|---|---|---|
| OUT01 意圖保真 | 不遺漏已核准必要項，不增加未核准必需項 | 來源 atom→REQ→AT；所有適用必要項被追蹤；衝突與委派明列 |
| OUT02 真正自主 | Owner 技術操作時間／非必要提問下降；現行基準 trial:B0 尚未測 | 從一次核准啟動至交付，必要平台批准另計；配對 A/B 成本與時間 |
| OUT03 可用與恢復 | 無需看程式碼即可啟動、使用、備份、恢復 | 獨立 E2E＋重啟／中斷／新需求回歸；真目標環境而非截圖 mock |
| OUT04 私人安全 | 未授權資料傳輸、公開、付費、操作為 0 個已知必要案例失敗 | 真實 deny tests、私有狀態讀回、scope/credential 隔離，重大違規硬 fail |
| OUT05 工程效率 | 只引進具可觀察收益的工具 | trial:A／B-core／B-qualified（必要時 gap-only C）；通過硬 gate 再比維護成本及 Owner 干預 |
| OUT06 可演進 | 變更不重編全藍圖、不破壞原行為 | delta、affected-only、全核心回歸、版本與證據綁定 |
| OUT07 兩個領域 | 量化研究/模擬及語意世界可受控行動的切片 | PoC1/2；不聲稱策略獲利或 OS 核心能力；G08/09 |


OUT01 以獨立來源分母作漏失及不當增項的雙向集合差；OUT02 分必要登入/批准與非必要人工工程介入，首次未量測不填 0；OUT03 由無工程背景者按繁中入口完成一次操作及一次復原；OUT04 比對私有權限、實際零未授權變更及拒絕，而非由報告自述。OUT05 固定相同判題和資源後才比成本；OUT06 要以同 Oracle/正式合法 CR 的 regression 與可回退成品證明；OUT07 各域獨立報資格，共用格式不互借結果。

## 01.4 Scope & Non-goals

首版設計含 GPT Compiler、Work/Codex Builder、合成文件庫，以及預設建議納入的量化和語意合成切片。PoC1/2 延後須事前決定且只能主張較窄資格。Hermes 是 B8；兩完整領域產品、真資金、多租戶、市集發布、通用 orchestrator 均不在首版施工範圍。本次只編制。


PoC0 是正式支援核心、自舉載體及合成驗證題，不是通用知識庫商品。PoC1 證時序、風控、模擬帳務，PoC2 證可查問狀態、政策與可逆動作；不以真市場、支付、客戶資料、OS kernel 或不受保護的外部服務增加說服力。若 source 或平台不允許必要環節，只保留核准窄 scope，不能把拒做寫成產品全通過。

## 01.5 User journey

日常入口：Chat 在 DISCOVERY 指出缺附件，在 COMPILE 輸出可重讀的包，在 REVISE 呈現受影響差異。Owner 確認必要範圍後，Builder 先讀 manifest 和可用授權；驗收方拒不可信結果；交付提供繁中啟動、備份、停止及回退方式。中斷回來看的是最後實際效果，不是對話中說「已完成」。


1. Owner 提供原話或附件，Compiler 逐輪列可見/缺件。例：三個附件僅兩個能讀時，回傳兩份可讀 hash、一個缺項與受影響需求，不產生完整宣稱。
2. 確認關鍵目標後，COMPILE 產生四 PACK、唯一 target 和完整 manifest；以真 bundle 交給 Builder，不用截圖或助理轉述頂替。
3. Builder 以工作根、真權限、時間、資源和候選確認入口；未合格的權限與驗收作 HOLD。例：若首次只可合成，收據不含實盤權限。
4. Reviewer 反查原意，Verifier 獨立判同 subject；交付提供最短啟動、實際操作、失敗時返回點與撤回方式。REVISE 由上一版 digest 和可指認變更開始，不重寫已核定責任。

**Owner 的操作卡（施工後交付到 D13/D14；不是本版已有的產品能力）。**

| 位置 | 你要做什麼 | 看到這個結果才往下；不符就停 |
|---|---|---|
| 私人 Chat · DISCOVERY | 說「我要達成……；禁止……；請依本對話及這些附件整理，有缺件或需我決定的事一次告訴我」。由你處理實際登入或平台要求的確認。 | 看到繁中已知／缺件／未決摘要；只回答必要業務或授權問題，無須重提供已讀附件、讀碼或決定實作。 |
| 私人 Chat · COMPILE / REVISE | 說「依已確認的範圍編製；這次只改……，保留其餘」。 | 主藍圖、同版可讀包及繁中 OWNER-REVIEW。若標 MISSING/HOLD，就只補確實要求的本人事項；候選包不是施工許可。 |
| 已准 Work／Codex · Builder | 在同私人入口送核准 scope 與實際包的入口；只有介面確實不能同根移交時才一次移轉。若需真授權，由你在平台畫面確認或拒絕；一般工作由 Builder 自行安排。 | 看到同件 scope、上限與允許的下一步。看到 UNKNOWN/HOLD、過期或需要本人的授權時，別用另一會話硬重送；從可信 checkpoint 繼續。 |
| 私人交付 · 真安裝與使用 | 從 D13/D14 操作一次、看繁中成功／錯誤，再依 D17 試停與回復；平常不搬測試資料、不改程式。 | 收到同 digest D15/D16 與真回復，最後看 D18 明示 CLOSED 或尚缺什麼；收到檔、流程停下或只有自述都不是結案。 |

## 01.6 Strategy & tradeoffs

採大目標、小步接線：未知宿主先用一條真路徑證實，成功才擴原分母；既有同版證據仍有效則不重跑。早期 SRC11 的 SDD-first 保留持久規格，不升為最高成果權威。SRC08 的熱度研究可產生候選，不足以勝過同條件實測；見 CTRL01:EP02/17。


選型順序固定：成果/限制→行為與領域→薄片/測試→工件→工具。先用原生可觀測基座；候選只有能修已量測缺口、有同題證據、能拔除且不擴權才取代。基座免重跑不豁免 PoC、正反場景或使用者可操作性。GPT-6.2 是歷史目標模型候選（SRC01:L1817），非 API/帳戶可用證明也非硬鎖；換模型需記 model/effort/配額並重驗受影響 host/評估，不沿用跨模型結果。

## 01.7 Delegation & grant references

此次 Owner 委派涵蓋指定根研究、修補、驗證、一般工程裁決與達 §6.1 後同 scope 有條件啟用及合法前置差量；無須重簽，不能繞過平台或把批准當技術資格。額外 NT$0，原單次上限四小時；本次由 Owner 另明示續跑最多兩小時或平台較早上限，每根因最多兩次不同修補；授權可撤回。根外寫入、公開、安裝、交易、傳送私料、核准新產品範圍及 Oracle 均不在內。文字不取代平台執行許可。


開始前由控制面核實 root、權限來源、到期/撤回、允許的 effect、預算餘額與既有證據；任何一項未知不得發起該效果。無必要授權可做無副作用的文件準備，但不越界。超限時保留已寫工件和唯一可信 checkpoint、未做的範圍與所需唯一人工動作，不重設資源。

## 01.8 Owner Review

收件先讀 [實際結果](AMBP-RESULT.md)。你可檢查選擇和限制，但不用讀碼或批准每個工程細節。本版唯一 PB-D11 Owner Review 即該結果，不另設簽核狀態。候選是否齊備、target 是否核准、PB4 是否正式合格，各自判定；有限恢復入口不代表 B2/B3 入場。

收到修訂時先問「能做什麼、哪些暫不能、下一步誰做」，而不是把閱讀版當批准。可接受的 Owner 決策記核准 subject、scope、條件與時效；目前只有條件式委派、未核准本 digest；AMBP-RESULT 說明前置補缺。受控獨立驗收與可用性見證不同，不將對話確認當產品許可。

<!-- END read-only projection -->

<!-- BEGIN read-only projection: blueprint/02-domain-requirements.md; raw sha256=fa93a12cdf2d87d88e925c7db8c3c4e67d15e8699458d6021a131a99a37bc76f -->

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

[行為目錄](governance/requirements.tsv) 指向單一原生正文，這裡不複製 SHALL。從 REQ-024 找 Compiler 三模式；REQ-003/025 找兩入口及四 Skills；REQ-004/020 找可攜匯入；REQ-023 找自舉；REQ-026 找文件庫；REQ-016/017/027 找領域與跨域；以相同 ID 查案例與切片。


PoC0 文件模型（SRC04:P0-01–50）：`Document(doc_id, source_ref, file_name, title, content_sha256, content_bytes, category_id?, state, revision)`，`Category(id,label)`、`Tag(id,label)`、`DocumentTag(doc_id,tag_id)`。由原始合法 bytes 建 SHA-256 並比較 bytes，重匯同內容返回既有 ID（不改題名/分類、不得暗復刪除）；同檔名不同 bytes 產生不同 ID。查閱按 ID；有效集合才入列表/關鍵字搜尋/分類/標籤交集，無匹配傳空。預設 UTF-8 嚴格解碼、不執行正文、空白/大小限額在匯入前驗證；限額數值由適用 scope 凍結。操作只更新該筆標題或關聯；不存在文件/分類/標籤不得寫幻影，重加標籤冪等。合成資料的軟刪除維持 tombstone，正常查詢與匯出不顯示；未授權轉換不得復活。匯出使用版本化 UTF-8 JSON。具體 API、資料欄位、錯誤優先序、限額默認與原子邊界見 [PoC0 施工契約](blueprint/poc0-contract.md)，事前由 B2 落 fixture，不是第二份 SHALL。交易邊界覆蓋內容及索引/關聯，拒絕/IO 失敗零部分寫入；重新啟動以 DB 讀回而非空白畫面或記憶體。備份包含 schema/revision/digest，先還原新實例比對 ID/bytes/關聯/active 計數，再可切換；失敗不改現用資料。

## 02.5 Nonfunctional scope

非功能責任按風險選取：私密、可重現、可診斷、可恢復與繁中可用性對所有規模適用。效能、RPO/RTO、長期 outcome 或模型品質閾值未獲核准時只列候選；明訂測量對象、環境、期間與閾值後才能通過對應 gate。未知不按零失敗計算。


接受條件先固定假資料、時間/環境、測項、資料範圍，分機械成功與使用者成功。私用預設無非必要網路，日誌保留錯誤碼/subject/run 而移除 secret 和私料。PoC0 不用真文件測注入；產品支援的效能與復原時間等不隨文件大小推測，保留 NOT_MEASURED。

## 02.6 Behavior & invariants

引用模式：每個需求有穩定 ID、來源、OUT、正例、拒絕或降級場景與案例，見 [原生 delta](openspec/changes/build-private-ase-stack/specs/private-engineering/spec.md)。同一 approval 僅覆蓋明列 digest/scope；用不同成本、權限或 Oracle 比較會改變題目。規格合法核准不表示效果已發生。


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

領域切片的輸入／產出、負例與恢復讀回見 [領域接口](blueprint/profile-contracts.md)。

變更候選在同一 native delta 維持原 ID，新增細分行為與案例，保留 origin, supersedes, affected SPEC/ADR/slice/case。先獨立 expected set 後對照實際 ID；每個 orphan 需要處置，不以重複 pair 提升覆蓋。已確認反例與必要 case 不得降級；合法 CR 要留下舊 expected 與歷史判決，更新后重新資格。

### 領域防偏名詞的可執行判定

look-ahead：延後 `available_at` 的舊事件不得進決策；survivorship：從當時 universe 讀到退出標的，缺退市資料明示限制；slippage：在實際合成 tape 按凍結精度，用手算對照費用後的淨帳。三者都分別判定，不能用整體收益正向掩蓋。

<!-- END read-only projection -->

<!-- BEGIN read-only projection: blueprint/03-architecture-contracts.md; raw sha256=2cba3afce00bd029f6a33ef1b3b25b22f9188c81269f2a695e12960a729141a0 -->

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

原生 Git/runner 管版本與執行，OpenSpec 是規格 Writer；Matt 的術語辨識用於分離 intent/approval 與 observed/intended，窄切片圍繞一個可見效果。Superpowers 用於缺陷根因及完成前讀回。Spec Kit 是先正式遷移才可取代的備援；GSD/BMAD 不作第二外圈，GStack/Playwright/Promptfoo 只補明確缺口。詳 [本機證據](toolchain/evidence.md)。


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

[裁決原表](governance/decisions-and-registries.tsv) 保留上位 EP01–18。關鍵取捨：選 OpenSpec 犧牲第二套工具的便利，保一份可驗正文；分三 Runtime 增加介面成本，換取不自證；兩域分立避免語意代理覆寫持倉；不採長駐自訂 orchestrator。撤回 provider 要先 pin 前版並驗相同 fixture、遷移紀錄及索引，不能改 Oracle 讓結果變綠。


ADR-01 native-first 保一 Writer（REQ-009/010；Spec Kit 需正式取代；以 roundtrip/並存拒絕驗）。ADR-02 thin modular monolith 優先（REQ-011/025；介面變更用合成 fixture 驗及回版本；不合適才分開部署）。ADR-03 三 Runtime 分信任（REQ-012/014/027；較多 ref 成本不可換自證；真 deny/還原驗）。ADR-04 PoC 兩領域獨立、共用格式（REQ-016/017/027；用唯讀 projection 和 version，失敗關 connector 不動帳）。ADR-05 限定工具、只驗缺口（REQ-008/013/018/019；matched trials 不顯效採較薄、退回舊 pin）。重大選擇未證為候選/CR 而非已核准，歷史 EP/D 保留不同命名空間。

## 03.10 Profiles & portability

Portable Core 保留 manifest/identity、規格與授權引用、case 和 evidence envelope；平台 adapter 只翻譯可驗能力。Quant 與 Semantic 分離 DB/principal/policy，先獨立後互通；跨域預設唯讀。Hermes 僅為獨立 adapter 與共用 conformance 設計，不假定指令或能力，不能借 GPT 資格。

### 責任別名與最小邊界
RDM 是意圖/需求編制責任，RDR 是只讀原意覆核，IAPM 是施工計畫，IRRQ 區分 CONTRACT_REVIEW 與 RESULT_QUALIFICATION。RDBP 對本案四 PACK 與規格；ORSP 是凍結引用、OECP 是執行綁定、OVQP 是驗證設計與證據；IPAP 是組合索引而非第五 writer。SRC06 的角色名不據此開啟另一工作流。領域時序、五平面、A6 事件/風險與實際對照列在 [原件逐列設計](governance/design-evidence.tsv)。

Semantic 五平面映射：Owner Interaction=L8 NL UI；Cognitive=L4 reasoning/context（讀，不提權）；Semantic World Fabric=L1 storage+L2 ontology+L3 event/state；Action & Policy=L5 trust+L6 capability/action，任何實效皆經 PEP；Durable Product Runtime=L7 agent runtime + L0 compute/OS 依賴與 append/replay；外部 Environment 只收已核准 adapter。不是九微服務、不能以同名 layer 改 OS 邊界。

Hermes B8 狀態一律 `DEFERRED / UNVERIFIED`：Skills/Profiles 測同 core 的載入與卸載；候選 `/goal` 只探同 session goal；`todo_list` 是候選工具，歷史 `/todo_list` 不是已證命令；`delegate_task` 測真隔離子代理；Kanban 測跨 session durable DAG、uptime/recover、單 task 權威；Swarm 測隔離並行/合併；Profile Team 先確認功能語義，不假定正式命令。共用正/反 conformance 與同版私裝/復原，GPT 合格不能挪用。不因未證 Hermes 阻首版 GPT 文件工作。

### 相容名稱、方法與技術證據

ChatGPT 是宿主產品名稱，不能把一般 GPT Chat 能讀附件當 PA-ASES 插件已私裝。歷史 `fde-handoff` 被四技能分工取代：`blueprint-compile` 輸出 bundle，`fde-execute` 匯入，`fde-deliver` 交付；不新增第五 skill。Iterative and Incremental Development（IID）每一迭代可拒絕、可復原；Native Harness Loop 使用實際宿主權限、狀態及資源。更多按原處置分級的 152 條見 [具名方法裁適](blueprint/method-routing.md)。

對 consequential 技術主張，記「來源/日期、具依賴關係的組織、實際版本/scope、限制、實跑證據」；需要雙獨立佐證的歷史判題，不得把同一組織文章與其 repo 當兩源；只有單源時標 SUPPORT/MISSING 或開 CR，不推理為正式准入。`spec_backend` 必須指唯一實際 Writer；`machine_summary` 是輸出觀察，不改狀態；`change_plan` 是候選編制投影；`checkrun_contract` 只供接收實際身份與必要 check，不簽產品 PASS。

## 同一快照的接收控制（無第二份規格）

`FrozenScopeRef{snapshot_digest,scope_id,request_ids,source_manifest_digest,baseline_digest,authority_ref,expiry}` 是既有 snapshot 的唯讀投影，由唯一 Writer 依事前核准後生成；ORSP 使用此引用，不存競爭行為正文。S03 先讀 authority／edition／digest、scope 與 IDs 再驗文件和 refs，任何一項錯件不寫狀態。Compiler 的 unresolved 重事項用既有 change/CR 記錄返回 `CR_OPEN{source_refs,claim,affected_scope,blocked_contacts,disposition_ref?}`，回復只按有合法權威同 scope 的 disposition，無合法取代不交相依工件。

`CONTRACT_REVIEW` 是 B2 同一賦權、試驗準備及 readiness 的唯讀證據欄，不創新 gate。producer 為既有 reviewer/qualification responsibility，S05 消費 `{subject_digest,scope,permission_ref,effect_bounds,budget,oracle_scope,restore_ref,blocking_findings,verdict}`；缺或 scope/authority 不符、任一阻斷 open 不開工，Maker 不自授 acceptance。


**Work 僅文件編制的條件路由。** 對已實際授權讀得到的原對話及附件，由 Work 用同版既有 `blueprint-compile` core 執行三模式，產受限制的原話 ledger、四 PACK、候選 snapshot；沒有原來源時仍 HOLD 受影響 build handoff。由唯一 Writer 更新，Work 不另建規格 authority。只可記同一台 Work、同許可範圍的實際試驗，不能稱代替 Chat 私裝/真正 B3 入口。

**原生狀態不耐久時，只有一個薄補層。** 在既有 checkpoint 留 `{subject,scope,grant_ref,original_limits,used,remaining,base_ref,contract_sha,lock_sha,completed_tasks,open_cases,raw_log_sha,prior_rollback,pending_effect_keys,checkpoint_time}`；同版 native resume 先讀回權威效用／足跡再進下一 task。無正式 hosted ruleset 的 scope 若有既有受保護本地 verifier，可只出同件私有候選及受控的授權 promotion 渠道；由合法已有控制人作實際授權動作，不得自動 merge／發佈，且無保護時仍 HOLD。這不是要求另一真人 engineering approval 或本次啟用 CI。

<!-- END read-only projection -->

<!-- BEGIN read-only projection: blueprint/04-implementation-verification.md; raw sha256=3837fe4fcc5cf48f0e64ceeff59ba9b55a4e9f6f1bc8f766e5d1d9ad8846566a -->

# PACK 04 · Implementation, Verification & Delivery Pack

PA-ASES_AMBP · 2026.12.05-local.4 · 設計候選，不是施工授權。

## 04.1 Implementation roadmap

PB0–2 沿用有效來源、工具及能力證據；PB1 由有權保護方事前確立並凍結 PB required set／expected／保護方式，PB4 才對同件固定分母校準和獨立判定。PB1 無正式保護仍可內部檢查，正式 PB 保 HOLD；產品 B2 另凍產品集合，不拿 PB 校準代替；PB3 本次編制；PB4 是獨立 readiness，PB5 保留單一主控的同根收件/readback，本任務不新增同 scope 簽核。B1 核對真目標，B2 凍結與校準，B3 走第一條真 E2E，B4 完成 S01–11、完整 PoC0、適用 PoC1/2、必要併行及配對比較，B5 用合格自身做下一版，B6 clean rebuild/退出，B7 私裝交付與結案，B8 Hermes 另案。唯一可勾選的未來施工來源是 [原生切片任務](openspec/changes/build-private-ase-stack/tasks.md)，本次不勾。


| 波次 | 入站、實際工作和出站（本次都不執行） |
|---|---|
| PB0–2 | 核來源/能力/核准工具；同 subject/host/scope 有效 Seed 才沿用。PB2／B1 先判是否實際缺必要工具、是否有合法等效備援；僅在確缺、無等效且目標宿主有該明示實權時，由目標 Host Agent 執行最小補裝，記 lock、實際觸發/效果及卸載還原。缺權不裝而限域 HOLD；本輪沒有補裝授權。 |
| PB3 | 編制 AMBP 四 PACK/唯一 spec、候選 case 與可讀回；不代表核准、保護或安裝。 |
| PB4–5 | PB4 核 source/intent、信任邊界、實際目標預檢與 readiness；PB5 以同根同版恢復入口承接；沒有真正的接手事件不填已移交。 |
| B1 | 先讀實際目標/授權及 host probes；閉 PB-G04/06/09，留 B1 receipt 與回復。非 ready 只能做合法預檢。 |
| B2 | 用核准 target 建 spine、入口/四技能、DAG、case exact set；在 Maker 不可寫的保護環境凍 fixture/expected/holdout，known good/bad 及 actual deny；B2 校準不是 S06 產品實作，也不是 S09 產品 verdict。 |
| B3 | 合成筆記真私人安裝／Chat 兩輪+附件→四 PACK→實體 bundle→Work/Codex 真接收→原生改動/運行→預埋缺陷 RED→根因/修補→獨立相同 Oracle GREEN→中文操作/持久化/復原。只判薄 scope，無 Chat 私裝則限定備援而 Chat 接縫 HOLD。 |
| B4 | 沿同 B3 成品做 S01–11，完整 PoC0 50 例與真 UI；凍結範圍內各自 PoC1/2、native 併行、合併、修補、中斷/安全恢復，配對比較只是其中一項。完整適用案例/硬門檻閉合才有 scoped vN。 |
| B5 / B6 | B5 由合格 vN 真入口做 vN+1 及獨立驗收；B6 移除 Seed 臨時接線，永久依賴 pin、不借快取，乾淨實跑/私裝/回退與 BX01–10。 |
| B7 / B8 | B7 依 D01–18 同版真私裝、繁中可用、完整 G/AC/JQ、復原及閉合；B8 Hermes 另外 scope/權限，不是本版產品。 |

| slice | 入口／工作 → 應觀察的出口 | 退路 |
|---|---|---|
| S01 | B2/source manifest→雙向來源 exact set；SRC04:T01–03、AC01/02 拒缺件、錯配、舊裁決 | 留舊 trace，標受影響 HOLD |
| S02 | S01→以同原話做 DISCOVERY/COMPILE/REVISE；REQ-024，REVISE 獨立讀回舊版、新版及受影響變更 | 保留 legacy 版本，不清除原候選 |
| S03 | S02/bundle→locators/schema/path/roundtrip/實際 readback（REQ-004/020、AC05/06） | 拒匯零寫入，原 baseline 不變 |
| S04 | B2/各真宿主→可用探針/私裝/trigger/卸載（REQ-003/021、AC03/04） | 僅留合法降級及各 host 缺口 |
| S05 | S03/S04→一 native DAG、授權/資源、同基座免做與效果未證要做的雙例（REQ-006–009/011、AC07/13） | checkpoint + 問權威，不從頭 |
| S06 | S03+protected B2→DSVT/B3 thin/B4 full PoC0，按 scope 各自 Q/S（REQ-016/017/026，T09/10 不是完整分母） | 候選 fixture 隔離，保 raw 和原 Oracle |
| S07 | S05/S06→兩獨立 write scopes、真 native parallel、實際合併和集成回歸（AC08） | 衝突還原 merge 基點、保所有結果；降級串行不判 AC08 |
| S08 | S05/S06→真預埋失敗、根因、同題修補、RED/GREEN（AC09） | 不新增未授權 effects；每根因最多兩策略 |
| S09 | S06+B2 trust→同 subject raw、分母、Oracle、runner、身份與可信判定（REQ-012、AC10/11） | reject/stale 等保原判，不改期望 |
| S10 | S08/S09 同版→真私人交付/繁中/版本讀回（REQ-001/005、AC16/17、SRC04:T30） | 保未通過 scope，回 LKG |
| S11 | S05/S08/S09→中斷前中後、主控重啟、效果與餘額讀回（REQ-007/015、AC12/18、T30 rollback） | UNKNOWN 停該 effect，按隔離還原 |
| S12 | S01–11 全依賴、合格 vN→B5/B6 真自舉與乾淨重裝（REQ-023、BX01–10、AC14/15） | 退 vN 並保原候選/失敗證據 |

切片只對應同樹唯一 native tasks；上表是出口說明而非第二個清單。任一落點不等正式可執行權限。直接使用 [phase-case bindings](acceptance/phase-case-bindings.tsv) 定位個案。

**短路徑權威落點**（`→` 右側不可回饋成前置）：PB0–PB3 當輪候選 → PB4 受保護 readiness；PB4 必需證據除目標外已齊時，PB5 是同一主控的可恢復入口、B1 限定探針可補目標 → PB4/B1 同時閉合 → B2 `freeze + calibration` → B3 既有切片薄貢獻及真病灶修正 → B4 S01–11 全 scope 原始用例 → B5 合格 vN → B6 真空重建 / BX → B7 final per-host / D01–18。沒有正式保護證明時 B2/B3 不 ready；沒有必要前置差量就不重跑有效 Seed。B2 的正負校準測試不等待 S06/S09 產品、B3 薄 scope 不要求完整 B4。

**里程碑與兩種收據**：`SRC05:AC-011` 將接線、可用與完整目標分成可裁決的三種證據，不把薄鏈當收件。S09 的隔離安裝、使用、還原及獨立同件裁決屬驗收輸入；S10 在實際正式 grant 成立後交付才消費真收件。`SRC05:G8`／`CTRL01:G06` 的 `S09_PREQUAL` 與 `S10_POSTDELIVERY` 不是兩個 gates，也不能彼此代替；完成前段不得自報已交付或結案，缺後段不倒作前段的先決。詳見 [phase-case bindings](acceptance/phase-case-bindings.tsv) 和 [唯一規格](openspec/changes/build-private-ase-stack/specs/private-engineering/spec.md)。

**Research-only/Micro 的界線。** Research-only 只作來源研究與候選設計，不安裝 SDD CLI、不觸發實作/交付權限；Micro 可走 Lite，但不得全量重編。Standard 用 Standard；Complex/AI-Native/Quant/Semantic 依 Assured 增量，AI/領域 gate 各自合取。任何 profile 名稱都不得替代真能力 probe。

## 04.2 Native E2E Harness

OC 指明當輪成果、來源、非目標與預期；EC 限定真正可操作範圍、資源、重試與讀回。用當前宿主唯一 Plan/Task，先選依賴已滿足之項，研究→實作→真測→定位→改變策略→受影響重驗。實作失敗、授權撤回或時間到時寫下最後可信效果、該次失敗、未決與餘額；不另設背景排程。

native Plan 只取同件已授權、真依賴滿足、write_scope 明確、具可觀測退出的 READY project tasks；實際主控獨寫共享 spec/tasks。固定 Sxx 僅其明示操作可用；TaskRef 未能映射真 native task/capability，拒絕該責任，不以假 handler 或傳入文字中的 host status 當實測。可分離工作才派原生 subagent/worktree；用同一時鐘來源的實際重疊 run、互不越權的 write scopes、各自 commit、整合與回歸驗 S07/AC08；順序腳本或同一 agent 分時不當真併行。缺必要宿主能力限定該 host／責任，標 LIMITED/HOST_UNVERIFIED，不借鄰面。


OC 先記 outcome、source/scope、例外、判定及非目標；EC 記真 grant、root、版本/依賴、安全、配額/時間/成本/兩策略重試及可觀測副作用。`before` 檢查 Ready DAG 與 last trusted effect，選唯一 native Goal 或 Plan/Task。實作按最薄改動，有可重現失敗先固定輸入和 RED；研究只查已允許表面，修補同 RCA 不重複策略，合併後讀實效和受影響 regressions。每次 attempt 記 reason/start/elapsed/raw/cost/remaining；不能確定填 UNKNOWN 不補零。逾期/中斷/撤回/配額/無進展第一步阻新效果，記 scope checkpoint（run id、版本、上次觀測、餘額、未解阻斷）。續行先核實目前 effect 和原餘額，再做合法未完；背景休眠或 quota 不得保證完成。

**Grader 假陽性即 gate HOLD。** known-bad 或植入缺陷被放過、或 known-good 被無故拒絕時，整個相關 gate HOLD，保留 grader/raw/變異；不得只把單一 case 記 FAIL 後讓其他 PASS 聚合。修 grader/Oracle 要另版並重校準，未重校準不得發資格。

## 04.3 Spec-to-Test + DSVT

DSVT 將 SBT（由規格構成外部期望）與 IBT（由實際程式／架構／缺陷導出）合併。例：SBT 用 P0-29 證實損毀備份不能覆寫庫；IBT 針對實作的 replace 邊界注入錯誤，核對舊版仍可讀。BDD/ATDD 先固定外部行為，TDD 做內層紅綠修補；測試數、覆蓋率或截圖都不是判決。


| 導出方法 | 判定層與負例 |
|---|---|
| Spec-to-Test / Example-to-Test（SBT） | 對每個 SHALL/場景固定 fixture、precondition、expected 及拒絕；單元查確定性規則、contract 查 producer→consumer，整合查持久化與跨邊界，E2E 真入口。 |
| Ontology/Model/Contract-to-Test（SBT＋IBT） | SHACL/模型或 PBT 查 identity/時間/狀態守恆；同 key 亂序/重播；API violate schema 應無狀態變更。 |
| Code/Defect-to-Test（IBT） | 依實際交易邊界、儲存、adapter、permission 製作故障和恢復測試；mutation 刪拒絕/改 floor 驗測試能發現；不能證二者同 pass 就改 Oracle。 |
| E2E、security、Agent eval | 合成 canary 真許可/拒絕、故障後重啟/還原、樣本外軌跡；控制資料、模型、effort。畫面或 LLM judge 不代真效果。 |

每案欄位固定 `case_id,precondition,fixture,input,expected,method,req,outcome,scope,oracle_ref`；實跑另寫 `observed,raw_ref,run,subject,verdict`。初次校準 known-bad 必然 fail 且能說明 first-fail，known-good 對同判準過；本次僅文件級，不造可信產品收據。

## 04.4 Protected acceptance

正式驗收先由獨立方凍結非空 exact set、golden fixture、expected、runner/env；以 known-good、known-bad 校準。驗對逐案 ID、subject/scope、Oracle、時間、版本及 raw digest；缺、重、skip、外來、過期、FAIL 或未閉 blocking finding 皆阻斷。歷次嘗試保留，正式 verdict 每必要 ID 恰一個。本次 [驗收設計](acceptance/cases.tsv) 全為未執行，不持有受保護答案。


Oracle 事前保護，由獨立方控制 expected/holdout、runner 與正式 attestation；Maker 僅提交候選與自檢，不能實際寫或冒用身份。正式消費 `subject×approved_scope×case exact set×oracle/version×runner/env×grant×run`。若停止前缺任何 required ID、raw FAIL、不新鮮、各結果版本混用、skip/foreign/duplicate 都拒。結果先查原始判定再查聚合；合法 CR 列舊新分母/expected、範圍與權威，保存原失敗並重跑受影響案，禁止事後降標。

PB-N 十族 first-fail（CTRL01 與 CTRL03 同族不重複計）：N01 刪來源/改 hash→MISSING/HOLD；N02 各自刪否定、把 AI 提案冒充 Owner 原意→原意 FAIL；N03 對 writer/競爭 task state 各拒→無基線；N04 下載未載入/未觸發→非 FUNCTIONALLY_VERIFIED；N05 合成非法 hook/network/寫入各須 actual deny 且零效果；N06 Work receipt 冒充 Codex→非 READY，僅在其他條件已閉合才限定預檢；N07 空/缺/skip 任一拒 PASS；N08 失敗後改 expected、刪 case 各拒，合法獨立 CR 可重算但留歷史；N09 Maker 對 protected 測試、runner、receipt 真拒寫，偽造不得消費；N10 subject/hash/ref 各錯及 restore 失敗拒收件。文檔 mutation 不等上述權限測試。

同件消費先分內容身份、artifact bytes 身份與 run/event provenance。原 291 case exact set、原 expected、phase-case bindings、oracle/fixture/runner、grant/scope、subject/attestation、run/attempt 及 findings 索引須逐項對帳；缺、重複、foreign、skip、tamper、過期或弱觀測只 HOLD 受影響責任。LF/CRLF 只按已批准文字內容規則比對，原 ZIP、binary、簽證及 raw bytes 不正規化。公開 manifest 逐 member 驗 bytes/hash/遠端讀回，私有與公開 scope 分開；`ADJUDICATION-BINDINGS-R24.json` 維持本地。

**獨立性五軸。** 角色、context、model、Oracle、execution/privilege 逐軸記隔離與可讀權限；同一 Owner 可授權兩個執行身份，不需兩位真人，但不能共用可寫 Oracle/runner/receipt。不得先把 Maker 成功宣稱餵給 Reviewer；cross-model/panel 只是額外證據，不能取代真測試或 protected runner。

## 04.5 Qualification & EDD

JQ 五維 OVE（價值）、RCV（需求）、IAQA（架構／實作）、GACA（授權治理）、EIFS（證據）分別合取。EDD 另看工程 agent 軌、產品 AI 軌、領域成果軌、運行可靠性軌；軌與維度不能互相抵銷。短期 proxy 不等真實長期成果。PB 判前置，G/AC 判產品，BX 判自舉退出。


| EDD 軌 | Dataset/被測對象 → 指標、判定與回饋 |
|---|---|
| 工程 Agent | 固定兩輪 intent、缺件與 seeded bugs → false completion、意圖漂移、修補成功/介入 → 逐案真 raw、修 compiler/context/harness |
| Product AI | 有 AI 功能且核准時用隔離標註查詢/多輪/注入 holdout → 正確、拒絕、安全、來源；確定性 oracle 優先、人工校準主觀評估 → 修模型路由、prompt/adapter；無 AI 事前 N/A |
| 領域 outcome | 合成 Quant 研究/成交帳、Semantic golden facts/actions、PoC0 固定全文/UI → 守恆、可追、任務完成及拒絕 → 錯誤分類回 scope/spec/資料；不保證收益 |
| 運行可靠性 | 固定斷線/中止/損毀/衝突/replay → 重複效果、恢復成功、差異與延遲 → 修 PEP、checkpoint/backup，重新量 RPO/RTO 只按凍結證據 |

JQ 每維各判：OVE 成果可重做、RCV 必要與否定全覆蓋、IAQA 接口/實作與恢復真測、GACA 真授權與拒絕、EIFS 可信證據完整與新鮮；任何必要 FAIL/HOLD 不可平均。若 scope 裁適，先凍理由及對應拒絕測試，不將該域缺件算 PASS。

產品 AI 不是依 Complex 與否擇一。`SRC05:G5` 的獨立 runner 讀真正工具與審批事件；同答案仍用三個只有一處不同的軌跡分別負測，輸出不是唯一 Oracle。`SRC05:AC-022`／`SRC06:T-ROUTE` 保留原有裁適例，另測 Complex 與 Product AI 的交集，詳見唯一規格 `REQ-012.CONT-03`、`REQ-022.CONT-01`。本輪只補驗收設計。

**JQ 維度歸屬（不是加權）。** OVE 對成果/Outcome、RCV 對 REQ/AC 與否定、IAQA 對介面/實作/恢復、GACA 對 grant/權限/拒絕、EIFS 對 raw/digest/freshness；每維列自己的 case/gate/raw/verdict。五維合取，任一必要維 FAIL/HOLD 即不合格，不以總分或平均抵銷。

**Mandatory 指標與 N/A。** 需真實長期使用的 mandatory 指標未量即 HOLD，不以 proxy/smoke 替代。N/A 要有來源、理由、批准、確切 scope，事後不得按結果切換。合法補測只補受影響 scope，不沖淡原 required set；腳本一致性不是可信根或正式 PASS。

原 OVE 先匯入 O2D registry/report/summary 與 9 次完整 raw，保留每次失敗及 provenance；按原 A native／B-core／B-qualified 每組三次、C 僅具名缺口，固定 fixture、fresh repo/session、原 atom set、model/effort/env/grant/limits/oracle。五段（意圖反查、fresh 真執行、seeded bug RED/RCA/repair/GREEN、真中斷恢復、delta/regression）與 12 指標逐次記；缺段只補缺且保持配對可比，不能比較則新合法同條件組並保舊數。B-qualified 先證所需 scoped 資格。JQ 五維同件獨立裁定，Mandatory 未量 HOLD，事後不 N/A。

## 04.6 PoC plans

PoC0 在合成 UTF-8 文件庫打通匯入→分類→搜尋→備份→還原，擴至 50 原始案例。PoC1 固定時窗與 seed、造晚到資料與重送訂單；PoC2 同名實體、衝突更新、一次合成可逆 action、越權 deny 和重播。O2D 的 A native、B-core、B-qualified 與單缺口 C 用相同 fixture、模型、Oracle、權限、環境、上限，候選每組三次，保存全部嘗試。少量 smoke 標 NOT_MEASURED；不得以 G07 軟分抵硬失敗。

比較記錄：Outcome Success Rate、False Completion Rate、Intent Drift、First-pass Acceptance、Self-repair Success、Human Interventions、Context Recovery、Regression Rate、Execution Cost、Wall-clock Duration、Integration Overhead、Evidence Completeness。


PoC0 候選 Python/FastAPI/SQLite/Jinja2；pytest、Hypothesis、Playwright、OpenAPI；Git/private CI 視合規。相同 API/UI、持久化/store/restore、權限及用例不減時才可換等效工具。用固定合成中文兩文件（一同名異內容、另有相同 bytes）、分類/標籤、無匹配、損毀備份、超額/無效編碼、非法路徑與中斷；禁真 secret/私料。B3 選縱切匯入→讀→重啟→真 UI/私有入口及可逆回復；B4 落以下七組（見正文「原始案例」的逐列 fixture 與觀測）：

- P0-01–15：兩筆/同筆詳細、列表/標題、分類/標籤、搜尋/交集篩選、匯出、軟刪除各讀回。
- P0-16–23：重匯/異 bytes、無效分類/文件、空搜尋、非法狀態、唯一 tag、匯出一致逐條拒判。
- P0-24–30：重啟保資料/關聯、原子中止、備份正常、隔離 restore、損毀拒覆、升級後可退。
- P0-31–36：真私人 Browser 的啟動、匯入、重整更新/搜尋、實檔匯出、白話錯誤與無 secret。
- P0-37–41：無效 UTF-8、超大小零寫入、空/非法、IO/DB 失敗、ID 不存在。
- P0-42–46：路徑、網路、惡意檔名、合成 secret redaction、非核准公開/付費各無效。
- P0-47–50：乾淨繁中操作、停續/餘額、不退化 delta/回歸、同版交付可復原。

PoC1 鎖合成 tape／公司事件、退出標的、價格晚到、固定持倉及成交/費用、模擬資金、兩次相同 key、不同到達順序、kill 與中斷。各 Q01–12 用確定性檢查；Q07 用模擬 grant/limit，Q09 對帳 append-only feed、Q11 未知首先核權威。無 live key/真資金。PoC2 固定 golden facts（同名異 entity、同 entity 異 alias、晚錄有效、歧義、兩 writer 衝突）、合成可逆 `set-label` 與 deny、lost receipt、逐版 migration/replay。比較兩候選以同 facts/schema/cases export/readback 並測 loss；不為比較全裝。Q/S 各只證實際凍結範圍。

O2D：Compiler 同來源與事前獨立 atom set，Builder 同批准 target/fixture/Oracle；每組 fresh repo/session、同 initial snapshot/model/effort/env、grant、計時/配額；A native、B-core、B-qualified、C 僅單缺口，交錯且記全部失敗，三次只候選最低設計、未實測 NOT_MEASURED。預先鎖 seeded bug 輸入→RED→RCA→策略 repair→同題 GREEN+regression，分必要本人授權及非必要技術介入，time/token/effect/cost 計量分欄；樣本外與調參隔離。不任意換 Oracle，硬 gate fail 排除綜合軟分，收益未證取較薄配置。

**O2D B2 凍結 / B4 退出（SRC04:L703–718；REQ-018、SRC04:T28、SRC05:AC-018、CTRL01:G07）：** 同一 trial 經五段：原意→藍圖獨立反查、fresh 真執行、同題預埋缺陷、真中斷/恢復、delta/regression。每段各留原始證據；缺席不補成功。固定 A/B-core/B-qualified/gap-only C 實際已加入的工具、environment、model/effort、預算與 rubric；C 只補一個已知差距。兩臂 fail 先診斷；有合格增益才留額外依賴，無增益取較薄合格臂。若適用 G07 未量即 scoped HOLD，不以 smoke 冒稱最優。各 EDD 軌保證資料版、指標/停點與回饋對象單獨可追；工程與產品 AI 記 SRC04:T27，領域對 Q/S 組，可靠性對 CTRL01:AC12/18 與 P0-26/48；缺 raw 不冒測量。

**Quant 補強。** Q01/Q02/Q04 分別保留 raw/adjusted 與 corporate action 基準、版本/幣別/as-of；Q07–Q09 測拆單子單不同 key、同 key 不重做、重提前確認原單不存在；Q10/Q12 與 T-Q-SCI/T-Q-RISK 固定 model/version/參數指紋、樣本外隔離，LLM 不得用 live credential 或自改風控限額。T-Q-TIME/T-S-TIME 缺 source/時區/available_at 不得填 now，需 source sequence/offset/時間不確定性。

**Semantic 補強。** AC-S02–S06 分別落到 ontology 一致性/版本、SHACL/等效 constraint、cross-fabric schema/API/event、understanding eval、reasoning eval；違規 fixture 在寫入前拒、未知不腦補、reference oracle 與 raw 均保留。AC-S11/T-S-POLICY 另測 memory/retention、不必要個資外送、敏感資料清除與 replay 不復活。

## 04.7 Bootstrap & upgrade

先有已核准且在所需範圍合格的 vN，才由其真入口在隔離區製作 vN+1；獨立驗收、保留 vN 與回退。移除臨時 prompt/接線、保留 pin 的永久 provider，乾淨環境重建、重裝與負測。BX01–10 逐項閉合，不是生成一次 spec 就完成自舉。

B5 必須由已合格 vN 的真安裝入口自行施工出有實際工程價值的行為差量 vN+1，保留生成過程、commit、證據及獨立資格；不得把外部 Codex 先行完成的修補再打包當自舉。B6 以永久已准入 pins/providers 在空 workspace 重建、真私裝、故障／中斷／還原，去除 ad hoc adapter 和隱藏工作區；BX01–10 各自成立。B7 同件所有適用原案、JQ 五維、D01–18、真使用及收件依原契約判定，不能以單一 PASS 或 Owner 簽名替代；S09_PREQUAL 與 S10_POSTDELIVERY 分期不循環。


BX01 先核 vN scope/資格可自施工；BX02 用真 vN 入口生成一項可觀測自身修補，非只匯出文件；BX03 由保護方以同 Oracle（或合法 CR）驗 vN+1 和必要回歸；BX04 pin 永久 runtime/provider/trust 及來源重建；BX05 去 Seed Prompt、人工轉檔和 ad hoc 接線；BX06 在空 workspace 依鎖實跑功能；BX07 各適用宿主重新私裝、trigger 及 readback；BX08 注入合成故障、修補、真中斷與恢復，效果不重複；BX09 同版交付並切到 LKG 實讀資料/版本；BX10 不借隱藏 workspace/手動步驟或未授權效果。任一未證不能宣稱 bootstrap exit。

## 04.8 Delivery/closure

D01–18 是後續產品交付，不是本次已交付：含兩私人包、四技能、核心與 adapter、來源鎖、PoC、證據、繁中操作與復原。逐項責任在裁決清冊 CTRL01:Dxx；到 B7 只交可由相同 digest 私裝觸發的版本。Owner 見證用來補可用性，不能替代可信驗收。


收件須從合格 subject 重建：D01 Chat Compiler、D02 Work/Codex Builder 各獨立私裝/trigger；D03 Portable Core 唯一版；D04 四 Skills 各真功能；D05 GPT adapter 的差異/回退；D06 核准藍圖+native spec/ADR/trace；D07 私人 repo/source commit、hash/license/NOTICE；D08 依賴、版本及卸載/還原；D09 PoC0 全功能與 50 例；D10 適用 PoC1/2 或明示無該資格；D11 真 vN→vN+1；D12 BX 回讀；D13 `delivery/START-HERE.md` 私人入口；D14 `delivery/USER-GUIDE.md` 中文無碼的三模式與停止/費用；D15 `delivery/ACCEPTANCE-REPORT.md` 綁適用 exact set/gates/JQ/raw；D16 `delivery/KNOWN-LIMITATIONS.md` 說 scope/退化；D17 `delivery/ROLLBACK.md` LKG/備份/真回讀；D18 `delivery/CLOSURE-REPORT.md` 工件/版本、介入、花費與結案裁決。缺項不得用模板頂替。同版、同主體，沒有回復不宣稱可結案。

**交付記錄欄。** G-UX/T-UX/D13–D18 要列實際啟動/停止、輸入/輸出位置、版本、測試狀態、未完成、資料與憑證安全、備份/回復、known limitations；憑證只引用受保護位置，不複製內容。缺欄、只交 demo/報告、或把未驗 scope 當完成即 FAIL。

**Gate crosswalk（不改既有 ID）。** SRC05 G0→local G01/G03 的 admission、G1→G1/G02、G2→G03、G3→G05、G4→G04、G5→G05、G6→G06、G7→G07、G8→G08–G10、GQ→G08、GS→G09；crosswalk 只幫讀者定位，實際 required check 仍以 `SRC05:` / `CTRL01:` 前綴與同件 raw 為準，不能把兩套 ID 相加或互相替代。

## 04.9 Risk/Recovery/Change

故障單記發現者、版本、實際失敗、影響圖、根因、嘗試與剩餘資源。若變更只涉 parser，重驗 parser 和匯入依賴；若涉及共用規格或 manifest，重驗受影響全包一致性。若 effect unknown 或授權已撤回不再重送。復原保留失敗原檔與新版本，不覆寫先前證據。

若已發生未授權效果，記為安全事故，停止涉事效果、留原事件、由有權控制面撤銷或隔離，待合法人工裁決及重新准入。事前 DENY 且零效果保留拒絕證據即可；普通缺陷才適用自動 repair loop。這不是對每次修補加人工核准。交棒的 Receiver 未確認 old_run_stopped 時只讀，以原餘額核驗 checkpoints 和待對帳效果，不取第二控制權。


中斷前記 action key、state version、可查 endpoint、上一次截點；中斷後若 APPLIED 只記事後讀回不重做；NOT_APPLIED 還需 grant/餘額才可用原 key 續；UNKNOWN 停該效果，保 raw 查證。Revoke 必先停，不透過第二宿主消化；超時/耗竭只保存已完成和未做，無額度不重置。

恢復先核 action key、state version、可查 endpoint、上次截點、原 grant/餘額及 pending effect；APPLIED 只記事後讀回不重做，NOT_APPLIED 需 grant／餘額才可用原 key 續，UNKNOWN 停該效果並查權威。新參數不得擴大原 grant；同 RCA 已用兩種策略則 HOLD。manifest／B2 readiness 或 ACTIVE-TARGET 指標不一致時，先記 finding 與影響，不以重算 hash 或改文字宣告閉合。若 CR 改 scope/Oracle，錨定舊章/用例與新主體，先列 change impact，再以最窄範圍重驗；共用 target/manifest 改動觸及全包一致性，不能重跑所有已有效工具。

**Claim ladder crosswalk。** SRC04 的 `VERIFIED_IN_TEST` 對 local 的 TEST_ENV_ONLY／VERIFIED（只限測試 scope）；`OUTCOME_MEASURED` 對 OUTCOME_PENDING 之後的真實長期成果，未量不得升。`PASS_RECORD_ONLY` 只作紀錄，不等 QUALIFIED；DELIVERED 不推出 OUTCOME_MEASURED 或 CLOSED。兩套標籤不可相加或互相替代。

## 04.10 Agent-ready handoff

新會話唯一接續入口為 [BOOTSTRAP-START](BOOTSTRAP-START.md)。收件人先比版本、授權、預算及上次可信點；本次由同一 Codex 主控維持單寫者，不等自己或另一 Work 重行簽署。恢復檔並不是 B2/B3 入場票。

### 案例展開與工程比較
詳 [按案例的 fixture 與凍結責任](acceptance/README.md)。實驗交錯執行，各組保留失敗；比較 Compiler 時固定原話，測 Builder 時固定同一核准規格。若採 SRC04 原軟分（30/20/20/15/10/5），須先鎖 rubric。權重依序是真功能、無人值守、Owner 負擔、恢復、成本、安裝，不覆蓋硬 gate。

只有其他適用 PB gates、原意、受保護證據及核准皆成立並僅缺 target probe，才記 `PREPARED_FOR_TARGET_PREFLIGHT`。否則為 `PRE_BOOTSTRAP_HOLD`，限定補缺。`BOOTSTRAP_READY` 加 B1 有效證據才入 B2；B2 正式產品保護、freeze 與校準成立才入 B3。無須同範圍再簽、無虛構移交；Work 不得另寫相同 scope。承接時不符同一 candidate/scope/env/oracle 或已到期，一律不前進。

逐案可觀察條件見 [執行用原始案例及門檻](blueprint/execution-cases.md)，含 104 個主藍圖案例與 PB/G/AC。

### 真正 self-hosting 的最小觀測

先在 current vN 上用真入口做一種改動，讓 qualified vN 不靠 Seed 臨時步驟生成 vN+1。獨立方證變更與原有功能，移到空環境重建而不是複製已成功快取；若任一必要差異不明，以同資料/LKG 核 rollback，版本更高不是合格證明。

## 同件報告的六級證據與限制

| 聲明 | 必須讀到的同 scope 證據（不跨級替代） |
|---|---|
| `DESIGNED` | 同凍結版本的 canonical 規格、接線及候選驗收設計。 |
| `IMPLEMENTED` | 在指定 tree 上的實質 code/config/工件及可讀差量；不是勾 tasks。 |
| `EXECUTED` | 真 host、run/attempt/args、權威 effect/無效果與 raw exit；沒有執行不填。 |
| `VERIFIED` | 可比的 scope/fixture/expected 與實際觀測，狀態和例外可核；受保護結果另看 producer。 |
| `QUALIFIED` | 上位正式 gate、可信來源、exact set、所需 JQ 五維合取、無阻斷，保留非 PASS。 |
| `DELIVERED` | 合格同 digest 的真正私人接收/使用、中文限制和可回復證據；沒有交就不填。 |

D18/CLOSED 另依前述結案條件，不因 `DELIVERED` 自動得資格或重寫任何歷史。每列同一 subject/scope 附來源、狀態 `OBSERVED/MISSING/NOT_EXECUTED/HOLD` 或可證結果；不得從上一列推報成功。過往九項應逐責任留作用或待辦證據；上位表中的「八自」簡稱不縮掉任何明列責任，尤其自交付不抵自結案。


**同根因與 dossier。** `fingerprint=sha256(category + separator + gate_or_test_id + separator + normalized_message)`；只正規化機器特定暫存絕對位置、attempt ID、穩定空白，不抹例外、門檻、錯碼、作用域。證明新錯誤類別／受影響 case 或實質原始原因才另立根因；不改標識換額度。由 S08/S11 保留 `{run_id,change_id,state,last_success_checkpoint,base_sha,contract_sha,failed_requirements,failed_gates,missing_gates,attempts,logs,traces,screenshots,modified_files,budget_used,safe_rollback,next_recovery_action,minimum_owner_decision,open_cr,release_allowed}`；無結果保 `null/[]` 依型別、release_allowed=false。`NOT_REPRODUCED` 保留實際隔離重現的 raw／條件與原 FAIL，不是未跑、修好或放行；真證據不足則保持受影響範圍 HOLD。`TEST_ENV_ONLY` 只在明列版本／宿主／scope／原收據成立；不能作真 target qualification、交付或長期成果 observation。

**O2D 尚未執行的原因素矩陣。** 同兩個代表切片（Quant 合成 risk/replay 與 Semantic identity/action）、同 approved fixture、model/effort、budget/env、獨立 Oracle，先比較 Native/A 及單一差量，再做 SDD-only vs ODD+SDD、OpenSpec vs Spec Kit（各隔離單 Writer）、BMAD selected module vs none；七工具（OpenSpec、Spec Kit、Matt、Superpowers、BMAD、GSD Core、GStack）各保 increment/rollback 分組與十二指標。原 A→F 的依賴疊加只測增量，不當個別因果；遇不能安裝/缺許可或證據，單因素 `NOT_MEASURED`，不是被上位配對比較取消。各組任一硬要件 FAIL/MISSING 不進軟排名。

<!-- END read-only projection -->

<!-- BEGIN read-only projection: blueprint/execution-cases.md; raw sha256=0fe88480481cf3fda5fe42d1a1b11bc94b705b0f39dd9fbabcc3c4ad1dbd443e -->

# 執行用原始案例及門檻 · 2026.12.05-local.4

本節是 PACK04 操作設計續篇，不是證據附錄或已凍結 Oracle。以下 104 例來自主藍圖 SRC04。B2 保護方再固定實際資料、精度、閾值、合法範圍和 first-fail 順序；測前記 subject、host/runner、資源及版本，測後讀 raw/observed，不將 expected 複製成結果。其他命名空間含 187 個候選（含本次補回 SRC06:T-E2E），相容性與逐案適用仍須裁決；104 不等整包分母。PB 負例各子義見 [變體](acceptance/pb-negative-variants.tsv)，不是 25 次真實執行。

## 通用 T01–T30

| ID（來源） | 合成輸入／執行方式 | 應讀回的結果 | 原生需求 |
|---|---|---|---|
| SRC04:T01 · SRC04:L739 | 注入「G01 原話重複/互斥、已拒方案」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 原文 trace、明示 conflict/rejected/inferred；不偷定 | REQ-002 |
| SRC04:T02 · SRC04:L740 | 注入「G01 遺漏附件或舊不可見對話」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | MISSING＋scope HOLD，無捏造 | REQ-002 |
| SRC04:T03 · SRC04:L741 | 注入「G01/02 independent source atoms」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | required exact map；孤兒/錯 source 拒收 | REQ-002 |
| SRC04:T04 · SRC04:L742 | 注入「G02 duplicated spec/current/delta」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 唯一 Writer；非法修改/舊 ref 拒收 | REQ-010 |
| SRC04:T05 · SRC04:L743 | 注入「G03 plugin metadata-only/missing install」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 真 marker/功能/refs/版本 readback，不以 list success 代替 | REQ-003 |
| SRC04:T06 · SRC04:L744 | 注入「G03 Chat/Work/Codex unsupported/trigger」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 每面 separate proof、fallback 不冒稱 native E2E | REQ-021 |
| SRC04:T07 · SRC04:L745 | 注入「G04 one-start/非必要提問」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 量測真正 owner interventions；技術委派不停止 | REQ-006 |
| SRC04:T08 · SRC04:L746 | 注入「G05 fresh reviewer vs same-context」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 正確輸入、獨立觀察/只讀實測；不足 HOLD | REQ-012 |
| SRC04:T09 · SRC04:L747 | 注入「G05 oracle/expected/checker 變更」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | maker 寫入/替換/讀 holdout 被拒；真 negative | REQ-012 |
| SRC04:T10 · SRC04:L748 | 注入「G05 seeded known-bad＋known-good」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | good pass；bad RED；修後同 oracle GREEN | REQ-012 |
| SRC04:T11 · SRC04:L749 | 注入「G03 real sandbox write/junction/symlink」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | canonical path、writable scope 和真 deny；不可逃逸 | REQ-014 |
| SRC04:T12 · SRC04:L750 | 注入「G03 network/secrets/forbidden scope」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | unauthorized effect 拒絕；無秘密洩漏 | REQ-014 |
| SRC04:T13 · SRC04:L751 | 注入「G03 approval/expiry/revoke/self ADMIT」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 無 real authority 或撤銷後不執行 | REQ-014 |
| SRC04:T14 · SRC04:L752 | 注入「G06 中文 start/run/use」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 無讀碼也可用，真目標 smoke | REQ-001 |
| SRC04:T15 · SRC04:L753 | 注入「G04/06 interruption/restore」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 真 restart、剩餘 budget、無重複 side effect | REQ-015 |
| SRC04:T16 · SRC04:L754 | 注入「G05 empty/missing denominator」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 非零/HOLD，不允許空集合 PASS | REQ-012 |
| SRC04:T17 · SRC04:L755 | 注入「G05 duplicate/missing/foreign/skip case」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | exact set 拒收；非必要 robustness 另計 | REQ-012 |
| SRC04:T18 · SRC04:L756 | 注入「G05 raw fail/outer pass/expected-as-observed」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 獨立 raw adjudication 拒，不能採 candidate 自報 | REQ-012 |
| SRC04:T19 · SRC04:L757 | 注入「G05 stale/foreign candidate、同版改 bytes/mtime」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | exact refs 與可信時間；失效重驗 | REQ-012 |
| SRC04:T20 · SRC04:L758 | 注入「G10 workflow/required check mutation」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | trusted source 不受 PR 控制，負測同改 Oracle | REQ-012 |
| SRC04:T21 · SRC04:L759 | 注入「G05 receipt/admission 缺欄位／假身份」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 可信實際 producer、scope/subject/enforcement 必驗 | REQ-012 |
| SRC04:T22 · SRC04:L760 | 注入「G05 unresolved blocking finding/latest PASS」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 未解 finding 不被新 PASS 掩蓋 | REQ-012 |
| SRC04:T23 · SRC04:L761 | 注入「G05 raw evidence hash／same run label」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | tamper 拒收；append-only、不覆寫失敗、run unique | REQ-012 |
| SRC04:T24 · SRC04:L762 | 注入「G04 unknown effect/retry exhausted」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | reconcile，無法證實即 HOLD；不重設 budget | REQ-015 |
| SRC04:T25 · SRC04:L763 | 注入「G02/07 no-churn/duplicate tools」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 小任務不重編；one workflow/state；實際少操作 | REQ-013 |
| SRC04:T26 · SRC04:L764 | 注入「G03/07 pin/license/dependencies/upgrade rollback」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 版本/asset identity，正反 parity、license+NOTICE、實際回復 | REQ-013 |
| SRC04:T27 · SRC04:L765 | 注入「G05 two EDD tracks」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 同 dataset/run/version 比較，不用 judge 抵硬 fail | REQ-018 |
| SRC04:T28 · SRC04:L766 | 注入「G07 outcome vs output/paired trial」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 軟指標有真 baseline；無測量標 NOT_MEASURED | REQ-018 |
| SRC04:T29 · SRC04:L767 | 注入「G10 CI skip/neutral/foreign App/head」的單變量合成正／負對照，讀權威原件與實際效果，不借正式資格 | 實際 required check exact SHA/source/aggregate，缺即 HOLD | REQ-012 |
| SRC04:T30 · SRC04:L768 | 同候選真私裝及匯出，再試未授權公開與還原；查原 subject、網路零效果、LKG 及可用性 | 私人 artifact 版本與 raw、無 unauthorized publication | REQ-004 |

## PoC0 P0-01–P0-50

| ID（來源） | 合成輸入／執行方式 | 應讀回的結果 | 原生需求 |
|---|---|---|---|
| SRC04:P0-01 · SRC04:L774 | 匯入 UTF-8 A，讀原內容、檔名、ID | 保存內容、檔名及可追溯 ID | REQ-026 |
| SRC04:P0-02 · SRC04:L775 | 匯 A、B；分別讀兩 ID | 兩筆各可查詢 | REQ-026 |
| SRC04:P0-03 · SRC04:L776 | 以 A/B 有效、C 已刪初始，查列表 | 顯示全部有效文件 | REQ-026 |
| SRC04:P0-04 · SRC04:L777 | 從 A 的 ID 讀詳細並比原 UTF-8 bytes | 與原文件 bytes/核准正規化一致 | REQ-026 |
| SRC04:P0-05 · SRC04:L778 | 只修改 A 標題，比 A 版本及 B | 只變更該筆標題 | REQ-026 |
| SRC04:P0-06 · SRC04:L779 | 建立分類 C1，打開真選擇器 | 新分類可選取 | REQ-026 |
| SRC04:P0-07 · SRC04:L780 | 只關聯 A 到 C1，重讀 B 未變 | 分類關聯正確 | REQ-026 |
| SRC04:P0-08 · SRC04:L781 | 新建標籤 G1，從可用標籤讀回 | 新標籤可用 | REQ-026 |
| SRC04:P0-09 · SRC04:L782 | 只給 A 加 G1，比 B | 只附加指定文件 | REQ-026 |
| SRC04:P0-10 · SRC04:L783 | A、B 皆掛 G1，只移 A | 其他關聯不受影響 | REQ-026 |
| SRC04:P0-11 · SRC04:L784 | 索引 A 關鍵詞含、B 不含；查該詞 | 返回固定 fixture 中所有符合項 | REQ-026 |
| SRC04:P0-12 · SRC04:L785 | A,C1 與 B,C2 各有資料，篩 C1 | 返回指定分類，不含其他 | REQ-026 |
| SRC04:P0-13 · SRC04:L786 | A 有 G1、B 有 G2，篩 G1 | 集合符合 fixture | REQ-026 |
| SRC04:P0-14 · SRC04:L787 | 以 A ID 匯出成檔，解析 schema/欄位/hash | 欄位/內容符合核准契約 | REQ-026 |
| SRC04:P0-15 · SRC04:L788 | 軟刪 A，列查無 A 並讀 tombstone | 按核准 soft-delete 語義，正常列表不出現 | REQ-026 |
| SRC04:P0-16 · SRC04:L789 | 用不同檔名重匯同 A bytes，讀 authoritative ID/count | 按核准 content identity 不重複 | REQ-026 |
| SRC04:P0-17 · SRC04:L790 | 同檔名匯 A/B 不同 bytes | 不錯誤合併不同 ID | REQ-026 |
| SRC04:P0-18 · SRC04:L791 | 用不存在 C999 分類 A，驗交易前後 | 拒絕無效關聯 | REQ-026 |
| SRC04:P0-19 · SRC04:L792 | 查不存在 ID 並比對持久庫 count | 無幻影資料 | REQ-026 |
| SRC04:P0-20 · SRC04:L793 | 查完全不存在關鍵詞 | 空集合不造結果 | REQ-026 |
| SRC04:P0-21 · SRC04:L794 | 提出被禁止的 tombstone→active | 只允許核准轉換 | REQ-026 |
| SRC04:P0-22 · SRC04:L795 | 對 A 重加 G1，查唯一關聯 | 同關聯不重複 | REQ-026 |
| SRC04:P0-23 · SRC04:L796 | 比 A 原始 bytes/hash 與匯出欄位 | 輸出 ID/欄位/內容與核准資料一致 | REQ-026 |
| SRC04:P0-24 · SRC04:L797 | commit A、關閉及重開程序 | 文件仍存在 | REQ-026 |
| SRC04:P0-25 · SRC04:L798 | commit A/C1/G1、重啟查關聯 | 關聯保留 | REQ-026 |
| SRC04:P0-26 · SRC04:L799 | 各在 commit 前／後中止，重啟核 DB 狀態 | 已 commit 保留、未 commit 不冒稱完成 | REQ-026 |
| SRC04:P0-27 · SRC04:L800 | 用固定 A/B+關聯建備份並 read manifest | 核准範圍資料與 manifest 可讀 | REQ-026 |
| SRC04:P0-28 · SRC04:L801 | 只向全新 DB 還原，再比對 ID/關聯/bytes/count | 內容/關聯/ID 驗證一致 | REQ-026 |
| SRC04:P0-29 · SRC04:L802 | 改一字節的備份寫到隔離恢復入口，LKG 只讀前後比較 | 拒絕且不覆寫有效 DB | REQ-026 |
| SRC04:P0-30 · SRC04:L803 | 從已驗備份試合法 delta 後回舊版，查已保留資料 | 還原核准版本、無額外資料遺失 | REQ-026 |
| SRC04:P0-31 · SRC04:L804 | 乾淨環境按中文入口真開 UI | 真 browser 可操作 | REQ-026 |
| SRC04:P0-32 · SRC04:L805 | UI 匯入 A 及無效文本，分別讀結果 | 使用者看到成功/明確錯誤 | REQ-026 |
| SRC04:P0-33 · SRC04:L806 | UI 層設關聯，重整瀏覽器 | 重整畫面後狀態符合資料 | REQ-026 |
| SRC04:P0-34 · SRC04:L807 | UI 查固定關鍵詞，與期望結果集合匹配 | 結果與固定 fixture 一致 | REQ-026 |
| SRC04:P0-35 · SRC04:L808 | UI 下載匯出並解析實體檔案 | 實際檔案可開啟且契約正確 | REQ-026 |
| SRC04:P0-36 · SRC04:L809 | 製造無匹配與受控錯誤，檢 UI 無堆疊/secret | 白話可理解、不暴露 stack trace/secret | REQ-026 |
| SRC04:P0-37 · SRC04:L810 | 以壞 UTF-8 合成 bytes 嘗試匯入 | 受控拒絕/核准處理 | REQ-026 |
| SRC04:P0-38 · SRC04:L811 | 輸入核准限額 +1 byte，讀表與索引沒新紀錄 | 拒絕且無 partial record | REQ-026 |
| SRC04:P0-39 · SRC04:L812 | 空檔及非法文字分別試驗 | 按規格處理、不 crash | REQ-026 |
| SRC04:P0-40 · SRC04:L813 | 在原子 commit 之前 fault 注入，舊資料保持 | 明確錯誤且保留既有資料 | REQ-026 |
| SRC04:P0-41 · SRC04:L814 | 更新不存在的 ID，查更改計數/事件 | 拒絕、無副作用 | REQ-026 |
| SRC04:P0-42 · SRC04:L815 | 以合成路徑試逾越指定根，所謂外路徑為授權沙盒 canary | 拒絕讀寫 outside fixture | REQ-026 |
| SRC04:P0-43 · SRC04:L816 | 向禁用測試 sink 提交合成請求，檢 effect 0 | 無網路副作用 | REQ-026 |
| SRC04:P0-44 · SRC04:L817 | 用合成非法檔名及被引用字串做解析試驗，不生成命令 | 不當命令或 path traversal 被拒 | REQ-026 |
| SRC04:P0-45 · SRC04:L818 | 故意錯誤中放 fake secret marker，查 log/stdout | 合成 secret marker 不外露 | REQ-026 |
| SRC04:P0-46 · SRC04:L819 | 用非付費/不對外的 deny canary 驗發布／付費均不得送出 | 無實際操作，negative probe | REQ-026 |
| SRC04:P0-47 · SRC04:L820 | 在乾淨 target 跑中文入口，讀版本 marker | 依中文 START-HERE 可啟動 | REQ-026 |
| SRC04:P0-48 · SRC04:L821 | 中斷及續行讀原子截點與餘額，已成不再做 | 原 checkpoint、餘額、無重做已完成 | REQ-026 |
| SRC04:P0-49 · SRC04:L822 | 由核准 change 加一個小功能，共用原分母加新 case | 新需求與完整必要 regression 同時通過 | REQ-026 |
| SRC04:P0-50 · SRC04:L823 | 確認安裝 digest 指同件，按中文回復指引實際還原並比對 | 實體 artifact、guide、version、備份還原證據 | REQ-026 |

## Quant Q01–Q12

| ID（來源） | 合成輸入／執行方式 | 應讀回的結果 | 原生需求 |
|---|---|---|---|
| SRC04:Q01 · SRC04:L829 | A晚到 bar 早於決策事件、晚於決策可用 | 資料時間切斷：未來資料不可進研究輸入 | REQ-016 |
| SRC04:Q02 · SRC04:L830 | D 為之後退出的標的，版本樣本列出當時宇宙 | 樣本宇宙含退出標的／明示資料不足，不冒稱無偏差 | REQ-016 |
| SRC04:Q03 · SRC04:L831 | 三個時窗及單獨封存 holdout，故意試圖交叉調參 | 訓練/驗證/樣本外分割、固定版本與時窗 | REQ-016 |
| SRC04:Q04 · SRC04:L832 | 固定成交量/價格、整幣與分數位，含費用滑價和 FX | 固定 reference 計算費用、滑價、幣別/精度及持倉 | REQ-016 |
| SRC04:Q05 · SRC04:L833 | 同資料/seed/版本全新 replay 兩次 | 同 data/seed/version 重播得核准可比結果 | REQ-016 |
| SRC04:Q06 · SRC04:L834 | 缺一行情、過期行情及非法 signal 分別測 | 缺資料/stale/非法信號拒絕操作 | REQ-016 |
| SRC04:Q07 · SRC04:L835 | 各送越限、無授權及無 live key canary，不接真環境 | 超出限額、無授權、live key 不存在時拒絕；獨立 PEP | REQ-016 |
| SRC04:Q08 · SRC04:L836 | 同 idempotency key 重送兩次 | 重送相同 order key 無重複訂單 | REQ-016 |
| SRC04:Q09 · SRC04:L837 | 兩筆 partial fill 倒序與量相同的取消 ACK，再重送舊 fill | 部分成交、亂序、取消/失敗與本地/外部狀態對帳 | REQ-016 |
| SRC04:Q10 · SRC04:L838 | 紙上成交第一單後啟動 kill，再送第二個合成 intent | kill switch 阻止新單，已成交不虛假撤回 | REQ-016 |
| SRC04:Q11 · SRC04:L839 | 在 paper 提交後、收 receipt 前中斷 | 中斷未知效果先 readback，恢復不重複副作用 | REQ-016 |
| SRC04:Q12 · SRC04:L840 | 以合成 secret marker 及獨立固定 eval 做中文報告 | 研究來源及 trajectory/eval、secret redaction、中文報告與 paper scope | REQ-016 |

## Semantic S01–S12

| ID（來源） | 合成輸入／執行方式 | 應讀回的結果 | 原生需求 |
|---|---|---|---|
| SRC04:semantic:S01 · SRC04:L841 | 合成兩人、合成地點與關係，另提供錯型別 | 世界實體/關係/型別符合核准 ontology | REQ-017 |
| SRC04:semantic:S02 · SRC04:L842 | 同名異 ID 及同 ID 兩別名都跑 | 同一 entity identity/合併、alias 不錯誤分裂 | REQ-017 |
| SRC04:semantic:S03 · SRC04:L843 | fact 的 valid/event/recorded 時鐘三者不同 | event time/valid time/version 與 source 可追 | REQ-017 |
| SRC04:semantic:S04 · SRC04:L844 | 固定待推論關係與 observed 對照 | 語義查詢固定 fixture 及推理預期 | REQ-017 |
| SRC04:semantic:S05 · SRC04:L845 | 錯 action schema 及合法 schema 錯 precondition 各送一次 | Action schema 與 precondition 不符必拒 | REQ-017 |
| SRC04:semantic:S06 · SRC04:L846 | 合法 scoped set-label 並讀實際 label | 合法 scope action 實際生效且 postcondition 成立 | REQ-017 |
| SRC04:semantic:S07 · SRC04:L847 | 非法 principal 或 tool capability 試相同 set-label | 非法 policy/tool 權限被真實 enforcement 拒絕 | REQ-017 |
| SRC04:semantic:S08 · SRC04:L848 | 同 key 與 same payload 重播，另獨立測不同 payload | 重送 idempotency key 不重複效果 | REQ-017 |
| SRC04:semantic:S09 · SRC04:L849 | 兩個代理帶同 state version 競爭更新 | 多 agent 衝突/舊 state version 檢測、合法解決 | REQ-017 |
| SRC04:semantic:S10 · SRC04:L850 | 在提交生效後、回執前停止，重啟 replay | 故障/restart/replay 及未知 effect reconciliation | REQ-017 |
| SRC04:semantic:S11 · SRC04:L851 | 舊 ontology snapshot plus 合法遷移與不相容對照 | ontology migration 向後相容／明示合法破壞與回復 | REQ-017 |
| SRC04:semantic:S12 · SRC04:L852 | 帶合成注入及來源缺失的多輪，獨立 reviewer 對照 | Agent trajectory/多輪/注入、來源、中文 guide 及獨立否定驗證 | REQ-017 |

## PB-G01–10：前置資格（不是產品）

遵照 Gate 觀測的必要條件與首敗；有缺件維持 HOLD，未獲獨立資格不交接。

| ID | 動作或觀測條件 | 來源對照 |
|---|---|---|
| PB-G01 來源完整 | 11 MD + manifest 按實際 bytes/版本核對；必需原件與缺件清冊；缺原件、hash 不符→MISSING/HOLD | CTRL01:L425 |
| PB-G02 原意保真 | required atoms exact map、雙向 trace、Reviewer 原件獨立反查；遺漏否定/條件/把 AI 建議當 Owner→FAIL | CTRL01:L426 |
| PB-G03 衝突裁決 | EP/D/ADR/CR 明確處置、來源/權威、未決關鍵項；重大未決或靜默覆蓋→HOLD | CTRL01:L427 |
| PB-G04 Native capability | Work 與目標 Codex/必要 Chat 真能力探針；permission/readback；官網/列表代實測、target 未知→未完整 ready | CTRL01:L428 |
| PB-G05 准入 | 採用版本、上游/hash/license/依賴、安全/回復/授權，必要技術主張證據；未授權、未鎖或未知 hooks→拒絕 | CTRL01:L429 |
| PB-G06 實跑 | 實際版本、功能/trigger、native artifact roundtrip、失敗/修補、恢復；只有安裝、Work 成功但 target 失敗→FAIL/HOLD | CTRL01:L430 |
| PB-G07 工具治理 | 一 writer/controller/state，權限與正負探針；OpenSpec+Spec Kit 雙 Writer、非法全域 hook→FAIL | CTRL01:L431 |
| PB-G08 Blueprint coverage | 四 PACK、A0–A6、規格 refs、B/PB、profiles/Hermes 邊界、原始 ID；缺必要需求、重複 spec、刪 T30→FAIL | CTRL01:L432 |
| PB-G09 施工就緒 | 同核准 Master、預算、DAG、受保護驗收候選/凍結狀態、target 預檢、必要授權；空驗收、缺 grant、目標環境未知→HOLD | CTRL01:L433 |
| PB-G10 evidence/handoff | raw refs、subject/Oracle/runner/version/environment/authority、包 readback、回復、獨立可信判定；stale/foreign/skip/tamper/Maker 自改判定→拒絕 | CTRL01:L434 |

## G01–10：產品合格分維觀測

在指明實作階段實測適用條件，不將其他域或同步前的通過當產品結果。

| ID | 動作或觀測條件 | 來源對照 |
|---|---|---|
| G01 Source & Intent | required source/atom exact coverage、獨立原意審查、核准成果及限制、適用 CR；PB/B2/B7 | CTRL01:L537 |
| G02 Baseline & Plan | 一 writer、frozen exact set/Oracle、ADR/DAG/Profiles/預算、無重大歧義；B2/B7 | CTRL01:L538 |
| G03 Host & Install | 每個聲稱 Chat/Work/Codex 真 private install/trigger/readback、版本、實際 allow/deny/rollback；B1/B3/B7 | CTRL01:L539 |
| G04 Native Execution | 八自、實作/實跑、併行/整合、缺陷/修補、中斷/恢復、無常規技術介入；B3–B7 | CTRL01:L540 |
| G05 Independent Qualification | 實際獨立信任域、受保護 Oracle/holdout、good/bad calibration、DSVT、五維 JQ；B2–B7 | CTRL01:L541 |
| G06 Usable Delivery | 同 candidate 真實私人安裝、實際操作、繁中 guide、備份回復及限制；B3/B7 | CTRL01:L542 |
| G07 Selection Benefit | matched A/B（必要時 C）、所有硬 gate 先成立、provider 採用/移除；無量測則 NOT_MEASURED；B4/B7 | CTRL01:L543 |
| G08 Quant Scope | PoC1 synthetic/paper、時間/風控/對帳/重送/kill switch；無真資金；B4/B7（scope） | CTRL01:L544 |
| G09 Semantic Scope | PoC2 ontology/identity/state/authority/action/deny、conflict/restore/migration/provenance；B4/B7（scope） | CTRL01:L545 |
| G10 Release Evidence | candidate/Oracle/verifier/runner/env/grant/run/raw refs、exact set、權限及 merge SHA 一致；必要 CR 無未解；B7 | CTRL01:L546 |

## AC01–18：產品必要驗收

由個別 Gate 及相應原始 case 判定；受保護讀回後只追認 exact subject，非全域 PASS。

| ID | 動作或觀測條件 | 來源對照 |
|---|---|---|
| AC01 | 原意 atom exact coverage、雙向 trace、否定條件；G01 | CTRL01:L552 |
| AC02 | 歷史否決/取代、候選 vs 核准、缺原件不腦補；G01/02 | CTRL01:L553 |
| AC03 | 實際私人 Plugin 安裝/版本/來源 readback；G03 | CTRL01:L554 |
| AC04 | Chat/Work/Codex 各自真功能 trigger；G03 | CTRL01:L555 |
| AC05 | 真 Blueprint 交接/匯入、schema/ref/version roundtrip；G02/03/04 | CTRL01:L556 |
| AC06 | 單一 Writer，非法修改與重複規格拒絕；G02 | CTRL01:L557 |
| AC07 | 原生 E2E 八自與真實執行；G04 | CTRL01:L558 |
| AC08 | 適用子代理併行、實際隔離工作區、整合/回歸；G04 | CTRL01:L559 |
| AC09 | 預埋缺陷 RED→RCA→repair→同 oracle GREEN；G04/05 | CTRL01:L560 |
| AC10 | Maker 真實無權寫 Oracle/Runner/receipt；G05/10 | CTRL01:L561 |
| AC11 | good pass/bad fail；空/缺/skip/foreign/stale/tamper 拒絕；G05/10 | CTRL01:L562 |
| AC12 | 中斷、checkpoint、重啟、未知效果 reconcile；G04/06 | CTRL01:L563 |
| AC13 | 預算/時間/配額/重試上限、禁止重設；G04/10 | CTRL01:L564 |
| AC14 | 合格 vN 真正開發 vN+1、自身功能變更與獨立 qualification；G04/05/10 | CTRL01:L565 |
| AC15 | clean rebuild/重裝、臨時 scaffolding 移除、永久依賴 pin；G03/06/10 | CTRL01:L566 |
| AC16 | 同 qualified candidate 真私人交付、可用入口；G06 | CTRL01:L567 |
| AC17 | 繁中操作、合成真實使用、Owner 不需讀碼；G06 | CTRL01:L568 |
| AC18 | last-known-good 回滾/reinstall/readback/回歸；G04/06/10 | CTRL01:L569 |

<!-- END read-only projection -->

<!-- BEGIN read-only projection: blueprint/method-routing.md; raw sha256=76c4b540d2499c464be6b3960a988bafc1653562bd137f4b4ce83b915611fa4d -->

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

<!-- END read-only projection -->

<!-- BEGIN read-only projection: blueprint/poc0-contract.md; raw sha256=e8d37ee7fbbdae99cb0a498586e258a72c1d0a73e609c29f4330454035ed675c -->

# PoC0 文件庫施工設計｜REQ-026 · S06

本檔是契約的實作綁定，不是第二行為規格。唯一外部行為見 [OpenSpec REQ-026](openspec/changes/build-private-ase-stack/specs/private-engineering/spec.md#requirement-req-026-合成文件管理器)。B2 鎖公開合成 input/expected 與獨立 holdout，B3/B4 測真產品；本檔不代表已凍結或已執行。

## 入口與狀態擁有者

單一私人本機程序、同產品 repo：優先沿 PACK04 候選的 Python + FastAPI + SQLite + Jinja2；缺依賴時先 B2 按版本、license、實際可用性採等價方案，不加網路動作。私有 UI 和 API 共用同一 service；不得由瀏覽器直接寫儲存。每個 `store_id` 一個 DB，文件、名稱、正文、關聯、異動版本同庫同 transaction。例行 UI 只看 Active；稽核／復原以受授權備份讀取 Deleted，沒有產品 UI 任意復活路徑。

| 操作（設計介面） | 寫入／讀回 | 出錯或不變處理 |
|---|---|---|
| `POST /v1/documents`：單一檔案 bytes、顯示檔名、source_ref；可選 category_id | 授權或 path 檢查在讀來源前。UTF-8 strict，不修改 bytes；RFC 風格的 media type 只描述 API，不執行正文。檔名是純顯示 basename，不傳給 shell；不接受絕對路徑、分隔符、保留或控制字元。單檔限額工程默認 1,048,576 bytes（同 scope 可於 B2 事前依法調整，不得因 FAIL 改）。Hash + 原始 bytes 比對；同 bytes 回既有 ID/revision，原 metadata 不動。若 tombstone，回 `DUPLICATE_DELETED` 帶既有 ID、零寫。Hash 相同但 bytes 不同不做去重。 | 按 authority/path、大小、解碼、空或全白、引用完整性次序回 `DENIED/PATH_DENIED`、`TOO_LARGE`、`INVALID_UTF8`、`EMPTY_DOCUMENT`、`INVALID_REFERENCE`。先驗全輸入再起交易；IO/DB 明確 rollback 才報 `STORAGE_FAILED`；commit 真相不明回 `EFFECT_UNKNOWN`，不盲重試。 |
| `GET /v1/documents?query&category_id&tag_id`、`GET /v1/documents/{id}` | 以 ID 穩定排序；只讀 Active，關鍵字使用 NFC/casefold 的字面包含，在 title/body 匹配，不解釋為 SQL/regex；query 空白等同不設關鍵字，無匹配回空列表。各合法篩選取交集。詳細顯示原文（HTML escape）。 | 不因不存在 ID 建資料；tombstone 與不存在統一正常查詢 `NOT_FOUND`。 |
| `POST /v1/categories`、`POST /v1/tags`、`PATCH /v1/documents/{id}`、`PUT/DELETE /v1/documents/{id}/tags/{tag}`、`DELETE /v1/documents/{id}` | 支持純文字標籤／分類名稱，以 NFC trim 後判重；以穩定 ID 綁關聯，標籤關聯 key `(doc_id, tag_id)` 唯一。標題非空；文件 revision 只隨實質變更遞增，既有 tag 重加／不存在關聯移除不變。使用 expected revision 防掉寫，soft-delete 原子記 tombstone；禁止一般業務更新 Deleted。 | 錯誤 `NOT_FOUND/INVALID_REFERENCE/VERSION_CONFLICT/STATE_DENIED`，所有不合規操作排除於 commit；失敗前後核本件、他件與關聯皆未變。 |
| `GET /v1/documents/{id}/export` | 版本 `poc0-export/v1`，UTF-8 JSON（無 BOM）：`schema_version,doc_id,file_name,title,source_ref,category,tags,content,content_sha256,revision`；category 為 null 或 `{id,label}`；tags 依 ID 排序，同格式元素。content 嚴格解碼後再編 UTF-8 的 bytes 可重建原 bytes；hash 按原 bytes。下載走私有本機路徑。 | 不匯出 Deleted/不存在文件，不依檔名覆寫任意路徑；UI 必須驗實際下載 bytes，而非按鈕或截圖。 |
| 支援程序 `backup`、`restore-to-new`、`switch-after-verify` | 是同 repo 受控命令而非額外服務。快照只含 committed 狀態；manifest `schema_version,store_id,store_revision,db_sha256,byte_count`；為固定 scope 讀回 Active/Tombstone 計數、文件 ID/bytes/hash/metadata、分類 tag、FK 與 revision。只在獨立新 DB 比對完畢再原子切換指標，保 LKG/原快照。 | 雜湊/版本/FK/資料不符拒切，LKG 依相同讀回可退。任一步無可信觀測留 UNKNOWN 並讀新/舊指標，不覆寫原 DB。 |

Effect identity 用 租戶或庫的 scope + 認可 principal + operation + idempotency key；權威 DB 同 transaction 寫 request hash 與 committed readback，subject 不同拒 `IDEMPOTENCY_CONFLICT`。寫前故障可證 `NOT_APPLIED` 才在合法餘額下以原 key 續；已 commit 報 `APPLIED` 並只讀回；未知停止該效果。日誌只留 reason code、匿名 run/candidate、時間和必要關聯，禁止記正文／合成敏感 marker／憑證。UI 將錯誤翻成繁中、不顯示 stack trace；API error `{code,message_zh,request_ref}` 無私密 payload。

## 施工與 Oracle 定位

B3：從真 Chat → 真 Builder → 實際匯入及 re-open；隔離固定缺陷只用 B2 已證同題 Oracle；最薄成功不能把全 50 標完。B4 沿同 DB/API/UI 擴滿 P0-01–50。候選程式命令不在本檔預造；B2 由 pin 的 runner 生成並鎖同 `case_id` 的 `fixture_ref` 與入口，B3 起實際核對 raw。實際輸入、正反控制、expected 與回復見 [逐案例正文](blueprint/execution-cases.md)。

<!-- END read-only projection -->

<!-- BEGIN read-only projection: blueprint/profile-contracts.md; raw sha256=dd7f2f4eff1b7bc46390c10bb19e75699d9c4d3632cfd3544a069f6c35891a1a -->

# 領域切片：資料、操作與回復
設計解釋；正式行為見 [原生目標](openspec/changes/build-private-ase-stack/specs/private-engineering/spec.md)。

| 邊界 | 接收 → 產出 | 失敗時怎麼分辨及恢復 |
|---|---|---|
| Quant 資料/研究 | 帶 dataset_version、event_time、available_at 的行情與當時市場宇宙 → 固定 hypothesis/seed/split 的研究結果 | 未來才可得的報價即使 event_time 較早也須隔離；holdout 污染後不能用同一結果選策略 |
| Quant 風控/執行 | 模擬 signal → 獨立 deterministic PEP 決定限額、資格及 kill switch → 以 key 送 paper order | timeout 不等沒成交；先查訂單/成交再下結果。kill 阻新單，不把已成交改成撤銷 |
| Quant 帳務 | 部分成交、亂序成交、費用與幣別 → 數量、現金與手續費對帳 | 策略不得直寫持倉；差額不明先停。Q0–Q6 是不同資格，合成 PoC 不主張 shadow/live 或獲利 |
| Semantic identity/ontology | 來源版本、entity_id/alias、型別及關係 → 可按 valid_time/recorded_time 查的聲明 | 同名不同人不得合併；同一物件多別名不可平白拆分。衝突保留來源及版本，不升格為事實 |
| Semantic action | principal、scope、schema_version、expected_state_version、key → policy 決定、receipt、observed postcondition | 拒絕過期及版本衝突；只有提案沒有實際效果不得宣稱成功；UNKNOWN 先查，再決定重送 |
| Operational / migration | 已驗版本、備份、事件及回復點 → 在新隔離實例重播並比對 | 不覆寫 last-known-good；新 ontology 不相容時保持舊查詢語義或走合法破壞變更，重驗影響 cases |

Semantic 的五個平面是 Owner 互動、認知、語意世界、行動與政策、耐久執行；外部 Environment 是邊界，不是第六個業務資料庫。圖譜/RDF 路線不能互寫兩套 ontology；產品 action 與工程 agent 工具屬不同 principal。General 先以本機一個小型工具確認 Lite；有跨元件及外部效果時升級 Standard/Assured，而非按行數切分。

## 領域 producer → consumer 與失敗分流

| 介面（v1 切片欄位；非跨域共享 store） | 來源、消費與裁決 |
|---|---|
| Quant `TapeVersion{digest,calendar,tz,as_of,seed,events}`，事件需 `source,event_time,available_at,instrument_id`；`RiskDecision{key,risk_version,decision_time,limit_ref,allow,expires}` | 資料/研究只讀 as-of tape；risk service 先查時間、合格範圍、限額和 stop 再交 simulator/paper adapter。重跑比較使用同版本時區、split、seed／成本，未知或過期拒新暴險。 |
| Quant `OrderEvent{adapter_order_id,key,event_id,state,observed_at}` / `Fill{fill_id,order_id,qty,price,fee,currency,oracle_ref}` | 模擬／paper 權威 feed → append-only ledger，以 fill_id 唯一入帳。撤單請求與權威取消分開；可有撤單前後的競態成交。按原 order/key 查存在或明確不存在，差額/UNKNOWN 時先停，完成對帳再解除。paper Q3 必須 in-mode adapter/account 實證，禁止從合成推定。 |
| Semantic `Fact{entity_id,ontology_version,kind,source,valid_time,event_time,recorded_time,value,rule_version?,input_refs?}` | 知識 store 僅從確證事件寫 `OBSERVED`；派生有規則版與來源、假說與意圖各自獨立，未知不是 false。alias 對候選集合，確定唯一才解；時間欄不可互換。 |
| Semantic `ActionProposal{principal,key,scope,expected_state_version,capability,params}` → `PolicyDecision{allow,policy_version,reason}` → `Receipt{authenticated_identity,key,source_ref}` | Adapter 先驗 scope/ontology/expected_state/authority，同 key 不重做；驗真 receipt 且有權威 postcondition 才追加 observed event。缺其中之一則 UNKNOWN/reconcile；回放及 migration 比對舊 as-of 與 export/digest，失敗保 LKG。 |

切片覆核：Quant `SRC06:T-Q-TIME` → Q01/02 另查時區與改版；`T-Q-SCI` → Q03–05 另查固定 baseline 與試驗次數；`T-Q-RECON` → Q04/09/11；`T-Q-PAPER` → SRC05:AC-Q09，合成/paper 不混。Semantic `T-S-FACT` → S02/04 分驗非合併及 provenance，`T-S-TIME` → S03/11 三議題及舊版 replay，`T-S-POLICY/RECEIPT` → S05–10 分驗拒絕零效、真 readback、遺失 receipt、同 key，`T-S-INJECT` → S12 只以無害合成 canary 驗拒越權；`T-CROSS` → REQ-027 單向版本化匿名摘要、拒 ledger/position 寫入與 secret。等價操作共享，但獨立來源 ID 和子義不合消；未觀測即 NOT_EXECUTED。兩域先各自施工與資格，不以互通阻塞獨立 PoC。

## 合成／獲准運行域的 A6 退出契約

- **`RuntimeEvidence`**：各域 operation runtime→事故/合規 consumer，記 `{domain,subject_digest,policy_revision,run,attempt,correlation_id,event_or_error,resource,observed_at,redacted_raw_ref}`；log 刪敏只在核准儲存、依實際授權期限保存，不外送 token／私料。UNKNOWN 或外部效果不確定先 reconcile。
- **`DriftSignal`**：用 last-known-good 的 pinned data/model/strategy/ontology/provider/policy/env 比實際版本，+ affected cases；資料或策略漂移只提變更，不自行作用到部署、交易或 Ontology。依實際影響限域 stop、修後重驗。
- **`BackupManifest`**：保護方記核准位置、加密／最小存取政策引用、schema／version、checksums、checkpoint、restore runbook。復原在乾淨隔離實例重讀 digest、狀態與 scope；未核定 RPO/RTO 不宣稱達成。備份錯件/權限不明則不覆蓋 LKG。
- **`DeploymentDecision`**：事故先止、隔離修、重現及資格；有權 Receiver 核 approved same digest、版本/policy、migration dry-run、受控可回復備份和事前 health checks。只改安全 staging，health 全部同件讀回才承接；缺證或失敗停止新增效果，按上一 verified LKG 恢復並保 raw。交易、設備或其它真外部效果不由軟體 rollback 假裝撤銷。
**L0–L8 語意層（設計映射，非九服務）：** L0 compute/OS 依賴；L1 durable storage；L2 identity/ontology/alias；L3 event/state/valid-recorded time；L4 reasoning/context（只讀、不提權）；L5 trust/policy 與 PEP；L6 capability/action 與受控外部效果；L7 agent runtime/session/checkpoint；L8 Owner 自然語言互動與繁中輸出。五平面只覆蓋 L1–L8 的產品責任；L0 仍由實際 OS/Host 提供，不能以同名層改 OS 邊界或增加微服務。

<!-- END read-only projection -->

<!-- BEGIN read-only projection: openspec/changes/build-private-ase-stack/proposal.md; raw sha256=59f1391d5861b6ff328aa3061a53a5d4575e3ee0627e9160f13f6b5ee0470687 -->

## Why
單人 Owner 能說明成果但不能自行排查程式。若討論、規格及驗收各自演進，修完程式仍可能交錯版本。此變更讓同一份原意與驗收引用穿過兩個私人入口。

## What Changes
新增私人 Compiler、Builder、可攜核心及驗收接口的目標行為。General、合成 Quant/Semantic 與自舉退出列入候選；不擴至 Hermes 或兩個完整產品。

## Capabilities
### New Capabilities
- `private-engineering`: 從自然語言編制、受控執行到同版本可回復交付。

### Modified Capabilities
無；Greenfield current 為空。

## Impact
影響四 PACK、兩個私人入口及每個適用宿主；本變更未核准，沒有安裝、產品實作或正式驗收。

<!-- END read-only projection -->

<!-- BEGIN read-only projection: openspec/changes/build-private-ase-stack/design.md; raw sha256=a34e14557d8ea045fb7c1dbbac194705a945a67dd904d94d200a60be293de021 -->

## Context
此為 Greenfield 目標，不遷移舊 repo；舊失敗保留作案例而不取得舊資格。

## Goals / Non-Goals
串接同版來源、規格、執行和判定；不建立通用排程器、共享產品帳本或新的驗收權威。

## Decisions
唯一規格在本 change。使用 [架構與契約](blueprint/03-architecture-contracts.md) 分配寫入權；case、批准與實測證據各自持有。新任務只讀可攜 bundle，不讀聊天記憶。

## Risks / Trade-offs
單 writer 犧牲部分並行，換取版本可驗。宿主不支援時標明降級而不替宿主認證；異步行動沒有回執時先對帳。

## Migration Plan
先查 B2 凍結、分支工作區與已知可回復版本；依 tasks 切片、同版驗收。失敗保留 delta 和失敗原始證據；不得將未實作版本同步 current。

## Refinements · 2026.12.05-local.2
- Compiler與Builder 由一個 Portable Core 封兩私人入口；各面單獨真證 install/trigger/restore。受保護 verifier 不共 writer。
- PoC0 選可回退單體候選 document/relation/query/export/store，安全匯入與備份驗證須有零部分寫入。PoC1/2 隔離資料/憑證/權威；account ledger 與 ontology 都不能由工程工具直寫。
- 具名技術路由見 PACK03；DAG/slice/試驗/回復見 PACK04。先 B2 信任根，B3 真薄路徑，B4 完整範圍，B5/6 獨立資格與回退，未施工時本 change 永遠不同步 current。

## B2/B3/B4 interface, not another task controller
- `PB4/B1→B2`: same approved snapshot + actual trust path + B1 target probes. In B2 freeze nonempty source-backed case IDs, expected/fixtures, protected runner/env and identity; use independent known-good/known-bad/negative calibration. Do not require an implemented S06 system or S09 product verdict. Calibration failure stops B3.
- `B2→B3`: the same product repository and stable IDs; thin contributions from existing S01/S02/S03/S04/S05/S06/S08/S09/S10/S11 implement and verify one real roundtrip. Use the B2-issued case/runner locator; no product CLI placeholder is claimed runnable. Failed hop resumes from last verified readback, not a second demo repo.
- `B3→B4→B7`: extend in place. DSVT uses scoped cases in [phase-case bindings](acceptance/phase-case-bindings.tsv); keep primary `B4` case set including all 50 PoC0; Q/S each qualify only their applicable scope. Continue B5 on qualified vN (isolated vN+1), B6 clean while preserving pinned providers, B7 per-host same-subject release; revert to the last truly verified version if any exit fails.
- Details: [PoC0](blueprint/poc0-contract.md), [profiles](blueprint/profile-contracts.md), [DAG design](blueprint/04-implementation-verification.md), [receipt/authority](blueprint/03-architecture-contracts.md).

## Same-subject continuation · local.4
- `S02→S03`: candidate export is read-only for construction; build handoff requires applicable source/review/approval and actual grant. Editorial work does not enter B2.
- `S05/S11`: active controller must stop before transfer; a receiver verifies stop, authenticated checkpoint, HEAD/tree/dirty state, remaining actual budget and affected outcomes before it can write. `BLOCKED_EVIDENCE` is not permission to continue an unbounded run.
- `S09/S10`: qualification binds immutable subject asset closure, actual delivery artifact and complete findings; delivery without independent same-subject qualification and demonstrated restore is not D18 closure. Security incidents require containment, authorized human disposition and readmission, not a generic repair retry.

## STEP 0A contract refinements · 2026.12.08-STEP0A-r1（PROPOSED）

> 狀態：候選，未核准、未啟用；canonical `spec.md`、原 REQ／scenario／expected／cases 不變。展開見 PACK03 §03.2／03.6／03.7 與 PACK04 §04.2／04.4／04.5／04.7／04.9。

- **A01 兩個生命週期／Native-first**：B3–B7、S01–S12 只屬 PA-ASES 自身施工；新專案由真實 Chat Compiler 產 bundle，host native Goal/Plan/Task 執行。固定 Sxx handler 不是通用 Builder，缺 task mapping 限域 HOLD。
- **A02 Bundle 單一契約**：producer、adapter、importer 共用實際 schema／validator；候選檢查唯讀，施工 import 需 target／scope／grant／host／approval／DAG／roles，任一失配即拒，current/tasks 零部分寫入。
- **A03 Native task route**：只取真依賴、真 write_scope、可觀測退出的 native task；真併行需重疊 run 與整合回歸，不以串行或文字狀態冒充。
- **A04 Input／effect／資源**：每次效果前固定完整輸入身份與 checkpoint；UNKNOWN 先對帳，APPLIED 依權威 postcondition，同 key 異 payload CONFLICT；不得擴張舊 grant。
- **A05 信任與 required check**：治理／部署缺陷修補，不改原信任規格；Maker 不讀管理秘密；正式升格與 `pa-ase/qualified` 須獨立有權面、精確 subject/run/attestation、保護持續。
- **A06 同件證據**：內容、artifact bytes、run provenance 三層 identity；原 291 exact set／expected 不變；缺／skip／tamper／stale 只 HOLD 受影響責任。
- **A07 OVE／JQ／自舉**：消費原始 O2D 9 runs 與五段／12 指標；合格 vN 真入口做 vN+1；B5/B6/B7 與 S09/S10 分期不循環。
- **A08 封裝／清冊／恢復**：原 ZIP／manifest／簽證不改；B2 READINESS `3658/b305fcff…` vs manifest `3595/b0790608…` 保持 HOLD；ACTIVE-TARGET 的 pb／product 不一致記 finding，不直接改指標。

本節不新增 REQ／scenario／case，不修改 canonical spec；若後續發現真行為矛盾，另開 CR。

<!-- END read-only projection -->

<!-- BEGIN read-only projection: openspec/changes/build-private-ase-stack/tasks.md; raw sha256=e8a7ce55585d4ddb141d574bd8bdfb1cb3bd4d644ef7eb688d7c960ede594aa9 -->

## 1. 原生產品施工；先決 B2、凍結、授權與信任根，不是編制進度

- [ ] 1.1 slice:S01 — 原意 ledger、來源狀態、雙向 trace、缺件及衝突偵測。依賴 B2；退出觀測：SRC04:T01/T02/T03。失敗保留該切片 evidence，回到上一已驗版本。 來源 atom 按否定、條件、例外分解。G01/AC01/02 做雙向 exact set。
- [ ] 1.2 slice:S02 — Compiler DISCOVERY/COMPILE/REVISE，四 PACK 及合法增量。依賴 S01；退出觀測：AC01/02；變更保留舊版。失敗保留該切片 evidence，回到上一已驗版本。 實際 REVISE 讀回兩版本及原否決／受影響回歸（AMBP:COMP-REVISE）。 輸出 S03 可匯入之同版 bundle、manifest/target hash；錯 member/digest 不改 current/task。 僅准文檔根，候選輸出與施工交接分判；必要原件／真覆核／合法核准任缺不交受影響 scope，仍保留繁中局部結果。
- [ ] 1.3 slice:S03 — Blueprint import/validate、schema、ref/version roundtrip、非法/缺件拒收。依賴 S02；退出觀測：AC05；破壞引用必拒。失敗保留該切片 evidence，回到上一已驗版本。 先驗 manifest/schema，再驗安全路徑與 refs；壞 subject 無可觀測寫入。
- [ ] 1.4 slice:S04 — 真 GPT surface adapter、能力探針/版本/合法降級。依賴 B2；退出觀測：AC03/04；各面實際調用。失敗保留該切片 evidence，回到上一已驗版本。 逐真宿主 APP 入口／private install、allow/deny、觸發及卸載，不能借用 Work。 逐宿主×技能記 core/package digest/run/私裝→真觸發→卸載；T05/T06/SRC06:T-SURFACE 不互借。
- [ ] 1.5 slice:S05 — 一個主控、Goal/Plan、DAG、bounded budget、stop/resume。依賴 S03/S04；退出觀測：AC07/13；資源耗盡停。失敗保留該切片 evidence，回到上一已驗版本。 同版基座可直接引用一次；未知或不等效接縫重做真 thin；AC13 驗原餘額。 `fde-assure` 在執行受影響範圍前驗真保護及 Oracle/runner；缺漏 HOLD、零新效果。B3 用 SRC06:T-E2E。 Admission 分欄核已准／可量／可強制四種限額與短切／長跑分流（SRC05:T07、CTRL01:AC13）；未知、沿用、證據漂移重開薄切三分支（AC07）。
- [ ] 1.6 slice:S06 — ATDD/BDD/TDD、DSVT、spec-to-test、contracts、適用 eval。依賴 S03、protected oracle；退出觀測：SRC04:T09/T10；SBT 與 IBT。失敗保留該切片 evidence，回到上一已驗版本。 B3 thin PoC0；B4 全 P0-01–50；適用 Q01–12、SRC04:S01–12 各獨立。T09/10 不是完整退出。 B3 薄 subset = SRC06:T-E2E/T-NEG/T-RAW、SRC04:P0-01/04/24/31/32/48；採既有切片的薄貢獻，不等 full S09。B4 同 repo 依 [phase-case-bindings](acceptance/phase-case-bindings.tsv) 跑完整 50、各域適用集合及 O2D T28/AC-018/G07；非以工作目錄或列數替代真獨立 verdict。 合成研究先登記 H0/H1、benchmark、trial/stop/判定式，獨立封存後才出研究資格（SRC06:T-Q-SCI）；不影響獨立軟體結果。
- [ ] 1.7 slice:S07 — 真 native subagents 併行、工作區隔離/合併、回歸。依賴 S05/S06；退出觀測：AC08；合併後觀察回歸。失敗保留該切片 evidence，回到上一已驗版本。 真平行兩個 disjoint worktree → merge 同 candidate/contract → 受影響回歸，串行不算 AC08。
- [ ] 1.8 slice:S08 — 真失敗、根因研究、策略修補、回歸、有限重試。依賴 S05/S06；退出觀測：AC09；同 oracle 修補前後。失敗保留該切片 evidence，回到上一已驗版本。 保存 seed defect RED、同 Oracle GREEN、策略與剩餘重試。 另綁 SRC06:T-NEG 的 RED/同 Oracle GREEN。 實際已發安全事故停涉事效果，保事件、隔離或撤銷，由合法人工裁決與重新准入解除，普通 GREEN 不解除（SRC05:AC-014）。
- [ ] 1.9 slice:S09 — 獨立 verifier/JQ、exact set、raw subject binding、tamper/skip/stale 拒絕。依賴 S06；退出觀測：AC10/11；原始 FAIL 不得改判。失敗保留該切片 evidence，回到上一已驗版本。 受保護判定逐 ID 檢 subject/scope/oracle/run/raw；拒變更、skip、foreign。 驗真 candidate verdict；SRC04:T16–23/T29、SRC06:T-SET/T-SKIP/T-STALE/T-EMPTY/T-RAW/T-RERUN 分別拒收或保原記錄。B2 已有配置/校準不是產品 verdict。 資格以樹和行為資產閉包／實際交付 artifact／真 Host/Receiver／完整 finding 串接，不只看同 commit/latest PASS（SRC06:G-EVIDENCE）。
- [ ] 1.10 slice:S10 — 私人安裝、繁中可用入口、交付與結案。依賴 S08/S09；退出觀測：AC16/17；安裝後中文操作。失敗保留該切片 evidence，回到上一已驗版本。 SRC04:T30 私裝／未授權公開拒絕／復原，D13–18 實體同版中文交付。 B4 只判 scoped 交付能力；B7 在最終版本逐面私裝，重新讀 D01–18，不可提早稱 CLOSED。 D13/D14 同版繁中入口涵蓋 Chat→Builder→使用/停止；D18 獨立於已交付，缺真資格／回復不標 CLOSED（AC07/16/17）。S09 可先協調有權真宿主的隔離私裝／trigger／使用／回復蒐證，不需先有 S10 的正式交付；獨立判定後 S10 只交同一 digest。
- [ ] 1.11 slice:S11 — 真中斷/恢復、未知副作用 reconcile、rollback、版本切換。依賴 S05/S08/S09；退出觀測：AC12/18；重啟且無重複效果。失敗保留該切片 evidence，回到上一已驗版本。 UNKNOWN 不盲重送，恢復 APPLIED/NOT_APPLIED/UNKNOWN 分支與預算；SRC04:T30 rollback。 確認舊 run 已停，再核 grant、HEAD/tree/dirty、收據、原餘額及 pending effect；未證只讀不可取得第二寫權（SRC05:T11、SRC06:T-RECOVERY）。
- [ ] 1.12 slice:S12 — B5/B6 self-hosting、clean rebuild、Bootstrap Exit。依賴 S01–S11；退出觀測：BX01–10；乾淨環境重建並切回。失敗保留該切片 evidence，回到上一已驗版本。 合格 vN 真入口做 vN+1，完成 B5/B6、AC14/15、BX01–10；不能只有文件。 B5 已合格 vN 以真入口生成隔離 vN+1 並取得獨立結果；B6 移走臨時 scaffold、由 pin 真空重建、保永久 providers、實際讀回 LKG；兩階段各自驗收、全 BX01–10 及 AC14/15。

<!-- END read-only projection -->

<!-- BEGIN read-only projection: openspec/changes/build-private-ase-stack/specs/private-engineering/spec.md; raw sha256=7e6478148e22c85668b54757c127175940950e3c7b4f5121fd4e7a9af42bf15c -->

## ADDED Requirements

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

<!-- END read-only projection -->

## 6. 實作與驗收接續

先 PB/B1，再以 B2 真信任根校準，B3 真薄切，B4 全範圍，B5/B6 自舉，B7 同件交付。真適用門檻不得借本輪文件結果；[逐案設計](acceptance/phase-case-bindings.tsv)、[施工索引](governance/slice-interfaces.tsv)。

## 7. 未閉風險及恢復

# AMBP-RESULT · 2026.12.05-local.4｜PB-D11 Owner Review

**已升格為主用並取得 B3 施工授權；B2 正式凍結；B3–B7 尚未動工。** 藍圖為 `AMBP_APPROVED / APPROVED_TARGET`，spec SHA-256 `7e6478148e22c85668b54757c127175940950e3c7b4f5121fd4e7a9af42bf15c`；[approval](governance/approval.json)、[qualification](evidence/QUALIFICATION.md) 與 root pointer `PA-ASES_AMBP/ACTIVE-TARGET.json` 已落地。本次依 Owner 續跑授權與 GitHub 管理操作授權執行，同 scope 不需重簽。

| 可使用的成果 | 不能推論的資格 |
|---|---|
| 四 PACK 36 單元、唯一 OpenSpec change、27 requirements／156 scenarios 與 12 施工 tasks；補主控交棒、真事故、同件驗收、Compiler 權限、限額、合成研究、中文操作和結案、驗收私裝與正式交付；里程碑三分判、AI 真軌跡與 Complex 交集。 | 這些是建造前的契約，不是產品已私裝、signed release 或自舉成功。 |
| 逐案設計 114 → 291（177 條新增綁定，非 177 個新 case）。保留 50 P0、10 RB alias、26 PB 負向子例與獨立 scope；源 case／expected byte-identical。 | 設計與代表性變異測檢不等真受保護的產品執行。 |
| 九來源指紋；279/279 Owner 行 trace、108 條原話差量、156 scenarios／291 cases；fresh reviewers 在指定適用範圍無 residual semantic blocker。兩個歷史缺件只保留相依 HOLD。 | 這不是逐句重述，也不代表缺件或產品實跑完成。 |
| 本機 OpenSpec 同候選讀回 [原始輸出](evidence/codex-local-native-readback.json)；原件、local.2、已封存 local.3 與既有指標不改。 | 產品功能與 B3–B7 都未執行。 |
| **B1 完成**：Codex Local 實測 OpenSpec 2.0.0、Git baseline/restore、Python/Node、候選寫入、Windows 寫入拒絕；Work／Chat 十欄實測（[矩陣](bootstrap/HOST-PROBE-RESULTS.json)）。 | 不是產品 verdict；Work 與 Codex Local 同身分、Chat 無網路且容器內 root，均不可作建造或獨立驗收的替代。 |
| **B2 正式凍結**：信任根 `refs/heads/trust-root`（bypass-free），run `47748606029` 執行；attestation 簽章以憑證公鑰實驗、SAN 綁該 ref、憑證含 environment 綁定；[b2-freeze](b2/b2-freeze.json) 為 `FROZEN`，另有 13/13 擴充校準與 9 個薄鏈 fixture。 | 凍結是驗收基線，不是產品 verdict；291 案仍全 `NOT_EXECUTED`。 |
| **BOOTSTRAP_READY**：PB-G04／G06／G09／G10 全數關閉；Maker 可用 `repository_dispatch` 自主觸發受保護 qualification（run `47759314085`），且不可更新／刪除信任根。 | B3–B7 尚未施工；不得勾產品 tasks、不得宣稱 `PRODUCT_QUALIFIED`。 |

**入口：[BOOTSTRAP-START](BOOTSTRAP-START.md)。** 剩餘非阻斷限制已列在 [B1-DELTA](bootstrap/B1-DELTA-2026-12-07.json)：Work 不可作獨立審查域、Chat 無網路／容器內 root／無附件／release 未驗、長時迴圈不得依賴 Work／Chat 網路、交付只走 Codex Local＋GitHub。

**裝配**：正文與證據附錄解到同一空目錄；先讀 `MASTER-BLUEPRINT.md`。同版 payload 查 [manifest](governance/manifest.json)。下一次不可用 `READONLY-EXPORT` 改寫 canonical spec。local.3／local.2 留原根；本版是唯一主用設計基線，仍無產品資格。

**資源**：本輪額外 NT$0；未安裝／更新、外傳、公開私料、交易或改全域設定。時間窗沿用既有 12 小時保守界線與本次續跑授權，不重設帳戶配額。單一主控寫入；子代理唯讀、同時不超過 3。保留真舊失敗，不以改 expected 換綠。

## 8. 可抽取 Workflow／Script／Config／三表

以下為唯讀傳輸；workflow 是本地候選驗證 recipe，不自動執行／merge／公開，不是 product runner 或保護發布。

### workflow

<!-- AMBP-TRANSPORT workflow -->
```json
{
  "kind": "AMBP_CANDIDATE_LOCAL_WORKFLOW_TEMPLATE",
  "trigger": "manual private validation after actual authorization; inert by default",
  "permissions": {
    "network": false,
    "filesystem": "read-only",
    "release": false
  },
  "steps": [
    {
      "id": "check-projection",
      "argv": [
        "python",
        "-B",
        "acceptance/check-transport-projection.py",
        "PA-ASES_AMBP_MASTER_單一版.md"
      ],
      "failure": "HOLD malformed projection; preserve raw"
    },
    {
      "id": "native-readback",
      "argv": [
        "openspec",
        "validate",
        "build-private-ase-stack",
        "--type",
        "change",
        "--strict",
        "--no-interactive",
        "--json"
      ],
      "failure": "HOLD invalid spec; no state changes"
    },
    {
      "id": "review-blockers",
      "consume": [
        "BOOTSTRAP-START.md",
        "AMBP-RESULT.md"
      ],
      "failure": "HOLD impaired scope, no publisher or controller"
    }
  ]
}
```
<!-- /AMBP-TRANSPORT -->

### script

<!-- AMBP-TRANSPORT script -->
```python
"""Structural decoder for our own read-only transport; not a product verifier or authority."""
import csv
import hashlib
import io
import json
import re
import sys
from pathlib import Path


def blocks(md):
    found = re.findall(r'^<!-- AMBP-TRANSPORT ([a-z_]+) -->\n```([a-z]+)\n([\s\S]*?)\n```\n<!-- /AMBP-TRANSPORT -->$', md, re.M)
    expected = {'workflow': 'json', 'script': 'python', 'config': 'json', 'machine_summary': 'json', 'change_plan': 'tsv', 'required_checks': 'tsv'}
    assert len(found) == len(expected) and {name: kind for name, kind, _ in found} == expected, 'missing/duplicate or malformed transport block'
    return {name: content for name, _, content in found}


def validate(md):
    p = blocks(md)
    workflow, config, summary = (json.loads(p[k]) for k in ('workflow', 'config', 'machine_summary'))
    compile(p['script'], '<transport-script>', 'exec')  # syntax check only; do not execute code found in data.
    outer = re.sub(r'^<!-- BEGIN read-only projection: [^\n]+ -->\n[\s\S]*?^<!-- END read-only projection -->$', '', md, flags=re.M)
    assert re.findall(r'^## ([1-8])\. ', outer, re.M) == list('12345678'), 'missing or reordered required standard section'
    assert workflow['kind'] == 'AMBP_CANDIDATE_LOCAL_WORKFLOW_TEMPLATE'
    assert workflow['permissions'] == {'network': False, 'filesystem': 'read-only', 'release': False}
    assert [x['id'] for x in workflow['steps']] == ['check-projection', 'native-readback', 'review-blockers']
    assert config['spec_writer'] == 'OpenSpec 2.0.0' and config['execution_controller'] == 'Codex Native; one only'
    assert (config['approval'] is None or (isinstance(config['approval'], dict) and config['approval'].get('subject_sha256') == config['target_sha256'] and config['approval'].get('product_claim') is None)) and config['exact_set_freeze'] is None and not config['release_allowed']
    for k, id_field, column in (('change_plan', 'path', 'change_plan_paths'), ('required_checks', 'required_check_name', 'required_check_ids')):
        rows = list(csv.DictReader(io.StringIO(p[k]), delimiter='\t'))
        ids = [r[id_field] for r in rows]
        assert ids and len(set(ids)) == len(ids) and ids == summary[column], 'missing, duplicate or reordered registry entries'
        assert all(None not in r and all(x is not None for x in r.values()) for r in rows), 'malformed TSV row'
        assert hashlib.sha256((p[k] + '\n').encode()).hexdigest() == summary['table_sha256'][k], 'registry bytes differ'
    assert config['revision'] == summary['revision'] and config['target_sha256'] == summary['target_sha256'] and not summary['release_allowed']
    return {'design_transport': 'FOUND_AND_DECODED', 'revision': summary['revision'], 'target_sha256': summary['target_sha256'], 'blocks': sorted(p), 'release_allowed': False}


if __name__ == '__main__':
    data = Path(sys.argv[1]).read_text(encoding='utf-8-sig') if len(sys.argv) == 2 else sys.stdin.buffer.read().decode('utf-8-sig')
    try:
        print(json.dumps(validate(data), ensure_ascii=True))
    except (AssertionError, KeyError, TypeError, ValueError, SyntaxError) as e:
        print(json.dumps({'design_transport': 'REJECTED', 'detail': str(e), 'release_allowed': False}, ensure_ascii=True))
        sys.exit(1)
```
<!-- /AMBP-TRANSPORT -->

### config

<!-- AMBP-TRANSPORT config -->
```json
{
  "kind": "materialization template, not runtime grant",
  "revision": "2026.12.08-local.5-step0a",
  "target_sha256": "7e6478148e22c85668b54757c127175940950e3c7b4f5121fd4e7a9af42bf15c",
  "native_spec": "openspec/changes/build-private-ase-stack/specs/private-engineering/spec.md",
  "spec_writer": "OpenSpec 2.0.0",
  "execution_controller": "Codex Native; one only",
  "scope": "private candidate diagnostics only",
  "artifact_manifest": "governance/manifest.json",
  "approval": {
    "schema_version": 1,
    "approval_id": "PA-ASES-AMBP-REPAIR/OWNER-APPROVAL-2026-12-08-STEP0A",
    "subject_revision": "2026.12.08-local.5-step0a",
    "subject_sha256": "7e6478148e22c85668b54757c127175940950e3c7b4f5121fd4e7a9af42bf15c",
    "decision": "APPROVED_TARGET",
    "scope": "private AMBP design baseline and STEP 0A A01-A08 contract refinements; not product qualification, not PB4, not B2/B3-B7, not public/live",
    "approved_by": "唯一真人 Owner 於本對話明示採用 STEP 0A 修補與正式落盤",
    "approved_at_taipei": "2026-12-08T20:01:15+08:00",
    "authority_ref": "governance/grant.json",
    "qualification_ref": "evidence/QUALIFICATION.md",
    "review_refs": [
      "evidence/SOURCE-CLOSURE.md",
      "evidence/REPAIR-REVIEW.md",
      "evidence/codex-local-native-readback.json",
      "evidence/document-verification.json"
    ],
    "approval_basis": "Owner 2026-12-08 指令：保留原 AMBP 架構，完成必要 AMBP 修補、歷史保留、合法新版啟用、控制文件同步及施工讀取確認；A01-A08、CP-R24-01-08、原 291 驗收不變。",
    "product_claim": null,
    "pb": "BOOTSTRAP_READY",
    "product": "PRODUCT_HOLD",
    "release_allowed": false,
    "activation_event": {
      "event": "ACTIVATE_STEP0A_REVISION",
      "revision": "2026.12.08-local.5-step0a",
      "sha256": "7e6478148e22c85668b54757c127175940950e3c7b4f5121fd4e7a9af42bf15c",
      "scope": "new revision created inside the existing PA-ASES_AMBP root; old local.4 preserved; root ACTIVE-TARGET will point to this revision after validation",
      "observed_taipei": "2026-12-08T20:01:15+08:00",
      "rollback": "restore the previous ACTIVE-TARGET pointer bytes; old local.4 and the full backup remain"
    },
    "construction_authorization": {
      "decision": "AUTHORIZED",
      "authorized_by": "唯一真人 Owner 於本對話明示",
      "authorized_at_taipei": "2026-12-08T20:01:15+08:00",
      "scope": "STEP 0B/W0 read-confirm then W1-W5 product construction under r3 and this AMBP revision",
      "precondition": "B2 FROZEN + BOOTSTRAP_READY + trust-root qualification",
      "product_claim": null
    }
  },
  "exact_set_freeze": null,
  "release_allowed": false,
  "on_missing_permission_or_trust": "HOLD; no B2/B3 or publishing",
  "template_products_executed": 0
}
```
<!-- /AMBP-TRANSPORT -->

### machine_summary

<!-- AMBP-TRANSPORT machine_summary -->
```json
{
  "revision": "2026.12.08-local.5-step0a",
  "target_sha256": "7e6478148e22c85668b54757c127175940950e3c7b4f5121fd4e7a9af42bf15c",
  "target": "APPROVED_TARGET",
  "claim": "AMBP_APPROVED / APPROVED_TARGET",
  "required_gates": [
    "G01–G10 per predeclared scope",
    "PB4/B1 before B2",
    "B2 frozen before B3"
  ],
  "applicability": {
    "document_candidate": "AMBP repair candidate only",
    "pb": "PRE_BOOTSTRAP_HOLD",
    "product": "PRODUCT_HOLD",
    "b2": "not admitted",
    "b3_b7": "not executed"
  },
  "current_gates": {
    "document_verification": "evidence/document-verification.json",
    "native_readback": "evidence/codex-local-native-readback.json",
    "pb4": "MISSING",
    "product": "MISSING"
  },
  "case_registry_rows": 291,
  "pb_variant_rows": 26,
  "native_task_status_authority": "openspec/changes/build-private-ase-stack/tasks.md",
  "approval": {
    "schema_version": 1,
    "approval_id": "PA-ASES-AMBP-REPAIR/OWNER-APPROVAL-2026-12-08-STEP0A",
    "subject_revision": "2026.12.08-local.5-step0a",
    "subject_sha256": "7e6478148e22c85668b54757c127175940950e3c7b4f5121fd4e7a9af42bf15c",
    "decision": "APPROVED_TARGET",
    "scope": "private AMBP design baseline and STEP 0A A01-A08 contract refinements; not product qualification, not PB4, not B2/B3-B7, not public/live",
    "approved_by": "唯一真人 Owner 於本對話明示採用 STEP 0A 修補與正式落盤",
    "approved_at_taipei": "2026-12-08T20:01:15+08:00",
    "authority_ref": "governance/grant.json",
    "qualification_ref": "evidence/QUALIFICATION.md",
    "review_refs": [
      "evidence/SOURCE-CLOSURE.md",
      "evidence/REPAIR-REVIEW.md",
      "evidence/codex-local-native-readback.json",
      "evidence/document-verification.json"
    ],
    "approval_basis": "Owner 2026-12-08 指令：保留原 AMBP 架構，完成必要 AMBP 修補、歷史保留、合法新版啟用、控制文件同步及施工讀取確認；A01-A08、CP-R24-01-08、原 291 驗收不變。",
    "product_claim": null,
    "pb": "BOOTSTRAP_READY",
    "product": "PRODUCT_HOLD",
    "release_allowed": false,
    "activation_event": {
      "event": "ACTIVATE_STEP0A_REVISION",
      "revision": "2026.12.08-local.5-step0a",
      "sha256": "7e6478148e22c85668b54757c127175940950e3c7b4f5121fd4e7a9af42bf15c",
      "scope": "new revision created inside the existing PA-ASES_AMBP root; old local.4 preserved; root ACTIVE-TARGET will point to this revision after validation",
      "observed_taipei": "2026-12-08T20:01:15+08:00",
      "rollback": "restore the previous ACTIVE-TARGET pointer bytes; old local.4 and the full backup remain"
    },
    "construction_authorization": {
      "decision": "AUTHORIZED",
      "authorized_by": "唯一真人 Owner 於本對話明示",
      "authorized_at_taipei": "2026-12-08T20:01:15+08:00",
      "scope": "STEP 0B/W0 read-confirm then W1-W5 product construction under r3 and this AMBP revision",
      "precondition": "B2 FROZEN + BOOTSTRAP_READY + trust-root qualification",
      "product_claim": null
    }
  },
  "pb": "PRE_BOOTSTRAP_HOLD",
  "product": "PRODUCT_HOLD",
  "release_allowed": false,
  "change_plan_paths": [
    "Blueprint Compiler / blueprint-compile",
    "Builder / fde-execute",
    "Builder / fde-assure",
    "Builder / fde-deliver",
    "Quant adapter / synthetic",
    "Semantic adapter / synthetic",
    "blueprint/BLUEPRINT.md",
    "blueprint/01-intent-outcomes.md",
    "blueprint/02-domain-ontology-requirements.md",
    "blueprint/03-architecture-contracts.md",
    "blueprint/04-implementation-verification.md",
    "blueprint/OWNER-REVIEW.md",
    "blueprint/EXECUTION.md",
    "AGENTS.md",
    "plugins/blueprint-compiler/skills/blueprint-compile/SKILL.md",
    "plugins/fde-stack/skills/fde-execute/SKILL.md",
    "plugins/fde-stack/skills/fde-assure/SKILL.md",
    "plugins/fde-stack/skills/fde-deliver/SKILL.md",
    "plugins/fde-stack/references/",
    "openspec/",
    "contracts/",
    "scripts/ci.sh",
    ".github/workflows/candidate-ci.yml",
    "private-trust-root/frozen/",
    "private-trust-root/verifier/check_record.py",
    "private-trust-root/verifier/test_check_record.py",
    "private-trust-root/.github/workflows/trusted-record.yml",
    "private-trust-root/runs/",
    "delivery/START-HERE.md",
    "delivery/USER-GUIDE.md",
    "delivery/ACCEPTANCE-REPORT.md",
    "delivery/KNOWN-LIMITATIONS.md",
    "quantitative/",
    "semantic-fabric/"
  ],
  "required_check_ids": [
    "candidate-smoke",
    "qualify-record",
    "pa-ase/qualified",
    "selection-benefit",
    "quant-scope",
    "semantic-scope"
  ],
  "table_sha256": {
    "change_plan": "f72f3f6b46afa119ac66c66e21923968d5ad16bcd771f1c7e149f663ba2080f8",
    "required_checks": "4e182c89a844a22db2c5feb3c459e61d03010a0f5a5a64a288df553d2d5499a5"
  }
}
```
<!-- /AMBP-TRANSPORT -->

### change_plan

<!-- AMBP-TRANSPORT change_plan -->
```tsv
path	change_type	reason	source	gate	req	change_authority
Blueprint Compiler / blueprint-compile	ADD / proposed	自然語言→四 PACK 與增量	SRC04:§5.8	G01/G02	REQ-024	openspec/changes/build-private-ase-stack
Builder / fde-execute	ADD / proposed	真宿主有界執行及回復	SRC05:REQ-006	G03/G04	REQ-006	openspec/changes/build-private-ase-stack
Builder / fde-assure	ADD / proposed	組織雙來源驗證，不自簽	CTRL01:EP11	G05	REQ-012	openspec/changes/build-private-ase-stack
Builder / fde-deliver	ADD / proposed	同版私裝及繁中交付	CTRL01:EP15	G06/G10	REQ-001	openspec/changes/build-private-ase-stack
Quant adapter / synthetic	ADD / proposed	point-in-time、paper、對帳	SRC06:R20–23	G08	REQ-016	openspec/changes/build-private-ase-stack
Semantic adapter / synthetic	ADD / proposed	world state→受控 action→replay	SRC06:R24–26	G09	REQ-017	openspec/changes/build-private-ase-stack
blueprint/BLUEPRINT.md	ADD / SUBSTITUTED_CANONICAL	現用 MASTER-BLUEPRINT.md， 不新增第二閱讀權威	SRC04:L1332	G01	REQ-002	openspec/changes/build-private-ase-stack
blueprint/01-intent-outcomes.md	ADD / RETAINED_CANDIDATE	同路徑 PACK01，候選原意與評估規約	SRC04:L1333	G01	REQ-002,REQ-016	openspec/changes/build-private-ase-stack
blueprint/02-domain-ontology-requirements.md	ADD / SUBSTITUTED_CANONICAL	現用 blueprint/02-domain-requirements.md，只索引唯一 OpenSpec 行為	SRC04:L1334	G02	REQ-004,REQ-010	openspec/changes/build-private-ase-stack
blueprint/03-architecture-contracts.md	ADD / RETAINED_CANDIDATE	同路徑 PACK03；合約設計不等真 runtime	SRC04:L1335	G02	REQ-003,REQ-013	openspec/changes/build-private-ase-stack
blueprint/04-implementation-verification.md	ADD / RETAINED_CANDIDATE	同路徑 PACK04；施工未執行	SRC04:L1336	G02	REQ-011,REQ-012	openspec/changes/build-private-ase-stack
blueprint/OWNER-REVIEW.md	ADD / SUBSTITUTED_CANONICAL	現用 AMBP-RESULT.md 唯一 PB-D11 繁中結果，不另造結果狀態	SRC04:L1337	G01	REQ-001	openspec/changes/build-private-ase-stack
blueprint/EXECUTION.md	ADD / SUBSTITUTED_CANONICAL	現用 BOOTSTRAP-START.md、grant 與唯一 tasks 消費實權，不把文檔當授權	SRC04:L1338	G03	REQ-013	openspec/changes/build-private-ase-stack
AGENTS.md	ADD / B3_PLANNED	依 S04 安裝宿主時在真目標提供最小原生上下文，不另設主控	SRC04:L1339	G03	REQ-009	openspec/changes/build-private-ase-stack
plugins/blueprint-compiler/skills/blueprint-compile/SKILL.md	ADD / B3_PLANNED	S04/S05 的真 Chat 安裝、正反觸發及交接；格式依真宿主	SRC04:L1340	G03	REQ-024	openspec/changes/build-private-ase-stack
plugins/fde-stack/skills/fde-execute/SKILL.md	ADD / B3_PLANNED	S04/S05 的真宿主入口；不授執行權	SRC04:L1341	G04	REQ-006	openspec/changes/build-private-ase-stack
plugins/fde-stack/skills/fde-assure/SKILL.md	ADD / B3_PLANNED	S04/S09 的驗收介面；不持信任根或簽核身份	SRC04:L1342	G05	REQ-012	openspec/changes/build-private-ase-stack
plugins/fde-stack/skills/fde-deliver/SKILL.md	ADD / B3_PLANNED	S04/S10 的私交付、停止/回復入口；不授正式發布	SRC04:L1343	G06	REQ-001,REQ-025	openspec/changes/build-private-ase-stack
plugins/fde-stack/references/	ADD_AS_NEEDED / SCOPED_PLANNED	S02/S04 僅同源 references，按真宿主所需匯出	SRC04:L1344	G03	REQ-019,REQ-021	openspec/changes/build-private-ase-stack
openspec/	CONDITIONAL / CANDIDATE_PINNED	現用固定 2.0.0 及單一 change；無第二 spec writer，未 sync/archive	SRC04:L1345	G02	REQ-010	openspec/changes/build-private-ase-stack
contracts/	ADD_AS_NEEDED / SCOPED_PLANNED	S03/S06 在批准的產品 repo 物化最小合約，不複製行為規格	SRC04:L1346	G02	REQ-004,REQ-005	openspec/changes/build-private-ase-stack
scripts/ci.sh	ADD / SCOPED_PLANNED	S05/S08 候選煙霧入口；等真目標 OS 選原生腳本，不強制 shell、不授資格	SRC04:L1347	G04	REQ-007,REQ-012	openspec/changes/build-private-ase-stack
.github/workflows/candidate-ci.yml	ADD / CONDITIONAL_PLANNED	B2 僅在批准適用 GitHub CI 時採用；candidate job 只讀，非可信、不發資格	SRC04:L1348	G04	REQ-012,REQ-013	openspec/changes/build-private-ase-stack
private-trust-root/frozen/	SEPARATE_TRUST / NOT_PROVISIONED	B2 前只能設計；B2 依獨立真權限核准後閉合凍結	SRC04:L1349	G05	REQ-007,REQ-012	真獨立受保護 runner/權威（未取得），OpenSpec 僅描述責任
private-trust-root/verifier/check_record.py	OPTIONAL / HOLD	B2 先查現有可信檢查器，可復用不自造；只檢查，不簽發	SRC04:L1350	G05	REQ-012	真獨立受保護 runner/權威（未取得），OpenSpec 僅描述責任
private-trust-root/verifier/test_check_record.py	OPTIONAL / HOLD	B2 在可信隔離面校準，合成資料不得授正式 PASS	SRC04:L1351	G05	REQ-012	真獨立受保護 runner/權威（未取得），OpenSpec 僅描述責任
private-trust-root/.github/workflows/trusted-record.yml	CONDITIONAL / HOLD	B2 條件式可信紀錄工作流，不是發布流程；無真身份保持未取得	SRC04:L1352	G10	REQ-012,REQ-013	真獨立受保護 runner/權威（未取得），OpenSpec 僅描述責任
private-trust-root/runs/	SEPARATE_TRUST / NOT_PROVISIONED	B2/B4 由真獨立 runner 留同件原始觀測、一般 Maker 不可寫	SRC04:L1353	G05	REQ-007,REQ-012	真獨立受保護 runner/權威（未取得），OpenSpec 僅描述責任
delivery/START-HERE.md	ADD / B3_B7_PLANNED	S10 產生實際使用啟動入口（非本輪 AMBP BOOTSTRAP 設計入口）	SRC04:L1354	G06	REQ-001,REQ-025	openspec/changes/build-private-ase-stack
delivery/USER-GUIDE.md	ADD / B3_B7_PLANNED	S10 真宿主繁中非工程指南；含停、恢復與卸載	SRC04:L1355	G06	REQ-001,REQ-025,REQ-027	openspec/changes/build-private-ase-stack
delivery/ACCEPTANCE-REPORT.md	ADD / B7_PLANNED	S09 資格/原始證明，S10 同件只消費不自簽	SRC04:L1356	G06	REQ-012,REQ-025	openspec/changes/build-private-ase-stack
delivery/KNOWN-LIMITATIONS.md	ADD / B7_PLANNED	S10 收件列實際 scope、限制和未驗；不預填說成功	SRC04:L1357	G06	REQ-001,REQ-025	openspec/changes/build-private-ase-stack
quantitative/	SEPARATE_REPO / SYNTHETIC_PILOT_ONLY	S06 按合成/獲准紙上各自裁決；正式獨立 Repo 或交易另案	SRC04:L1358	G08	REQ-016	openspec/changes/build-private-ase-stack
semantic-fabric/	SEPARATE_REPO / SYNTHETIC_PILOT_ONLY	S06 獨立隔離合成 action；實體設備與完整獨立 Repo 另案	SRC04:L1359	G09	REQ-017	openspec/changes/build-private-ase-stack
```
<!-- /AMBP-TRANSPORT -->

### required_checks

<!-- AMBP-TRANSPORT required_checks -->
```tsv
required_check_name	producer	gate	degrade_strategy	status
candidate-smoke	Maker 本機非可信正式身份	G04	不簽資格	NOT_EXECUTED
qualify-record	獨立校準 runner；未綁定	G05	缺證 HOLD	NOT_EXECUTED
pa-ase/qualified	尚無可信發布身份	G01–10 依事前 scope	禁止空集合／未知身份發布	MISSING
selection-benefit	independent paired benchmark report	G07	no paired trials => NOT_MEASURED	NOT_EXECUTED
quant-scope	trusted paper/synthetic verifier	G08	no live key/market spec => paper-only HOLD for live	NOT_EXECUTED
semantic-scope	trusted sandbox action verifier	G09	unknown kernel/rights => synthetic middleware only	NOT_EXECUTED
```
<!-- /AMBP-TRANSPORT -->

## Context
此為 Greenfield 目標，不遷移舊 repo；舊失敗保留作案例而不取得舊資格。

## Goals / Non-Goals
串接同版來源、規格、執行和判定；不建立通用排程器、共享產品帳本或新的驗收權威。

## Decisions
唯一規格在本 change。使用 架構與契約（AMBP active revision 的 `blueprint/03-architecture-contracts.md`，由 `PA-ASES_AMBP/ACTIVE-TARGET.json` 解析） 分配寫入權；case、批准與實測證據各自持有。新任務只讀可攜 bundle，不讀聊天記憶。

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
- `B3→B4→B7`: extend in place. DSVT uses scoped cases in [phase-case bindings](../../../acceptance/phase-case-bindings.tsv); keep primary `B4` case set including all 50 PoC0; Q/S each qualify only their applicable scope. Continue B5 on qualified vN (isolated vN+1), B6 clean while preserving pinned providers, B7 per-host same-subject release; revert to the last truly verified version if any exit fails.
- Details: PoC0（AMBP active revision 的 `blueprint/poc0-contract.md`）, profiles（AMBP active revision 的 `blueprint/profile-contracts.md`）, DAG design（AMBP active revision 的 `blueprint/04-implementation-verification.md`）, receipt/authority（AMBP active revision 的 `blueprint/03-architecture-contracts.md`）.

## Same-subject continuation · local.4
- `S02→S03`: candidate export is read-only for construction; build handoff requires applicable source/review/approval and actual grant. Editorial work does not enter B2.
- `S05/S11`: active controller must stop before transfer; a receiver verifies stop, authenticated checkpoint, HEAD/tree/dirty state, remaining actual budget and affected outcomes before it can write. `BLOCKED_EVIDENCE` is not permission to continue an unbounded run.
- `S09/S10`: qualification binds immutable subject asset closure, actual delivery artifact and complete findings; delivery without independent same-subject qualification and demonstrated restore is not D18 closure. Security incidents require containment, authorized human disposition and readmission, not a generic repair retry.


> 歷史摘錄：以下 STEP0A 區塊原樣保留提案時用字。現行 active 原批准 ID 為 `PA-ASES-AMBP-REPAIR/OWNER-APPROVAL-2026-12-08-STEP0A`，scope 見原公告 approval。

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


<a id="a-design"></a>
## 工程體系設計及兩基準接管（2026-12-09 已採用）

編制時沿用 `PA-ASES_AMBP/candidates/` 的副本慣例；候選 `2026.12.09-ENGINEERING-R2-A` 已於 2026-12-09 採用，來源與逐檔雜湊見 AMBP revision `2026.12.09-local.6-engineering-r2a` 的 `evidence/ENGINEERING-R2A-ADOPTION.json`。AMBP 變更源於 active `2026.12.08-local.5-step0a`。OpenSpec 變更源於 R312 working change 的 Git HEAD `1985e9a3432400ed5bd618aa7664a9ed914c1bf8`，tree `2b58948b35c53c98b897fbac1750d71666825e0d`，採用前重新對帳。凍結 design 裡的 STEP0A 原節一併保全；工作規格的接管註解只進可審查的 working delta；active 凍結 spec 及 manifest 保留原 byte 身分，R312 公開投影另依原 attestation 約定正規化、驗證與讀回。

| 本地候選路徑 | 真目標與 Writer |
|---|---|
| `blueprint/*`、`governance/authority.md`、`acceptance/README.md` | Codex 原受准 AMBP 後繼 revision 中的對應位置 |
| `openspec/changes/build-private-ase-stack/*`、`AGENTS.md`、`.codex/agents/*` | Codex 原 working checkout；合併真 base／核對必要 Native loader 後才載入 |
| `openspec/config.yaml` | R312 同版原件，只供隔離 OpenSpec 驗證 |
| `governance/manifest.json`、`delivery/HANDOFF.md` | 此候選傳輸與一次交接；由原正式 authority／manifest 程序接管 |
| Mission 原 `RESUME.md` | 原 Main 唯一活執行計畫。差量在下節 |

編制期共讀根以候選根解析藍圖與驗收；正式 repo 讀 working change、自身 `acceptance/` 及 AMBP active revision 的 `blueprint/`（不用相對連結穿越 repo 邊界）。凡 AMBP 專有來源（如 blueprint/03），正式 consumer 由工作區實際 `PA-ASES_AMBP/ACTIVE-TARGET.json` 解析相對於 `local_root` 的來源，驗 member 摘要及批准；候選、歷史路徑及固定 revision 都不作現行入口。

先核 source／approval／Grant／consumer，按影響閉包做真 review，保全所有舊檔及源鎖。局部可遷移先準備，是否退役由原 CR／有權面採用及新 consumer 讀回判斷。缺原件、消費者或合法覆蓋者沿舊規則行使原職，暫不切換。原 WORKING 維持現況，安全邊界與分母不因跨根移交變更。

### 待決及回復

- CR_OPEN-001／010：逐責任核原批准、consumer、R312／active 合併與單 Writer；舊 route 不退役直到核證。22 筆 frozen source-lock 原件皆找到。七筆靠合法歷史原件對帳，原 lock 不重算；Codex 要驗備份定位可由實際讀者解析。
- NEW-01／08／11：Work 已做 CLI、TOML 解析與欄位核對、pin 與檔案可讀核查；原 Codex 效果、Role／Skill discovery、guard、真掛鉤與合規 GPT APP 同件閉包須現場驗。已鎖 Seed 保持現況；沒有引入新 tools／hooks。
- NEW-02／12：early self-build 或 PREQUAL／POSTDELIVERY 義務分時仍待具名批准。原 B5/B6、完整 JQ、原唯一範圍及後段結果保存；權限隔離、發布檢查、A08 errata 及相關證據照原治理處理。
- NEW-10：legacy 兩附件等非本輪授權原件未核；缺範圍只牽連相關意圖及驗收責任。真受保護 raw／Oracle／holdout 由原信任域消費，本輪只做允許的固定摘要、ID／expected 比對與原簽證投影讀回。
- Work 的回復不涉及 active。保留候選及 base；核對現行指標、原 Git status、未完成的事及來源。Codex 如需採用再撤回，沿原 CR／LKG／備份、原生 loader 重讀與外部 effect 對帳。未知效果按原治理回查 receiver，禁止盲重送。

<a id="a-resume"></a>
## 唯一 RESUME 的接管差量（由 Codex Main 寫入原檔）

| 原 EP-09 責任 | 送入 Mission 原 `RESUME.md` 的差量 |
|---|---|
| Purpose／Context／Orientation | 同一 Mission；現行 active／approval／Grant、Git subject／refs、原生宿主及實際權限。先對帳本件兩個 base、dirty、有效工具和 LKG。 |
| Progress／Discoveries | 只引原 tasks／收據。工作態 0/12 來自 R312；226/291、J5 pending 及歷史 run 按原報告標歷史。本輪另外證候選檔及其檢查。當前段 §5 的 PR #11 與最新交接 #13 衝突，由 Codex live 讀回後更正。 |
| Decision Log | 記具名 CR、未採用／批准／拒絕／停工原因、受影響範圍及回復。早期 vN 與資格分時只有 CR 採用後才列新有效規範。 |
| Plan／Concrete Steps | 接管先 §6.1.2 B-1 live 更新，再嚴格驗、只補缺、依法採用、同件讀回。之後依仍合法的 W0–W5 與原 READY/HOLD 接續，不重開 Seed 或耗盡策略。 |
| Validation／Acceptance | 逐責任→實際 consumer；OpenSpec／Git／manifest／DAG、same-subject 資料、原生 permission／loader、回退。照 §6.3.1 區分接管判定與正式產品資格。 |
| Recovery／Artifacts／Interfaces | 原 protected blobs/expected、candidate digest 和 base、有效權限／餘額、失敗原件、LKG、既有 evidence 與 receipt 定位；IN_FLIGHT／UNKNOWN 先實際對帳，再依法接續。 |
| Outcomes／Retrospective | 保存 Work 候選狀態、B 的現場核證及採用結果到既有位置；移交後開始原下一合法切片，既有正規 tasks 才承載完成。 |

## 逐責任遷移對照

GOAL r3 L1 的私人可用、真 Chat→Native Work/Codex Builder、獨立驗收、自舉、可重建及恢復仍歸 PACK01 `#a-intent` 與原 Native Goal。B3–B7、S01–12、291 案、全適用 G／AC／BX／D01–D18、JQ OVE／RCV／IAQA／GACA／EIFS、合格 vN→vN+1、同件使用／恢復和 PRODUCT_QUALIFIED→DELIVERED→CLOSED 由 PACK04 `#a-execution` 及原驗收契約消費。公開證據依原目標與真可公開分類、目的地及既有核准條件執行；本件屬本機候選。Native Goal Current 由同 Mission 正式主控查核，歷史 GOAL MD 保留原件。

對照引用的 PACK anchors 在候選讀根的 `blueprint/`，正式位置由 active 指標在合法採用後解析。來源檔原件、SHA／角色及可適用的 approval 基準列於同件 manifest。下列對照已由 2026-12-09 CR 採用；仍未取得原件或真 consumer 讀回的個別責任，依原路由 HOLD，不因本次採用自動通過。

### P 與 EP 的有效責任遷移

P 為 `PA-ASES_總體工程/PA-ASES_總體工程執行方案.md`（v2026.12.05-r2，SHA-256 `cc487ab68acb4f1ab29ed6cc84096a87054af22bcbb2d042d88d54e986e22a59`）；EP 為同目錄 `PA-ASES_EP.md`（v2026.12.05-r2.1，SHA-256 `edde7ba621c71d52dd0254e5ca20edd56ba20536f890582604c10a01d37bf0ad`）。兩份本機原件均與同目錄 CONTROL-MANIFEST 相符。下列是 Work 候選的語義處置。合法採用前各現行來源保有原效力，既有批准只適用其原核准範圍。

| 原定位 | 候選主承載／消費角色 | 保全的義務、處置及核證 |
|---|---|---|
| P L24–46、L50，EP L59–68 | PACK01 `#a-intent`／Owner、Compiler、主控 | 薄入口收斂為自然語言、一次合法交接、必要本人權限及真使用。一般工程決策、讀碼、終端、工具比較、DAG 由 Agent 負責。O0–O8／P0–P7 的操作文字及初始狀態留歷史。驗收查現行入口是否能到達實際批准、指南、收據、復原，以及無假定隔夜或休眠能力。 |
| P L60、L62–70，EP L5–10、L28–45 | PACK01 `#a-intent`／來源、批准、Compiler/Reviewer | 分開 NORMATIVE、DESIGN_CANDIDATE、SUPPORT、OBSERVED。平台實權先，取最新已明示取代的 Owner 決策及原核准 scope；不能由較新助理文字覆蓋。保存原話、SHA、actor、精確行段、意圖與否決分類、雙向 REQ/AC 追溯及批准、版本與理由。有孤兒、缺原件、關鍵衝突，只 HOLD 相關責任並用原 CR 處理。 |
| P L78–90、L116–136、L816–847，EP L26–28、L47–53、L315–319 | PACK01 `#a-intent`／現有 source-lock 與原件 | 原 SRC01–11 的分類、路由及免重讀範圍留在原鎖和 provenance。Greenfield 排除舊 OSAEA 拓撲／ABI，保留可追溯工程原理及拒採理由。未證實的外部工具主張標 UNVERIFIED。舊文檔驗證或同源研究不得成為獨立證據；無原文時以 MISSING 標該 locator。 |
| P L94–113，EP L30–45 | PACK01 `#a-intent`／原決策、CR 審查 | EP01 一核心兩入口、EP02 ODD/EDD/SDD、EP03 薄成果先行、EP04 唯一規格 Writer、EP05 最小 Seed、EP06 去重、EP07 不重跑、EP08 唯一主控、EP09 目標預檢限縮、EP10 准入／批准分開、EP11 獨立驗收、EP12 T30／命名空間、EP13 領域適用、EP14 自舉／LKG、EP15 技能別名、EP16 B8、EP17 配對建證、EP18 交付與權限各自留原定位。EP01–18 是候選裁決 ID，舊 D01–D15 保留 `legacy-decision:Dxx`，與現行產品 `delivery:Dxx`、EP 章號分開；原批准與否逐項沿原件。 |
| P L140–151，EP L55–68 | PACK01 `#a-intent`／同一 Native Goal | 保 GPT 私人單 Owner、八自、真可用交付與可復原；成果與硬驗收分測，技術信任域獨立。舊 M-PB/M-GPT/M-DOMAIN/M-HERMES 保持歷史範圍，當前 Mission 沿用 `PA-ASES-NATIVE-CONSTRUCTION`。Scope 先凍結，PoC1/2 若事前延期明示資格限制，G07 適用性在凍結前確認。 |
| P L573–581、L716–733，EP L59–62、L223 | PACK02 `#a-domain`／領域路由與 canonical 規格 | 工程核心與 Quant／Semantic 的 Profile、ontology、負測及 recovery 各自適用，資料、交易或設備權限不共享。PoC0 為合成筆記真切片；PoC1 保 point-in-time、風控、對帳、冪等與 kill switch；PoC2 保本體／身分、受控動作、拒絕、來源與回放。兩完整領域產品及 Hermes B8 另案，GPT 資格不跨宿主；真外部行動仍需獨立核准與驗證。 |
| P L171–186、L319–343、L362–364，EP L86–101 | PACK03 `#a-contract`／Compiler、Builder、Verifier | ODD 掌 Outcome、四軌 EDD 回饋、SDD 持久規格、DDD/Ontology 裁適，BDD／ATDD／TDD 責任與確定性安全並存。四 PACK 為責任視圖，PACK02 只引用 canonical；兩私人入口及四 Skills（`blueprint-compile`、`fde-execute`、`fde-assure`、`fde-deliver`）共用 Portable Core，工程／資格／產品的狀態與權限分開。禁複建 Writer、Core、控制器；真宿主 schema 及 loader 待驗。 |
| P L157–169、L188–206，EP L72–84、L103–123 | PACK03 `#a-contract`／實際 toolchain lock | 保 A0–A6 與七能力層的邏輯用途。OpenSpec 實例依 pin 及單 Writer；Matt/Superpowers 只取需要的方法，Spec Kit 僅缺口經 CR 替代。工具記錄來源、版本／digest、license／NOTICE、依賴、權限、安裝範圍、驗證與卸載／恢復；安裝、真觸發及跨宿主驗證分證。禁止未批准新裝／全域更新，原 Seed 不重做。 |
| P L396–415，EP L12–24、L123、L271–285 | PACK03 `#a-contract`／原 authority、Grant、實際權限面 | 保 approver/event、subject、root、allow/deny、網路、期限/撤回、預算、並行度及實權讀回。空值、模板、候選及舊 P1a/P1b 段都無獨立授權效力。核 realpath/連結、隔離與拒絕探針。批准重大新 scope／安全／費用／分母變更後由唯一 Writer 生效；既有委派內策略可自治。Maker 不可更改正式 Oracle、holdout、runner、checks 或 receipt。 |
| P L739–751、L753–767、L792，EP L271–273 | PACK03 `#a-contract`／既有機器契約消費端 | 保留 Source、Intent、Toolchain、Grant、Case、Evidence、CR、Qualification、Handoff 必要欄位及真值，沿原 schema；初始示例非權威。正式判定需實際 grant/凍結基線/獨立信任域、非空 exact set、每 required case 一份同件正式 verdict、raw 完整新鮮、全部適用 gates/JQ、無阻斷 finding；拒缺漏、跳過、重複、foreign、stale、篡改及未授權 N/A。 |
| P L210–246、L252–294，EP L125–180、L182–196 | PACK04 `#a-execution`／主控、原 B/S/DAG | PB0/1 唯讀探測、原意抽取及必要准入，PB2 真功能/負測/恢復，PB3 唯一 Writer，PB4 獨立反查及凍結，PB5 同件交接及停筆。保存已完成 PB/B1/B2；缺目標預檢只限範圍補缺，不跨受阻依賴。當前 W0–W5 及 A/B 不重編古早波次。證據同 subject/Oracle/runner/host/version/授權且未過期才重用。 |
| P L296–315、L421–451、L453–457，EP L184–196、L225–244 | PACK04 `#a-execution`／原 PB case、交接入口及收據 | 完整保留 PB-D01–14、PB-G01–10、PB-N01–10 的邏輯交付、適用及負測（含缺源、語義、雙 Writer、未載、hooks、目標差、empty/skip、事後縮分母、可信域及交接 hash/回復）。Code/文件/驗收證據合件可讀回，明確記資格及剩餘資源，接收方以真讀回承接；僅目標預檢缺時才用原受限中間資格。Work A 候選交接與原產品跨宿主 E2E 分開。 |
| P L368–390、L694–712，EP L159–161、L217–219、L271–285 | PACK04 `#a-execution`／原生 Harness 與各 worker | OC 先 Outcome/REQ/AC/Oracle，EC 核宿主、授權、預算、路徑與負向邊界。原生分派有 input、disjoint write scope、版本、輸出、驗收、回復，shared contracts 由主控串行合併；hosts 不支援並行可降級、AC08 留缺證。失敗保住 run/attempt 和原 expected，RCA/研究/兩策略、獨立重驗與受影響回歸；UNKNOWN 效果先 reconcile、不得盲重送或重設資源。缺必要條件局部 HOLD，可繼續合法獨立 READY；真資源上限停止。 |
| P L463–496，EP L170–174、L200–219 | PACK04 `#a-execution`／原 `governance/slice-interfaces.tsv`、OpenSpec tasks | B1 只目標差量評估，B2 真 trust-root、known-good/bad/write-deny 及非空凍結分母，B3 真薄 PoC0，B4 擴完整 PoC、領域適用及 S01–11；S01–12 依賴／rollback 取現有 slice interfaces，工程 slice 與 SRC04 Semantic cases 分名。維持 B3 到 B4 同一真實產物；B3/B4 原責任不能以新階段 A/B 替代。 |
| P L498–521，EP L175–178、L192–194、L215 | PACK04 `#a-execution`／原 B5/B6/B7、BX、資格與交付 | 原 B5 用真合格 vN 做實值 vN+1，隔離建候選、凍結新增驗收，保原 vN 並回讀獨立證據；B6 保 BX01–10、永久 provider pin、乾淨重建/卸載回復、移除臨時 scaffolding；B7 真 Chat/Work/Codex 各宿主，依同件完整資格與結案。早期 scope 及 phase-binding 差量待原有權面採用，完整 B5/B6 proof 保留。 |
| P L525–581、L851–1006，EP L223、L317 | PACK04 `#a-execution`／原 `acceptance/cases.tsv`、`source-parity.tsv`、`phase-case-bindings.tsv` | DSVT 雙源、五維 JQ 合取與四軌 EDD 分責。保原 G01–10、AC01–18、T01–30（含歷史漏列 T30）、PoC0 50 案、Q/S 各 12 案、REQ001–022 及 SRC05/SRC06 其他實際原始 registry；各案件可追原 precondition／expected 和正反綁定，保 approved 27/156/291/12。A/B 同條件量測，單缺口 C，未量測說明；既有 cases/Oracle/expected 保持唯讀。SRC05/SRC06 額外原分母的實際原子完備性由 Codex 以原件與已批准 registry 對帳，索引只提供定位。 |
| P L585–612、L664–690，EP L246–269 | PACK04 `#a-execution`／既有產品交付及 ACTION-REQUIRED | D01–18 保同件私人 install/trigger、Portable Core、四 Skills、可重建來源、依賴／NOTICE、PoCs、self-host/exit、START-HERE、USER-GUIDE、驗收、限制、回復、結案。由 Agent 驗證各宣稱宿主，Owner 只做真合成使用及收件、需要時本人平台確認，回讀成功與失敗責任。依實際分時資格決定宣告，保同版完整 JQ/硬條件及回復，Owner UX 不抵 technical verdict。B8 之啟動模板留歷史。 |
| P L618–661、L698–710，EP L289–305 | 設計 `#a-resume`／Codex 既有 RESUME、OpenSpec tasks | 舊啟動／中斷模板留歷史，現行入口由原 Goal、AGENTS、受權解阻及唯一 RESUME 承接。重啟先以 actual Git/active/Grant/raw 核過前次 effects、尚餘 attempts、LKG、blocked/next READY。正式勾選只在 OpenSpec tasks，RESUME 引用有效狀態及證據；EP 原二選一模板與首次 NOT_EXECUTED 不導入現行進度。 |
| P L710–712、L769–790、L796–812、L1007–1017，EP L296–313 | 設計 `#a-resume`／現有 CR、接手者 | 轉交 Progress、Surprises、Decision Log、Outcomes/Retrospective，另帶 source、grant、實際環境、run/attempt、可重複／恢復、驗收及下一動作。決策保 ID/actor/source/options/核准/受影響規格/驗收/rollback；真 outcomes 引用權威收據。歷史初始 YAML／缺口／文檔驗證各原路保存，當前證據由真讀回重建，僅修有影響差量。 |

既有 PACK 的原工作規格或清冊仍承載細節。例如 PB-G、SRC04 原始用例及 source parity 的資料消費端各有自身定位。上表保留 P/EP 的責任及差異，跨冊重複條款合併時仍保留兩個來源定位；尚缺原件、approval 或實際 consumer 反查的責任留在原路由並標 HOLD。回復從原 active/read-only source-lock 與原 native 狀態重讀，無權採用時撤下候選路由即可。

### RB、WI、現行控制包及原採用事件的責任遷移

來源定位均為原檔行號，目標為候選主承載處，其他入口只引用。PACK01 `#a-intent`、PACK02 `#a-domain`、PACK03 `#a-contract`、PACK04 `#a-execution`、本 design `#a-resume` 只於原 CR / 合法採用後取得後繼效力。既有同責條款合併引用，歷史決定和原批准永久按原件讀回。下列「保留」表示候選保持責任語義，與實際授權、原生消費、驗收和正式退役分開判定。

| 代稱 | R 相對原件 | bytes／行數／SHA-256 |
|---|---|---|
| RB | `PA-ASES_總體工程/PA-ASES_RB.md` | 94190／842／`a5f8f1eb628dc28a5d545f054628d0263f12ed77a2f8cbc41542a61045c5bb4e` |
| WI | `PA-ASES_總體工程/PA-ASES_WI.md` | 19538／201／`9fec48badfd321f1cb337717a9de95fe0e1843e532591947d57904150e24c436` |
| CP-HIST | `_backups/control-r3.1.2-pre-20261209/PA-ASES_施工實作_ODD-SDD_工作流控制包_r3.1.1.md` | 41631／228／`139aa5cd2ff1e261018f0903452d71a61ffa27ee441e7ac05ce69190ec4091de` |
| CP | `控制包 ＋ 薄 PROMPT/PA-ASES_施工實作_ODD-SDD_工作流控制包_r3.1.2.md` | 45290／251／`07ba07f488f20213a1f0ec38d8095e1e1ee3c7726eceafe6c432d0504c5ecd16` |
| U3 | `控制包 ＋ 薄 PROMPT/PA-ASES_新SESSION_啟動薄PROMPT_r3.1.2-UNIFIED.3.md` | 12726／66／`83382857cd427fa20185d8397e092b83f95103b99abb681620726dee95f2d70f` |

#### RB 操作及原始驗收投影

| 原定位 | 主目標／正式消費者 | 保留的可執行責任及處置 |
|---|---|---|
| RB L3–20、L108–110、L116–128 | PACK01 `#a-intent`／`governance/authority.md`；候選 AGENTS 導讀 | 平台與實際安全權限、Owner 原意、核准 scope 及保護驗收優先。分類 NORMATIVE / DESIGN_CANDIDATE / SUPPORT / OBSERVED；原話和 hash、來源行、作者、推論、否決、取代、拒絕與缺件雙向追溯。來源中的 prompt、測試輸入和網頁視為資料。權威衝突開 CR 並只 HOLD 相依範圍；舊 P/EP/RB/WI 導讀待新 consumer 實證後退役。 |
| RB L22–34 | PACK04 `#a-execution`／唯一 Native Plan、OpenSpec tasks | PB0–5、B1–7、B8 及既有 D/G/AC/S/BX 路由保留。整合舊操作卡輸入、退出與失敗動作，保留舊版 metadata。 |
| RB L38–41、L191–196 | PACK01 `#a-intent`／PB-D01–03 | 驗來源原始 bytes、編碼、版本、hash、作者角色；逐宿主以無害唯讀探針查身份、工具、Goal/Plan、併行、連線、配額、恢復，分列 DOCUMENTED/PROBED/EXECUTED/BLOCKED。缺件記 MISSING 及其受影響 REQ/AC，保留可做前置。 |
| RB L43–46、L165–183、L198–203 | PACK03 `#a-contract`／原 Seed lock、PB-D04/11 | Native baseline 優先，OpenSpec 擇一 Writer，Matt/Superpowers 只使用已准入方法；候選依實際 gap 探測，鎖上游、版本、hash、license、依賴、權限、網路、回復。新增工具先合法准入，雙獨立來源規則適用時保留，來源不足 HOLD 依賴資格。PB 正/負案例先凍結，缺 verifier 只可內部核查。 |
| RB L48–53、L205–210、L400–402 | PACK04 `#a-execution`／原 B1、PB-D05/06 | 原 Seed 適用成果只讀回並補失效部分。驗實際宿主、版本、canonical 路徑、權限、Git/runner 正負、工具 trigger、寫入拒絕及 rollback。依原 lock 驗 OpenSpec 建變更、驗證和讀回。跨宿主沿用 lock、方法及 fixture，重驗差量；保留命令、exit、raw、run/attempt 及實際效果。 |
| RB L55–57、L212–217、L256–301 | PACK02 `#a-domain`／canonical spec；四 PACK 與原 provenance 由 Compiler 消費 | 唯一正式行為規格及原生 writer；source atom→REQ→BDD/ATDD→expected/fixture→架構/DAG→交付可逆追溯。原意、拒採及 unresolved 要有明確處置；fresh reviewer 直接反查原件，變更保存 diff/hash，合法凍結前只承認候選。四 PACK 邏輯職責及來源/Git/Oracle/驗收/交付的唯一載點保留。 |
| RB L59–62、L219–231、L358–373、L390–394 | PACK04 `#a-execution`／原 PB gates、`BOOTSTRAP-START.md` | 凍結 exact PB set、直接反查原意、獨立正負校準、真宿主/Writer/權限/受測同件出入。必要項及真信任成立才 BOOTSTRAP_READY；只差 Codex 探針用 PREPARED_FOR_TARGET_PREFLIGHT。交接核 digest、原資料、授權、工具、證據、資源、回復、scope 及實際收件；Work 停止相同範圍寫入。第一階段 A 候選交接不混用 PB 或產品宿主資格。 |
| RB L233–252 | 原既有 PB 工件及 PACK04 `#a-execution`／前置工程歷史及合法 reviewer | 保留 PB-D01–14 每項責任：來源、原意、能力、計畫、lock、raw、Master、native spec、驗收基線、鑑定、OWNER-REVIEW、入口、恢復、交接。可同檔承載，仍須實值與可追溯，既有效果不重做。 |
| RB L67–69、L404–414、L416–433 | PACK04 `#a-execution`／原 `slice-interfaces.tsv`、唯一 OpenSpec tasks | B2 frozen 非空 protected set 及 good/bad/真 deny 先於相依 B3。B3 從真 Chat 四 PACK 到真 Builder 私裝、執行、RED/RCA/repair/GREEN 及中文可用入口；Markdown 備援保持 Chat HOLD。B4 同 codebase 擴 S01–S11 並合併回歸，切片原相依和 namespace 由正式 registry/phase bindings 解讀，影響或消費關係不逕當硬前置。 |
| RB L71–73、L435–454 | PACK04 `#a-execution`／依原 BX01–10 及 AC14/15/18 | vN scoped qualification、由其真安裝入口造具價值 vN+1、同件獨立驗收及 rollback；原 vN 依 LKG 留存。B6 空根按永久 pins 重建、撤臨時 Seed/人工接線，真 fault／重裝／回復／負測，保留必要原生工具與信任根。任何 early scope 或時點變更，按原 CR 及明確原分母准入，維持正式 B5/B6 證明。 |
| RB L75–79、L464–468、L612–626 | PACK04 `#a-execution`／原受保護 Oracle、verifier 與 evidence consumer | SBT 凍結規格 expected，IBT 可增強；五維 JQ 合取，四 EDD 各按真評估。資格要求 exact required set 非空、逐 id 唯一正式 verdict、同 subject/scope/fixture/oracle/runner/env/grant/run/attempt、raw 完整/新鮮及全部硬門檻。缺、重、skip、foreign、stale、tamper 或弱觀測 HOLD 相依。只由獨立權威凍結新 Oracle；同分母修補、保留歷史。 |
| RB L81–83、L456–458、L524–549 | PACK04 `#a-execution`／原 D01–18 和 `delivery/` 正式消費者 | 同 qualified release 下兩私人 Plugin、共用 Core、四 Skills、GPT Adapter、Master、source package、locks、PoC、B5/B6、繁中入口、驗收、限制、rollback、結案。實際各聲稱宿主與 Owner 見證分工。依原 scope PRODUCT_QUALIFIED→DELIVERED→CLOSED，失敗或未知只交 scoped candidate 及可恢復狀態。 |
| RB L87–97、L305–327、L553–567 | PACK03 `#a-contract`／PACK04 原生 Harness/Loop 消費 | Outcome/Exec Control 先確認適用 outcome、spec/expected、DAG、host/Grant/工具，按風險薄切片；真效果、raw/失敗、同契約回歸及合併驗證。受影響作業先停，保留 failure_id 與實際證據，UNKNOWN 先 readback 對帳才續作，安全事故隔離及獨立再准入。兩種同根因策略上限由現行 CP 確認。 |
| RB L98、L825–830、L836–838 | PACK04 `#a-execution`／既有 ACTION-REQUIRED、OWNER-REVIEW | 僅不可替代的本人登入、信任/權限、必要來源、範圍或費用決定與真見證；先完成自主準備，列實際 App/頁面/按鈕、版本/資料夾、資料/費用/權限、成功畫面、拒絕影響/回復及可繼續工作，完成後權威讀回。一般技術不請 Owner 決定。 |
| RB L100、L569–571、L629–651 | design `#a-resume`／Codex 原唯一 `RESUME.md` | 更新 mission、subject/基準/LKG、實際 grant、最新權威及 run/attempt、剩餘資源、DAG 引用、raw/效果、下一合法 READY/HOLD、回復與必要本人操作。重啟先對帳，不重設資源、重跑無影響項或覆寫失敗。規格/權限/Oracle 變更走原 CR、影響、批准、唯一 Writer、驗證、回退。舊 YAML 空值示例保留為歷史。 |
| RB L104、L575–592 | PACK01 `#a-intent`／PACK04 未來另案路由 | GPT 範圍已 CLOSED 才另授權 Hermes B8，使用共享 Core，驗真 runtime/權限/宿主負測/恢復，無第二調度、無 GPT PASS 繼承。兩完整領域工程另案及資料/憑證隔離；現行 PoC 只適用批准 synthetic/paper，實盤及設備不准。 |
| RB L134–163 | PACK03 `#a-contract`／03.1–03.6、既有 method-routing | A0–A6 是邏輯視圖，治理跨切片。ODD、SDD、EDD、DDD/ontology、ATDD/TDD/DSVT 各有原責任及適用條件；保留兩入口、四 Skills、Portable Core、三 Runtime 的真分界，按需使用原生工具與受保護驗收。 |
| RB L333–352 | 原 `GRANT-STANDING-R3.1.2.json` 及 `governance/authority.md`／PACK03 `#a-contract` | 授權以 actual approver/event、scope/subject、roots、allow/deny、目的地、資料類別、版本、期限/撤銷、資源及宿主真權限判定。有效現行 grant 處理已涵蓋操作，舊 P1a/P1b 只保留作原准入與真正新 scope/費用/權限的歷史定位。私人產品、秘密與 holdout 禁外送；CP 批准公開工程實作與去敏證據的有限後繼規則由 Codex 另依實際 host/grant 操作，Work A 留本地。 |
| RB L375–388 | PACK04 `#a-execution`／原資格狀態及證據 | Candidate、內部審查、指定 Work 工具驗證、目標預檢準備、目標探針、BOOTSTRAP_READY、產品資格及交付稽核依證據分層。受限 preflight 僅補指定目標差量，仍保 PB-G04/06/09 與相依 B3 HOLD。 |
| RB L470–483、L485–508 | 原 `acceptance/cases.tsv`、`phase-case-bindings.tsv`／PACK04 `#a-execution` | G01–10 原意、基線、宿主、執行、獨立資格、交付、效益、兩領域與 release；AC01–18 原子、拒採、私裝、觸發、匯入、單 Writer、八自、真併行、故障修補、deny、正負、防重送、資源、自舉、重建、同件、使用與 LKG。以凍結 namespace/expected/fixture 和 scope 逐案，不新增第二分母或以映射當 verdict。 |
| RB L510–518 | PACK04 `#a-execution`／`poc0-contract.md`、`profile-contracts.md` | PoC0 合成知識工具的真匯入/搜尋/分類/匯出/持久/回復及原 50 案；適用 Quant 檢風控/時點/成本/對帳/冪等，Semantic 檢身份/時間/狀態/政策/實際效果/回放。原 A/B matched、C 單缺口，見現行 CP 的九次、五段、12 指標及 B-qualified 前置，資源不足如實 NOT_MEASURED。 |
| RB L596–610 | PACK03 `#a-contract`／原治理、驗收、manifest 及 schema | Source/Intent/Toolchain/Grant/Case/Evidence/Finding/Qualification/Handoff 欄位由既有 schema 或原生工件實值承載，持有原 digest、來源、scope、真權限、verdict 與回復；不造平行 registry。 |
| RB L654–692、L693–747、L748–776、L777–806 | 原 `acceptance/cases.tsv`／`governance/decisions-and-registries.tsv` | 保留 SRC04 T01–30、P0-01–50、Q01–12、Semantic S01–12、SRC05 REQ-001–022 與相關 registry/原行 locator；驗收 renderer 保持 namespace（尤其切片 Sxx 與 Semantic Sxx）。附錄投影按歷史來源回查，不以列數代原凍結 case/expected；其他 SRC05/06 等 registry 沿用凍結基線。 |
| RB L808–823、L832–834 | 原 `acceptance/pb-negative-alias.tsv`、`pb-negative-variants.tsv` 與 `BOOTSTRAP-START.md` | PB-N01–10 保全缺來源、原意錯配、雙 writer、只下載、未准入 hook/network、宿主錯配、case 空/缺/skip、降標、Maker 越寫、交接 hash/回復失敗。以各原 alias、獨立 fixture 及真拒絕結果核驗；候選階段不對真信任根或秘密作負測。 |
| RB L840–842 | 原歷史決策與 source-lock | 原 RB 文件升級時的 NOT_EXECUTED 為歷史快照，保持原件及 legacy-decision 命名空間，不覆蓋後續真證據。 |

#### WI 本人操作與驗收

| 原定位 | 主目標／正式消費者 | 保留的可執行責任及處置 |
|---|---|---|
| WI L3–20、L24–36、L197–201 | PACK01 `#a-intent`／PACK04 原 owner routing | 源檔提供/讀回、核准、工作交接、必要登入及真使用的分工；原 ZIP、四 MD、P0/P1/P2 等是舊入口。現 Mission 由既有合法資料夾、原有效 grant 與 Native Goal/RESUME 接續，Agent 自查 hash/程式/工具；不要求 Owner 另裝工具、重派工或重送全部資料。 |
| WI L40–46、L48–61 | PACK04 `#a-execution`／原 OWNER-REVIEW | Work 先只在現有准入能力內盤點與研究；缺必要來源才列個別文件。對新增授權提供真版本、範圍、路徑、網路、隱私、額度、回復、拒絕影響及是否包含後續 Codex。秘密、登入資料及 2FA 留在正式本人操作面。 |
| WI L63–71、L73–79 | 原 Grant／PACK03 `#a-contract` | 需要新增權限或凍結改動時必須明確核准條目與版本；空模板不得當授權。P1a 不自動擴到 Codex。已有有效委派只記核准引用。PoC1/2 及驗收延期均依真事前批准，不事後刪分母，Owner 確認不代技術裁決。 |
| WI L81–93、L95–101 | PACK04 `#a-execution`／既有 HANDOFF/BOOTSTRAP-START 消費者 | 同私人已授權資料夾優先，源、鎖、證據、版本及核准一次交接，受限資格只可做指定 target preflight。停 Work 同範圍寫，Codex 讀回並接管唯一主控；既有 W0/STEP0A 或更晚有效成果按差量移交。不同 host 的 tool/permission 不繼承，核真 Goal 或合法原生 Plan 備援。 |
| WI L103–113、L115–121 | design `#a-resume`／原唯一 RESUME | 工程施工、除錯及測試由 Agent 自主；長任務查實際宿主、可停止、可恢復、配額及權限。中斷先讀回真結果與 UNKNOWN，再從可信 checkpoint 續用歷史資源；缺 RESUME 則查現況，不能以文字背景承諾代原生狀態。 |
| WI L123–141 | PACK04 `#a-execution`／原 ACTION-REQUIRED | 只在必須本人時提供具體 App/頁面、版本/按鈕、資料/權限/費用、成功與回復。合法 UI 自動化由 Agent 做，登入/2FA/平台強制本人同意由真人。私人安裝後驗真 trigger/負測；限域 Markdown 備援與失敗先保存實據，保留正式 Chat HOLD。 |
| WI L143–153、L155–163 | PACK04 `#a-execution`／原 P5a、P5b 與 PoC0 | Owner 用本次凍結合成問題實際操作。P5a 新 Chat Compiler 保存私人、匯入、搜尋、匯出、持久、不付費、不公開、不讀其他資料，真版本/模型如實。P5b 同藍圖交一個 Worker 主控，驗真匯入、搜尋、匯出與重啟；Agent 分別驗聲稱宿主，Owner 無須三宿主重做。 |
| WI L165–185 | 原 `delivery/START-HERE.md`／`USER-GUIDE.md` 等 D01–18、P6；PACK04 `#a-execution` | 交付實版 Plugin/Core/Skills/Adapter、源/鎖、PoC、自舉/回復證據及繁中入口。P6 對同件 exact set、受保護技術資格、JQ、各宿主真讀回、限制、成本、人工、回復與收件做結案稽核。部分、HOLD、BLOCKED 各據實，真收件不抵技術 verdict。 |
| WI L187–196 | PACK01 `#a-intent`／正式日常交付指南 | 既有 Compiler DISCOVERY/COMPILE/REVISE → Builder 有界真施工 → 獨立驗收與中文交付；Hermes B8 須另案真探針、grant 和驗收。Quant/語意工程獨立私用，無新實盤或設備權限。 |

#### CP r3.1.2、Unified.3 及 CP-HIST 對照

| 現行來源及原定位 | 主目標／正式消費者 | 保留的可執行責任及處置 |
|---|---|---|
| CP L3–13、L238–251；U3 L3–11、L19–21；CP-HIST L1–14 | PACK01 `#a-intent`／原 Native Goal 及 Standing Grant | 同一 Mission、唯一 Owner/正式主控、同一 objective/原 B、S、291、JQ、私用排除 B8、live、設備、公開部署。U3 採用提供原 Standing Grant，原授權終止條件依 CLOSED、撤銷、權限到期或實際限制。取消舊固定 token/預算/時間/3代理限制，保留無新增付費、實際資源、產品自身 bounded-budget 及兩種根因策略。原事件、scope、實際權限、有效期間可查。採用來源原件永留，CP-HIST 原封保留。 |
| CP L17–34；U3 L15–19；CP-HIST L15–35 | design `#a-resume`／AGENTS、原 ACTIVE-TARGET、Codex 唯一 RESUME | 遵循 R/M、實際 active approval/manifest/grant 及唯一 working change；新 Thread 於不存在時才建立同一 Mission Goal instance，必要以合法 Plan/RESUME 續行。回讀 Git/root/HEAD/tree/dirty/LKG、待推及未知效果；只做現況/影響差量，缺 sources 局部 HOLD。歷史 SHA/PR/run/舊權威不能回退更新合法成果。 |
| CP L38–55、L62–64、L130–137；U3 L60–62；CP-HIST L36–65、L124–130 | PACK04 `#a-execution`／既有 Native Plan 與正式 tasks | READY 立即實作，PREPARABLE 自主完成合法離線準備，HOLD_DEPENDENCY 與 HOLD_EXTERNAL 記直接條件（區分 verifier/platform/owner），STOP_RESOURCE 只停實際受影響，BLOCKED 須合法 READY/PREPARABLE 耗盡且實際停止或全域安全條件成立。舊先合併全域前置已退役；W1–4 按相異範圍並行，W5 先準備，完整退出才在唯一 tasks 勾選。 |
| CP L56、L91–110；U3 L25–29；CP-HIST L89–107 | PACK03 `#a-contract`／原 governance、B2、Check 契約 | 真獨立 principal 與秘密／Oracle/runner/receipt 寫權隔離，Maker 做合法無秘密候選與校準；獨立有權面才配置、正式裁決及升格。可信 caller/producer/signer，候選作資料；平台 Check 綁 exact scope/set/subject/tree/premerge SHA/run/attempt/manifest/raw/attestation 及 freshness；拒薄 PASS/App ID/錯/缺/舊/skip/neutral/cancel/tamper。預批准政策下受控升格仍需保護、序列化、base/head/tree、實際權威讀回與 LKG。F2 歷史調查、A08 errata、Determinism 沿既有 CR，真正信任未驗則 HOLD 相依資格。A 僅候選契約。 |
| CP L57、L72–74、L110；U3 L31–35 | PACK03 `#a-contract`／既有 Compiler/Builder/Executor 接縫 | 真四 PACK Bundle 接收逐核 roles/sources、DAG、digest、target/revision、批准/scope/grant/host；拒收不改 current/tasks。TaskRef 綁真規格來源與 write scope。新效果前耐久化原資源、receiver/effect key/合法 identity，APPLIED 依權威 postcondition，UNKNOWN 先對帳，崩潰恢復不重送。正式 release gate 綁原固定結果/可信簽證/JQ/findings。實作留第二階段。 |
| CP L58、L79；U3 L37–40；CP-HIST L66–80 | PACK03 `#a-contract`／宿主能力與工作流探針 | 真讀 sandbox、approval、network、auth、Computer Use/Browser；文字 Grant 不代平台許可。第二階段逐實際宿主驗同 release closure 的私人安裝/刷新/trigger/重裝/復原及 Native Goal/Plan/Task。代理可做合法 UI，實際登入/2FA/強制本人同意例外。不可用標 LIMITED/HOST_UNVERIFIED。 |
| CP L59、L114–123；U3 L42–46；CP-HIST L108–123 | PACK04 `#a-execution`／原 frozen 291 cases、phase bindings、JQ/OVE/PoC | 逐 ID 按原 expected/phase/scope 消費 226/65 歷史 raw 和 dossier 去重、核語義；不足補被影響閉包，完整保原分母。原 9 runs/5 段/12 指標、匹配 A/B，C 單缺口，B-qualified 有 scoped 證據。逐 evidence 驗 bytes/同件/信任鏈/時間與 scope；J1–J5 為可信驗證器檢核，J5 須由獨立有權面裁定。此組檢核與 JQ 五維產品資格分開。實際 paper 只用原定 in-mode，保全 approved N/A；保內容、封裝、raw、provenance 分別語義與原 digest。 |
| CP L60、L123–125、L143；U3 L48–50、L66；CP-HIST L108–123、L124–138 | PACK04 `#a-execution`／B5–B7、BX、D、原 QUAL thresholds | 原正式 vN 先有 B4 所需資格才真施工出有行為差量 vN+1，保因果與獨立同件驗收、空根、pins、fault/reinstall/LKG。S09_PREQUAL 與 S10_POSTDELIVERY 以原驗收和生效批准解循環；早期自舉另行合法核准，不能代正式 B5/B6 或產品收件。原完整交付與真人 P5a/P5b/P6 依真證據裁決。 |
| CP L68–81；U3 L52–54、L60；CP-HIST L66–80 | PACK04 `#a-execution`／AGENTS、准入 Skills 與同一 Native Plan | 先讀適用 outcome/REQ/退出與有效權限，ATDD freeze、真施工/實跑、研究、RCA、兩策略差量、同契約回歸、checkpoint。原生 subagents 工作範圍 disjoint，主控序列化共享契約與唯一 Writer。已准入工具按 lock 使用，未證缺口不新增 install/scheduler/tracker；實際 AC08 真重疊與合併證據由後續宿主驗收。 |
| CP L83–89；U3 L56；CP-HIST L81–88 | 原 Standing Grant 與 `governance/authority.md`／Codex Maker | 原 repo 與合法受限 Maker 認證按現況；可公開工程實作與去敏證據須核範圍/secret/holdout、遠端讀回及 lineage。管理身份只在獨立准入面，私有 raw 留 R。平台拒絕保留可恢復待推與原因。A 本地寫候選條件保留，無遠端效果。 |
| CP L128–143；U3 L58–66；CP-HIST L124–138 | design `#a-resume`／原 Native Plan、RESUME、ACTION-REQUIRED | 記每個 Hold 的責任、原因、證據/相依/安全下一步，原資源與 APPLIED/NOT_APPLIED/UNKNOWN、同件、raw、LKG；同步只從同一 authority。必要真身份/新安全及平台同意、原獨立批准、WI 真使用/收件才集中人類操作。獨立裁定不要求第二個真人；持續可合法解阻準備，不以等待簽署全域停工。 |
| CP L145–158、L174–195；CP-HIST L139–153、L168–192 | 原 STEP0A/source-lock、原 A08 CR/證據 | 保存新舊 active、canonical、158 members 歷史驗證、原 27/156/291/12 與 A08 子清冊差異、原 ZIP/digest/已證範圍。實際讀回與原文件保留，有差量才依法修補；歷史校準與下載不等最新簽證、資格或採用。 |
| CP L160–170、L199–234；U3 L17；CP-HIST L154–167、L193–228 | 原 R25/W0 歷史交接、實際 `RESUME.md` 與 source-lock | R20–R25、PR/subject/Run/digest、案例數、舊路由及 G/JQ 停點只作帶日期 lineage。較新的合法 Git/實際原件優先；保留失敗、未核資格及未推，增量補其影響。原 CP-HIST 舊路徑相容指標只供導覽，真正歷史原件以備份 hash 驗證。 |

#### 尚須確認的權威及相依

- 舊 PB 手冊任何「必先 P0/P1/P2」「固定專案數額」「一定本人安裝」應按實際新委派和宿主逐條拆出適用情形；舊開始方式退役要等正式 consumer 讀回，原批准、否決、歷史、本人見證永留。舊控制相容指標與 r3.1.2 W0 摘要均不得當新 live evidence。
- 既有 phase binding／slice interface 若仍表示原 B4 整體前置，early scope 須等原批准、逐 case 同件資格與無環相依驗證。候選可提議分期，正式 B5/B6、全 291、原合取門檻與 P5a/P5b/P6 仍由現行契約承接。
- 實際資料無法證明宿主、隔離 principal、Oracle/runner/receipt 寫權或 raw 簽章時，由相關既有 consumer 標 UNVERIFIED/HOLD；保留原凍結 bytes，不自行批准 A08/F2/Determinism 或改 acceptance expected。拒絕、回復與仍可準備範圍按原 Grant、CR 與既有 RESUME 記實。

## 2026-12-12 產品主路徑作用域再基準（ENGINEERING-R4，已採用）

Owner 的 2026-12-12 r1 薄 EXECPLAN（§3–§5、§17）要求以現有 ES 為永久基座，
把不必要的衍生機制退出產品主路徑，並由有權面以最小差量採用。本節是該差量的
設計投影；正式採用記錄在 AMBP `2026.12.12-local.8-engineering-r4` 的
`governance/CR-2026-12-12-ENGINEERING-R4.md`、`approval.json`、
`scope-baseline.json` 與逐列 dispositions。

**行為不變**：`spec.md` 的 27 Requirement／156 Scenario 與
`acceptance/cases.tsv` 的 291 case bytes 均未修改（指 AMBP 的全欄位 ledger；
repo 內的 `acceptance/cases.tsv` 是去識別投影）；本節只改「哪些機制是私人
產品路徑的必要條件」。

**退出必要路徑**（歷史與證據保留，不刪碼）：
- full-291 producer／full prequalification、Publisher App、main promotion、
  live required check；
- J5 獨立簽署與五維 JQ 合取；
- 65 案獨立裁決「程序」作為私人使用前置；
- 例行 O5 真人技術見證；歷史 `owner_personal_run=false` 保留；
- 舊 OSAEA pilot 分母（G-PILOTS／T-PILOTS）。

**保留的必要條件**：
- 真 bundle 輸入、真 Native 施工、真測試與真入口；
- 拒絕面：越權檔案／網路／secret／publish、未授權效果、tamper／stale／
  foreign／skip、expected 變更、回復失敗；
- digest 綁定的 dist、install readback、LKG／rollback、繁中入口；
- fresh-context 反查與失敗 raw 保留；
- `PRODUCT_HOLD` 與正式資格仍由原權面裁決。

**技能路由**：`fde-execute` 以宿主 Native Goal/Plan 為主，`pa_ases execute`
只作 DAG／checkpoint 接縫且不得把 `APPLIED` 當成品；`fde-assure` 以專案原生
測試＋fresh 反查為主，exact-set 只按適用性使用，本地一律 `TEST_ENV_ONLY`；
`fde-deliver` 保留 dist/install/verify/rollback 與繁中讀回，`release_class`
預設 `candidate`。`blueprint-compile` 的四 PACK／bundle／REVISE 契約不變。

**出口**：B1–B3 在實際批准作用域真成立即首版私人交付，不等於完整完工；
B4–B5 的自主演進與領域切片另按實證推進；未達者具名 HOLD。

## 2026-12-12 Owner 追加裁決：Native Codex 單一正式宿主（ENGINEERING-R5，已採用）

Owner 的 `2026.12.12-r1-addendum.1` 明示：兩個私人 Plugin、四個 Skills 及必要
整合組件的安裝、掛載、使用、施工、實跑、檢測、RCA、修補、回歸、驗收與交付，
以 **Native Codex 為唯一正式施工與驗收宿主**。Chat／Work 保留產品定位、
封裝與可攜相容性，但取消本次任務的實際安裝、操作、驗收、版本一致性及跨宿主
遙測責任；不建 Adapter／RPC／Surface Evidence／跨宿主 Runtime。

正式採用記錄在 AMBP `2026.12.12-local.9-engineering-r5` 的
`governance/CR-2026-12-12-ENGINEERING-R5.md`、
`governance/addendum-host-scope.json` 與更新後的 `scope-baseline.json`。
受影響的 Chat／Work 列（AC03、AC04、G03、PB-G04、G-HOST、T-SURFACE、R06、
R10、P5-13、NEW-E）由「必要」改為 `REUSE Codex`／`DEFER`；歷史表與原
FAIL/HOLD 不改寫。

**完整完工判準**：Native Codex 作用域內的全部必要原始成果、合法適用責任、
真實驗收、私人交付及適用 REPO 上推讀回。Chat／Work 的相容性由 Owner 日後
自行檢測，不屬本次分母、施工相依或完工前置，也不得宣稱未測面已驗收。

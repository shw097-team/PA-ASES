## 1. 原生產品施工；先決 B2、凍結、授權與信任根，不是編制進度

- [ ] 1.1 slice:S01 — 原意 ledger、來源狀態、雙向 trace、缺件及衝突偵測。依賴 B2；退出觀測：SRC04:T01/T02/T03。失敗保留該切片 evidence，回到上一已驗版本。 來源 atom 按否定、條件、例外分解。G01/AC01/02 做雙向 exact set。
- [ ] 1.2 slice:S02 — Compiler DISCOVERY/COMPILE/REVISE，四 PACK 及合法增量。依賴 S01；退出觀測：AC01/02；變更保留舊版。失敗保留該切片 evidence，回到上一已驗版本。 實際 REVISE 讀回兩版本及原否決／受影響回歸（AMBP:COMP-REVISE）。 輸出 S03 可匯入之同版 bundle、manifest/target hash；錯 member/digest 不改 current/task。 僅准文檔根，候選輸出與施工交接分判；必要原件／真覆核／合法核准任缺不交受影響 scope，仍保留繁中局部結果。
- [ ] 1.3 slice:S03 — Blueprint import/validate、schema、ref/version roundtrip、非法/缺件拒收。依賴 S02；退出觀測：AC05；破壞引用必拒。失敗保留該切片 evidence，回到上一已驗版本。 先驗 manifest/schema，再驗安全路徑與 refs；壞 subject 無可觀測寫入。
- [ ] 1.4 slice:S04 — 真 GPT surface adapter、能力探針/版本/合法降級。依賴 B2；退出觀測：AC03/04；各面實際調用。失敗保留該切片 evidence，回到上一已驗版本。 逐真宿主 APP 入口／private install、allow/deny、觸發及卸載，不能借用 Work。 逐宿主×技能記 core/package digest/run/私裝→真觸發→卸載；T05/T06/SRC06:T-SURFACE 不互借。
- [ ] 1.5 slice:S05 — 一個主控、Goal/Plan、DAG、bounded budget、stop/resume。依賴 S03/S04；退出觀測：AC07/13；資源耗盡停。失敗保留該切片 evidence，回到上一已驗版本。 同版基座可直接引用一次；未知或不等效接縫重做真 thin；AC13 驗原餘額。 `fde-assure` 在執行受影響範圍前驗真保護及 Oracle/runner；缺漏 HOLD、零新效果。B3 用 SRC06:T-E2E。 Admission 分欄核已准／可量／可強制四種限額與短切／長跑分流（SRC05:T07、CTRL01:AC13）；未知、沿用、證據漂移重開薄切三分支（AC07）。
- [ ] 1.6 slice:S06 — ATDD/BDD/TDD、DSVT、spec-to-test、contracts、適用 eval。依賴 S03、protected oracle；退出觀測：SRC04:T09/T10；SBT 與 IBT。失敗保留該切片 evidence，回到上一已驗版本。 B3 thin PoC0；B4 全 P0-01–50；適用 Q01–12、SRC04:S01–12 各獨立。T09/10 不是完整退出。 B3 薄 subset = SRC06:T-E2E/T-NEG/T-RAW、SRC04:P0-01/04/24/31/32/48；採既有切片的薄貢獻，不等 full S09。B4 同 repo 依 [phase-case-bindings](../../../acceptance/phase-case-bindings.tsv) 跑完整 50、各域適用集合及 O2D T28/AC-018/G07；非以工作目錄或列數替代真獨立 verdict。 合成研究先登記 H0/H1、benchmark、trial/stop/判定式，獨立封存後才出研究資格（SRC06:T-Q-SCI）；不影響獨立軟體結果。
- [ ] 1.7 slice:S07 — 真 native subagents 併行、工作區隔離/合併、回歸。依賴 S05/S06；退出觀測：AC08；合併後觀察回歸。失敗保留該切片 evidence，回到上一已驗版本。 真平行兩個 disjoint worktree → merge 同 candidate/contract → 受影響回歸，串行不算 AC08。
- [ ] 1.8 slice:S08 — 真失敗、根因研究、策略修補、回歸、有限重試。依賴 S05/S06；退出觀測：AC09；同 oracle 修補前後。失敗保留該切片 evidence，回到上一已驗版本。 保存 seed defect RED、同 Oracle GREEN、策略與剩餘重試。 另綁 SRC06:T-NEG 的 RED/同 Oracle GREEN。 實際已發安全事故停涉事效果，保事件、隔離或撤銷，由合法人工裁決與重新准入解除，普通 GREEN 不解除（SRC05:AC-014）。
- [ ] 1.9 slice:S09 — 獨立 verifier/JQ、exact set、raw subject binding、tamper/skip/stale 拒絕。依賴 S06；退出觀測：AC10/11；原始 FAIL 不得改判。失敗保留該切片 evidence，回到上一已驗版本。 受保護判定逐 ID 檢 subject/scope/oracle/run/raw；拒變更、skip、foreign。 驗真 candidate verdict；SRC04:T16–23/T29、SRC06:T-SET/T-SKIP/T-STALE/T-EMPTY/T-RAW/T-RERUN 分別拒收或保原記錄。B2 已有配置/校準不是產品 verdict。 資格以樹和行為資產閉包／實際交付 artifact／真 Host/Receiver／完整 finding 串接，不只看同 commit/latest PASS（SRC06:G-EVIDENCE）。
- [ ] 1.10 slice:S10 — 私人安裝、繁中可用入口、交付與結案。依賴 S08/S09；退出觀測：AC16/17；安裝後中文操作。失敗保留該切片 evidence，回到上一已驗版本。 SRC04:T30 私裝／未授權公開拒絕／復原，D13–18 實體同版中文交付。 B4 只判 scoped 交付能力；B7 在最終版本逐面私裝，重新讀 D01–18，不可提早稱 CLOSED。 D13/D14 同版繁中入口涵蓋 Chat→Builder→使用/停止；D18 獨立於已交付，缺真資格／回復不標 CLOSED（AC07/16/17）。S09 可先協調有權真宿主的隔離私裝／trigger／使用／回復蒐證，不需先有 S10 的正式交付；獨立判定後 S10 只交同一 digest。
- [ ] 1.11 slice:S11 — 真中斷/恢復、未知副作用 reconcile、rollback、版本切換。依賴 S05/S08/S09；退出觀測：AC12/18；重啟且無重複效果。失敗保留該切片 evidence，回到上一已驗版本。 UNKNOWN 不盲重送，恢復 APPLIED/NOT_APPLIED/UNKNOWN 分支與預算；SRC04:T30 rollback。 確認舊 run 已停，再核 grant、HEAD/tree/dirty、收據、原餘額及 pending effect；未證只讀不可取得第二寫權（SRC05:T11、SRC06:T-RECOVERY）。
- [ ] 1.12 slice:S12 — B5/B6 self-hosting、clean rebuild、Bootstrap Exit。依賴 S01–S11；退出觀測：BX01–10；乾淨環境重建並切回。失敗保留該切片 evidence，回到上一已驗版本。 合格 vN 真入口做 vN+1，完成 B5/B6、AC14/15、BX01–10；不能只有文件。 B5 已合格 vN 以真入口生成隔離 vN+1 並取得獨立結果；B6 移走臨時 scaffold、由 pin 真空重建、保永久 providers、實際讀回 LKG；兩階段各自驗收、全 BX01–10 及 AC14/15。


## 原清單消費規則（2026-12-09 已採用；勾選仍由正式 Writer 依退出證據核銷）

- Codex 原 Main 依 design 的同件交接核對新舊 active、同版 frozen 原件、受影響路徑及 Grant 後，才按原效力使用此 working change。Native Plan 只投影原切片；只有既有原退出與實際受信結果成立才由正式 Writer 勾選。
- 本次 A 階段編制、技術 smoke 及合法接管另由同一 Mission 的既有 design／HANDOFF／RESUME 承載。S01–12 維持原依賴、TaskRef、退出、原預期及發布前置。產品作用域與相依未符時使用原局部 HOLD；可行的 READY／PREPARABLE 依既有權限繼續。

## 2. 2026-12-12 產品主路徑再基準與首版私人交付（R57）

依 ENGINEERING-R4 的作用域再基準施工；原 1.1–1.12 的歷史依賴與 expected 不變，
本節只投影新作用域的必要工作。勾選仍由正式 Writer 依真退出證據核銷。

- [x] 2.1 作用域再基準依法採用：AMBP r4、CR／approval／scope-baseline、291／156／35／27 逐列去向，spec 與 AMBP cases bytes 不變（repo 的 cases.tsv 是去識別投影）。退出：G-BASELINE PASS、spec／cases 與 r3 相等。
- [x] 2.2 四個 Skills 的產品主路徑切換：三個 FDE skill 改走 Native 施工／成熟驗收／真交付；`blueprint-compile` 契約不變；plugin-dist、packages 與 manifest 同版重建。退出：loader／package readback、路由契約測試、舊版可回復。
- [x] 2.3 V1 陌生專案真 E2E：真 bundle 輸入、真實作、真測試、真入口與繁中輸出；不得以 `APPLIED` 或報告代替。退出：新產品檔案、測試 raw、實際執行輸出。
- [x] 2.4 0.2.0 私人建置與安裝：dist digest、逐檔 readback、繁中入口、backup／rollback 回 LKG。退出：install-receipt、verify、rollback 實跑。
- [x] 2.5 V2 負測與修補回歸：真缺陷 RED→同 Oracle GREEN、拒絕面（錯件／篡改／越權／缺備份）與中斷恢復。退出：同件 raw 與回歸。
- [x] 2.6 適用 REPO 上推與讀回：去敏實作／證據／交付說明，遠端 commit/tree 與內容 digest 讀回。退出：remote readback。
- [x] 2.7 唯一 RESUME 核銷：實證、限制、LKG、下一 READY 或具名 HOLD。

## 3. 2026-12-12 自舉、恢復與領域代表切片（R58）

- [x] 3.1 V3 自舉：安裝版 0.2.0 執行 compile／import／execute／build／install 產出 0.2.1；真缺陷（build 用工具版本標記 target）已修，0.2.1／0.2.2 自建標示正確。
- [x] 3.2 真中斷與對帳：pytest 中被真正 kill → `BLOCKED_UNKNOWN` → 新增 `reconcile`（需 evidence；NOT_APPLIED 才允許一次重試）→ I01/I02 沿用、I03 重試、I04/I05 完成。
- [x] 3.3 領域代表切片：Quant point-in-time／risk／paper／RiskPEP live 拒絕；Semantic ontology／provenance／policy／補償式 label／tombstone；跨域唯讀拒絕。`TEST_ENV_ONLY`。
- [x] 3.4 真多代理互斥寫域：doctor 與 drift 兩個 worker 使用不相交檔案，Main 整合、重建與全套測試；`git archive` 乾淨重建 660/1。
- [ ] 3.5 完整 B5 領域產品與任何正式資格／promotion 主張：未授權或未證，保留具名 HOLD。Work parity 已依 Owner addendum 移出本次完工前置。

## 4. 2026-12-12 Owner 追加裁決（ENGINEERING-R5）

- [x] 4.1 以 Native Codex 為唯一正式施工與驗收宿主；Chat／Work 只保留定位與封裝，不列入本次安裝、操作、驗收、版本一致或遙測責任。
- [x] 4.2 收斂 R06／R10／P5-13／NEW-E／NEW-G 與 Chat／Work 歷史阻斷：逐列去向見 AMBP `governance/addendum-host-scope.json`；不建跨宿主 Runtime，不改歷史證據。
- [x] 4.3 完成判準改為 Native Codex 作用域內的必要成果、真實驗收、私人交付與 REPO 讀回；不等待 Owner 的 Chat／Work 測試，也不宣稱未測面已驗收。

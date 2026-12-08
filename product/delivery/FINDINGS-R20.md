# R20 Findings

每個 finding 都有可重跑證據；修正前的 drift 由 v2 `status_consistency` 實際輸出。

| ID | 嚴重度 | 狀態 | 摘要 |
|---|---|---|---|
| F-R20-01 | HIGH | FIXED | R19 status checker 有三個漏判：跳過「證據：」行、漏掃 HANDOFF/SESSION-REPORT/CLOSEOUT、未核對逐案分類清單。修正前 24 findings。 |
| F-R20-02 | HIGH | FIXED | CLOSED-CHECKLIST 仍把 11 個已執行案例列為待辦：T27/T28/T08/AC09/T21/T29/G0/T13/T16/PB-G06/PB-G08；G10 放錯分類。 |
| F-R20-03 | MEDIUM | FIXED | JQ-5D snapshot 221/70、JQ-5D.md 剩餘 70、ACCEPTANCE-REPORT 214 案/77 剩餘/88 案、REMAINING-COVERAGE 91 案，全部過期。 |
| F-R20-04 | HIGH | FIXED | 4 案證據仍宣稱「trust-root unchanged at c44da83」（T20/T17/T-CI/T-WRITER，兩份文件共 8 處）；現行 trust-root 為 fb7c1a6c18c3cd5935067404e375d32cc0eecdbd。 |
| F-R20-05 | MEDIUM | OPEN | run 47958454241 的 artifact bytes 本 session 未下載；`BINDINGS-R20.json` 為 PARTIAL（30/31），`artifact_bytes_verified=false`。下載需要認證，本 session 的 Maker 憑證自動使用被平台政策拒絕。 |
| F-R20-06 | MEDIUM | OPEN | 薄 PROMPT §4 的 Maker 憑證路徑不存在；實際檔為同目錄 `PA-ASES Maker (restricted)_API.txt`。屬文件漂移，未讀取內容。 |
| F-R20-07 | HIGH | OPEN | `main@4652d8d` 的 tasks.md 勾了 9/12 slices；R20 slice audit 顯示 0/12 具備退出證據；工作副本為 0/12。公開投影與工作清單不一致。 |
| F-R20-08 | HIGH | OPEN | 升格 blocked：ruleset 無 bypass，Maker 不得停用；需 Owner 獨立管理面一次性執行。 |
| F-R20-09 | LOW | FIXED | PROMOTION.md 硬編「195 案數」與現況不符。 |
| F-R20-10 | MEDIUM | FIXED | 交付工具不完整/脆弱：product 缺 `status_consistency.py`；`guard.py` 需 admin token（已加 `guard_public.py`）；`promotion_bindings` 以 `checks-2` 推論 exact set（已改明示 `case_details` 並綁 run/attempt/head/name/path）。 |

## 可重跑證據

- `evidence/STATUS-DRIFT-R20.json`（修正前 24）與 `evidence/STATUS-DRIFT-R20-POST.json`（修正後 0）
- `evidence/GUARD-R20.json`（13/13 PASS，公開唯讀）
- `evidence/BINDINGS-R20.json`（PARTIAL，30/31）
- `evidence/CALIBRATION-R20-LOCAL.json`（226/226 PASS，TEST_ENV_ONLY）
- `evidence/SLICE-EXIT-AUDIT.json`（0/12 EXIT_READY）
- `evidence/CODEX-HOST-INSTALL.json`（兩個 plugin byte-identical）
- tools 測試：`python -m pytest -q` → 18 passed

## 未解 finding 的處理

F-R20-05/06/07/08 不由 Maker 自行關閉：
- 05 需 Owner/Maker 授權的一次 artifact 下載或公開上傳；
- 06 需 Owner 更新薄 PROMPT；
- 07 需在下一次合法投影時把 main tasks.md 同步為工作副本的真實 0/12，或補齊真退出證據；
- 08 見 `ACTION-REQUIRED-promotion.md`。

## 追加 finding（自舉重跑）
- **F-R20-11（MEDIUM，OPEN）**：bundle 身分不是 content-addressed。undle.json 的 created_at 與 evision.json 的 created_at 都進入 digest；以同一 vN 重跑自舉，vN+1 由 c9a8bf9f… 變成 cb8eba15…（兩次都 PASS_LOCAL）。
  影響：功能可重建，但不可宣稱「同 digest 重建」或位元級重現。證據：vidence/SELFHOST-R20.json。
  建議修法（未施工、需升格）：以 digest_scheme 將 volatile 欄位排除於 digest，保留 legacy 驗證；屬核心身分語意變更，未經受保護資格不應直接改。

### F-R20-11 追查（R21 實驗）
- 在工作區副本實作 content-v2（undle_digest/dist_digest 排除 created_at），新增 7 個測試；全套 66 passed。
- 以受保護 harness 重判 226 案：**FAIL 2**（CTRL01:BX04、CTRL01:PB-G06）。
- 根因：受保護 harness 在 BX04 自行以舊公式重算 dist digest；PB-G06 使用產品的舊 erify_install。
- 結論：determinism 修正必須同步更新**受保護 harness**與產品，並重新凍結/資格；Maker 不可單方完成。產品維持 5f09d33，不採用未協調變更。
- 證據：vidence/DETERMINISM-R21-EXPERIMENT.json、epro-226-r21/。

### F-R20-11 CR（R21）
- 已備妥 delivery/CHANGE-REQUEST-determinism-r21.md：產品 3 檔＋1 測試、受保護 harness 2 處的 scheme-aware 修正。
- 以**修正後的 harness 副本**重判 v34 候選：**PASS 226/226**；未修正 harness 則 FAIL 2（BX04、PB-G06）。
- 結論：兩側同步修正足以解決；需獨立 authority 核准、套用至受保護面並走正式 promotion。產品與 trust-root 均未變更。

## R22 finding
| ID | 嚴重度 | 狀態 | 摘要 |
|---|---|---|---|
| F-R22-01 | HIGH | FIXED | uild_dist 只打包 core/src/delivery，但 START-HERE 要使用者執行 .\scripts\start-poc0.ps1；安裝版沒有啟動器，私人使用入口實際不可用。已改為一併打包 scripts/*.ps1（dev .py 仍排除），新增 	est_dist_launchers.py 與 guide_check（PASS 6/6）。 |

- F-R22-01 驗證：以新候選樹重跑受保護 harness **226/226 PASS**（CALIBRATION-R22-LOCAL.json，TEST_ENV_ONLY）；exact set 與 run 47958454241 相同。此為本地回歸，不構成正式資格；正式仍為 79850e1。

## R22 finding 2
| ID | 嚴重度 | 狀態 | 摘要 |
|---|---|---|---|
| F-R22-02 | HIGH | FIXED | d-report.py 把 Chat/Work 的「installed+triggered」當成 PROVEN，但 CHAT-WORK-INSTALL.json 的回覆只是讀取技能定義（無真實功能）。已要求 unctional_evidence: true 才算 PROVEN；metadata-only 降為 PARTIAL。D13/D14 也改為需 GUIDE-CHECK.json PASS。重算：11 PROVEN / 3 PROVEN_LOCAL / 4 PARTIAL。 |

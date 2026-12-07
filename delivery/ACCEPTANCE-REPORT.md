# 驗收報告（B3 薄鏈 · 本機）

## 1. 聲明等級

| 等級 | 狀態 | 依據 |
|---|---|---|
| DESIGNED | 成立 | AMBP `2026.12.05-local.4` spec `7e6478…bf15c` |
| IMPLEMENTED | 成立 | product repo commit（見 `evidence/B3-EVIDENCE.json` `product_head`） |
| EXECUTED | 成立 | 本機 real run，raw 在 `evidence/b3-thin-run/assurance/raw/` |
| VERIFIED | 部分 | 本機獨立重判 ACCEPTED；**非**受保護正式 verdict |
| QUALIFIED | **HOLD** | trust-root qualification 尚無產品 subject 接縫（見 `CR-product-qualification-seam.md`） |
| DELIVERED | 部分 | 本機私人安裝＋讀回；Chat/Work 私裝待 Owner |

## 2. 本次 exact set（9 案，未增減）

`SRC06:T-E2E`, `SRC06:T-NEG`, `SRC06:T-RAW`, `SRC04:P0-01`, `SRC04:P0-04`,
`SRC04:P0-24`, `SRC04:P0-31`, `SRC04:P0-32`, `SRC04:P0-48`

| 案例 | 觀測 | 結果 |
|---|---|---|
| SRC06:T-E2E | bundle digest 一致、DAG 全 APPLIED、stage 安裝讀回全 true | PASS |
| SRC06:T-NEG | 植入缺陷讀回被截斷 → RED；同 Oracle 修補 → GREEN | PASS |
| SRC06:T-RAW | raw `exit=2` 但 summary 偽造 PASS → 消費者 REJECTED | PASS |
| SRC04:P0-01 | 內容、檔名、ID 皆讀回 | PASS |
| SRC04:P0-04 | 重讀 bytes SHA256 與原始相同 | PASS |
| SRC04:P0-24 | 關庫重開後文件存在 | PASS |
| SRC04:P0-31 | 真 HTTP UI：首頁／上傳／明細可操作 | PASS（真本機 socket） |
| SRC04:P0-32 | 無效 UTF-8 顯示繁中錯誤、有效檔顯示成功 | PASS |
| SRC04:P0-48 | stop_after=1 後續行，A 只執行 1 次、B 接續 | PASS |

## 3. 受保護驗收缺口（阻斷正式資格）

`trust-root` 的 `qualification.yml` 目前只在受保護 ref 內執行 trusted
synthetic/structural runner；candidate 僅被視為資料。它**不會執行產品程式碼**，
因此不能產生本產品的行為 verdict。若逕用它宣告 B3 PASS，即屬控制包禁止的
「借 synthetic PASS」。因此在建立產品 subject 接縫（需 Owner 核准的 CR）之前，
本產品維持 `PRODUCT_HOLD`。

## 4. 重跑指令

```powershell
$env:PYTHONPATH="<product>\src"
python -m pytest tests -q
python -m pa_ases chain --root <evidence>\b3-thin-run --sources <product>\sources.json
python -m pa_ases assure-consume --receipt <evidence>\b3-thin-run\assurance\latest.json `
  --exact "SRC06:T-E2E,SRC06:T-NEG,SRC06:T-RAW,SRC04:P0-01,SRC04:P0-04,SRC04:P0-24,SRC04:P0-31,SRC04:P0-32,SRC04:P0-48" `
  --subject <evidence>\b3-thin-run\bundle --oracle <evidence>\b3-thin-run\assurance\oracle.json
```

## 5. B4：PoC0 全 50 案（本機）

- exact set：`SRC04:P0-01` … `SRC04:P0-50`（恰 50，不增不減）。
- Oracle：取自主用基線 `b2/oracle/expected.json` 的 P0 子集，未由本產品自寫。
- 結果：**PASS 50/50**，`failures: []`；逐案 raw 在 `evidence/b4-poc0/assurance/raw/`。
- 受保護判定仍為 `TEST_ENV_ONLY`（原因同 §3）。

## 6. AC08：兩個 disjoint worktree 重疊執行＋合併回歸（本機）

| 項 | 值 |
|---|---|
| 分支 A | commit `5c84d67`，start 18:02:12.345 → end 18:02:13.180，exit 0 |
| 分支 B | commit `f2a1b2a`，start 18:02:12.343 → end 18:02:13.176，exit 0 |
| 重疊 | true（時間窗實際交疊） |
| 合併 | A exit 0、B exit 0，merge commit `6691ec5` |
| 合併後 | 全測試 exit 0、薄鏈 exit 0 |

後續已以 **native subagent** 重跑同一設計：兩個子代理（alpha `01a24ffb-266b…`、
beta `01a24ffb-2754…`）時間窗 18:09:57–18:10:38 實際重疊，各自產生互斥模組與測試、
各自 exit 0；合併進同一候選 commit `911649a`（0 衝突），合併後全測試與薄鏈 exit 0
→ `PASS_NATIVE`。證據：`evidence/AC08-NATIVE.json`、`evidence/ac08-native/`。

## 7. 乾淨重建（B6 的必要條件之一）

把來源複製到空目錄（排除 `.git`、快取、`dist`、`private-data`）後，以 pin 的
`src` 重跑：全測試 exit 0、薄鏈 exit 0。這證明不依賴原工作目錄快取；
完整 BX01–10 仍待 B5 合格 vN。

## 8. B5 自舉（本機）

以 vN bundle `e1214471…` 為輸入，走產品自身入口：

| 步驟 | 結果 |
|---|---|
| revise | 產生 vN+1 `14082d7b…`（base digest 記錄、受影響案例列出） |
| import | vN+1 匯入隔離 root，`current.json` 讀回一致 |
| execute | DAG 全部 APPLIED |
| assure | 薄九案 PASS |
| deliver | vN+1 發行包安裝、逐檔讀回 true |
| vN 保全 | vN 檔案 digest 與 bundle digest 完全不變 |

## 9. BX01–10 與 D01–D18 對照（本機）

- BX：**9 項 PROVEN_LOCAL**、1 項 PARTIAL（BX07：Chat/Work 私裝待 Owner）。
- D：**12 項 PROVEN**、4 項 PARTIAL（D01/D02/D05/D15：跨宿主私裝與正式資格）。
- 明細：`evidence/BX-D-CROSSWALK.json`（每項附證據位置）。

## 10. S04 宿主能力探針（真跑）

`codex-local`：python/git/repo/worktrees/sqlite/檔案寫入/loopback HTTP/私人安裝
全部 true → `VERIFIED_LOCAL`。Chat/Work 仍為 `LIMITED`，未取得私裝證據。
檔案：`evidence/HOST-PROBE-CODEX.json`。

## 11. PoC1／PoC2（合成，本機）

規格 REQ-016（Quant）與 REQ-017（Semantic）在凍結 spec 中有明列場景，故判為適用。

- PoC1：Q01–Q12 **12/12 PASS**（point-in-time、universe、時窗、成本、重播、缺資料、風控 PEP、
  同 key、部分成交／亂序／重複 fill、kill、中斷、報告 redaction）。`evidence/QS-CASES.json`。
- PoC2：semantic S01–S12 **12/12 PASS**（型別、identity/alias、三時鐘、推論、action schema／
  precondition、scope 生效、capability 拒絕、idempotency、競態、restart、migration、注入）。
- 全部為合成資料，無真資金、無 broker credential、無 live adapter。

## 12. 覆蓋與缺口

- 已覆蓋 106/291（36.4%）。
- 其餘 185 案分類見 `evidence/GAP-MATRIX.json`：受保護／事故 gate、證據流程 gate、
  跨宿主安裝、工程 T 未實作。**未覆蓋者一律不計入任何 PASS。**

## 13. 受保護 B3 正式 verdict（trust-root）

| 項目 | 值 |
|---|---|
| run | `47817798586`（repository_dispatch，`scope=product-thin`） |
| candidate | `04e32301f52cff1a2cd51be54d836a6f1ccc7a4f`（根層產品樹） |
| verdict | **PASS** |
| product_subject | **ok = true**；10/10 檢查（identity + 9 案） |
| structural / behaviour / extended | 0 / PASS / true |
| attestation | `attested-result` artifact 已產生（attest job success） |
| 失敗前例 | run `47816903716`（接縫路徑 bug）已 fail-closed，未誤發 PASS |

此 verdict 由 trust-root `9467d4c` 的 `product-subject` job（無 secrets、`contents: read`）
產生候選證據，再由 `evaluate` job 重判 raw digest／subject／expected／exit，並由
`attest` job 綁定簽證。Maker 自產的 summary 或 exit code 不構成判定。

## 14. B5：vN → vN+1（受保護 scoped qualification）

| 項目 | vN | vN+1 |
|---|---|---|
| 候選 | `04e3230` | `a6a7339` |
| run | `47817798586` | `47819543834` |
| 受保護檢查 | 10（identity＋9 案） | **54（identity＋53 案）** |
| 增量 | — | 文件版本歷史（每次建立／修改／刪除寫入 `document_versions`，API `/history`、UI 顯示） |
| vN 保全 | — | vN 分支與 verdict 未變更 |

vN+1 的 53 案涵蓋 PoC0 全 50 案與 SRC06 T-E2E/T-NEG/T-RAW，全部由同一受保護接縫重判；
這同時把 B4 的 PoC0 50 案納入正式證據（受保護覆蓋 53/291）。

## 15. B6：自舉退出與 BX01–BX10

- 乾淨空目錄重建（排除 `.git`／快取／`dist`）每次驗收皆重跑：測試與薄鏈通過。
- BX 矩陣：**6 PROVEN、1 PARTIAL**（BX07 跨宿主私裝）；其餘以本地證據為
  `PROVEN_LOCAL`。明細：`evidence/BX-D-CROSSWALK.json`。
- 未保留任何臨時 Session 路徑於產品程式；永久依賴為標準庫（pins 記錄於 `core/manifest.json`）。

## 16. B7：D01–D18 交付矩陣

- **11 PROVEN、3 PROVEN_LOCAL、4 PARTIAL、0 HOLD**（`evidence/D01-D18.json`）。
- PARTIAL 為 D01/D02（Chat／Work 私裝待 Owner）、D05（跨宿主 adapter）、D10（PoC1/2 僅合成）。
- D09（PoC0 50）與 D11（vN→vN+1）已綁受保護 verdict；D15 綁 `RESULT-MANIFEST.json`。

### 已安裝發行物實證

`evidence/INSTALL-VERIFY.json`：從 `dist` 安裝到獨立目錄後，以該安裝啟動 UI、上傳文件、
備份、還原到新庫、二次安裝與回滾，全部 PASS（install / ui_start / upload / backup /
restore / rollback / version）。此為「私人可用性」的直接證據，不依賴原始 repo 目錄。

## 17. 第二輪 vN+1 → vN+2（73 案）

| 項目 | 值 |
|---|---|
| 受保護 run | `47824028026` |
| 候選 | `9e97688`（SQLite busy_timeout、`poc0 check` 完整性命令） |
| 受保護檢查 | **74/74**（identity ＋ 73 案） |
| verdict | **PASS**（structural 0、behaviour PASS、extended true、attest 成立） |
| 覆蓋 | 受保護 **73/291** |

73 案包含 B3 薄鏈、PoC0 全 50、SRC06 T×3、SRC05 T01–T07 與 AC-Q／AC-S 各 7／6 案。

## 18. Chat／Work 私人 SKILLS-PLUGIN（已安裝並觸發）

| 表面 | Plugin | ID | 觸發證據 |
|---|---|---|---|
| Chat | PA-ASES Blueprint Compiler | `Plugin_b3dea8e0a438819199e3f89805784735` | https://chatgpt.com/c/6b16aee3-5ea0-83e8-a343-b039a33027c9 |
| Chat | PA-ASES FDE Stack | `Plugin_650313b688448191aae95f0c809c4919` | https://chatgpt.com/c/6b16aeaf-c794-83ee-bcdc-8121d920b52d |
| Work | PA-ASES FDE Stack | 同上（帳號層私人 plugin） | https://chatgpt.com/c/6b16af30-21c4-83ec-a2ab-63cccd8052fc |

兩者以 Agent Plugins 1.0（`plugin.json`＋`skills/`）建立、私人安裝並實際掛載；
回覆分別確認 `blueprint-compile` 與 `fde-execute`／`fde-assure`／`fde-deliver`。
封裝與建置腳本：`scripts/build-plugins.py`、`plugin-dist/`；證據：`evidence/CHAT-WORK-INSTALL.json`。

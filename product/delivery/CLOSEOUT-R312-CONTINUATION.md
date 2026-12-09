# CLOSEOUT｜PA-ASES-NATIVE-CONSTRUCTION（r3.1.2 續工 SESSION）

日期：2026-12-09（Asia/Taipei）  
狀態：**PARTIAL / HOLD（Goal blocked）**  
正式判定：**226/291、JQ NOT_PASS（J1–J4 true、J5 pending）、tasks 0/12、`PARTIAL_HOLD`、deliverable=false**

---

## 1. 本 SESSION 的範圍與結果

採用 `PA-ASES_新SESSION_啟動薄PROMPT_r3.1.2-UNIFIED.3` 的 Standing Grant，完成控制包 r3.1.2、可信發布接縫、新一輪受保護資格、Chat/Work 宿主讀回與工程衛生。沒有宣告 `PRODUCT_QUALIFIED`、`DELIVERED` 或 `CLOSED`。

### 已完成

| 面 | 結果 |
|---|---|
| W0 控制包 | r3.1.2（45,290 bytes、sha `07ba07f4…`）落盤；r3.1.1 完整備份；GOAL/HANDOFF 已校正 |
| W0 Grant | `GRANT-STANDING-R3.1.2.json`（sha `14389ed6…`）已掛入 ACTIVE-TARGET |
| W0 Permission | sandbox／網路／GitHub／Computer Use 實測記錄 |
| W1 Workflow | hardening 已套入 `qualification.yml`；YAML 9/9 PASS |
| W2 Release Gate | `promote_safe`／`promote_apply`／`verify_all --require-release` 真接入；tools 143 tests 0 fail |
| W3 Chat | 兩 Plugin 實體讀回：Compiler 0.3.0（`Plugin_b3dea8e0…`）、FDE 0.1.0（`Plugin_650313b6…`） |
| W3 Work | **合規 PASS**：GPT APP 獨立視窗 5308580、Work、DeepSeek V4.1 Flash High；`bmk.py`／`test_bmk.py`／`README.md`，pytest **7 passed** |
| W4 Attestation | `gh attestation verify` 對 b029f20 與 1985e9a 均 exit 0；signer `qualification.yml@trust-root` |
| W4 Raw | 1985e9a artifact raw 226/226 ACCEPTED、291 exact partition |
| W5 資格 | `candidate-r312` @ **`1985e9a`**、run **`48235579718`** PASS；PR **#13** open／clean |
| 私人安裝 | `R\PA-ASES_PRIVATE` 更新為 1985e9a：177 檔、content `00af19e9…`、LKG `a13dfae…` |

---

## 2. 升格／層級稽核

| 項目 | 現況 | 判定 |
|---|---|---|
| main | `4652d8d`，無產品 | 正確；正式升格需隔離管理面與 required check |
| candidate-r312 | `1985e9a`，local=remote | 正確保留為候選；PR #13 open |
| candidate-r25c | `b029f20`，PR #12 closed | 歷史候選，未被誤當主用 |
| r3.1.2 控制包 | 本機 active＋證據分支已推 | 正確；控制文件不進產品 main |
| Standing Grant | 本機 active＋已推 | 正確 |
| 私人安裝 | 已由舊 9cdf10a 更新為 1985e9a | 已修正；標示 SCOPED_QUALIFIED_PREQUAL，非正式交付 |
| 證據 | `M\evidence` 與公開 projection | 無過審項目被錯放可棄層 |

未發現「已過審但被錯放可棄層」的情形；唯一層級落差是私人安裝先前仍停在 9cdf10a，本次已刷新。

---

## 3. 工程衛生

已刪除（皆有可重建來源或已備份）：

- `work/auth`
- 5 個 `*-install.failed-*` 測試殘留
- `work/w3-gptapp-r312/__pycache__`、`.pytest_cache`
- `_tools/gh/gh.zip`（保留已解壓的 `gh.exe`）
- `worktrees/r25c-candidate`（clean；分支 `candidate-r25c` 保留）

保留（有證據引用或需重建）：

- `work/w3-gptapp-r312`（合規 Work 產出）
- `work/harness-r25-aligned` 及前輪證據引用目錄
- `evidence/promotion-r25c`、`evidence/promotion-r312` 原始 artifact
- `_backups/control-r3.1.2-pre-20261209`

公開分支秘密掃描：`github_pat_`／`ghp_`／`AKIA`／PRIVATE KEY **0 hits**。

---

## 4. 偏離與事故

1. 先前以 ChatGPT web Work、GPT-6.2 Sol、既有瀏覽器分頁執行 Work 測試，違反 Owner 事後追加的宿主約束；已標 `NON_COMPLIANT`，只作歷史。
2. 曾誤判獨立 GPT APP 視窗不存在；實際視窗 `5308580` 已在 Work 模式並使用 DeepSeek，後續已在其上完成合規測試。
3. 未合併任何 PR、未停用保護、未 force-push、未使用管理 PAT 作正式升格。

---

## 5. 未完成（外部）

| # | 項目 | 需要誰 | 驗收 |
|---|---|---|---|
| 1 | 隔離管理面部署並強制 `pa-ase/qualified` | 真正隔離管理面 | ruleset 含 required check；exact subject 成功 |
| 2 | 合併 PR #13 | 隔離管理面 | main tree = `2b58948…`；readback |
| 3 | J5＋65 案 | 獨立 Qualification 面 | 五維合取 PASS、65 列無 UNRESOLVED |
| 4 | A08 errata | 原 CR/ADR 權威 | errata＋readmission |
| 5 | Work bundle→builder 同件閉包 | Agent＋合規 GPT APP | 同一 bundle 經 Work builder 產出並驗收 |
| 6 | Chat 新分頁測試 | Agent | 新分頁完成 trigger→bundle |
| 7 | WI P5a/P5b/P6 | Owner | 真使用與收件 |

---

## 6. 非主張

不宣告 `PRODUCT_QUALIFIED`、`DELIVERED`、`CLOSED`、291/291、tasks 12/12 或 JQ PASS。

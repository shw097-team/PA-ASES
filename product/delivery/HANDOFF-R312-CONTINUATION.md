# HANDOFF｜PA-ASES-NATIVE-CONSTRUCTION（r3.1.2 續工，給全新 SESSION）

更新：2026-12-09（Asia/Taipei）  
接手第一步：不要重做已完成項；先讀 §1，再依 §4 做 live 讀回。

---

## 1. 必讀順序

1. `C:\Projects\Agent_Workspace\PA-ASES_Workspace\控制包 ＋ 薄 PROMPT\PA-ASES_新SESSION_啟動薄PROMPT_r3.1.2-UNIFIED.3.md`
2. `C:\Projects\Agent_Workspace\PA-ASES_Workspace\控制包 ＋ 薄 PROMPT\PA-ASES_施工實作_ODD-SDD_工作流控制包_r3.1.2.md`
3. `M\RESUME.md`（當前段）
4. `M\delivery\CLOSEOUT-R312-CONTINUATION.md`
5. `M\evidence\SESSION-AUDIT-R312.json`
6. `M\delivery\ACTION-REQUIRED-R25.md`

`M = C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION`

---

## 2. 目前權威位置

| 項目 | 值 |
|---|---|
| AMBP active | `2026.12.08-local.5-step0a`（spec `7e647814…`） |
| Standing Grant | `R\PA-ASES_AMBP\GRANT-STANDING-R3.1.2.json`（sha `14389ed6…`） |
| main | `4652d8dd7031fcf6ce9c62fa814868107aa91444`（無產品） |
| trust-root | `fb7c1a6c18c3cd5935067404e375d32cc0eecdbd` |
| 合格主體 | `candidate-r312` @ `1985e9a3432400ed5bd618aa7664a9ed914c1bf8`（tree `2b58948…`） |
| 受保護 run | `48235579718` attempt 1，scope `product-r312`，PASS |
| 升格 PR | **#13** open／clean；舊 #12 closed |
| 私人安裝 | `R\PA-ASES_PRIVATE`：0.1.0、177 檔、content `00af19e9…`、LKG `a13dfae…` |
| 證據分支 | `session-2026-12-07-product`（本次結案後 head 以 live 讀回為準） |
| 正式判定 | 226/291、JQ NOT_PASS、tasks 0/12、`PARTIAL_HOLD` |

---

## 3. 本 SESSION 已完成（勿重做）

- r3.1.2 控制包、Standing Grant、Native Permission
- Release Gate 接入 `promote_safe`／`promote_apply`／`verify_all`
- qualification workflow hardening（YAML 9/9）
- 新候選 1985e9a 受保護 PASS、raw 226/226 ACCEPTED、291 partition
- `gh attestation verify` exit 0（signer `qualification.yml@trust-root`）
- Chat 兩 Plugin 實體讀回（0.3.0／0.1.0）
- 合規 Work 測試：GPT APP 獨立視窗 5308580、Work、DeepSeek High；pytest 7 passed
- PR #13 已開；PR #12 已關閉
- 私人安裝已刷新至 1985e9a（prequal，非正式交付）
- 工程衛生與本機 worktree 清理

---

## 4. 開工檢查（每次新 SESSION）

```powershell
cd C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION\product
git ls-remote origin refs/heads/main refs/heads/candidate-r312 refs/heads/session-2026-12-07-product refs/heads/trust-root
```

再讀：

```powershell
python M\worktrees\r25-2026-12-08\product\delivery\tools\verify_all.py --base M --product M\worktrees\r25-2026-12-08\product --evidence M\evidence
```

預期：PASS 5/5；`--require-release` 則因 35 gates 未簽而 FAIL（正確）。

---

## 5. 續工順序

### A. W1：隔離管理面（真正外部）

1. 由真正隔離、有權的管理 principal 部署 `qualification.yml` + publisher，並在 main ruleset `28904758` 加入 required check `pa-ase/qualified`。
2. 以 `promote_safe.py --require-release-gate` 對 `1985e9a`、run `48235579718`、artifact digests 做 GO/NO_GO。
3. 合併 PR #13；readback main tree `2b58948…`、required check、ruleset、trust-root、LKG。
4. 不得由 Maker 自核、不得停保護、不得 force-push。

### B. W4：J5 與 65 案（真正外部）

- 輸入：`CASE-DOCKET-R25.json`（15/15 自檢）、`ADJUDICATION-SIGNOFF-R25.md`、`QUALIFICATION-R312.json`、`evidence/promotion-r312`。
- 由獨立 Qualification 面逐案裁決；J5 簽署；五維 OVE/RCV/IAQA/GACA/EIFS 合取。
- 不得以 Maker 自檢、Work advisory 或卷宗數代替。

### C. W3：合規宿主閉環

- **Work**：使用本地 GPT APP 獨立視窗（5308580 或新開），保持預設 **DeepSeek V4.1 Flash High**；不得使用 web Work。
- 下一缺口：把已匯入 bundle 交給 Work builder，完成同件 bundle→builder→測試→回復閉包；現有 7-test 專案只證明 Work build 能力。
- **Chat**：一律另開新分頁，不得使用 Owner 原分頁；完成 trigger→四 PACK→bundle→import。
- 載入 Work 檔案時注意 Computer Use 的 `coordinate input geometry is unavailable` 與 minimized window 限制。

### D. A08 與 WI

- A08：`A08-ERRATA-MEMBER-CANDIDATE.json` 已備；由原 CR/ADR 權威批准與 readmission。
- WI P5a/P5b/P6：Owner 真使用、停止、恢復與收件。

---

## 6. 禁制與坑

1. **不要**用 Maker 合併 PR #13 或改 ruleset；Maker live 仍是 `admin=true`，隔離未成立。
2. **不要**用 web Work、GPT-6.2 Sol 或 Owner 既有分頁做正式 W3；那些是 NON_COMPLIANT。
3. **不要**把 `w3-work-r312` 的 web 產出當正式 Work 資格外；只作歷史與 bmk.py 比對。
4. **不要**重跑 226 案或重做已 PASS 的 run；只補受影響責任。
5. `dist_digest` 含 created_at；跨 build 比對用 `content_digest`。
6. Windows 長路徑：核心 IO 已用 `native_path`；新工具仍可能受 MAX_PATH 影響。
7. 刪除/搬移前先驗絕對路徑前綴；PowerShell `$HOME` 是唯讀變數。
8. worktree 的 `.git` 是檔案；不要用 robocopy 覆寫。

---

## 7. 驗證指令

```powershell
python -m pytest M\worktrees\r312-candidate\tests -q
python -m pytest M\worktrees\r312-candidate\delivery\tools\tests -q
python -B M\worktrees\r312-candidate\delivery\tools\verify_all.py --base M --product M\worktrees\r312-candidate --evidence M\evidence
python -B M\worktrees\r312-candidate\delivery\tools\docket_check.py --docket M\evidence\CASE-DOCKET-R25.json --cases R\PA-ASES_AMBP\revisions\2026.12.08-local.5-step0a\acceptance\cases.tsv --manifest M\evidence\promotion-226-r2\RESULT-MANIFEST.json --signoff M\delivery\ADJUDICATION-SIGNOFF-R25.md --active-target R\PA-ASES_AMBP\ACTIVE-TARGET.json --evidence-root M --ambp-root R\PA-ASES_AMBP
```

Attestation：

```powershell
$env:GH_TOKEN = Get-Content R\PA-ASES Maker (restricted)_API.txt -Raw
R\_tools\gh\bin\gh.exe attestation verify M\evidence\promotion-r312\attested-manifest.json --repo shw097-team/PA-ASES
Remove-Item Env:GH_TOKEN
```

---

## 8. 檔案地圖

- 控制包／grant：`R\控制包 ＋ 薄 PROMPT\`、`R\PA-ASES_AMBP\GRANT-STANDING-R3.1.2.json`
- 證據：`M\evidence\`（promotion-r312、QUALIFICATION-R312、SESSION-AUDIT-R312、W3-*）
- 交付文件：`M\delivery\`（CLOSEOUT/HANDOFF/ACTION-REQUIRED）
- 合格候選：`M\worktrees\r312-candidate`（branch `candidate-r312`）
- 公開投影：`M\worktrees\r25-2026-12-08\product\projection\evidence\`
- 私人安裝：`R\PA-ASES_PRIVATE`（含 `install-receipt.json`、`dist-manifest.json`、LKG）


# PA-ASES 本 SESSION 執行報告（R24 收斂段）

- 產出時間：2026-12-08
- 承接：Native Goal（active）、r2 施工控制包、薄 PROMPT r2
- 交付分支：`session-2026-12-07-product` @ `290a310`（本輪從 `062e1d2` 前進 6 個 commit）
- 正式 trust-root：`fb7c1a6c18c3cd5935067404e375d32cc0eecdbd`（未變）

## 1. 一句話結論

本輪把「v34b 已取得正式受保護資格、但還沒升格」之後的所有**可自主完成**工作做完：同 digest 重建與安裝實測落證、BX10 隱藏 workspace 隔離真跑、Chat／Work 同件功能測試前置、PREQUAL 升格前 GO 判定、PB-G01 藍圖位元審計、剩餘案件補證提案。**尚未達 CLOSED**，卡點只剩需要 Owner／獨立身分的四件事。

## 2. 權威狀態（未變）

| 項 | 值 |
|---|---|
| 正式 verdict | 226/291（run `47958454241` attempt 1，228 checks = 226+2） |
| 剩餘 | 65（HUMAN 15 / EVID 12 / ELSEWHERE 20 / PARTIAL 8 / HOST 6 / AGG 2 / EXCL 2） |
| JQ 五維 | NOT_PASS（OVE 已量測，待獨立裁決；其餘 PARTIAL） |
| Required Check | `pa-ase/qualified` 尚未列為 required |
| tasks.md | 工作副本 0/12；main 9/12 為無退出證據的過期勾選 |

### vN+1 候選（已受保護資格、未升格）

| 項 | 值 |
|---|---|
| 候選 | `78f34ea`（`candidate-v34b-flat`） |
| 受保護 run | `47987479003` attempt 1 PASS，三 job success，226 案／228 checks，七 required 全 true |
| Artifact | candidate-result `7ced7eee…`、attested `757d6b0b…`、product-subject `a4c1f482…`（與 API 相符） |
| RESULT-MANIFEST | sha256 `161fe542…` |
| raw 重比對 | 226/226 MATCH |
| 升格分支 | `tr-v34b` @ `82afaca`，`promote.py --dry-run` = DRY_RUN_OK |

## 3. 本輪完成的工作（全部有機器證據）

### 3.1 v34b 同 digest 重建與交付實測
- `git archive 78f34ea` → 197 檔；tree digest 前後均 `8befdeca…`（重建不變）。
- pytest 71 passed / 2 skipped、0 fail；`pa_ases chain` COMPLETE（assurance PASS、installed 0.1.0）。
- `install-verify.py` 8/8 PASS；安裝版繁中啟動器 12 項檢查全真（UI／中文上傳／重啟資料／backup／restore／1 筆還原）。
- 證據：`evidence/REBUILD-V34B.json`、`evidence/DOC-EXEC-V34B.json`。

### 3.2 BX10 隱藏 workspace 檢查
- 出貨程式 `src/pa_ases`：個人絕對路徑、workspace 名稱、seed prompt、互動輸入、外部 URL **全部 0 命中**。
- 工具腳本僅 2 類已解釋命中（偵測器自身字面值、JSON `$schema`）。
- 隔離真跑：在含空白＋中文的外部目錄、只給 `PYTHONPATH=src` 執行 `python -m pa_ases chain` → COMPLETE，樹 digest 前後不變。
- 證據：`evidence/BX10-EVIDENCE.json`、`evidence/PINS-V34B.json`。

### 3.3 Chat／Work 同件功能測試前置
- 固定 fixture `delivery/chat-work-fixture.md`（atoms A1–A3）；Chat 與 Work 必須用同一份。
- Runbook `delivery/CHAT-WORK-FUNCTIONAL-TEST.md`：Chat 回傳四 PACK zip → 主控 `pa_ases import` 驗；Work 回 state → 主控 `pa_ases status` 驗。
- runbook 自測：對既有 bundle `c09f1adb…` 實跑 import + status，10 切片、10 tasks，PASS。
- 證據：`evidence/CHAT-WORK-FUNCTIONAL-PREP.json`。

### 3.4 PREQUAL 升格前 GO／NO-GO
- 新增 `delivery/tools/prequal.py`（只讀既有證據，缺檔不當 PASS）。
- 九項全真 → **GO_PENDING_OWNER**；工具測試 70 passed。
- 證據：`evidence/PREQUAL-V34B.json`。

### 3.5 剩餘案件補證（提案，不改裁決）
- `PB-G01`：11 MD＋manifest 審計完成（sha256 LF、bytes、lines、heading；skills/contracts/profiles 相符；LICENSE/NOTICE 存在）→ 提案 EVIDENCE_AVAILABLE。
- `SRC04:T07`：O2D 九次實測 `human_interventions=0` → 提案 EVIDENCE_AVAILABLE（caveat：凍結 fixture）。
- `PB-G05`：provenance＋pins 已足 → 提案 EVIDENCE_AVAILABLE。
- `T-PIN`、`PB-G03` 維持 HUMAN_REQUIRED（缺 provider/rights 與 Chat/Work parity；缺權威 EP/D/ADR/CR 清單）。
- 證據：`evidence/PB-G01-AUDIT.json`、`evidence/REMAINING-EVIDENCE-ADDENDUM-R24.json`。

### 3.6 換行正規化（新發現）
- manifest 的 `spec_sha256` 是 LF（git blob）雜湊；Windows CRLF 工作樹的 raw hash 不同。跨平台重建比較必須先 CRLF→LF 正規化，否則會出現假的不一致。
- 已寫入 `KNOWN-LIMITATIONS.md` 第 10 項與 `PINS-V34B.json` 的 `eol_policy`。

## 4. 驗證結果（可重跑）

```powershell
cd <M>\product
python delivery/tools/status_consistency.py --root delivery `
  --adjudication ../evidence/REMAINING-ADJUDICATION.json `
  --qualification ../evidence/QUALIFICATION-B7-FORMAL-226-R2.json `
  --receipt ../evidence/PROMOTION-RECEIPT-226-R2.json `
  --manifest ../evidence/promotion-226-r2/RESULT-MANIFEST.json `
  --receipts-dir ../evidence
# CONSISTENT 0

python delivery/tools/verify_all.py --base .. --raw-dir <本機 raw>
# PASS 6 ran failed: []

python delivery/tools/prequal.py --evidence ../evidence
# GO_PENDING_OWNER failed: []

cd delivery/tools; python -m pytest -q tests
# 70 passed
```

## 5. 推送紀錄（公開交付分支）

```
062e1d2  (本輪起點)
10e3c53  v34b same-digest rebuild + install/doc-exec evidence; docs updated
021aadf  BX10 isolated hidden-workspace run + pins (PASS_LOCAL)
1b66520  Chat/Work same-fixture functional test kit + runbook self-test
721cc25  PREQUAL gate (GO_PENDING_OWNER) + docs
f5a74ce  remaining-case evidence addendum + PB-G01 audit + EOL policy
290a310  REBUILD eol policy note
```

- 每次推送前皆以 token tail＋secret pattern＋個人路徑掃描，命中 0。
- 遠端讀回驗證：`product/delivery/CLOSURE-REPORT.md` 本機與遠端 sha256 前 16 碼相同。

## 6. 真正剩下的 Owner／獨立身分動作（不得代行）

1. **升格 v34b**：在隔離管理環境執行 `promote.py`（目標 `82afaca`、candidate `78f34ea`；指令在 `delivery/OWNER-ACTIONS-R22.md`）。Maker 不持有管理憑證、不自核。
2. **Chat／Work 真功能**：依 `delivery/CHAT-WORK-FUNCTIONAL-TEST.md` 跑一次，回傳 zip／state 路徑；主控驗收後才把 D01/D02/D05 升 PROVEN。
3. **JQ 五維獨立裁決**：OVE 資料已量測（9 runs、12 指標），需 Maker 以外身分簽署。
4. **Required Check 部署**：套用 `W1-qualified-check-job.yml` 與 main ruleset（`pa-ase/qualified`）。
5. **65 案獨立裁定**：裁決包已綁定（dossier 10/10、JQ packet 17/17），補證提案見 `REMAINING-EVIDENCE-ADDENDUM-R24.json`。

## 7. 判定

- `PRODUCT_QUALIFIED → DELIVERED → CLOSED` **尚未成立**。
- 不得以 CI 綠燈、本地 226、工具 PASS 或 PREQUAL GO 代替正式資格。
- LKG、raw、失敗歷史與 RESUME 均保留；任何時候可從 `delivery/HANDOFF.md` 續跑。

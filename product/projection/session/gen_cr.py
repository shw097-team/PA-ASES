import pathlib
text = """# CR · Trust-root 快轉（2eb1f2d → e15c284）｜驗收器強化 + 86 案 Harness

## 1. 請求（一句話）
核准將 `trust-root` 由 `2eb1f2d1d9fa5aa0b9f73b3520dbf6632a142f86` 快轉至 `e15c28432887607878e10ef1fea9e37f8f758422`（fast-forward，關聯 ruleset `28907936`：停用 → 推送 → 立即恢復 → 讀回 active）。

## 2. 動機（為什麼現在要動信任根）
上一版受保護驗收器（2eb1f2d）有四個實際缺口，會讓「宣稱 exact-set」與「實際執行的案例」脫鉤：

1. **exact-set／唯一性**：只比對 `exact_set` 欄位與陣列長度。把某案從 `cases` 拿掉、再複製另一案，長度不變、`exact_set` 仍宣稱完整，即可在少跑一案的情況下 PASS。
2. **raw observed 未獨立重判**：驗證器只信 harness 的 `exit`，不檢查 raw 檔內 `observed` 是否等於凍結結果。
3. **可信簽證缺口**：`summary.harness_sha256` 完全沒被檢查。candidate 若自帶一份較寬鬆的 harness，可自行認證。
4. **Required Check 缺口**：`all(receipt.get("mutants", {}).values())` 在 mutants 缺檔／空字典時 vacuously 成立；七個 mutant（missing／duplicate／changed_expected／empty_set／unknown_case／false_status／wrong_digest）沒有逐一要求；`checked_count` 也沒有與 291 分母綁定。

本 CR 同時把產品驗收覆蓋由 78 案提升至 86 案（新增 CTRL01 ×4、SRC05 ×4）。

## 3. 變更清單（僅信任根側）
| 檔案 | 變更 |
|---|---|
| `qualification/product/harness.py` | THIN 78→86；新增 `case_ctrl_batch()`（CTRL01:AC01/AC02/AC05/AC12、SRC05:AC-005/007/011/014） |
| `qualification/product/oracle.json` | 新增 8 條凍結 expected（文字取自 `acceptance/cases.tsv`） |
| `qualification/product/observed.json` | 新增；86 案凍結 `observed` 值（兩次全量重跑 0 差異） |
| `b2/runner/protected_qualify.py` | 強化 `verify_product_subject` 與 `main()` 的 Required Check 收斂 |
| `.github/workflows/qualification.yml` | （未推送；Maker token 缺 `workflow` scope）僅加 `test -f .../observed.json`，非必要 |

**產品原始碼、oracle 語義、驗收分母（291）均未變更、未放寬。**

## 4. 校準（本機實跑，皆為新版程式）
- Harness 全量：**3 次 / 3 × 86/86 PASS**；兩次獨立全量重跑 `observed` 逐案比對 **0 差異**。
- Flat 候選模擬（product payload + 信任根 b2/acceptance，LF 正規化）：harness PASS；受保護入口 **verdict=PASS**。
  - `required_checks`：candidate_map / metamorphic / structural / behaviour / extended_calibration / product_subject 全 True。
- 驗收器自身負測（同一入口）：`control_accepted=True`，其餘 **9/9 全數拒絕**
  （missing_case、duplicate_case、observed 篡改、harness digest、raw exit、raw digest、expected 篡改、subject 綁定、raw 缺檔）。
- 明細：`evidence/VERIFIER-B5-HARDENING.json`（雜湊、指令、限制）。

## 5. 影響
- `PRODUCT_THIN` 78 → 86；正式覆蓋 **86/291**（其餘 205 案不宣稱執行）。
- 下一次 protected run 會以 86 案 exact-set 重判；舊的 78 案 summary 會被正確拒絕（fail-closed）。

## 6. 回復方案
- trust-root 退回 `2eb1f2d1d9…` 即完全復原（同樣需核准）。
- 候選分支 `tr-product-subject-b4`（e15c284）與舊 commit 均保留；產品與候選不受影響。

## 7. 未解 / 後續
- 205 案尚未實作（CTRL01 52、SRC04 54、SRC05 48、SRC06 50、AMBP 1）；後續以同一模式分批擴充，再一次性升格。
- workflow 斷言 patch 已備份在 evidence，具 `workflow` scope 的憑證可補推。
"""
p = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work\CR-TRUST-ROOT-B5.md")
p.write_text(text, encoding="utf-8")
print(p.stat().st_size)

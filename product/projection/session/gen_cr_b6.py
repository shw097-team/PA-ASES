import pathlib
cr = """# CR · Trust-root 受控升格（e15c284 → cb52d44）｜150 案 + 產品修補

## 1. 差量（固定 SHA）

| 項 | 值 |
|---|---|
| 現行 trust-root | `e15c28432887607878e10ef1fea9e37f8f758422`（86 案，run 47834842228 PASS） |
| 候選 trust-root | `cb52d44553dd2abf8a7265494cde63cadd129100`（分支 `tr-product-subject-b5`） |
| 父提交 | `e15c284…`（合法 fast-forward，無 merge） |
| 對應產品候選 | `d3462b8de369a52a2303e08bb022cb99517bbb4a`（`session-2026-12-07-flat-v7`） |
| 變更 | `qualification/product/{harness.py,oracle.json,observed.json}`、`b2/runner/protected_qualify.py` 的 `PRODUCT_THIN` 由 86 擴至 150 |

產品側（候選 commit 內）：
- `assure.consume` 拒收空 expected exact set（`EXPECTED_EXACT_EMPTY`）。
- `assure.run_exact_set` 將 raw 寫入 `raw/<run_id>/`，後續 run 不得覆寫先前（含失敗）raw。

## 2. 校準（本機，全部以新版程式）

- Harness：**4 次全量 150/150 PASS**；獨立重跑 `observed` **0 差異**。
- Flat 候選模擬（LF、CI 結構）：harness PASS；受保護入口 verdict=PASS。
  - required_checks：candidate_map / metamorphic / structural / behaviour / extended_calibration / product_subject 全 True。
- 驗收器負測（前批已建立）：control 接受、9/9 攻擊全拒。
- 產品測試：59 passed / 2 skipped。
- 明細：`evidence/CANDIDATE-150-CALIBRATION.json`。

## 3. 影響

- 升格後正式覆蓋 **150 / 291**；其餘 **141** 案維持 NOT_EXECUTED（清冊 `delivery/REMAINING-COVERAGE.md`）。
- 舊 86 案 summary 會被新 exact-set 正確拒絕（fail-closed）。

## 4. 回復

- trust-root 退回 `e15c284…` 即完全復原；候選分支與 commit 全部保留。

## 5. 執行狀態

**未執行。** 本無人值守 session 沒有「真正隔離且具平台權限的管理面」，
依 Owner 預授權條款不得自行解除信任根；已保留現行保護，改以
`delivery/ACTION-REQUIRED-trust-root-b6.md` 交付受控升格步驟。
"""
act = """# ACTION REQUIRED · trust-root 受控升格（B6）

> 需要：真正隔離且具 Administration 權限的管理面（或 Owner 本人）。
> 本 session 未執行，因無隔離管理面。

## 前置
- 現行 trust-root：`e15c28432887607878e10ef1fea9e37f8f758422`
- 升格目標：`cb52d44553dd2abf8a7265494cde63cadd129100`（fast-forward）
- 驗收候選：`d3462b8de369a52a2303e08bb022cb99517bbb4a`
- Ruleset：`28907936`

## 步驟
1. 讀回 ruleset 狀態，確認為 `active`。
2. 暫時設為 `disabled`，並讀回確認。
3. 以管理憑證推送：`git push origin cb52d44…:trust-root`（僅 fast-forward）。
4. 立即恢復 ruleset 為 `active`，讀回確認。
5. 以 `ls-remote` 讀回 `refs/heads/trust-root`，確認等於 `cb52d44…`。
6. `repository_dispatch`（event `ambp-qualify`）：
   `candidate_sha=d3462b8de369a52a2303e08bb022cb99517bbb4a`, `scope=product-thin`。
7. 等 run 完成，下載 `candidate-result` / `product-subject` / `attested-result`。
8. 驗證 `RESULT-MANIFEST.json`：verdict=PASS、product_subject.checks 共 **152**（identity+trusted_harness+150）全 true、required_checks 六項全 true。
9. 若任何一步失敗：將 trust-root 回復 `e15c284…`，恢復 ruleset，保留證據並回報。

## 失敗保護
- 推送前先確認本機 commit 物件存在且父提交等於現行 trust-root。
- Ruleset 恢復放在 `finally` 區塊；中斷後重新執行前先讀回實際狀態。
"""
for name, text in (("CR-TRUST-ROOT-B6.md", cr), ("ACTION-REQUIRED-trust-root-b6.md", act)):
    p = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")/name
    p.write_text(text, encoding="utf-8")
    print(name, p.stat().st_size)

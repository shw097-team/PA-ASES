# ACTION-REQUIRED：切換 trust-root 到產品 subject 接縫

## 現況

- 產品候選已更新：`session-2026-12-07-product` @ `5861fcf`（含 R2 修補）。
- 受保護接縫修補已推成**普通分支**：`tr-product-subject` @ `9467d4c`。
  - 新增 `qualification/product/harness.py`（受信任 harness，以子程序＋HTTP 觀察產品效果）
  - 新增 `qualification/product/oracle.json`（9 案凍結預期）
  - 修改 `b2/runner/protected_qualify.py`：重判 unprivileged artifact 的 raw digest、subject、expected、exit
  - 修改 `.github/workflows/qualification.yml`：新增 `product-subject` job（無 secrets、contents: read），`evaluate` 下載其 artifact 後重判
- 本地已驗證：harness 對產品 9/9 PASS；把任一 raw 篡改後 verifier 立即 REJECTED。
- 尚未變更：`trust-root` 仍為 `3f6795b`；ruleset `28907936` 仍 active。

## 為什麼需要 Owner

把 `trust-root` 前移到 `9467d4c` 必須暫時停用 ruleset `28907936`（保護 trust-root 的
update/deletion/non-fast-forward）。這是安全設定變更，工具層已要求 Owner 明示核准，
不得由 Maker 或代理自行繞過。

## 影響半徑（Blast Radius）

| 項目 | 影響 |
|---|---|
| trust-root | 由 `3f6795b` → `9467d4c`（新增 job 與 verifier 擴充；既有 B2 資料驗證路徑不變） |
| main 觸發器 | 不變（仍 `repository_dispatch` → reusable `@trust-root`） |
| 既有 scopes | 非 `product*` scope 不需 product artifact，行為與現在相同 |
| 失敗模式 | 若 harness 在 CI 失敗，verdict 為 FAIL（fail-closed），不會誤發資格 |
| 回復 | 將 trust-root 退回 `3f6795b` 即完全復原（同樣需一次 ruleset 暫停） |

## 最小操作（可直接執行）

1. 核准本項：允許暫時停用 `28907936`、將 `trust-root` 快轉到 `9467d4c`、立即恢復 ruleset。
2. 我將執行：
   - PATCH ruleset → `disabled`，讀回確認
   - `git push origin 9467d4c:trust-root`
   - PATCH ruleset → `active`，讀回確認
3. 之後由 Maker 觸發：
   `repository_dispatch`，`scope=product-thin`，`candidate_sha=5861fcf…`
4. 讀回 `RESULT-MANIFEST.json` 的 `product_subject` 區塊與 attestation。

## 若不核准

維持現狀：產品仍是 `TEST_ENV_ONLY`，B3 正式 verdict 無法成立；其餘已完成的
本機證據與公開投影不受影響。

import pathlib, shutil
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
dl = base/"product"/"delivery"
text = """# PROMOTION · 受控升格與一次性設定

## 機制
- `b2/promotion/promote.py`（trust-root 內）在受保護環境 `promotion` 中執行：
  驗證凍結 manifest（observed/oracle/harness/CR 雜湊與 195 案數）→ 檢查
  `origin/trust-root` 為候選的祖先（合法 fast-forward）→ 停用 ruleset
  `28907936` → 推送 → **finally 恢復 ruleset** → 權威讀回 → dispatch
  protected qualification → 驗證 `RESULT-MANIFEST`（PASS、candidate、N+2 checks、required_checks）→
  產出 `PROMOTION-RECEIPT.json` 並簽證。
- `.github/workflows/promotion.yml`：workflow_dispatch（target、candidate、manifest、dry_run、source_ref）。

## 一次性 Owner／隔離管理面操作（唯一必要）
1. 在 repo 建立 environment `promotion`，限制僅允許受保護分支／指定審查者。
2. 於該 environment 新增 secret `PAASES_ADMIN_TOKEN`：fine-grained token，
   僅此 repo，`contents: write` + `administration: write`，短效期。
3. 首次 bootstrap：以 `source_ref` 指定已審查的候選分支（此後固定 `trust-root`），
   `dry_run=false` 執行一次。之後每次升格只需 dispatch，無需再逐批授權。

## 安全界線
- 候選無法修改 trust-root 上的 workflow／promote.py。
- Manifest 綁定 observed/oracle/harness/CR 雜湊與 case 數；雜湊不符即 fail-closed。
- Ruleset 若未能恢復，升格判定失敗並保留證據；不得長期停用。
- 負測：觀測雜湊不符、calibration 非 PASS、CR 不符、非 fast-forward、target 等於現行
  → 全部拒絕（本機已驗）。
"""
for name in ("PROMOTION.md", "ACTION-REQUIRED-promotion.md"):
    p = dl/name
    p.write_text(text, encoding="utf-8")
    (ws/"product"/"delivery"/name).write_text(text, encoding="utf-8")
print("written")

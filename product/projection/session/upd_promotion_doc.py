import pathlib
ws = pathlib.Path(r"C:\Users\user\Documents\Codex\2026-12-07\56\work")
base = pathlib.Path(r"C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION")
text = """# PROMOTION · 受控升格與一次性設定

## 機制
- `b2/promotion/promote.py`（trust-root 內）在受保護環境 `promotion` 中執行：
  驗證凍結 manifest（observed/oracle/harness/CR 雜湊與 195 案數）→ 檢查
  `origin/trust-root` 為候選的祖先（合法 fast-forward）→ 停用 ruleset
  `28907936` → 推送 → **finally 恢復 ruleset** → 權威讀回 → dispatch
  protected qualification → 驗證 `RESULT-MANIFEST`（PASS、candidate、N+2 checks、
  required_checks）→ 產出 `PROMOTION-RECEIPT.json` 並簽證。
- Workflow 模板：`qualification/promotion/promotion.workflow.yml`。
  Maker 憑證缺 `workflow` scope，無法直接建立 `.github/workflows/`；
  由 Owner／隔離管理面一次性複製為 `.github/workflows/promotion.yml`。

## 一次性 Owner／隔離管理面操作（唯一必要）
1. 複製 `qualification/promotion/promotion.workflow.yml` → `.github/workflows/promotion.yml`。
2. 建立 environment `promotion`（限制受保護分支／指定審查者）。
3. 於該 environment 新增 secret `PAASES_ADMIN_TOKEN`：fine-grained token，
   僅此 repo，`contents: write` + `administration: write`，短效期。
4. 首次 bootstrap：以 `source_ref` 指定已審查候選分支（此後固定 `trust-root`），
   `dry_run=false` 執行一次。之後每次升格只需 dispatch。

## 安全界線
- 候選無法修改 trust-root 上的 promote.py／workflow。
- Manifest 綁定 observed/oracle/harness/CR 雜湊與 case 數；不符即 fail-closed。
- Ruleset 未恢復則升格失敗；不得長期停用。
- 本機負測：觀測雜湊、calibration、CR、expected_old、target=current 全數拒絕。
"""
for p in (base/"product"/"delivery"/"PROMOTION.md", ws/"product"/"delivery"/"PROMOTION.md"):
    p.write_text(text, encoding="utf-8")
print("promotion doc updated")

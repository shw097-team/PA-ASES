$ErrorActionPreference = "Stop"
$base = "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION"
chcp 65001 | Out-Null
$lines = @(
  "# RESUME · PA-ASES-NATIVE-CONSTRUCTION",
  "",
  "| 欄位 | 值 |",
  "|---|---|",
  "| 產品候選 | session-2026-12-07-product @ facdfde |",
  "| 受保護接縫（現行） | trust-root @ 9467d4c（已上線；CI 證實 fail-closed，但候選樹有 product/ 前綴 bug） |",
  "| 修正後接縫 | tr-product-subject-b4 @ 3873e4b（53 案、前綴自動偵測，本地含前綴樹 53/53 PASS） |",
  "| 失敗 run | 47816903716（scope=product-thin；product-subject 失敗、evaluate 失敗、attest 跳過；無誤發 PASS） |",
  "| ruleset | 28907936 active（已恢復） |",
  "| 下一步 | Owner 核准 trust-root 9467d4c → 3873e4b；再觸發 product-thin |",
  "",
  "證據：evidence\QUALIFY-RUN.json、evidence\qualify-logs\、evidence\harness-local\summary.json"
)
Set-Content -Encoding UTF8 (Join-Path $base "RESUME.md") ($lines -join "`n")
Write-Output "resume updated"

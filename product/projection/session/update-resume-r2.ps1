$ErrorActionPreference = "Stop"
$ws = "C:\Users\user\Documents\Codex\2026-12-07\56"
$base = "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION"
$ev = Join-Path $base "evidence"
$prod = Join-Path $base "product"
chcp 65001 | Out-Null
Copy-Item -Force (Join-Path $ws "work\ACTION-REQUIRED-admin-token.md") (Join-Path $base "delivery\ACTION-REQUIRED-admin-token.md")
Copy-Item -Force (Join-Path $ws "work\ACTION-REQUIRED-admin-token.md") (Join-Path $ev "ACTION-REQUIRED-admin-token.md")
Copy-Item -Force (Join-Path $ws "work\ACTION-REQUIRED-trust-root.md") (Join-Path $base "delivery\ACTION-REQUIRED-trust-root.md")
Copy-Item -Force (Join-Path $ws "work\ACTION-REQUIRED-trust-root.md") (Join-Path $ev "ACTION-REQUIRED-trust-root.md")

$harness = Get-Content (Join-Path $ev "harness-local\summary.json") -Raw -Encoding UTF8 | ConvertFrom-Json
$record = [ordered]@{
  kind = "TRUST_ROOT_SEAM_CANDIDATE"
  at = (Get-Date).ToString("o")
  tr_branch = "tr-product-subject"
  tr_commit = "9467d4c663193fa207571968c8bcea35eeb31e3b"
  trust_root_current = "3f6795b6d13e369a4ced2c82ec7119b92c83d435"
  candidate_branch = "session-2026-12-07-product"
  candidate_commit = "5861fcff511d93e5ba75505b641cdd81bb6cd5f3"
  local_harness_verdict = $harness.verdict
  local_harness_cases = $harness.cases.Count
  verifier_negative = "tampered raw -> REJECTED (SRC04:P0-04 false)"
  ruleset_state = "active (unchanged)"
}
$record | ConvertTo-Json | Set-Content -Encoding UTF8 (Join-Path $ev "TR-SEAM-CANDIDATE.json")

$lines = [System.Collections.Generic.List[string]]::new()
$lines.Add("# RESUME · PA-ASES-NATIVE-CONSTRUCTION")
$lines.Add("")
$lines.Add("> 2026-12-07 r2 續工 Delta：以 `收斂性續工暨正式資格交付 Mission` 為現行授權。")
$lines.Add("")
$lines.Add("| 欄位 | 值 |")
$lines.Add("|---|---|")
$lines.Add("| 基線 | AMBP 2026.12.05-local.4（spec 7e6478…bf15c） |")
$lines.Add("| 產品候選 | session-2026-12-07-product @ 5861fcf（R2 修補已納入） |")
$lines.Add("| 本機驗收 | B3 9/9、PoC0 50/50、T/AMBP 30/31、Q/S 24/24、SRC06 T* 31/31、B5 PASS_LOCAL |")
$lines.Add("| 受保護接縫 | tr-product-subject @ 9467d4c（9 案，已核准）；tr-product-subject-b4 @ 5ca8a67（34 案） |")
$lines.Add("| 本地 harness | 34/34 PASS；篡改 raw 後 verifier REJECTED |")
$lines.Add("| trust-root | 3f6795b（未變） |")
$lines.Add("| ruleset | 28907936 active（未變） |")
$lines.Add("| 待 Owner | 管理 PAT 加 Administration: read/write，或明示確認由瀏覽器 UI 停用/恢復 ruleset |")
$lines.Add("| 剩餘資源 | 額外費用 0；12h 委派自本次送出起算 |")
$lines.Add("")
$lines.Add("下一步（唯一）：Owner 核准後執行 trust-root 快轉，再以 scope=product-thin、candidate_sha=5861fcf… 觸發 qualification。")
Set-Content -Encoding UTF8 (Join-Path $base "RESUME.md") ($lines -join "`n")
Write-Output "resume updated"

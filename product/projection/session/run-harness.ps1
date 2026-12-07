$ErrorActionPreference = "Stop"
$ws = "C:\Users\user\Documents\Codex\2026-12-07\56"
$base = "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION"
$env:PYTHONUTF8 = "1"
chcp 65001 | Out-Null
Remove-Item -Recurse -Force (Join-Path $base "evidence\harness-local") -ErrorAction SilentlyContinue
python (Join-Path $ws "work\trustroot\qualification\product\harness.py") `
  --subject (Join-Path $base "product") `
  --out (Join-Path $base "evidence\harness-local") `
  --oracle (Join-Path $ws "work\trustroot\qualification\product\oracle.json")
Write-Output ("exit=" + $LASTEXITCODE)

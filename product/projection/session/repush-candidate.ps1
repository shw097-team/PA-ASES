$ErrorActionPreference = "Stop"
$ws = "C:\Users\user\Documents\Codex\2026-12-07\56"
$base = "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION"
$prod = Join-Path $base "product"
chcp 65001 | Out-Null

# clean recursive projection copies from the canonical product
$old = Join-Path $prod "projection"
if (Test-Path $old) { Remove-Item -Recurse -Force $old }
robocopy (Join-Path $ws "work\product\projection") $old /E /NFL /NDL /NJH /NJS /NP | Out-Null
if ($LASTEXITCODE -ge 8) { throw "robocopy projection failed" }
$global:LASTEXITCODE = 0

Set-Location $prod
git config core.longpaths true
git add -A
if ($LASTEXITCODE -ne 0) { throw "git add failed" }
$staged = (git diff --cached --name-only | Measure-Object -Line).Lines
Write-Output ("staged=" + $staged)
git -c user.name="PA-ASES Maker" -c user.email="maker@pa-ases.invalid" commit -q -m "R3: delivery closure, evidence-driven JQ, projection cleanup" 2>$null
Write-Output ("head=" + (git rev-parse HEAD))

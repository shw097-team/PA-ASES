$ErrorActionPreference = "Stop"
$base = "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION"
$prod = Join-Path $base "product"
$ev = Join-Path $base "evidence"
$env:PYTHONUTF8 = "1"
chcp 65001 | Out-Null
Set-Location $prod
$env:PYTHONPATH = Join-Path $prod "src"
python (Join-Path $prod "scripts\gap-matrix.py") $prod $ev $ev | Out-Null
python (Join-Path $prod "scripts\jq-bound.py") $prod $ev $ev
$g = Get-Content (Join-Path $ev "GAP-MATRIX.json") -Raw -Encoding UTF8 | ConvertFrom-Json
Write-Output ("covered=" + $g.covered + " uncovered=" + $g.uncovered)

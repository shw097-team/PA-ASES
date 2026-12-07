$ErrorActionPreference = "Stop"
$ws = "C:\Users\user\Documents\Codex\2026-12-07\56"
$base = "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION"
$prod = Join-Path $base "product"
$ev = Join-Path $base "evidence"
$env:PYTHONUTF8 = "1"; $env:PYTHONIOENCODING = "utf-8"
chcp 65001 | Out-Null
Copy-Item -Force (Join-Path $ws "work\sources.json") (Join-Path $ws "work\product\sources.json")
robocopy (Join-Path $ws "work\product") $prod /E /XD __pycache__ .pytest_cache .git /NFL /NDL /NJH /NJS /NP | Out-Null
if ($LASTEXITCODE -ge 8) { throw "robocopy failed" }
$global:LASTEXITCODE = 0
Set-Location $prod
$env:PYTHONPATH = Join-Path $prod "src"
python (Join-Path $prod "scripts\qs-suite.py") $prod $ev $ev | Tee-Object -FilePath (Join-Path $ev "qs-output.txt")
$qsExit = $LASTEXITCODE
python -m pytest tests -q *>&1 | Select-Object -Last 2
$pytestExit = $LASTEXITCODE
git add -A
git -c user.name="PA-ASES Maker" -c user.email="maker@pa-ases.invalid" commit -q -m "PoC1/PoC2 synthetic core and Q/S suite"
[ordered]@{ head = (git rev-parse HEAD); qs = $qsExit; pytest = $pytestExit } | ConvertTo-Json

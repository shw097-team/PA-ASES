$ErrorActionPreference = "Stop"
$R = "C:\Projects\Agent_Workspace\PA-ASES_Workspace"
$base = Join-Path $R "_construction\PA-ASES-NATIVE-CONSTRUCTION"
$prod = Join-Path $base "product"
$ev = Join-Path $base "evidence"
$ws = "C:\Users\user\Documents\Codex\2026-12-07\56"
$env:PYTHONUTF8 = "1"; $env:PYTHONIOENCODING = "utf-8"
chcp 65001 | Out-Null

Copy-Item -Force (Join-Path $ws "work\sources.json") (Join-Path $ws "work\product\sources.json")
robocopy (Join-Path $ws "work\product") $prod /E /XD __pycache__ .pytest_cache .git /NFL /NDL /NJH /NJS /NP | Out-Null
if ($LASTEXITCODE -ge 8) { throw "robocopy failed" }
$global:LASTEXITCODE = 0

Set-Location $prod
$env:PYTHONPATH = Join-Path $prod "src"
python (Join-Path $prod "scripts\selfhost.py") $prod (Join-Path $ev "b3-thin-run\bundle") (Join-Path $ev "b5-selfhost") | Tee-Object -FilePath (Join-Path $ev "b5-selfhost-output.txt")
$shExit = $LASTEXITCODE

python (Join-Path $prod "scripts\bx-check.py") $prod $ev $ev | Tee-Object -FilePath (Join-Path $ev "bx-output.txt")
$bxExit = $LASTEXITCODE

python -m pytest tests -q *>&1 | Select-Object -Last 2
$pytestExit = $LASTEXITCODE

git add -A
git -c user.name="PA-ASES Maker" -c user.email="maker@pa-ases.invalid" commit -q -m "B5 self-host scripts, BX/D crosswalk" 2>$null
$head = git rev-parse HEAD

[ordered]@{ head = $head; selfhost_exit = $shExit; bx_exit = $bxExit; pytest_exit = $pytestExit } | ConvertTo-Json

$ErrorActionPreference = "Stop"
$ws = "C:\Users\user\Documents\Codex\2026-12-07\56"
$base = "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION"
$tmp = Join-Path $ws "work\tree-prefixed"
if (Test-Path $tmp) { Remove-Item -Recurse -Force $tmp }
New-Item -ItemType Directory -Force -Path (Join-Path $tmp "product") | Out-Null
robocopy (Join-Path $base "product") (Join-Path $tmp "product") /E /XD .git __pycache__ .pytest_cache projection /NFL /NDL /NJH /NJS /NP | Out-Null
if ($LASTEXITCODE -ge 8) { throw "robocopy failed" }
$global:LASTEXITCODE = 0
$env:PYTHONUTF8 = "1"
chcp 65001 | Out-Null
$out = Join-Path $ws "work\tree-out"
if (Test-Path $out) { Remove-Item -Recurse -Force $out }
python (Join-Path $ws "work\trustroot\qualification\product\harness.py") `
  --subject $tmp `
  --out $out `
  --oracle (Join-Path $ws "work\trustroot\qualification\product\oracle.json")
Write-Output ("exit=" + $LASTEXITCODE)
$s = Get-Content (Join-Path $out "summary.json") -Raw -Encoding UTF8 | ConvertFrom-Json
Write-Output ("verdict=" + $s.verdict + " cases=" + $s.cases.Count)

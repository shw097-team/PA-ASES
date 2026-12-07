$ErrorActionPreference = "Stop"
$ws = "C:\Users\user\Documents\Codex\2026-12-07\56"
$base = "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION"
$prod = Join-Path $base "product"
$ev = Join-Path $base "evidence"
$par = Join-Path $ws "work\parallel"
$env:PYTHONUTF8 = "1"; $env:PYTHONIOENCODING = "utf-8"
chcp 65001 | Out-Null

Copy-Item -Force (Join-Path $ws "work\sources.json") (Join-Path $ws "work\product\sources.json")
robocopy (Join-Path $ws "work\product") $prod /E /XD __pycache__ .pytest_cache .git /NFL /NDL /NJH /NJS /NP | Out-Null
if ($LASTEXITCODE -ge 8) { throw "robocopy failed" }
$global:LASTEXITCODE = 0

# merge the two native subagent deliverables (disjoint modules)
Copy-Item -Force (Join-Path $par "a\ac08_alpha.py") (Join-Path $prod "src\pa_ases\ac08_alpha.py")
Copy-Item -Force (Join-Path $par "b\ac08_beta.py") (Join-Path $prod "src\pa_ases\ac08_beta.py")
(Get-Content (Join-Path $par "a\test_ac08_alpha.py") -Raw -Encoding UTF8).Replace(
  "from ac08_alpha import", "from pa_ases.ac08_alpha import") |
  Set-Content -Encoding UTF8 (Join-Path $prod "tests\test_ac08_alpha.py")
(Get-Content (Join-Path $par "b\test_ac08_beta.py") -Raw -Encoding UTF8).Replace(
  "from ac08_beta import", "from pa_ases.ac08_beta import") |
  Set-Content -Encoding UTF8 (Join-Path $prod "tests\test_ac08_beta.py")
New-Item -ItemType Directory -Force -Path (Join-Path $ev "ac08-native") | Out-Null
Copy-Item -Force (Join-Path $par "a\stamp.json") (Join-Path $ev "ac08-native\a.json")
Copy-Item -Force (Join-Path $par "b\stamp.json") (Join-Path $ev "ac08-native\b.json")

Set-Location $prod
$env:PYTHONPATH = Join-Path $prod "src"
python -m pytest tests -q *>&1 | Tee-Object -FilePath (Join-Path $ev "ac08-native-regression.txt") | Select-Object -Last 2
$reg = $LASTEXITCODE
python -m pa_ases chain --root (Join-Path $ev "ac08-native-chain") --sources (Join-Path $prod "sources.json") | Out-Null
$chain = $LASTEXITCODE

$a = Get-Content (Join-Path $ev "ac08-native\a.json") -Raw -Encoding UTF8 | ConvertFrom-Json
$b = Get-Content (Join-Path $ev "ac08-native\b.json") -Raw -Encoding UTF8 | ConvertFrom-Json
$overlap = ([datetime]$a.start -lt [datetime]$b.end) -and ([datetime]$b.start -lt [datetime]$a.end)

git add -A
git -c user.name="PA-ASES Maker" -c user.email="maker@pa-ases.invalid" commit -q -m "AC08 native subagents: alpha/beta merged with regression"
$head = git rev-parse HEAD

$rec = [ordered]@{
  kind = "AC08_NATIVE_SUBAGENT_EVIDENCE"
  generated_at = (Get-Date).ToString("o")
  workers = @(
    [ordered]@{ id = "01a24ffb-266b-75f1-b2ea-8722199e0718"; name = "alpha"; start = $a.start; end = $a.end; exit = $a.pytest_exit; files = $a.files },
    [ordered]@{ id = "01a24ffb-2754-7321-84c9-7c10b481e2af"; name = "beta"; start = $b.start; end = $b.end; exit = $b.pytest_exit; files = $b.files }
  )
  overlapping_execution = $overlap
  merge = @{ head = $head; strategy = "copy disjoint modules into one candidate"; conflicts = 0 }
  post_merge = @{ pytest_exit = $reg; chain_exit = $chain; log = "ac08-native-regression.txt" }
  verdict = if ($overlap -and $a.pytest_exit -eq 0 -and $b.pytest_exit -eq 0 -and $reg -eq 0 -and $chain -eq 0) { "PASS_NATIVE" } else { "FAIL" }
}
$rec | ConvertTo-Json -Depth 6 | Set-Content -Encoding UTF8 (Join-Path $ev "AC08-NATIVE.json")
$rec | ConvertTo-Json -Depth 4 -Compress

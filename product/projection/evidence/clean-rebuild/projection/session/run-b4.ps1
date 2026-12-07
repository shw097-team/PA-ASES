$ErrorActionPreference = "Stop"
$R = "C:\Projects\Agent_Workspace\PA-ASES_Workspace"
$base = Join-Path $R "_construction\PA-ASES-NATIVE-CONSTRUCTION"
$prod = Join-Path $base "product"
$ev = Join-Path $base "evidence"
$A = Join-Path $R "PA-ASES_AMBP\revisions\2026.12.05-local.4"
$env:PYTHONUTF8 = "1"; $env:PYTHONIOENCODING = "utf-8"
chcp 65001 | Out-Null

# refresh product from the authoring workspace
Copy-Item -Force "C:\Users\user\Documents\Codex\2026-12-07\56\work\sources.json" "C:\Users\user\Documents\Codex\2026-12-07\56\work\product\sources.json"
robocopy "C:\Users\user\Documents\Codex\2026-12-07\56\work\product" $prod /E /XD __pycache__ .pytest_cache .git /NFL /NDL /NJH /NJS /NP | Out-Null
if ($LASTEXITCODE -ge 8) { throw "robocopy failed" }
$global:LASTEXITCODE = 0
Set-Location $prod
$env:PYTHONPATH = Join-Path $prod "src"

# frozen oracle: P0 subset taken from the approved baseline oracle
python -c "import json,sys; d=json.load(open(r'$A\b2\oracle\expected.json',encoding='utf-8')); o={k:v for k,v in d.items() if k.startswith('SRC04:P0-')}; json.dump(o,open(r'$ev\poc0-oracle.json','w',encoding='utf-8'),ensure_ascii=False,indent=2); print(len(o))"

$pytestLog = Join-Path $ev "pytest-b4.txt"
python -m pytest tests -q *>&1 | Tee-Object -FilePath $pytestLog | Select-Object -Last 2
$pytestExit = $LASTEXITCODE

$b4 = Join-Path $ev "b4-poc0"
python -m pa_ases poc0-accept --root $b4 --oracle (Join-Path $ev "poc0-oracle.json") --product $prod | Tee-Object -FilePath (Join-Path $ev "poc0-accept.json") | Out-Null
$b4Exit = $LASTEXITCODE
$receipt = Get-Content (Join-Path $b4 "assurance\latest.json") -Raw -Encoding UTF8 | ConvertFrom-Json

# clean rebuild: copy source without VCS/cache into an empty workspace and re-run from pins only
$clean = Join-Path $ev "clean-rebuild"
if (Test-Path $clean) { Remove-Item -Recurse -Force $clean }
robocopy $prod $clean /E /XD .git __pycache__ .pytest_cache private-data dist /NFL /NDL /NJH /NJS /NP | Out-Null
$global:LASTEXITCODE = 0
$cleanLog = Join-Path $ev "clean-rebuild.txt"
Push-Location $clean
$env:PYTHONPATH = Join-Path $clean "src"
python -m pytest tests -q *>&1 | Tee-Object -FilePath $cleanLog | Select-Object -Last 2
$cleanExit = $LASTEXITCODE
$cleanChain = Join-Path $clean "..\clean-chain"
python -m pa_ases chain --root $cleanChain --sources (Join-Path $clean "sources.json") | Out-Null
$cleanChainExit = $LASTEXITCODE
Pop-Location
$env:PYTHONPATH = Join-Path $prod "src"

$summary = [ordered]@{
  kind = "B4_POC0_LOCAL_EVIDENCE"
  generated_at = (Get-Date).ToString("o")
  oracle_cases = (Get-Content (Join-Path $ev "poc0-oracle.json") -Raw -Encoding UTF8 | ConvertFrom-Json).PSObject.Properties.Name.Count
  pytest = @{ exit = $pytestExit; log = "pytest-b4.txt" }
  poc0 = @{ exit = $b4Exit; verdict = $receipt.verdict; failures = $receipt.failures
            exact_set = $receipt.exact_set; receipt_digest = $receipt.receipt_digest
            subject_tree_digest = $receipt.subject_tree_digest }
  clean_rebuild = @{ pytest_exit = $cleanExit; chain_exit = $cleanChainExit
                     note = "source copied without .git/caches into empty dir; tests and thin chain re-run" }
  qualification = "TEST_ENV_ONLY"
}
$summary | ConvertTo-Json -Depth 6 | Set-Content -Encoding UTF8 (Join-Path $ev "B4-EVIDENCE.json")

$summary.poc0 | ConvertTo-Json -Depth 4

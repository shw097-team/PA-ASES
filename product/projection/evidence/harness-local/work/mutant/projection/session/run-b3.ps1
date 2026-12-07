$ErrorActionPreference = "Stop"
$R = "C:\Projects\Agent_Workspace\PA-ASES_Workspace"
$base = Join-Path $R "_construction\PA-ASES-NATIVE-CONSTRUCTION"
$prod = Join-Path $base "product"
$ev = Join-Path $base "evidence"
$ws = "C:\Users\user\Documents\Codex\2026-12-07\56"

chcp 65001 | Out-Null
$env:PYTHONUTF8 = "1"
$env:PYTHONIOENCODING = "utf-8"
$env:PYTHONPATH = Join-Path $prod "src"

Copy-Item -Force (Join-Path $ws "work\sources.json") (Join-Path $prod "sources.json")

$pytestLog = Join-Path $ev "pytest-local.txt"
Set-Location $prod
python -m pytest tests -q *>&1 | Tee-Object -FilePath $pytestLog | Select-Object -Last 5
$pytestExit = $LASTEXITCODE

$chainRoot = Join-Path $ev "b3-thin-run"
python -m pa_ases chain --root $chainRoot --sources (Join-Path $prod "sources.json") | Tee-Object -FilePath (Join-Path $ev "chain-output.json") | Out-Null
$chainExit = $LASTEXITCODE

$chainPath = Join-Path $chainRoot "chain.json"
if (-not (Test-Path $chainPath)) {
  Get-Content (Join-Path $ev "chain-output.json") -Raw -Encoding UTF8
  throw "chain.json missing (exit $chainExit)"
}
$chain = Get-Content $chainPath -Raw -Encoding UTF8 | ConvertFrom-Json
$receiptPath = Join-Path $chainRoot "assurance\latest.json"
$receipt = Get-Content $receiptPath -Raw -Encoding UTF8 | ConvertFrom-Json
$oracle = Join-Path $chainRoot "assurance\oracle.json"
$subject = Join-Path $chainRoot "bundle"

$exact = ($receipt.exact_set -join ",")
python -m pa_ases assure-consume --receipt $receiptPath --exact $exact --subject $subject --oracle $oracle | Tee-Object -FilePath (Join-Path $ev "consume.json") | Out-Null
$consumeExit = $LASTEXITCODE

python (Join-Path $prod "scripts\build-packages.py") | Tee-Object -FilePath (Join-Path $ev "packages.txt") | Out-Null

$head = (git -C $prod rev-parse HEAD)
$record = [ordered]@{
  kind = "B3_LOCAL_EVIDENCE"
  generated_at = (Get-Date).ToString("o")
  product_head = $head
  spec_sha256 = (Get-FileHash -Algorithm SHA256 (Join-Path $prod "openspec\changes\build-private-ase-stack\specs\private-engineering\spec.md")).Hash.ToLower()
  pytest = @{ exit = $pytestExit; log = "pytest-local.txt" }
  chain = @{ exit = $chainExit; status = $chain.status; steps = $chain.steps; summary = $chain.summary; root = "b3-thin-run" }
  assurance = @{ verdict = $receipt.verdict; failures = $receipt.failures; exact_set = $receipt.exact_set;
                 subject_tree_digest = $receipt.subject_tree_digest; receipt_digest = $receipt.receipt_digest }
  consume = @{ exit = $consumeExit; result = (Get-Content (Join-Path $ev "consume.json") -Raw -Encoding UTF8 | ConvertFrom-Json) }
  qualification = "TEST_ENV_ONLY; formal verdict requires trust-root protected product subject (not present)"
}
$record | ConvertTo-Json -Depth 8 | Set-Content -Encoding UTF8 (Join-Path $ev "B3-EVIDENCE.json")
$record | ConvertTo-Json -Depth 6 -Compress

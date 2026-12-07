$ErrorActionPreference = "Stop"
$ws = "C:\Users\user\Documents\Codex\2026-12-07\56"
$base = "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION"
$prod = Join-Path $base "product"
$ev = Join-Path $base "evidence"
$env:PYTHONUTF8 = "1"
chcp 65001 | Out-Null

Copy-Item -Force (Join-Path $ws "work\sources.json") (Join-Path $ws "work\product\sources.json")
robocopy (Join-Path $ws "work\product") $prod /E /XD __pycache__ .pytest_cache .git /NFL /NDL /NJH /NJS /NP | Out-Null
if ($LASTEXITCODE -ge 8) { throw "robocopy failed" }
$global:LASTEXITCODE = 0

foreach ($step in @("run-b3.ps1", "run-b4.ps1", "run-t.ps1", "run-qs.ps1", "run-sgate.ps1", "run-b5.ps1", "run-s04.ps1", "consolidate3.ps1")) {
  Write-Output ("===== " + $step)
  & pwsh -NoProfile -ExecutionPolicy Bypass -File (Join-Path $ws "work\$step")
  if ($LASTEXITCODE -ne 0) { throw "$step failed with $LASTEXITCODE" }
}

Set-Location $prod
$env:PYTHONPATH = Join-Path $prod "src"
python (Join-Path $prod "scripts\gap-matrix.py") $prod $ev $ev | Tee-Object -FilePath (Join-Path $ev "gap-output.txt") | Out-Null

Set-Location $prod
git add -A
git -c user.name="PA-ASES Maker" -c user.email="maker@pa-ases.invalid" commit -q -m "candidate freeze: full local acceptance pass"
$head = git rev-parse HEAD
$tag = "candidate-" + (Get-Date -Format "yyyyMMdd-HHmmss")
git tag -f $tag $head | Out-Null

$b3 = Get-Content (Join-Path $ev "B3-EVIDENCE.json") -Raw -Encoding UTF8 | ConvertFrom-Json
$b4 = Get-Content (Join-Path $ev "B4-EVIDENCE.json") -Raw -Encoding UTF8 | ConvertFrom-Json
$t = Get-Content (Join-Path $ev "T-CASES.json") -Raw -Encoding UTF8 | ConvertFrom-Json
$sh = Get-Content (Join-Path $ev "b5-selfhost\selfhost.json") -Raw -Encoding UTF8 | ConvertFrom-Json
$ac = Get-Content (Join-Path $ev "AC08-NATIVE.json") -Raw -Encoding UTF8 | ConvertFrom-Json
$jq = Get-Content (Join-Path $ev "JQ-MAPPING.json") -Raw -Encoding UTF8 | ConvertFrom-Json
$pr = Get-Content (Join-Path $ev "HOST-PROBE-CODEX.json") -Raw -Encoding UTF8 | ConvertFrom-Json
$gap = Get-Content (Join-Path $ev "GAP-MATRIX.json") -Raw -Encoding UTF8 | ConvertFrom-Json

$cand = [ordered]@{
  schema_version = 1
  kind = "PAASES_CANDIDATE"
  created_at = (Get-Date).ToString("o")
  git_head = $head
  git_tag = $tag
  spec_sha256 = (Get-FileHash -Algorithm SHA256 (Join-Path $prod "openspec\changes\build-private-ase-stack\specs\private-engineering\spec.md")).Hash.ToLower()
  results = [ordered]@{
    b3_thin = @{ verdict = $b3.assurance.verdict; receipt = $b3.assurance.receipt_digest; bundle = $b3.chain.summary.bundle_digest; subject = $b3.assurance.subject_tree_digest }
    poc0_50 = @{ verdict = $b4.poc0.verdict; receipt = $b4.poc0.receipt_digest; subject = $b4.poc0.subject_tree_digest }
    t_cases = @{ pass = $t.pass; total = $t.total; failed = $t.failed }
    selfhost = @{ verdict = $sh.verdict; vn = $sh.vn.bundle; vn1 = $sh.vn_plus_one.bundle; preserved = $sh.steps.vn_preserved.digest_unchanged }
    ac08_native = @{ verdict = $ac.verdict; overlap = $ac.overlapping_execution; merge = $ac.merge.head }
    host_probe = $pr.status
    jq = @{ verdict = $jq.verdict; coverage = $jq.coverage_ratio; blocking = $jq.blocking_dimensions }
    gaps = @{ covered = $gap.covered; uncovered = $gap.uncovered
              by_class = ($gap.by_class.PSObject.Properties | ForEach-Object { @{ name = $_.Name; count = $_.Value.count } }) }
  }
  qualification = "TEST_ENV_ONLY"
  protected_verdict = $null
  note = "Local acceptance candidate. Not a product qualification; trust-root product subject seam absent."
}
$cand | ConvertTo-Json -Depth 8 | Set-Content -Encoding UTF8 (Join-Path $ev "CANDIDATE.json")
$cand | ConvertTo-Json -Depth 4

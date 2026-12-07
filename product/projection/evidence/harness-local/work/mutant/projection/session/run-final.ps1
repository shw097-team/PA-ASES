$ErrorActionPreference = "Stop"
$ws = "C:\Users\user\Documents\Codex\2026-12-07\56"
foreach ($step in @("run-b3.ps1", "run-b4.ps1", "run-b5.ps1", "consolidate3.ps1")) {
  Write-Output ("===== " + $step)
  & pwsh -NoProfile -ExecutionPolicy Bypass -File (Join-Path $ws "work\$step")
  if ($LASTEXITCODE -ne 0) { throw "$step failed with $LASTEXITCODE" }
}

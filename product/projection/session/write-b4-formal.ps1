$ErrorActionPreference = "Stop"
$ev = "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION\evidence"
Copy-Item -Force (Join-Path $ev "RESULT-MANIFEST-78.json") (Join-Path $ev "RESULT-MANIFEST.json")
$m = Get-Content (Join-Path $ev "RESULT-MANIFEST-78.json") -Raw -Encoding UTF8 | ConvertFrom-Json
$run = Get-Content (Join-Path $ev "QUALIFY-RUN-78.json") -Raw -Encoding UTF8 | ConvertFrom-Json
$ok = ($m.product_subject.checks.PSObject.Properties | Where-Object { $_.Value -eq $true }).Count
$total = ($m.product_subject.checks.PSObject.Properties | Measure-Object).Count
$record = [ordered]@{
  kind = "PROTECTED_B4_78_EVIDENCE"
  run_id = $run.id
  run_url = $run.html_url
  candidate_sha = $m.candidate_sha
  scope = $m.scope
  verdict = $m.verdict
  checks_ok = $ok
  checks_total = $total
  structural_exit = $m.structural.exit
  behaviour = $m.behaviour.verdict
  extended_calibration = $m.extended_calibration.passed
  manifest_sha256 = (Get-FileHash -Algorithm SHA256 (Join-Path $ev "RESULT-MANIFEST-78.json")).Hash.ToLower()
  at = (Get-Date).ToString("o")
}
$record | ConvertTo-Json -Depth 5 | Set-Content -Encoding UTF8 (Join-Path $ev "QUALIFICATION-B4-78-FORMAL.json")
$record | ConvertTo-Json -Depth 3

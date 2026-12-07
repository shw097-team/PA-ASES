$ErrorActionPreference = "Stop"
$ev = "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION\evidence"
$m = Get-Content (Join-Path $ev "RESULT-MANIFEST.json") -Raw -Encoding UTF8 | ConvertFrom-Json
$run = Get-Content (Join-Path $ev "QUALIFY-RUN-FLAT.json") -Raw -Encoding UTF8 | ConvertFrom-Json
$checks = @{}
foreach ($p in $m.product_subject.checks.PSObject.Properties) { $checks[$p.Name] = $p.Value }
$record = [ordered]@{
  kind = "PROTECTED_B3_VERDICT"
  run_id = $run.id
  run_url = $run.html_url
  workflow_ref = $m.trusted_ref
  scope = $m.scope
  candidate_sha = $m.candidate_sha
  verdict = $m.verdict
  product_subject_ok = $m.product_subject.ok
  checks = $checks
  structural_exit = $m.structural.exit
  behaviour = $m.behaviour.verdict
  extended_calibration = $m.extended_calibration.passed
  manifest_sha256 = (Get-FileHash -Algorithm SHA256 (Join-Path $ev "RESULT-MANIFEST.json")).Hash.ToLower()
  at = (Get-Date).ToString("o")
}
$record | ConvertTo-Json -Depth 6 | Set-Content -Encoding UTF8 (Join-Path $ev "QUALIFICATION-B3-FORMAL.json")
$record | ConvertTo-Json -Depth 3

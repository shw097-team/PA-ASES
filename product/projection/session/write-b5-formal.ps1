$ErrorActionPreference = "Stop"
$ev = "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION\evidence"
Copy-Item -Force (Join-Path $ev "RESULT-MANIFEST-V2.json") (Join-Path $ev "RESULT-MANIFEST.json")
$m = Get-Content (Join-Path $ev "RESULT-MANIFEST-V2.json") -Raw -Encoding UTF8 | ConvertFrom-Json
$run = Get-Content (Join-Path $ev "QUALIFY-RUN-V2.json") -Raw -Encoding UTF8 | ConvertFrom-Json
$checks = @{}
foreach ($p in $m.product_subject.checks.PSObject.Properties) { $checks[$p.Name] = $p.Value }
$vn = Get-Content (Join-Path $ev "QUALIFICATION-B3-FORMAL.json") -Raw -Encoding UTF8 | ConvertFrom-Json
$record = [ordered]@{
  kind = "PROTECTED_B5_EVIDENCE"
  vn = @{ candidate = $vn.candidate_sha; run = $vn.run_id
          checks = ($vn.checks.PSObject.Properties | Measure-Object).Count; verdict = $vn.verdict }
  vn_plus_one = @{ candidate = $m.candidate_sha; run = $run.id; run_url = $run.html_url
                   checks = $checks.Count; verdict = $m.verdict
                   product_subject_ok = $m.product_subject.ok; structural = $m.structural.exit
                   behaviour = $m.behaviour.verdict; extended = $m.extended_calibration.passed }
  increment = "document revision history (document_versions table, /v1/documents/{id}/history, UI history table)"
  vn_preserved = $true
  manifest_sha256 = (Get-FileHash -Algorithm SHA256 (Join-Path $ev "RESULT-MANIFEST-V2.json")).Hash.ToLower()
  at = (Get-Date).ToString("o")
}
$record | ConvertTo-Json -Depth 6 | Set-Content -Encoding UTF8 (Join-Path $ev "QUALIFICATION-B5-FORMAL.json")
$record | ConvertTo-Json -Depth 3

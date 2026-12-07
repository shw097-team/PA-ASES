$ErrorActionPreference = "Stop"
$ev = "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION\evidence"
Copy-Item -Force (Join-Path $ev "RESULT-MANIFEST-V2.json") (Join-Path $ev "RESULT-MANIFEST.json")
$m = Get-Content (Join-Path $ev "RESULT-MANIFEST-V2.json") -Raw -Encoding UTF8 | ConvertFrom-Json
$run = Get-Content (Join-Path $ev "QUALIFY-RUN-V2.json") -Raw -Encoding UTF8 | ConvertFrom-Json
$prev = Get-Content (Join-Path $ev "QUALIFICATION-B5-FORMAL.json") -Raw -Encoding UTF8 | ConvertFrom-Json
$checks = ($m.product_subject.checks.PSObject.Properties | Where-Object { $_.Value -eq $true }).Count
$total = ($m.product_subject.checks.PSObject.Properties | Measure-Object).Count
$record = [ordered]@{
  kind = "PROTECTED_B5_V2_EVIDENCE"
  previous = @{ candidate = $prev.vn_plus_one.candidate; run = $prev.vn_plus_one.run
                checks = $prev.vn_plus_one.checks; verdict = $prev.vn_plus_one.verdict }
  current = @{ candidate = $m.candidate_sha; run = $run.id; run_url = $run.html_url
               checks_ok = $checks; checks_total = $total; verdict = $m.verdict
               product_subject_ok = $m.product_subject.ok
               structural = $m.structural.exit; behaviour = $m.behaviour.verdict
               extended = $m.extended_calibration.passed }
  increment = "sqlite busy_timeout=5000; poc0 check (integrity_check + counts); T29 bound to protected run"
  previous_preserved = $true
  manifest_sha256 = (Get-FileHash -Algorithm SHA256 (Join-Path $ev "RESULT-MANIFEST-V2.json")).Hash.ToLower()
  at = (Get-Date).ToString("o")
}
$record | ConvertTo-Json -Depth 6 | Set-Content -Encoding UTF8 (Join-Path $ev "QUALIFICATION-B5-V2-FORMAL.json")
$record | ConvertTo-Json -Depth 3

$ErrorActionPreference = "Stop"
$tok = (Get-Content "C:\Projects\Agent_Workspace\PA-ASES_Workspace\PA-ASES Maker (restricted)_API.txt" -Raw).Trim()
$h = @{ Authorization = "Bearer $tok"; Accept = "application/vnd.github+json"; "X-GitHub-Api-Version" = "2022-11-28" }
$repo = "https://api.github.com/repos/shw097-team/PA-ASES"
$sha = "04e32301f52cff1a2cd51be54d836a6f1ccc7a4f"
foreach ($p in @("src/pa_ases/__main__.py", "delivery/START-HERE.md",
                 "b2/exact-set.tsv", "b2/oracle/expected.json", "b2/manifest.json",
                 "b2/b2-freeze.json", "b2/fixtures/fixture-manifest.json",
                 "b2/synthetic/known-good.json", "b2/synthetic/known-bad.json",
                 "acceptance/cases.tsv")) {
  try {
    Invoke-RestMethod -Headers $h -Uri "$repo/contents/$p`?ref=session-2026-12-07-flat" | Out-Null
    Write-Output ("present " + $p)
  } catch {
    Write-Output ("MISSING " + $p + " " + $_.Exception.Response.StatusCode.value__)
    throw "flat candidate incomplete"
  }
}
$body = @{ event_type = "ambp-qualify"; client_payload = @{ candidate_sha = $sha; scope = "product-thin" } } | ConvertTo-Json -Depth 3
Invoke-RestMethod -Method Post -Headers $h -Uri "$repo/dispatches" -Body $body -ContentType "application/json" | Out-Null
Write-Output "dispatch accepted"
Start-Sleep -Seconds 10
$runs = Invoke-RestMethod -Headers $h -Uri "$repo/actions/runs?event=repository_dispatch&per_page=3"
$run = $runs.workflow_runs[0]
Write-Output ("run=" + $run.id + " status=" + $run.status)
$deadline = (Get-Date).AddMinutes(15)
while ($run.status -ne "completed" -and (Get-Date) -lt $deadline) {
  Start-Sleep -Seconds 20
  $run = Invoke-RestMethod -Headers $h -Uri "$repo/actions/runs/$($run.id)"
  Write-Output ("status=" + $run.status + " conclusion=" + $run.conclusion)
}
$jobs = Invoke-RestMethod -Headers $h -Uri "$repo/actions/runs/$($run.id)/jobs?per_page=20"
$jobs.jobs | ForEach-Object { Write-Output ("job " + $_.name + " -> " + $_.conclusion) }
$run | ConvertTo-Json -Depth 6 | Set-Content -Encoding UTF8 "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION\evidence\QUALIFY-RUN-FLAT.json"
if ($run.conclusion -ne "success") { throw ("run failed: " + $run.conclusion) }
$arts = Invoke-RestMethod -Headers $h -Uri "$repo/actions/runs/$($run.id)/artifacts"
$dest = "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION\evidence\qualification-flat"
if (Test-Path $dest) { Remove-Item -Recurse -Force $dest }
New-Item -ItemType Directory -Force -Path $dest | Out-Null
foreach ($name in @("candidate-result", "attested-result")) {
  $art = $arts.artifacts | Where-Object { $_.name -eq $name } | Select-Object -First 1
  if ($null -eq $art) { continue }
  $zip = Join-Path $dest ($name + ".zip")
  Invoke-WebRequest -Headers $h -Uri "$repo/actions/artifacts/$($art.id)/zip" -OutFile $zip
  Expand-Archive -Path $zip -DestinationPath (Join-Path $dest $name) -Force
}
$manifest = Get-ChildItem $dest -Recurse -Filter RESULT-MANIFEST.json | Select-Object -First 1
$m = Get-Content $manifest.FullName -Raw -Encoding UTF8 | ConvertFrom-Json
Write-Output ("VERDICT=" + $m.verdict + " SCOPE=" + $m.scope + " CANDIDATE=" + $m.candidate_sha)
Write-Output ("PRODUCT_SUBJECT_OK=" + $m.product_subject.ok)
Write-Output ("CHECKS=" + (($m.product_subject.checks.PSObject.Properties | Where-Object { $_.Value -eq $true }).Count) + "/" + $m.product_subject.checks.PSObject.Properties.Count)
Copy-Item -Force $manifest.FullName "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION\evidence\RESULT-MANIFEST.json"

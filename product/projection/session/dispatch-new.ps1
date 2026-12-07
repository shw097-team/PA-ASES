$ErrorActionPreference = "Stop"
$R = "C:\Projects\Agent_Workspace\PA-ASES_Workspace"
$ev = Join-Path $R "_construction\PA-ASES-NATIVE-CONSTRUCTION\evidence"
$tok = (Get-Content (Join-Path $R "PA-ASES Maker (restricted)_API.txt") -Raw).Trim()
$h = @{ Authorization = "Bearer $tok"; Accept = "application/vnd.github+json"; "X-GitHub-Api-Version" = "2022-11-28" }
$api = "https://api.github.com/repos/shw097-team/PA-ASES"
$sha = $env:CAND_SHA
$before = (Invoke-RestMethod -Headers $h -Uri "$api/actions/runs?event=repository_dispatch&per_page=10").workflow_runs | ForEach-Object { $_.id }
$body = @{ event_type = "ambp-qualify"; client_payload = @{ candidate_sha = $sha; scope = "product-thin" } } | ConvertTo-Json -Depth 3
Invoke-RestMethod -Method Post -Headers $h -Uri "$api/dispatches" -Body $body -ContentType "application/json" | Out-Null
Write-Output "dispatch accepted"
$run = $null
for ($i = 0; $i -lt 30; $i++) {
  Start-Sleep -Seconds 6
  $runs = (Invoke-RestMethod -Headers $h -Uri "$api/actions/runs?event=repository_dispatch&per_page=10").workflow_runs
  $run = $runs | Where-Object { $before -notcontains $_.id } | Select-Object -First 1
  if ($run) { break }
}
if (-not $run) { throw "no new run appeared" }
Write-Output ("run=" + $run.id + " status=" + $run.status)
$deadline = (Get-Date).AddMinutes(20)
while ($run.status -ne "completed" -and (Get-Date) -lt $deadline) {
  Start-Sleep -Seconds 20
  $run = Invoke-RestMethod -Headers $h -Uri "$api/actions/runs/$($run.id)"
  Write-Output ("status=" + $run.status + " conclusion=" + $run.conclusion)
}
$jobs = Invoke-RestMethod -Headers $h -Uri "$api/actions/runs/$($run.id)/jobs?per_page=20"
$jobs.jobs | ForEach-Object { Write-Output ("job " + $_.name + " -> " + $_.conclusion) }
$run | ConvertTo-Json -Depth 6 | Set-Content -Encoding UTF8 (Join-Path $ev "QUALIFY-RUN-78.json")
if ($run.conclusion -ne "success") { throw ("run failed: " + $run.conclusion) }
$arts = Invoke-RestMethod -Headers $h -Uri "$api/actions/runs/$($run.id)/artifacts"
$dest = Join-Path $ev "qualification-78"
if (Test-Path $dest) { Remove-Item -Recurse -Force $dest }
New-Item -ItemType Directory -Force -Path $dest | Out-Null
foreach ($name in @("candidate-result", "attested-result")) {
  $art = $arts.artifacts | Where-Object { $_.name -eq $name } | Select-Object -First 1
  if ($null -eq $art) { continue }
  $zip = Join-Path $dest ($name + ".zip")
  Invoke-WebRequest -Headers $h -Uri "$api/actions/artifacts/$($art.id)/zip" -OutFile $zip
  Expand-Archive -Path $zip -DestinationPath (Join-Path $dest $name) -Force
}
$manifest = Get-ChildItem $dest -Recurse -Filter RESULT-MANIFEST.json | Select-Object -First 1
Copy-Item -Force $manifest.FullName (Join-Path $ev "RESULT-MANIFEST-78.json")
$m = Get-Content $manifest.FullName -Raw -Encoding UTF8 | ConvertFrom-Json
$okCount = ($m.product_subject.checks.PSObject.Properties | Where-Object { $_.Value -eq $true }).Count
$total = ($m.product_subject.checks.PSObject.Properties | Measure-Object).Count
Write-Output ("VERDICT=" + $m.verdict + " SCOPE=" + $m.scope + " CANDIDATE=" + $m.candidate_sha)
Write-Output ("PRODUCT_SUBJECT_OK=" + $m.product_subject.ok + " CHECKS=" + $okCount + "/" + $total)

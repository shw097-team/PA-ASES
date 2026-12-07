$ErrorActionPreference = "Stop"
$tok = (Get-Content "C:\Projects\Agent_Workspace\PA-ASES_Workspace\PA-ASES Maker (restricted)_API.txt" -Raw).Trim()
$h = @{ Authorization = "Bearer $tok"; Accept = "application/vnd.github+json"; "X-GitHub-Api-Version" = "2022-11-28" }
$repo = "https://api.github.com/repos/shw097-team/PA-ASES"
$runId = 47816903716
$deadline = (Get-Date).AddMinutes(12)
do {
  Start-Sleep -Seconds 15
  $run = Invoke-RestMethod -Headers $h -Uri "$repo/actions/runs/$runId"
  Write-Output ("status=" + $run.status + " conclusion=" + $run.conclusion)
} while ($run.status -ne "completed" -and (Get-Date) -lt $deadline)

$jobs = Invoke-RestMethod -Headers $h -Uri "$repo/actions/runs/$runId/jobs?per_page=20"
$jobs.jobs | ForEach-Object { Write-Output ("job " + $_.name + " -> " + $_.conclusion) }
$run | ConvertTo-Json -Depth 5 | Set-Content -Encoding UTF8 "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION\evidence\QUALIFY-RUN.json"

if ($run.conclusion -eq "success") {
  $arts = Invoke-RestMethod -Headers $h -Uri "$repo/actions/runs/$runId/artifacts"
  $arts.artifacts | ForEach-Object { Write-Output ("artifact " + $_.name + " id=" + $_.id + " bytes=" + $_.size_in_bytes) }
  $dest = "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION\evidence\qualification-result"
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
  if ($manifest) {
    $m = Get-Content $manifest.FullName -Raw -Encoding UTF8 | ConvertFrom-Json
    Write-Output ("VERDICT=" + $m.verdict)
    Write-Output ("SCOPE=" + $m.scope + " CANDIDATE=" + $m.candidate_sha)
    Write-Output ("PRODUCT_SUBJECT_OK=" + $m.product_subject.ok + " CHECKS=" + ($m.product_subject.checks.PSObject.Properties.Count))
    Copy-Item -Force $manifest.FullName (Join-Path "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION\evidence" "RESULT-MANIFEST.json")
  }
} else {
  Write-Output "run not successful; inspect logs"
}

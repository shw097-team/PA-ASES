$ErrorActionPreference = "Stop"
$tok = (Get-Content "C:\Projects\Agent_Workspace\PA-ASES_Workspace\PA-ASES Maker (restricted)_API.txt" -Raw).Trim()
$h = @{ Authorization = "Bearer $tok"; Accept = "application/vnd.github+json"; "X-GitHub-Api-Version" = "2022-11-28" }
$api = "https://api.github.com/repos/shw097-team/PA-ASES"
$ev = "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION\evidence"
$sha = "2128bed29531cb6a0a76ade2f60094d14c70267a"
$prev = (Invoke-RestMethod -Headers $h -Uri "$api/actions/runs?event=repository_dispatch&per_page=5").workflow_runs
$baseline = 0
if ($prev -and $prev.Count -gt 0) { $baseline = ($prev | Measure-Object -Property id -Maximum).Maximum }
$body = @{ event_type = "ambp-qualify"; client_payload = @{ candidate_sha = $sha; scope = "product-thin" } } | ConvertTo-Json -Depth 3
Invoke-RestMethod -Method Post -Headers $h -Uri "$api/dispatches" -Body $body -ContentType "application/json" | Out-Null
Write-Output ("dispatch accepted baseline=" + $baseline)
$deadline = (Get-Date).AddMinutes(35)
$run = $null
while ($null -eq $run -and (Get-Date) -lt $deadline) {
  Start-Sleep -Seconds 10
  $runs = (Invoke-RestMethod -Headers $h -Uri "$api/actions/runs?event=repository_dispatch&per_page=10").workflow_runs
  $cand = $runs | Where-Object { $_.id -gt $baseline } | Sort-Object id | Select-Object -First 1
  if ($cand) { $run = $cand }
}
if ($null -eq $run) { throw "no new run" }
Write-Output ("run=" + $run.id)
while ($run.status -ne "completed" -and (Get-Date) -lt $deadline) {
  Start-Sleep -Seconds 20
  $run = Invoke-RestMethod -Headers $h -Uri "$api/actions/runs/$($run.id)"
  Write-Output ("status=" + $run.status + " conclusion=" + $run.conclusion)
}
$run | ConvertTo-Json -Depth 6 | Set-Content -Encoding UTF8 (Join-Path $ev "QUALIFY-RUN-V16-86.json")
$arts = Invoke-RestMethod -Headers $h -Uri "$api/actions/runs/$($run.id)/artifacts?per_page=30"
$dest = Join-Path $ev "qualification-v16-86"
if (Test-Path $dest) { Remove-Item -Recurse -Force $dest }
New-Item -ItemType Directory -Force -Path $dest | Out-Null
foreach ($name in @("candidate-result","product-subject","attested-result")) {
  $art = $arts.artifacts | Where-Object { $_.name -eq $name } | Select-Object -First 1
  if ($null -eq $art) { Write-Output ("missing " + $name); continue }
  $zip = Join-Path $dest ($name + ".zip")
  Invoke-WebRequest -Headers $h -Uri "$api/actions/artifacts/$($art.id)/zip" -OutFile $zip
  Expand-Archive -Path $zip -DestinationPath (Join-Path $dest $name) -Force
}
$manifest = Get-ChildItem $dest -Recurse -Filter RESULT-MANIFEST.json | Select-Object -First 1
if ($manifest) {
  Copy-Item -Force $manifest.FullName (Join-Path $ev "RESULT-MANIFEST-V16-86.json")
  $m = Get-Content $manifest.FullName -Raw -Encoding UTF8 | ConvertFrom-Json
  $checks = $m.product_subject.checks.PSObject.Properties
  $ok = ($checks | Where-Object { $_.Value -eq $true }).Count
  Write-Output ("VERDICT=" + $m.verdict + " CAND=" + $m.candidate_sha)
  Write-Output ("PS_OK=" + $m.product_subject.ok + " CHECKS=" + $ok + "/" + $checks.Count)
  Write-Output ("REQ=" + ($m.required_checks | ConvertTo-Json -Compress))
} else { Write-Output "manifest missing" }

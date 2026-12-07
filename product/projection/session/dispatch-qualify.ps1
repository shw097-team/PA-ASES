$ErrorActionPreference = "Stop"
$tok = (Get-Content "C:\Projects\Agent_Workspace\PA-ASES_Workspace\PA-ASES Maker (restricted)_API.txt" -Raw).Trim()
$h = @{ Authorization = "Bearer $tok"; Accept = "application/vnd.github+json"; "X-GitHub-Api-Version" = "2022-11-28" }
$body = @{ event_type = "ambp-qualify"; client_payload = @{ candidate_sha = "facdfdeaef0755405d3a245174963fa8ba1c3e73"; scope = "product-thin" } } | ConvertTo-Json -Depth 3
$r = Invoke-RestMethod -Method Post -Headers $h -Uri "https://api.github.com/repos/shw097-team/PA-ASES/dispatches" -Body $body -ContentType "application/json"
Write-Output "dispatch accepted"
Start-Sleep -Seconds 8
$runs = Invoke-RestMethod -Headers $h -Uri "https://api.github.com/repos/shw097-team/PA-ASES/actions/runs?event=repository_dispatch&per_page=5"
$runs.workflow_runs | Select-Object -First 3 | ForEach-Object {
  Write-Output ("run " + $_.id + " status=" + $_.status + " conclusion=" + $_.conclusion + " created=" + $_.created_at + " head=" + $_.head_sha)
}

$ErrorActionPreference = "Stop"
$tok = (Get-Content "C:\Projects\Agent_Workspace\PA-ASES_Workspace\PA-ASES Maker (restricted)_API.txt" -Raw).Trim()
$h = @{ Authorization = "Bearer $tok"; Accept = "application/vnd.github+json"; "X-GitHub-Api-Version" = "2022-11-28" }
$dest = "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION\evidence\logs-eval"
if (Test-Path $dest) { Remove-Item -Recurse -Force $dest }
New-Item -ItemType Directory -Force -Path $dest | Out-Null
$zip = Join-Path $dest "logs.zip"
Invoke-WebRequest -Headers $h -Uri "https://api.github.com/repos/shw097-team/PA-ASES/actions/runs/47827695067/logs" -OutFile $zip
Expand-Archive -Path $zip -DestinationPath $dest -Force
Get-ChildItem $dest -Recurse -File | Where-Object { $_.Name -like "*trusted evaluation*" -or $_.Name -like "*Run the trusted entry*" } | ForEach-Object {
  Write-Output ("===== " + $_.Name)
  Get-Content $_.FullName -Tail 60 | ForEach-Object { Write-Output $_ }
}

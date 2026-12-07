$ErrorActionPreference = "Stop"
$tok = (Get-Content "C:\Projects\Agent_Workspace\API KEY\GITHUB-REPO_SHW097-4.txt" -Raw).Trim()
$h = @{ Authorization = "Bearer $tok"; Accept = "application/vnd.github+json"; "X-GitHub-Api-Version" = "2022-11-28" }
$resp = Invoke-WebRequest -Headers $h -Uri "https://api.github.com/repos/shw097-team/PA-ASES"
Write-Output ("oauth-scopes: " + $resp.Headers["x-oauth-scopes"])
Write-Output ("accepted-permissions: " + $resp.Headers["x-accepted-github-permissions"])
$user = Invoke-RestMethod -Headers $h -Uri "https://api.github.com/user"
Write-Output ("login: " + $user.login)
$rules = Invoke-RestMethod -Headers $h -Uri "https://api.github.com/repos/shw097-team/PA-ASES/rulesets/28907936"
Write-Output ("ruleset: " + $rules.name + " enforcement=" + $rules.enforcement)
$membership = try { Invoke-RestMethod -Headers $h -Uri "https://api.github.com/repos/shw097-team/PA-ASES/collaborators/" + $user.login + "/permission" } catch { $null }
if ($membership) { Write-Output ("permission: " + $membership.permission + " role=" + $membership.role_name) }

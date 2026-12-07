$ErrorActionPreference = "Stop"
$tok = (Get-Content "C:\Projects\Agent_Workspace\API KEY\GITHUB-REPO_SHW097-4.txt" -Raw).Trim()
$h = @{ Authorization = "Bearer $tok"; Accept = "application/vnd.github+json"; "X-GitHub-Api-Version" = "2022-11-28" }
foreach ($uri in @(
    "https://api.github.com/repos/shw097-team/PA-ASES",
    "https://api.github.com/repos/shw097-team/PA-ASES/rulesets",
    "https://api.github.com/repos/shw097-team/PA-ASES/rulesets/28907936",
    "https://api.github.com/repos/shw097-team/PA-ASES/environments/qualification",
    "https://api.github.com/repos/shw097-team/PA-ASES/branches/main/protection"
  )) {
  try {
    $r = Invoke-RestMethod -Headers $h -Uri $uri -TimeoutSec 30
    $name = if ($r.name) { $r.name } else { "" }
    $enf = if ($r.enforcement) { $r.enforcement } else { "" }
    Write-Output ("OK   " + $uri + " name=" + $name + " enforcement=" + $enf)
  } catch {
    Write-Output ("FAIL " + $uri + " -> " + $_.Exception.Response.StatusCode.value__)
  }
}

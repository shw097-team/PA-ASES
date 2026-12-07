$ErrorActionPreference = "Stop"
$R = "C:\Projects\Agent_Workspace\PA-ASES_Workspace"
$base = Join-Path $R "_construction\PA-ASES-NATIVE-CONSTRUCTION"
$prod = Join-Path $base "product"
$ev = Join-Path $base "evidence"
$tok = (Get-Content (Join-Path $R "PA-ASES Maker (restricted)_API.txt") -Raw).Trim()
$env:PAASES_TOKEN = $tok
$env:GIT_TERMINAL_PROMPT = "0"
$helper = '!f() { echo "username=x-access-token"; echo "password=$PAASES_TOKEN"; }; f'
$branch = "session-2026-12-07-flat-v5"
$clone = Join-Path $env:TEMP ("paases-v2-" + [guid]::NewGuid().ToString("N"))

git -c credential.helper="$helper" -c core.autocrlf=false clone -q --depth 1 --branch main "https://github.com/shw097-team/PA-ASES.git" $clone
Set-Location $clone
git config core.autocrlf false
git checkout -b $branch | Out-Null
foreach ($item in @("src","core","packages","scripts","tests","delivery")) {
  robocopy (Join-Path $prod $item) (Join-Path $clone $item) /E /XD __pycache__ .pytest_cache /NFL /NDL /NJH /NJS /NP | Out-Null
  if ($LASTEXITCODE -ge 8) { throw "robocopy $item failed" }
  $global:LASTEXITCODE = 0
}
foreach ($f in @("pyproject.toml","LICENSE","NOTICE","sources.json")) {
  Copy-Item -Force (Join-Path $prod $f) (Join-Path $clone $f)
}
New-Item -ItemType Directory -Force -Path (Join-Path $clone "acceptance") | Out-Null
foreach ($f in @("links.tsv","phase-case-bindings.tsv","pb-negative-alias.tsv","pb-negative-variants.tsv","source-parity.tsv")) {
  Copy-Item -Force (Join-Path $prod "acceptance\$f") (Join-Path $clone "acceptance\$f")
}
git add -A
$staged = (git diff --cached --name-only | Measure-Object -Line).Lines
Write-Output ("staged=" + $staged)
if ($staged -eq 0) { throw "nothing staged" }
git -c user.name="PA-ASES Maker" -c user.email="maker@pa-ases.invalid" commit -q -m "vN+4 candidate: supplementary acceptance tables without touching baseline cases.tsv"
$sha = git rev-parse HEAD
git -c credential.helper="$helper" -c core.safecrlf=false push origin ("HEAD:refs/heads/" + $branch) 2>&1 | Select-Object -Last 2 | ForEach-Object { Write-Output $_ }
if ($LASTEXITCODE -ne 0) { throw "push failed" }
Write-Output ("CANDIDATE=" + $sha)
Remove-Item Env:PAASES_TOKEN -ErrorAction SilentlyContinue
Set-Location $R
Remove-Item -Recurse -Force $clone

$h = @{ Authorization = "Bearer $tok"; Accept = "application/vnd.github+json"; "X-GitHub-Api-Version" = "2022-11-28" }
$api = "https://api.github.com/repos/shw097-team/PA-ASES"
$body = @{ event_type = "ambp-qualify"; client_payload = @{ candidate_sha = $sha; scope = "product-thin" } } | ConvertTo-Json -Depth 3
Invoke-RestMethod -Method Post -Headers $h -Uri "$api/dispatches" -Body $body -ContentType "application/json" | Out-Null
Write-Output "dispatch accepted"
Start-Sleep -Seconds 10
$run = (Invoke-RestMethod -Headers $h -Uri "$api/actions/runs?event=repository_dispatch&per_page=3").workflow_runs[0]
Write-Output ("run=" + $run.id + " status=" + $run.status)
$deadline = (Get-Date).AddMinutes(20)
while ($run.status -ne "completed" -and (Get-Date) -lt $deadline) {
  Start-Sleep -Seconds 20
  $run = Invoke-RestMethod -Headers $h -Uri "$api/actions/runs/$($run.id)"
  Write-Output ("status=" + $run.status + " conclusion=" + $run.conclusion)
}
$jobs = Invoke-RestMethod -Headers $h -Uri "$api/actions/runs/$($run.id)/jobs?per_page=20"
$jobs.jobs | ForEach-Object { Write-Output ("job " + $_.name + " -> " + $_.conclusion) }
$run | ConvertTo-Json -Depth 6 | Set-Content -Encoding UTF8 (Join-Path $ev "QUALIFY-RUN-V2.json")
if ($run.conclusion -ne "success") { throw ("run failed: " + $run.conclusion) }
$arts = Invoke-RestMethod -Headers $h -Uri "$api/actions/runs/$($run.id)/artifacts"
$dest = Join-Path $ev "qualification-v2"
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
Copy-Item -Force $manifest.FullName (Join-Path $ev "RESULT-MANIFEST-V2.json")
$m = Get-Content $manifest.FullName -Raw -Encoding UTF8 | ConvertFrom-Json
$okCount = ($m.product_subject.checks.PSObject.Properties | Where-Object { $_.Value -eq $true }).Count
Write-Output ("VERDICT=" + $m.verdict + " SCOPE=" + $m.scope + " CANDIDATE=" + $m.candidate_sha)
Write-Output ("PRODUCT_SUBJECT_OK=" + $m.product_subject.ok + " CHECKS=" + $okCount + "/" + $m.product_subject.checks.PSObject.Properties.Count)

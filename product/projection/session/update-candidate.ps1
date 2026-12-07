$ErrorActionPreference = "Stop"
$R = "C:\Projects\Agent_Workspace\PA-ASES_Workspace"
$prod = Join-Path $R "_construction\PA-ASES-NATIVE-CONSTRUCTION\product"
$tok = (Get-Content "C:\Projects\Agent_Workspace\API KEY\GITHUB-REPO_SHW097-4.txt" -Raw).Trim()
$env:PAASES_TOKEN = $tok
$env:GIT_TERMINAL_PROMPT = "0"
$helper = '!f() { echo "username=x-access-token"; echo "password=$PAASES_TOKEN"; }; f'
$branch = "session-2026-12-07-product"
$clone = Join-Path $env:TEMP ("paases-cand-" + [guid]::NewGuid().ToString("N"))
try {
  git -c credential.helper="$helper" clone -q --depth 1 --branch $branch "https://github.com/shw097-team/PA-ASES.git" $clone
  Remove-Item -Recurse -Force (Join-Path $clone "product")
  robocopy $prod (Join-Path $clone "product") /E /XD .git __pycache__ .pytest_cache /NFL /NDL /NJH /NJS /NP | Out-Null
  if ($LASTEXITCODE -ge 8) { throw "robocopy failed" }
  $global:LASTEXITCODE = 0
  Set-Location $clone
  git config core.longpaths true
  git add -A
  if ($LASTEXITCODE -ne 0) { throw "git add failed" }
  $staged = (git diff --cached --name-only | Measure-Object -Line).Lines
  Write-Output ("staged=" + $staged)
  if ($staged -eq 0) { throw "nothing staged after sync" }
  git -c user.name="PA-ASES Maker" -c user.email="maker@pa-ases.invalid" commit -q -m "R2 convergence: honest case verdicts, raw-bound consumer, budget/UNKNOWN handling, approval and HOLD gates"
  if ($LASTEXITCODE -ne 0) { throw "commit failed" }
  $head = git rev-parse HEAD
  git -c credential.helper="$helper" -c core.safecrlf=false push origin ("HEAD:refs/heads/" + $branch) 2>&1 |
    Select-Object -Last 3 | ForEach-Object { Write-Output $_ }
  if ($LASTEXITCODE -ne 0) { throw "push failed" }
  Write-Output ("CANDIDATE_SHA=" + $head)
  $stamp = [ordered]@{ at = (Get-Date).ToString("o"); branch = $branch; commit = $head }
  $stamp | ConvertTo-Json | Set-Content -Encoding UTF8 (Join-Path $R "_construction\PA-ASES-NATIVE-CONSTRUCTION\evidence\CANDIDATE-PUSH.json")
} finally {
  Remove-Item Env:PAASES_TOKEN -ErrorAction SilentlyContinue
  Set-Location $R
  if (Test-Path $clone) { Remove-Item -Recurse -Force $clone }
}

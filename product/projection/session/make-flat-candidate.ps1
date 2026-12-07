$ErrorActionPreference = "Stop"
$R = "C:\Projects\Agent_Workspace\PA-ASES_Workspace"
$prod = Join-Path $R "_construction\PA-ASES-NATIVE-CONSTRUCTION\product"
$tok = (Get-Content (Join-Path $R "PA-ASES Maker (restricted)_API.txt") -Raw).Trim()
$env:PAASES_TOKEN = $tok
$env:GIT_TERMINAL_PROMPT = "0"
$helper = '!f() { echo "username=x-access-token"; echo "password=$PAASES_TOKEN"; }; f'
$branch = "session-2026-12-07-flat"
$clone = Join-Path $env:TEMP ("paases-flat-" + [guid]::NewGuid().ToString("N"))
try {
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
  git add -A
  $staged = (git diff --cached --name-only | Measure-Object -Line).Lines
  Write-Output ("staged=" + $staged)
  if ($staged -eq 0) { throw "nothing staged" }
  git -c user.name="PA-ASES Maker" -c user.email="maker@pa-ases.invalid" commit -q -m "Flat product candidate (root layout) for the approved product-subject harness"
  $head = git rev-parse HEAD
  git -c credential.helper="$helper" -c core.safecrlf=false push origin ("HEAD:refs/heads/" + $branch) 2>&1 |
    Select-Object -Last 3 | ForEach-Object { Write-Output $_ }
  if ($LASTEXITCODE -ne 0) { throw "push failed" }
  Write-Output ("FLAT_SHA=" + $head)
} finally {
  Remove-Item Env:PAASES_TOKEN -ErrorAction SilentlyContinue
  Set-Location $R
  if (Test-Path $clone) { Remove-Item -Recurse -Force $clone }
}

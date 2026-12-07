$ErrorActionPreference = "Stop"
$R = "C:\Projects\Agent_Workspace\PA-ASES_Workspace"
$base = Join-Path $R "_construction\PA-ASES-NATIVE-CONSTRUCTION"
$prod = Join-Path $base "product"
$tok = (Get-Content (Join-Path $R "PA-ASES Maker (restricted)_API.txt") -Raw).Trim()
$env:PAASES_TOKEN = $tok
$env:GIT_TERMINAL_PROMPT = "0"
$helper = '!f() { echo "username=x-access-token"; echo "password=$PAASES_TOKEN"; }; f'
$branch = "session-2026-12-07-flat-v22"
$clone = Join-Path $env:TEMP ("paases-v22-" + [guid]::NewGuid().ToString("N"))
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
git -c user.name="PA-ASES Maker" -c user.email="maker@pa-ases.invalid" commit -q -m "vN+22 candidate: per-run raw evidence dirs, consume rejects empty exact set, B6 delivery docs"
$sha = git rev-parse HEAD
git -c credential.helper="$helper" -c core.safecrlf=false push origin ("HEAD:refs/heads/" + $branch) 2>&1 | Select-Object -Last 2 | ForEach-Object { Write-Output $_ }
if ($LASTEXITCODE -ne 0) { throw "push failed" }
Write-Output ("CANDIDATE=" + $sha)
Remove-Item Env:PAASES_TOKEN -ErrorAction SilentlyContinue
Set-Location $R
















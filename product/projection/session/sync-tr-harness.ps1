$ErrorActionPreference = "Stop"
$src = "C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\qualification\product"
$repo = "C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo"
Copy-Item -Force (Join-Path $src "harness.py") (Join-Path $repo "qualification\product\harness.py")
Copy-Item -Force (Join-Path $src "oracle.json") (Join-Path $repo "qualification\product\oracle.json")
Set-Location $repo
git checkout tr-product-subject-b4 | Out-Null
git add -A
$staged = (git diff --cached --name-only | Measure-Object -Line).Lines
Write-Output ("staged=" + $staged)
if ($staged -eq 0) { throw "nothing staged" }
git -c user.name="PA-ASES Owner" -c user.email="owner@pa-ases.invalid" commit -q -m "Sync 20-case trusted harness and oracle"
$head = git rev-parse HEAD
$tok = (Get-Content "C:\Projects\Agent_Workspace\PA-ASES_Workspace\PA-ASES Maker (restricted)_API.txt" -Raw).Trim()
$env:PAASES_TOKEN = $tok
$env:GIT_TERMINAL_PROMPT = "0"
$helper = '!f() { echo "username=x-access-token"; echo "password=$PAASES_TOKEN"; }; f'
try {
  git -c credential.helper="$helper" -c core.safecrlf=false push origin HEAD:tr-product-subject-b4 2>&1 |
    Select-Object -Last 2 | ForEach-Object { Write-Output $_ }
  if ($LASTEXITCODE -ne 0) { throw "push failed" }
  Write-Output ("B4_BRANCH=" + $head)
} finally {
  Remove-Item Env:PAASES_TOKEN -ErrorAction SilentlyContinue
}

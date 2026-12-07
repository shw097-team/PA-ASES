$ErrorActionPreference = "Stop"
$repo = "C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo"
$tok = (Get-Content "C:\Projects\Agent_Workspace\API KEY\GITHUB-REPO_SHW097-4.txt" -Raw).Trim()
Set-Location $repo
git config core.longpaths true
git checkout -B tr-product-subject-b4 9467d4c663193fa207571968c8bcea35eeb31e3b | Out-Null
git add -A
$staged = (git diff --cached --name-only | Measure-Object -Line).Lines
Write-Output ("staged=" + $staged)
if ($staged -eq 0) { throw "nothing staged" }
git -c user.name="PA-ASES Owner" -c user.email="owner@pa-ases.invalid" commit -q -m "Extend product subject harness to 20 PoC0 cases"
$head = git rev-parse HEAD
$env:PAASES_TOKEN = $tok
$env:GIT_TERMINAL_PROMPT = "0"
$helper = '!f() { echo "username=x-access-token"; echo "password=$PAASES_TOKEN"; }; f'
try {
  git -c credential.helper="$helper" -c core.safecrlf=false push origin HEAD:tr-product-subject-b4 2>&1 |
    Select-Object -Last 3 | ForEach-Object { Write-Output $_ }
  if ($LASTEXITCODE -ne 0) { throw "push failed" }
  Write-Output ("B4_BRANCH=" + $head)
} finally {
  Remove-Item Env:PAASES_TOKEN -ErrorAction SilentlyContinue
}

$ErrorActionPreference = "Stop"
$R = "C:\Projects\Agent_Workspace\PA-ASES_Workspace"
$repo = "C:\Users\user\Documents\Codex\2026-12-07\56\work\trustroot\repo"
$tok = (Get-Content "C:\Projects\Agent_Workspace\API KEY\GITHUB-REPO_SHW097-4.txt" -Raw).Trim()
Set-Location $repo
git config core.longpaths true
git add -A
$staged = (git diff --cached --name-only | Measure-Object -Line).Lines
if ($staged -gt 0) {
  git -c user.name="PA-ASES Owner" -c user.email="owner@pa-ases.invalid" commit -q -m "Protected product-subject seam (candidate): trusted harness, artifact re-adjudication, unprivileged job"
}
$head = git rev-parse HEAD
$env:PAASES_TOKEN = $tok
$env:GIT_TERMINAL_PROMPT = "0"
$helper = '!f() { echo "username=x-access-token"; echo "password=$PAASES_TOKEN"; }; f'
try {
  git -c credential.helper="$helper" -c core.safecrlf=false push origin ("HEAD:refs/heads/tr-product-subject") 2>&1 |
    Select-Object -Last 3 | ForEach-Object { Write-Output $_ }
  if ($LASTEXITCODE -ne 0) { throw "branch push failed" }
  $remote = git -c credential.helper="$helper" ls-remote origin refs/heads/tr-product-subject
  Write-Output ("TR_BRANCH=" + ($remote -join " "))
} finally {
  Remove-Item Env:PAASES_TOKEN -ErrorAction SilentlyContinue
}

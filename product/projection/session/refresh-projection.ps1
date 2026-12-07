$ErrorActionPreference = "Stop"
$ws = "C:\Users\user\Documents\Codex\2026-12-07\56"
$base = "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION"
$prod = Join-Path $base "product"
$ev = Join-Path $base "evidence"
$proj = Join-Path $ws "work\product\projection"
$env:PYTHONUTF8 = "1"
chcp 65001 | Out-Null

if (Test-Path $proj) { Remove-Item -Recurse -Force $proj }
New-Item -ItemType Directory -Force -Path $proj | Out-Null
robocopy $ev (Join-Path $proj "evidence") /E /XD __pycache__ .pytest_cache projection work /NFL /NDL /NJH /NJS /NP | Out-Null
if ($LASTEXITCODE -ge 8) { throw "robocopy evidence failed" }
$global:LASTEXITCODE = 0
New-Item -ItemType Directory -Force -Path (Join-Path $proj "session") | Out-Null
Get-ChildItem (Join-Path $ws "work\*.ps1") | Where-Object { $_.Name -notin @("project-to-repo.ps1","git-access-check.ps1","push-branch.ps1","create-pr.ps1","publish-main-based.ps1","verify-projection.ps1","verify2.ps1","fetch-workflows.ps1","clone-trustroot.ps1") } | Copy-Item -Destination (Join-Path $proj "session")
Copy-Item -Force (Join-Path $ws "work\*.py") (Join-Path $proj "session") -ErrorAction SilentlyContinue
Copy-Item -Force (Join-Path $ws "work\sources.json") (Join-Path $proj "session") -ErrorAction SilentlyContinue

python (Join-Path $ws "work\make-manifest.py") $proj (Join-Path $ws "work\product") | Out-Null

$tok = (Get-Content (Join-Path "C:\Projects\Agent_Workspace\PA-ASES_Workspace" "PA-ASES Maker (restricted)_API.txt") -Raw).Trim()
$tail = if ($tok.Length -gt 16) { $tok.Substring($tok.Length - 16) } else { "" }
$patterns = @("github_pat_[A-Za-z0-9_]{20,}", "ghp_[A-Za-z0-9]{20,}", "AKIA[0-9A-Z]{16}", "-----BEGIN [A-Z ]*PRIVATE KEY-----")
$hits = @()
foreach ($f in (Get-ChildItem -Recurse -File $proj)) {
  if ($f.Length -gt 20MB) { continue }
  $text = [Text.Encoding]::UTF8.GetString([IO.File]::ReadAllBytes($f.FullName))
  foreach ($p in $patterns) { if ($text -match $p) { $hits += "$($f.FullName) :: $p" } }
  if ($tail -and $text.Contains($tail)) { $hits += "$($f.FullName) :: TOKEN_TAIL" }
}
if ($hits.Count -gt 0) { $hits | ForEach-Object { Write-Output ("SECRET HIT: " + $_) }; throw "secret scan failed" }
Write-Output ("projection files=" + (Get-ChildItem -Recurse -File $proj).Count + " scan=clean")

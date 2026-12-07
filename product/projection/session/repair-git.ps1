$ErrorActionPreference = "Stop"
$prod = "C:\Projects\Agent_Workspace\PA-ASES_Workspace\_construction\PA-ASES-NATIVE-CONSTRUCTION\product"
Set-Location $prod
if (Test-Path (Join-Path $prod ".git\MERGE_HEAD")) {
  git rm --force --quiet --cached "src/pa_ases/__pycache__/__init__.cpython-311.pyc" 2>$null
  git add -A
  git -c user.name="PA-ASES Maker" -c user.email="maker@pa-ases.invalid" commit -q -m "resolve AC08 merge (drop bytecode)"
}
foreach ($dir in @("src/pa_ases/__pycache__", "src/pa_ases/poc0/__pycache__", "tests/__pycache__")) {
  git rm -r --cached --force --quiet -- $dir 2>$null
  if (Test-Path (Join-Path $prod $dir)) { Remove-Item -Recurse -Force (Join-Path $prod $dir) }
}
Set-Content -Encoding UTF8 (Join-Path $prod ".gitignore") "__pycache__/`n*.pyc`n.pytest_cache/`nprivate-data/`ndist/`n"
git add -A
git -c user.name="PA-ASES Maker" -c user.email="maker@pa-ases.invalid" commit -q -m "purge bytecode caches from index"
$left = git ls-files | Select-String -Pattern "__pycache__|\.pyc$"
if ($left) { Write-Output "STILL: $left"; exit 1 }
Write-Output ("clean head " + (git rev-parse HEAD))

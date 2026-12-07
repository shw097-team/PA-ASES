$ErrorActionPreference = "Stop"
$src = "C:\Users\user\Documents\Codex\2026-12-07\56\work\product"
$R = "C:\Projects\Agent_Workspace\PA-ASES_Workspace"
$base = Join-Path $R "_construction\PA-ASES-NATIVE-CONSTRUCTION"
$dst = Join-Path $base "product"

New-Item -ItemType Directory -Force -Path $base, $dst, (Join-Path $base "evidence"), (Join-Path $base "delivery"), (Join-Path $base "worktrees") | Out-Null

robocopy $src $dst /E /XD __pycache__ .pytest_cache .git /NFL /NDL /NJH /NJS /NP | Out-Null
$rc = $LASTEXITCODE
if ($rc -ge 8) { throw "robocopy failed: $rc" }
$global:LASTEXITCODE = 0

# import the canonical openspec change read-only from the approved baseline
$A = Join-Path $R "PA-ASES_AMBP\revisions\2026.12.05-local.4"
if (-not (Test-Path (Join-Path $dst "openspec"))) {
  Copy-Item -Recurse -Force (Join-Path $A "openspec") (Join-Path $dst "openspec")
}
New-Item -ItemType Directory -Force -Path (Join-Path $dst "acceptance") | Out-Null
foreach ($f in @("cases.tsv","links.tsv","checkrun-contract.tsv","phase-case-bindings.tsv","pb-negative-alias.tsv","pb-negative-variants.tsv")) {
  Copy-Item -Force (Join-Path $A "acceptance\$f") (Join-Path $dst "acceptance\$f")
}

Set-Location $dst
if (-not (Test-Path (Join-Path $dst ".git"))) {
  git init -q
  git config user.name "PA-ASES Maker"
  git config user.email "maker@pa-ases.invalid"
}
git add -A
git -c user.name="PA-ASES Maker" -c user.email="maker@pa-ases.invalid" commit -q -m "PA-ASES product: B3 thin construction candidate" 2>$null
$head = git rev-parse HEAD
$spec = (Get-FileHash -Algorithm SHA256 (Join-Path $dst "openspec\changes\build-private-ase-stack\specs\private-engineering\spec.md")).Hash.ToLower()
[pscustomobject]@{ product=$dst; head=$head; spec_sha256=$spec; files=(Get-ChildItem -Recurse -File $dst | Where-Object { $_.FullName -notlike "*\.git\*" }).Count } | ConvertTo-Json
